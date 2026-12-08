#!/usr/bin/env python3
"""Sinh folder <api-dir> trong collection Postman từ tc.json. Tên mọi request bắt đầu bằng '[mã TC]'.

  python render_postman.py <api-dir> [--collection <file>]

- Chạy check stage 5 trước; FAIL hoặc chưa khoá bước 5 → không ghi.
- Chế độ demo: ghi vào <api-dir>/_out/postman/; lần đầu dựng từ script, biến và folder 00-setup của collection thật (chỉ đọc).
- Chỉ thay folder trùng tên api-dir; folder khác, script và biến cấp collection giữ nguyên.
- Setup chạy trong pre-request bằng pm.sendRequest; loại này không kế thừa script cấp collection nên tự gắn X-Student-Id.
- Đọc lại và dọn là request riêng ngay sau request chính ('[mã] đọc lại…', '[mã] dọn…'). Không gộp vào test script:
  report Newman chỉ giữ request/response CUỐI của mỗi item, gộp thì report hiện lệnh dọn thay cho request đang kiểm.
- known_bug + biến SKIP_KNOWN_BUGS=true → bỏ qua cả TC, ghi assertion "skipped" kèm link issue.
- Setup không 2xx → assertion "SETUP…" fail, bỏ qua request chính và các request theo sau (Blocked).
"""
import argparse
import json
from pathlib import Path

from _common import die, enabled, latest_frozen, load_api, out_root
from check_api_tc import Checker, report

COMMON = r"""
// {{$day+N}} / {{$day-N}}: ngày UTC hôm nay ± N dạng YYYY-MM-DD (Postman không có biến ngày tương đối).
const days = v => v.replace(/\{\{\$day([+-]\d+)\}\}/g, (_, n) => new Date(Date.now() + Number(n) * 864e5).toISOString().slice(0, 10));
const sub = v => typeof v === 'string' ? pm.variables.replaceIn(days(v))
  : Array.isArray(v) ? v.map(sub)
  : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, sub(x)])) : v;
const parse = res => { try { return res.json(); } catch (e) { return undefined; } };
// Bước đi 'id=12' trên mảng: phần tử có id là 12 (so dạng chuỗi).
const step = (x, k) => Array.isArray(x) && k.includes('=') ? x.find(e => e && String(e[k.split('=')[0]]) === k.split('=')[1]) : x[k];
const dig = (o, path) => path === '' ? o : path.split('.').reduce((x, k) => x === null || x === undefined ? undefined : step(x, k), o);
""".strip()

PRE = r"""
const halt = () => { pm.variables.set('_haltedTc', TC.id); pm.execution.skipRequest(); };
const send = (s, cb) => {
  const header = { 'X-Student-Id': pm.variables.get('studentId') };
  const auth = s.auth === 'user' ? 'Bearer {{userToken}}' : s.auth === 'admin' ? 'Bearer {{adminToken}}'
    : s.auth.bearer !== undefined ? 'Bearer ' + s.auth.bearer : s.auth.raw;
  if (auth !== undefined) header.Authorization = sub(auth);
  const req = { url: sub('{{baseUrl}}' + s.path), method: s.method, header };
  const raw = s.raw_body !== undefined ? sub(s.raw_body) : s.body !== undefined ? JSON.stringify(sub(s.body)) : undefined;
  if (raw !== undefined) { header['Content-Type'] = 'application/json'; req.body = { mode: 'raw', raw }; }
  Object.assign(header, sub(s.headers || {}));
  pm.sendRequest(req, cb);
};
// Dựng trạng thái tuần tự; mỗi bước phải 2xx và lấy được biến cần lưu.
const setup = i => {
  if (i >= TC.setup.length) return;
  const s = TC.setup[i];
  send(s, (err, res) => {
    let good = false;
    pm.test(`[${TC.id}] SETUP ${i + 1} – ${s.name}: 2xx`, () => {
      if (err) throw new Error(String(err));
      pm.expect(res.code, res.text().slice(0, 200)).to.be.within(200, 299);
      for (const [k, p] of Object.entries(s.save || {})) {
        const v = dig(parse(res), p);
        pm.expect(v, `lưu ${k} từ ${p}`).to.not.equal(undefined);
        pm.variables.set(k, v);
      }
      good = true;
    });
    good ? setup(i + 1) : halt();
  });
};
if (TC.known_bug && String(pm.variables.get('SKIP_KNOWN_BUGS')).toLowerCase() === 'true') {
  console.log(`[${TC.id}] bỏ qua, lỗi đã biết: ${TC.known_bug}`);
  pm.test.skip(`[${TC.id}] KNOWN_BUG ${TC.known_bug}`, () => {});
  halt();
} else {
  pm.variables.unset('_haltedTc');
  for (const [k, v] of Object.entries(TC.vars)) pm.variables.set(k, sub(v));
  setup(0);
}
""".strip()

# Request đọc lại / dọn: bỏ qua nếu request chính của TC đã bị bỏ qua.
FOLLOW = "if (pm.variables.get('_haltedTc') === TC.id) pm.execution.skipRequest();"
CLEAN = "pm.test(`[${TC.id}] CLEANUP ${TC.n} – ${TC.name}: 2xx`, () => pm.expect(pm.response.code).to.be.within(200, 299));"

POST = r"""
const OPS = {
  equals: (a, v) => pm.expect(a).to.eql(v), not_equals: (a, v) => pm.expect(a).to.not.eql(v),
  exists: a => pm.expect(a).to.not.equal(undefined), not_exists: a => pm.expect(a).to.equal(undefined),
  type: (a, v) => pm.expect(a).to.be.a(v), contains: (a, v) => pm.expect(a).to.include(v),
  not_contains: (a, v) => pm.expect(a).to.not.include(v), matches: (a, v) => pm.expect(a).to.match(new RegExp(v)),
  one_of: (a, v) => pm.expect(a).to.be.oneOf(v), gt: (a, v) => pm.expect(a).to.be.above(v),
  gte: (a, v) => pm.expect(a).to.be.at.least(v), lt: (a, v) => pm.expect(a).to.be.below(v), lte: (a, v) => pm.expect(a).to.be.at.most(v)
};
const res = pm.response, e = TC.expect;
// Response không phải JSON là kết quả thật → AssertionError. Lỗi loại khác trong pm.test = lỗi script (triage dựa vào điều này).
const jsonBody = () => {
  const b = parse(res);
  if (b === undefined) pm.expect.fail('response không phải JSON: ' + res.text().slice(0, 100));
  return b;
};
const t = (name, fn) => pm.test(`[${TC.id}] ${TC.where}${name}`, fn);
t(`status ${e.status.join('/')}`, () => pm.expect(res.code).to.be.oneOf(e.status));
for (const j of e.json || []) t(`${j.path || '(body)'} ${j.op}${'value' in j ? ' ' + JSON.stringify(j.value) : ''}`,
  () => OPS[j.op](dig(jsonBody(), sub(j.path)), sub(j.value)));
if (e.schema) t('schema', () => { jsonBody(); pm.response.to.have.jsonSchema(e.schema); });
for (const [k, v] of Object.entries(e.headers || {})) v === null
  ? t(`không có header ${k}`, () => pm.expect(res.headers.has(k)).to.equal(false))
  : t(`header ${k} chứa ${v}`, () => pm.expect(String(res.headers.get(k))).to.include(v));
for (const s of e.body_not_contains || []) t(`body không chứa ${s}`, () => pm.expect(res.text()).to.not.include(sub(s)));
if (e.max_ms) t(`≤ ${e.max_ms} ms`, () => pm.expect(res.responseTime).to.be.at.most(e.max_ms));
""".strip()


def event(listen, data, *code):
    tc = json.dumps(data, ensure_ascii=False)
    for c in (0x2028, 0x2029):  # xuống dòng theo chuẩn JS cũ
        tc = tc.replace(chr(c), f"\\u{c:04x}")
    return {"listen": listen, "script": {"type": "text/javascript", "exec": "\n".join((f"const TC = {tc};", *code)).split("\n")}}


def request(r, desc):
    header = []
    if "body" in r or "raw_body" in r:
        header.append({"key": "Content-Type", "value": "application/json"})
    if isinstance(r["auth"], str):
        auth = {"user": "Bearer {{userToken}}", "admin": "Bearer {{adminToken}}", "none": None}[r["auth"]]
    else:
        auth = f"Bearer {r['auth']['bearer']}" if "bearer" in r["auth"] else r["auth"]["raw"]
    if auth is not None:
        header.append({"key": "Authorization", "value": auth})
    for k, v in r.get("headers", {}).items():
        header = [h for h in header if h["key"].lower() != k.lower()] + [{"key": k, "value": v}]
    req = {"method": r["method"], "header": header, "url": "{{baseUrl}}" + r["path"], "description": desc}
    if "body" in r or "raw_body" in r:
        raw = r["raw_body"] if "raw_body" in r else json.dumps(r["body"], ensure_ascii=False, indent=2)
        req["body"] = {"mode": "raw", "raw": raw, "options": {"raw": {"language": "json"}}}
    return req


def items(tc):
    """Request chính + các request đọc lại + các request dọn của một TC."""
    i = tc["id"]
    pre = {"id": i, "known_bug": tc.get("known_bug"), "vars": tc.get("vars", {}), "setup": tc.get("setup", [])}
    desc = (f"Nguồn: {', '.join(tc['source'])} · {tc['group']}/{tc['technique']} · {tc['origin']}\n\n"
            f"Tiền điều kiện: {tc['precondition']}\n\nExpected: {tc['expected_text']}")
    out = [{"name": f"[{i}] {tc['title']}", "request": request(tc["request"], desc),
            "event": [event("prerequest", pre, COMMON, PRE),
                      event("test", {"id": i, "where": "", "expect": tc["expect"]}, COMMON, POST)]}]
    follow = event("prerequest", {"id": i}, FOLLOW)
    for n, v in enumerate(tc.get("verify", []), 1):
        data = {"id": i, "where": f"đọc lại {v['name']}: ", "expect": v["expect"]}
        out.append({"name": f"[{i}] đọc lại {n} – {v['name']}", "request": request(v, f"Kiểm side-effect của {i}"),
                    "event": [follow, event("test", data, COMMON, POST)]})
    for n, s in enumerate(tc.get("cleanup", []), 1):
        out.append({"name": f"[{i}] dọn {n} – {s['name']}", "request": request(s, f"Trả lại dữ liệu sau {i}"),
                    "event": [follow, event("test", {"id": i, "n": n, "name": s["name"]}, CLEAN)]})
    return out


def one_collection(d):
    found = list((d / "postman").glob("*.postman_collection.json"))
    if len(found) > 1:
        die(f"{d / 'postman'} có {len(found)} collection, chỉ rõ bằng --collection")
    return found[0] if found else None


def demo_collection(api_dir, root, given):
    """Collection riêng của demo. --collection ở chế độ demo chỉ là nguồn để dựng lần đầu, không bao giờ bị ghi."""
    if p := one_collection(root):
        return p
    src = given or next((c for d in api_dir.resolve().parents if (c := one_collection(d))), None)
    if not src:
        die("demo: không thấy collection gốc ở các thư mục cha, chỉ rõ bằng --collection")
    col = json.loads(src.read_text(encoding="utf-8"))
    col["info"] = {k: v for k, v in col["info"].items() if k != "_postman_id"} | {"name": col["info"]["name"] + " [DEMO]"}
    col["item"] = [x for x in col["item"] if x["name"] == "00-setup"]
    p = root / "postman" / "demo.postman_collection.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(col, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("api_dir", type=Path)
    ap.add_argument("--collection", type=Path)
    a = ap.parse_args()
    c = Checker(a.api_dir)
    data = c.run(5)
    if report(c, 5, data):
        die("check stage 5 FAIL → quay lại bước 4; không render")
    if not latest_frozen(a.api_dir, "5"):
        die("chưa khoá Expected: chạy freeze.py --step 5 trước")
    folder = a.api_dir.resolve().name
    api, root = load_api(a.api_dir), out_root(a.api_dir)
    col_path = demo_collection(a.api_dir, root, a.collection) if api["demo"] else a.collection or one_collection(root)
    if not col_path:
        die(f"không thấy collection trong {root / 'postman'}, chỉ rõ bằng --collection")
    col = json.loads(col_path.read_text(encoding="utf-8"))
    if "X-Student-Id" not in json.dumps(col.get("event", [])):
        die("pre-request cấp collection không gắn X-Student-Id")
    live = [t for t in data["tcs"] if enabled(t)]
    new = {"name": folder, "description": f"{api['method']} {api['endpoint']} – sinh từ {folder}/tc.json, không sửa tay.",
           "item": [x for t in live for x in items(t)]}
    names = [x["name"] for x in col["item"]]
    if folder in names:
        col["item"][names.index(folder)] = new
    else:
        col["item"].append(new)
    if not any(v["key"] == "SKIP_KNOWN_BUGS" for v in col.setdefault("variable", [])):
        col["variable"].append({"key": "SKIP_KNOWN_BUGS", "value": "false"})
    col_path.write_text(json.dumps(col, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    kb = sum(bool(t.get("known_bug")) for t in live)
    print(f"{col_path.name} / {folder}: {len(live)} TC, {len(new['item'])} request ({kb} TC gắn known_bug)")


if __name__ == "__main__":
    main()

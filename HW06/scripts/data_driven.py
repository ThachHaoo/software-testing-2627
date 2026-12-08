#!/usr/bin/env python3
"""Sinh dữ liệu cho Collection Runner từ api2-coupon/tc.json (Expected đã khoá, không gõ tay):

  python HW06/scripts/data_driven.py

- postman/data/coupon_dom.csv: nhóm TC miền "tổng đơn so với ngưỡng tối thiểu", mỗi TC một dòng.
- folder 04-data-driven-coupon trong collection: 1 request dùng {{code}}, {{total_amount}} và Expected từ CSV.
CI và lượt chính thức chọn folder bằng --folder nên không chạy folder này.
"""
import csv
import json
import re
from pathlib import Path

HW = Path(__file__).resolve().parent.parent
PICK = [f"CPN-DOM-{n:02d}" for n in (1, 2, 3, 4, 5, 6, 7, 8, 10)]
FOLDER = "04-data-driven-coupon"
COLS = ["tc_id", "code", "total_amount", "expected_status", "expected_discount", "expected_final"]

PRE = r"""
// Mỗi dòng CSV dùng một user mới để lượt dùng mã không ảnh hưởng nhau.
if (!pm.iterationData.get('tc_id')) throw new Error('Chưa chọn file dữ liệu: postman/data/coupon_dom.csv (xem RUNNER.md)');
const email = `ddt.${pm.variables.replaceIn('{{$guid}}')}@example.com`, password = 'Test1234!';
const post = (path, body, cb) => pm.sendRequest({
  url: pm.variables.replaceIn('{{baseUrl}}') + path, method: 'POST',
  header: { 'Content-Type': 'application/json', 'X-Student-Id': pm.variables.get('studentId') },
  body: { mode: 'raw', raw: JSON.stringify(body) }
}, (err, res) => {
  pm.test(`SETUP ${path}: 2xx`, () => { if (err) throw new Error(String(err)); pm.expect(res.code).to.be.within(200, 299); });
  if (!err && res.code < 300) cb(res.json());
});
post('/api/register', { name: 'Nguyen Van A', email, password }, r => {
  pm.variables.set('uid', r.id);
  post('/api/login', { email, password }, l => pm.variables.set('tok', l.token));
});
""".strip()

TEST = r"""
const d = k => pm.iterationData.get(k), id = d('tc_id');
const body = pm.response.json();
pm.test(`[${id}] ${d('code')} / ${d('total_amount')}: status ${d('expected_status')}`, () => pm.response.to.have.status(Number(d('expected_status'))));
for (const [field, col] of [['discount_amount', 'expected_discount'], ['final_amount', 'expected_final']]) {
  const want = d(col);
  if (want === '' || want === undefined || want === null) pm.test(`[${id}] không có ${field}`, () => pm.expect(body[field]).to.equal(undefined));
  else pm.test(`[${id}] ${field} = ${want}`, () => pm.expect(body[field]).to.equal(Number(want)));
}
""".strip()


def main():
    tcs = {t["id"]: t for t in json.loads((HW / "api2-coupon/tc.json").read_text(encoding="utf-8"))["tcs"]}
    rows = []
    for i in PICK:
        t = tcs[i]
        m = re.fullmatch(r'\{"code": "(\w+)", "total_amount": (\d+), "user_id": \{\{uid\}\}\}', t["request"]["raw_body"])
        want = {j["path"]: j.get("value", "") for j in t["expect"]["json"]}
        if not m or len(t["expect"]["status"]) != 1 or t["verify"] or set(want) != {"discount_amount", "final_amount"}:
            raise SystemExit(f"DỪNG: {i} không cùng dạng với request data-driven")
        rows.append([i, m[1], m[2], t["expect"]["status"][0], want["discount_amount"], want["final_amount"]])
    out = HW / "postman/data/coupon_dom.csv"
    with open(out, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([COLS, *rows])
    js = lambda listen, src: {"listen": listen, "script": {"type": "text/javascript", "exec": src.split("\n")}}
    folder = {
        "name": FOLDER,
        "description": "Data-driven: chạy bằng Collection Runner với postman/data/coupon_dom.csv, xem postman/RUNNER.md. Sinh bằng scripts/data_driven.py, không sửa tay.",
        "item": [{"name": "Apply coupon – dữ liệu từ CSV", "event": [js("prerequest", PRE), js("test", TEST)],
                  "request": {"method": "POST", "url": "{{baseUrl}}/api/apply-coupon",
                              "header": [{"key": "Content-Type", "value": "application/json"}, {"key": "Authorization", "value": "Bearer {{tok}}"}],
                              "body": {"mode": "raw", "raw": '{"code": "{{code}}", "total_amount": {{total_amount}}, "user_id": {{uid}}}', "options": {"raw": {"language": "json"}}}}}]}
    p = HW / "postman/HW06_API.postman_collection.json"
    col = json.loads(p.read_text(encoding="utf-8"))
    col["item"] = [x for x in col["item"] if x["name"] != FOLDER] + [folder]
    p.write_text(json.dumps(col, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{out}: {len(rows)} dòng · folder {FOLDER}")


if __name__ == "__main__":
    main()

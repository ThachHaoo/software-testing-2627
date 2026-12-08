#!/usr/bin/env python3
"""Kiểm assumptions.md / tc.json / audit.md / extend_sv.md của một API. Lỗi → exit 1.

  python check_api_tc.py <api-dir> --stage 0|2|3|5
  python check_api_tc.py <api-dir> --init-sv     # sinh khung audit.md, extend_sv.md (giữ ô SV đã điền)
  python check_api_tc.py <api-dir> --skip-sv 1|4 # chỉ demo = true: ô SV còn trống → "bỏ qua (demo)"

stage 0: khảo sát đủ bảng, đủ 7 SEC được phân loại.
stage 2: thêm – SV đã duyệt; TC miền + trạng thái đúng cấu trúc, phủ mọi EC và T.
stage 3: thêm – ≥ min_tc TC do AI sinh, đủ 4 nhóm, mỗi SEC trong phạm vi có TC.
stage 5: thêm – audit đủ, ≥ min_sv TC của SV khớp extend_sv.md, không đổi phần đã khoá.
"""
import argparse
import json
import re
from pathlib import Path

from _common import (ALL_SEC, GROUP_CODE, PLACEHOLDER, SKILL, SKIP, enabled, die, expect_text, latest_frozen,
                     load_api, load_tc, locked_view, md_cell, md_rows, request_text)

VERDICTS = ("VALID", "INVALID", "INCOMPLETE")
TYPES = {"object": dict, "array": list, "string": str, "boolean": bool, "null": type(None)}
AUDIT_HEAD = ["TC", "Tiêu đề", "Request", "Expected (lời)", "Máy kiểm", "Nguồn", "Verdict", "Lý do", "Đã sửa gì"]
AUDIT_SV = ["<SV chấm>", "<SV viết>", "<SV viết hoặc ->"]


def validate(v, sch, root, path="$"):
    """Validator cho tập con JSON Schema mà references/tc_schema.json dùng."""
    if "$ref" in sch:
        node = root
        for k in sch["$ref"][2:].split("/"):
            node = node[k]
        return validate(v, node, root, path)
    if "anyOf" in sch:
        if any(not validate(v, s, root, path) for s in sch["anyOf"]):
            return []
        return [f"{path}: không khớp dạng nào cho phép ({json.dumps(v, ensure_ascii=False)[:80]})"]
    if "enum" in sch:
        return [] if v in sch["enum"] else [f"{path}: {v!r} không thuộc {sch['enum']}"]
    t = sch.get("type")
    if t == "integer":
        ok = isinstance(v, int) and not isinstance(v, bool)
    else:
        ok = t is None or isinstance(v, TYPES[t])
    if not ok:
        return [f"{path}: phải là {t}"]
    err = []
    if isinstance(v, str):
        if len(v) < sch.get("minLength", 0):
            err.append(f"{path}: quá ngắn (≥ {sch['minLength']} ký tự)")
        if "pattern" in sch and not re.search(sch["pattern"], v):
            err.append(f"{path}: {v!r} không khớp {sch['pattern']}")
    if isinstance(v, list):
        if len(v) < sch.get("minItems", 0):
            err.append(f"{path}: cần ≥ {sch['minItems']} phần tử")
        for i, x in enumerate(v):
            err += validate(x, sch.get("items", {}), root, f"{path}[{i}]")
    if isinstance(v, dict):
        props = sch.get("properties", {})
        err += [f"{path}: thiếu '{k}'" for k in sch.get("required", []) if k not in v]
        for k, x in v.items():
            if k in props:
                err += validate(x, props[k], root, f"{path}.{k}")
            elif sch.get("additionalProperties") is False:
                err.append(f"{path}: trường lạ '{k}'")
    return err


class Checker:
    def __init__(self, api_dir, ignore_lock=False):
        self.dir = Path(api_dir)
        self.api = load_api(api_dir)
        self.ignore_lock = ignore_lock
        self.err, self.warn = [], []
        self.survey_ids = {"A": {}, "V": {}, "S": {}, "T": {}}

    def read(self, name):
        p = self.dir / name
        if not p.exists():
            self.err.append(f"không có {p}")
            return ""
        return p.read_text(encoding="utf-8")

    def skipped(self, name, text):
        """Chuỗi bỏ qua chỉ hợp lệ trong demo. Với API thật, có ở bất kỳ đâu trong file của SV cũng là lỗi."""
        if n := text.count(SKIP):
            if self.api["demo"]:
                self.warn.append(f"{name}: {n} ô SV '{SKIP}'")
            else:
                self.err.append(f"{name}: {n} ô '{SKIP}' – chỉ dùng được khi demo = true, SV phải tự điền")

    # bước 0–1
    def survey(self, approved):
        text = self.read("assumptions.md")
        for k in self.survey_ids:
            self.survey_ids[k], dup = md_rows(text, rf"{k}-\d{{2,}}")
            self.err += [f"assumptions.md: mã {d} bị trùng" for d in dup]
            if not self.survey_ids[k]:
                self.err.append(f"assumptions.md: bảng {k}-xx trống")
        for i, c in self.survey_ids["A"].items():
            if len(c) != 6 or not all(c):
                self.err.append(f"assumptions.md {i}: cần đủ 6 cột, không ô trống (đang có {len(c)})")
        if not any(len(c) > 1 and c[1] == "schema" for c in self.survey_ids["A"].values()):
            self.err.append("assumptions.md: chưa có A-xx loại 'schema' (giả định hình dạng response)")
        sec, na = set(self.api["sec"]), set(self.api["sec_na"])
        if sec & na:
            self.err.append(f"api.toml: {sorted(sec & na)} vừa ở sec vừa ở sec_na")
        if missing := [s for s in ALL_SEC if s not in sec | na]:
            self.err.append(f"api.toml: {missing} chưa xếp vào sec hoặc sec_na (kèm lý do)")
        if unknown := sorted((sec | na) - set(ALL_SEC)):
            self.err.append(f"api.toml: mã lạ {unknown}")
        if approved:
            self.skipped("assumptions.md", text)
            n = re.sub(r"<!--.*?-->", "", text, flags=re.S).count(PLACEHOLDER)  # chú thích của template có nhắc tên ô
            if n:
                self.err.append(f"assumptions.md: còn {n} ô '{PLACEHOLDER}…' – SV chưa duyệt xong (bước 1)")
            for i, c in self.survey_ids["A"].items():
                if not re.match(r"(OK|BỎ)\b", c[-1]) and not (self.api["demo"] and c[-1] == SKIP):
                    self.err.append(f"assumptions.md {i}: cột SV duyệt phải bắt đầu bằng OK hoặc BỎ, đang là {c[-1]!r}")

    # bước 2–3
    def tcs(self, stage):
        data = load_tc(self.dir / "tc.json")
        schema = json.loads((SKILL / "references" / "tc_schema.json").read_text(encoding="utf-8"))
        bad = validate(data, schema, schema)
        self.err += [f"tc.json {e}" for e in bad]
        if bad:
            return None  # cấu trúc hỏng thì các kiểm sau không đáng tin
        tcs, seen, sigs = data["tcs"], set(), {}
        parts = {}
        for p in data["partitions"]:
            if p["id"] in parts:
                self.err.append(f"{p['id']}: lớp bị trùng mã")
            parts[p["id"]] = p
            if p["var"] not in self.survey_ids["V"]:
                self.err.append(f"{p['id']}: biến {p['var']} không có trong assumptions.md")
        for t in tcs:
            self.one(t, parts, seen, sigs)
        live = [t for t in tcs if enabled(t)]
        covered = {c for t in live for c in t["covers"]}
        for what, ids in (("lớp", parts), ("chuyển trạng thái", self.survey_ids["T"])):
            if miss := [i for i in ids if i not in covered]:
                self.err.append(f"{what} chưa có TC phủ: {miss}")
        vars_with_ec = {p["var"] for p in data["partitions"]}
        if miss := [v for v in self.survey_ids["V"] if v not in vars_with_ec]:
            self.err.append(f"biến chưa phân lớp: {miss}")
        if stage >= 3:
            ai = [t for t in tcs if t["origin"] != "SV"]
            if len(ai) < self.api["min_tc"]:
                self.err.append(f"mới có {len(ai)} TC do AI sinh, cần ≥ {self.api['min_tc']}")
            for g in GROUP_CODE:
                if not any(t["group"] == g for t in live):
                    self.err.append(f"nhóm {g} chưa có TC")
            cited = {s for t in live for s in t["source"]}
            if miss := [s for s in self.api["sec"] if s not in cited]:
                self.err.append(f"SEC trong phạm vi chưa có TC: {miss}")
        return data

    def one(self, t, parts, seen, sigs):
        i, e = t["id"], self.err.append
        if i in seen:
            e(f"{i}: trùng mã")
        seen.add(i)
        prefix, code = i.split("-")[:2]
        if prefix != self.api["prefix"]:
            e(f"{i}: tiền tố phải là {self.api['prefix']}")
        want = "SV" if t["origin"] == "SV" else GROUP_CODE[t["group"]]
        if code != want:
            e(f"{i}: origin={t['origin']}, group={t['group']} thì mã phải là {want}")
        for s in t["source"]:
            if s.startswith("A-"):
                row = self.survey_ids["A"].get(s)
                if not row:
                    e(f"{i}: {s} không có trong assumptions.md")
                elif row[-1].startswith("BỎ"):
                    e(f"{i}: {s} đã bị SV bỏ, không dùng làm căn cứ")
            elif s.startswith("FR-") and s.split(".")[0] not in self.api["fr"]:
                e(f"{i}: {s} ngoài phạm vi api.toml fr={self.api['fr']}")
            elif s.startswith("SEC-") and s not in self.api["sec"]:
                e(f"{i}: {s} không nằm trong api.toml sec")
        ecs = [c for c in t["covers"] if c.startswith("EC-")]
        for c in t["covers"]:
            if c not in (parts if c.startswith("EC-") else self.survey_ids["T"]):
                e(f"{i}: covers {c} không tồn tại")
        if t["origin"] != "SV":
            g = t["group"]
            if g == "domain" and not ecs:
                e(f"{i}: TC miền phải phủ ≥ 1 EC")
            if g == "state" and not any(c.startswith("T-") for c in t["covers"]):
                e(f"{i}: TC trạng thái phải phủ ≥ 1 T")
            if g == "domain" and sum(1 for c in ecs if c in parts and not parts[c]["valid"]) > 1:
                e(f"{i}: phủ > 1 lớp không hợp lệ (lỗi này che lỗi kia)")
            if g == "security" and not any(s.startswith("SEC-") for s in t["source"]):
                e(f"{i}: TC bảo mật phải dẫn SEC-xx")
            if g == "schema" and not ("schema" in t["expect"] or any("schema" in v["expect"] for v in t.get("verify", []))):
                e(f"{i}: TC schema không có expect.schema")
        for where, r in [("request", t["request"])] + [(s["name"], s) for k in ("setup", "verify", "cleanup") for s in t.get(k, [])]:
            if "body" in r and "raw_body" in r:
                e(f"{i} ({where}): dùng cả body lẫn raw_body")
        for ex in [t["expect"]] + [v["expect"] for v in t.get("verify", [])]:
            for j in ex.get("json", []):
                if j["op"] not in ("exists", "not_exists") and "value" not in j:
                    e(f"{i}: {j['path']} {j['op']} thiếu value")
                elif j["op"] == "matches":
                    try:
                        re.compile(j["value"])
                    except (re.error, TypeError) as x:
                        e(f"{i}: regex {j['value']!r} hỏng ({x})")
        main = (t["request"]["method"], t["request"]["path"].split("?")[0])
        if t["origin"] != "SV" and main[0] != self.api["method"]:
            self.warn.append(f"{i}: method {main[0]} khác API đang kiểm ({self.api['method']} {self.api['endpoint']})")
        sig = json.dumps([t.get("vars"), t.get("setup"), t["request"]], sort_keys=True)
        if enabled(t) and t["group"] != "schema":
            if sig in sigs:
                self.warn.append(f"{i}: cùng setup + request với {sigs[sig]} (trùng lặp?)")
            sigs.setdefault(sig, i)
        ok2xx = any(200 <= s < 300 for s in t["expect"]["status"])
        if main[0] != "GET" and ok2xx and not (t.get("cleanup") or t.get("setup")):
            self.warn.append(f"{i}: đổi dữ liệu nhưng không có setup riêng hay cleanup (Self-cleaning)")
        if not (set(t["expect"]) - {"status"} or t.get("verify")):
            self.warn.append(f"{i}: chỉ kiểm status code")

    # bước 4–5
    def human(self, data):
        tcs = {t["id"]: t for t in data["tcs"]}
        ai = {i: t for i, t in tcs.items() if t["origin"] != "SV"}
        audit, extend = self.read("audit.md"), self.read("extend_sv.md")
        self.skipped("audit.md", audit)
        self.skipped("extend_sv.md", extend)
        rows, dup = md_rows(audit, r"[A-Z]{2,5}-[A-Z]+-\d{2,}")
        self.err += [f"audit.md: {d} có 2 dòng" for d in dup]
        f3 = latest_frozen(self.dir, "3")
        if not f3:
            self.err.append("chưa có bản đóng băng bước 3")
        orig = {t["id"]: t for t in load_tc(f3)["tcs"]} if f3 else {}
        if gone := sorted(set(orig) - set(tcs)):
            self.err.append(f"TC AI bị xoá khỏi tc.json: {gone} – giữ lại, đặt enabled=false")
        for i, t in ai.items():
            c = rows.get(i)
            if not c or len(c) != len(AUDIT_HEAD):
                self.err.append(f"audit.md: {i} thiếu dòng hoặc lệch cột")
                continue
            verdict, reason = c[6], c[7]
            if any(PLACEHOLDER in x for x in c[6:]) or not reason:
                self.err.append(f"audit.md: {i} SV chưa chấm xong")
                continue
            skip = self.api["demo"] and c[6:] == [SKIP] * 3
            if verdict not in VERDICTS and not skip:
                self.err.append(f"audit.md: {i} verdict {verdict!r} không thuộc {VERDICTS}")
                continue
            if i not in orig:
                if f3:
                    self.err.append(f"{i}: origin {t['origin']} nhưng không có trong bản đóng băng bước 3")
                continue
            changed = locked_view(t) != locked_view(orig[i])
            if changed and verdict == "VALID":
                self.err.append(f"{i}: verdict VALID nhưng nội dung đã khác bản AI")
            if changed and skip:
                self.err.append(f"{i}: audit bỏ qua nhưng nội dung đã khác bản AI")
            if not changed and verdict != "VALID" and not skip:
                self.err.append(f"{i}: verdict {verdict} nhưng chưa sửa và chưa enabled=false")
            if enabled(t) and changed != (t["origin"] == "Both"):
                self.err.append(f"{i}: origin phải là {'Both' if changed else 'AI'}")
        # TC của SV: lời trong extend_sv.md là bản gốc, tc.json chỉ là bản chép
        ext = parse_extend(extend)
        sv = {i: t for i, t in tcs.items() if t["origin"] == "SV"}
        skip = {i for i, x in ext.items() if self.api["demo"] and x["title"] == x["expected"] == x["source"] == SKIP}
        filled = {i: x for i, x in ext.items() if PLACEHOLDER not in x["raw"] and i not in skip}
        if len(filled) + len(skip) < self.api["min_sv"]:
            self.err.append(f"extend_sv.md: {len(filled)} TC đã viết xong, cần ≥ {self.api['min_sv']}")
        for i in sorted(set(filled) ^ set(sv)):
            self.err.append(f"{i}: chỉ có ở {'extend_sv.md' if i in filled else 'tc.json'}")
        for i in set(filled) & set(sv):
            if filled[i]["title"] != sv[i]["title"]:
                self.err.append(f"{i}: tiêu đề trong tc.json khác extend_sv.md")
            if filled[i]["expected"] != sv[i]["expected_text"]:
                self.err.append(f"{i}: expected_text khác dòng Expected SV viết")
            src = [s.strip() for s in filled[i]["source"].split(",") if s.strip()]
            if src != sv[i]["source"]:
                self.err.append(f"{i}: source khác dòng Nguồn SV viết")
        gap = self.dir / "gap_analysis_sv.md"
        gap_text = gap.read_text(encoding="utf-8") if gap.exists() else ""
        self.skipped("gap_analysis_sv.md", gap_text)
        no_4b = skip and not filled  # demo: không có TC của SV nên bỏ qua bước 4b
        if (not gap_text or PLACEHOLDER in gap_text) and not no_4b:
            self.warn.append("gap_analysis_sv.md chưa có hoặc chưa viết xong (bước 4b)")
        # khoá Expected
        base = latest_frozen(self.dir, "5")
        if base and not self.ignore_lock:
            old = {t["id"]: locked_view(t) for t in load_tc(base)["tcs"]}
            for i in sorted(set(old) | set(tcs)):
                if i not in old or i not in tcs:
                    self.err.append(f"{i}: {'thêm' if i in tcs else 'xoá'} sau khi đã khoá ({base.name})")
                    continue
                new = locked_view(tcs[i])
                if diff := [k for k in new if new[k] != old[i][k]]:
                    self.err.append(f"{i}: đổi {diff} sau khi đã khoá ({base.name})")

    def run(self, stage):
        self.survey(approved=stage >= 2)
        data = self.tcs(stage) if stage >= 2 else None
        if stage >= 5 and data:
            self.human(data)
        return data


def parse_extend(text):
    """Khối '### <mã> – <tiêu đề>' + các dòng '- Nhãn: giá trị'."""
    out = {}
    for m in re.finditer(r"^### (\S+) – (.*?)\s*$(.*?)(?=^### |\Z)", text, re.M | re.S):
        body = m[3]

        def field(label):
            f = re.search(rf"^- {label}: *(.*?)\s*$", body, re.M)
            return f[1] if f else ""
        out[m[1]] = {"title": m[2], "expected": field("Expected"), "source": field("Nguồn"), "raw": m[0]}
    return out


def init_sv(c):
    data = load_tc(c.dir / "tc.json")
    p = c.dir / "audit.md"
    old = md_rows(p.read_text(encoding="utf-8"), r"[A-Z]{2,5}-[A-Z]+-\d{2,}")[0] if p.exists() else {}
    ai = [t for t in data["tcs"] if t["origin"] != "SV"]
    done = {i for i, r in old.items() if r[6:] != AUDIT_SV}
    if lost := sorted(done - {t["id"] for t in ai}):
        raise SystemExit(f"DỪNG: {lost} SV đã chấm nhưng không còn trong tc.json – không ghi file nào")
    if bad := [i for i in done if len(old[i]) != len(AUDIT_HEAD)]:
        raise SystemExit(f"DỪNG: audit.md {bad} lệch số cột (dấu | trong ô phải viết \\|) – không ghi file nào")
    row = "| " + " | ".join(AUDIT_HEAD) + " |\n|" + "---|" * len(AUDIT_HEAD) + "\n"
    for t in ai:
        machine = expect_text(t["expect"]) + "".join(f" ‖ đọc lại {v['name']}: {expect_text(v['expect'])}" for v in t.get("verify", []))
        cells = [t["id"], t["title"], f"Trước: {t['precondition']}\n{request_text(t)}", t["expected_text"], machine, ", ".join(t["source"])]
        cells += old[t["id"]][6:] if t["id"] in done else AUDIT_SV
        row += "| " + " | ".join(md_cell(x) for x in cells) + " |\n"
    if p.exists():  # chỉ thay bảng, giữ mọi chữ SV viết ngoài bảng
        lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
        idx = [k for k, ln in enumerate(lines) if ln.lstrip().startswith("|")]
        if not idx or idx[-1] - idx[0] + 1 != len(idx):
            raise SystemExit("DỪNG: audit.md phải có đúng 1 bảng liền nhau – không ghi file nào")
        new = "".join(lines[:idx[0]]) + row + "".join(lines[idx[-1] + 1:])
    else:
        new = (f"# Audit TC do AI sinh – {c.api['name']}\n\n"
               "Verdict: VALID / INVALID / INCOMPLETE. Thang đo: `references/checklist_7_attributes.md` của skill.\n"
               "Sửa TC thì sửa trong `tc.json` (origin = Both); bỏ hẳn thì `enabled: false`. Dấu `|` trong ô viết `\\|`.\n\n" + row)
    p.write_text(new, encoding="utf-8", newline="\n")
    print(f"{p}: {len(ai)} TC, giữ {len(done)} dòng SV đã điền")
    q = c.dir / "extend_sv.md"
    if q.exists():
        print(f"{q}: đã có, không đụng")
        return
    s = (f"# TC SV tự viết – {c.api['name']}\n\n"
         "Mỗi TC một khối. Nguồn: mã cách nhau bằng dấu phẩy (FR-xx, SEC-xx, API-x.y, A-xx). Expected viết trên một dòng.\n")
    for n in range(1, c.api["min_sv"] + 1):
        s += (f"\n### {c.api['prefix']}-SV-{n:02d} – <SV tiêu đề>\n\n- Nhóm: <SV domain/state/security/schema>\n"
              "- Nguồn: <SV>\n- Tiền điều kiện: <SV>\n- Request: <SV>\n- Expected: <SV>\n")
    q.write_text(s, encoding="utf-8", newline="\n")
    print(f"{q}: khung {c.api['min_sv']} TC")


def skip_sv(c, step):
    """Demo: ghi SKIP vào ô SV còn trống của bước 1 hoặc 4; giữ ô SV đã điền và chú thích HTML."""
    if not c.api["demo"]:
        die(f"{c.dir}: không phải demo, phần 🔒 phải do SV làm")
    texts = {c.dir / f: c.read(f) for f in (["assumptions.md"] if step == 1 else ["audit.md", "extend_sv.md"])}
    if c.err:
        die("; ".join(c.err))
    for p, text in texts.items():
        parts = re.split(r"(<!--.*?-->)", text, flags=re.S)
        n = 0
        for k in range(0, len(parts), 2):
            parts[k], m = re.subn(re.escape(PLACEHOLDER) + r"[^>\n]*>", SKIP, parts[k])
            n += m
        p.write_text("".join(parts), encoding="utf-8", newline="\n")
        print(f"[DEMO] {p}: {n} ô SV → '{SKIP}'")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("api_dir", type=Path)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--stage", type=int, choices=[0, 2, 3, 5])
    g.add_argument("--init-sv", action="store_true")
    g.add_argument("--skip-sv", type=int, choices=[1, 4])
    a = ap.parse_args()
    c = Checker(a.api_dir)
    if a.init_sv:
        return init_sv(c)
    if a.skip_sv:
        return skip_sv(c, a.skip_sv)
    data = c.run(a.stage)
    raise SystemExit(report(c, a.stage, data))


def report(c, stage, data):
    for w in c.warn:
        print(f"  cảnh báo  {w}")
    for e in c.err:
        print(f"  LỖI       {e}")
    if data:
        by = {g: sum(t["group"] == g for t in data["tcs"]) for g in GROUP_CODE}
        org = {o: sum(t["origin"] == o for t in data["tcs"]) for o in ("AI", "Both", "SV")}
        print(f"{len(data['tcs'])} TC · nhóm {by} · nguồn {org} · tắt {sum(not enabled(t) for t in data['tcs'])}")
    print(f"{'[DEMO] ' if c.api['demo'] else ''}check stage {stage}: {'FAIL' if c.err else 'PASS'} ({len(c.err)} lỗi, {len(c.warn)} cảnh báo)")
    return 1 if c.err else 0


if __name__ == "__main__":
    main()

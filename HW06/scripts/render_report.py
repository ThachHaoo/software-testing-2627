#!/usr/bin/env python3
"""Sinh bảng số liệu vào report, README, CI report. Chỉ thay phần giữa <!-- AUTO:<tên> --> và <!-- /AUTO:<tên> -->.

  python HW06/scripts/render_report.py

Nguồn: tc.json, audit.md, bản đóng băng bước 3, JSON lượt Newman chính thức (newman/_trial/official/, không commit),
nhóm fail (fail_groups.py), bugs/BUG-*.md (chỉ chép Tiêu đề/Severity/Priority khi SV đã viết), ci/known_bugs.md (URL issue).
"""
import re
from collections import Counter

from fail_groups import BUGS, DC, GROUPS, HW, NO_BUG, OFFICIAL, SV, die, load_tc, md_cell, md_rows, read_newman
from _common import enabled, latest_frozen, load_api

FILES = ["23120255_HW06_Report.md", "README.md", "ci/CI_CD_Report.md"]
KIND = ["domain", "state", "security", "schema"]
ST = ["Passed", "Failed", "Blocked", "Skipped"]
WAIT = "(AI chép từ BUG-*.md sau khi SV viết)"


def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head), *["| " + " | ".join(map(str, r)) + " |" for r in rows]])


def field(text, name):
    m = re.search(rf"^- {name}: *(.*?) *$", text, re.M)
    if not m:
        die(f"BUG: thiếu trường {name}")
    return WAIT if SV in m[1] or not m[1] else md_cell(m[1])


def collect():
    design, audit, runs, groups, tot = [], [], [], [], Counter()
    for api, (px, endpoint, gs) in GROUPS.items():
        d, name = HW / api, load_api(HW / api)["name"]
        tcs = {t["id"]: t for t in load_tc(d / "tc.json")["tcs"]}
        gen = load_tc(latest_frozen(d, "3"))["tcs"]
        sv = [t for t in tcs.values() if t["origin"] == "SV"]
        off = sum(not enabled(t) for t in tcs.values())
        cell = lambda xs: [Counter(t["group"] for t in xs)[k] for k in KIND]
        design += [[name, "AI sinh", *cell(gen), len(gen)], ["", "SV tự viết", *cell(sv), len(sv)]]
        verdict = Counter(c[6] for c in md_rows((d / "audit.md").read_text(encoding="utf-8"), r"[A-Z]+-[A-Z]+-\d{2,}")[0].values())
        if sum(verdict.values()) != len(gen) or set(verdict) - {"VALID", "INCOMPLETE", "INVALID"}:
            die(f"{api}: audit.md lệch số TC AI sinh: {verdict}")
        audit.append([name, verdict["VALID"], verdict["INCOMPLETE"], verdict["INVALID"], len(gen)])
        js = OFFICIAL / f"{api}.json"
        if not js.exists():
            die(f"không có {js}; cần JSON của lượt chính thức")
        res, started = read_newman(js, tcs)
        if miss := [i for i, t in tcs.items() if enabled(t) and i not in res]:
            die(f"{api}: TC chưa chạy: {miss}")
        st = Counter(r["status"] for r in res.values())
        log = (HW / f"newman/official/{api}.log").read_text(encoding="utf-8")
        ass = re.search(r"assertions │\s+(\d+) │\s+(\d+)", log)
        runs.append([name, started, len(res), *[st[s] for s in ST], f"{ass[2]}/{ass[1]}", f"`newman/official/{api}.html`"])
        tot.update({"gen": len(gen), "sv": len(sv), "off": off, "run": len(res), **st, **verdict, "af": int(ass[2]), "at": int(ass[1])})
        bug_of = {c: "BUG-" + "-".join(b) for b in BUGS for c in b}
        for gid, kind, sign, basis, _, members in gs:
            what = bug_of.get(gid) or ("không lập" if gid in NO_BUG else "dây chuyền, không lập riêng" if kind == DC else "chưa quyết định")
            groups.append([gid, name, md_cell(sign), kind, len(members), what])
    design.append(["**Tổng**", "", *[sum(r[2 + k] for r in design) for k in range(4)], tot["gen"] + tot["sv"]])
    audit.append(["**Tổng**", tot["VALID"], tot["INCOMPLETE"], tot["INVALID"], tot["gen"]])
    runs.append(["**Tổng**", "", tot["run"], *[tot[s] for s in ST], f"{tot['af']}/{tot['at']}", ""])
    kb = (HW / "ci/known_bugs.md").read_text(encoding="utf-8")
    issue = {b: c[1] if len(c) > 1 else "" for b, c in md_rows(kb, r"BUG-[\w-]+")[0].items()}
    skip = sum(1 for c in md_rows(kb, r"[A-Z]{3}-[A-Z]+-\d+")[0].values() if c[-1] == "bỏ qua")
    bugs = []
    for b in BUGS:
        n = "BUG-" + "-".join(b)
        text = (HW / f"bugs/{n}.md").read_text(encoding="utf-8")
        bugs.append([f"[{n}](bugs/{n}.md)", field(text, "Tiêu đề"), field(text, "Severity"), field(text, "Priority"), ", ".join(b), issue.get(n) or "(chưa tạo)"])
    done = sum(bool(v) for v in issue.values())
    return {
        "design": table(["API", "Nguồn", "Miền", "Trạng thái", "Bảo mật", "Schema", "Tổng"], design),
        "audit": table(["API", "VALID", "INCOMPLETE", "INVALID", "TC AI sinh"], audit)
        + f"\n\nTC INCOMPLETE được sửa (`origin: Both`), TC INVALID bị tắt (`enabled: false`, {tot['off']} TC, không xoá). Lý do từng TC: `<api>/audit.md`.",
        "runs": table(["API", "Bắt đầu", "TC chạy", *ST, "Assertion fail", "Report"], runs),
        "groups": table(["Nhóm", "API", "Dấu hiệu (Expected → Actual)", "Loại", "Số TC", "Quyết định SV"], groups)
        + "\n\nMột TC có thể nằm ở nhiều nhóm vì gom theo từng assertion. Expected/Actual nguyên văn và căn cứ: `bugs/fail_groups.md`.",
        "bugs": table(["Bug", "Tiêu đề", "Severity", "Priority", "Nhóm", "Issue"], bugs),
        "summary": table(["Chỉ số", "Giá trị"], [
            ["Số API", len(GROUPS)], ["TC do AI sinh (generated)", tot["gen"]], ["TC SV tự viết thêm (added)", tot["sv"]], ["TC bị tắt sau audit", tot["off"]],
            ["TC đã chạy (executed)", tot["run"]], ["Passed", tot["Passed"]], ["Failed", tot["Failed"]], ["Blocked", tot["Blocked"]],
            ["Bug SV quyết định lập", f"{len(BUGS)} (đã tạo issue: {done})"]]),
        "ci": table(["Chỉ số", "Giá trị"], [["TC đang bật", tot["run"]], ["TC đã biết lỗi, CI bỏ qua", skip], ["TC CI thực sự chạy", tot["run"] - skip]]),
    }


def main():
    data, used = collect(), set()
    for f in FILES:
        p = HW / f
        s = p.read_text(encoding="utf-8")
        for k in re.findall(r"<!-- AUTO:(\w+) -->", s):
            if k not in data or s.count(f"<!-- AUTO:{k} -->") != 1 or s.count(f"<!-- /AUTO:{k} -->") != 1:
                die(f"{f}: marker AUTO:{k} lạ, lặp hoặc thiếu phần đóng")
            a, rest = s.split(f"<!-- AUTO:{k} -->")
            s = f"{a}<!-- AUTO:{k} -->\n{data[k]}\n<!-- /AUTO:{k} -->" + rest.split(f"<!-- /AUTO:{k} -->")[1]
            used.add(k)
        p.write_text(s, encoding="utf-8", newline="\n")
        print(f"Đã cập nhật {f}")
    if set(data) - used:
        print("Bảng không có marker:", sorted(set(data) - used))


if __name__ == "__main__":
    main()

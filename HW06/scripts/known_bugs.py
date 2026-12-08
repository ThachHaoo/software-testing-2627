#!/usr/bin/env python3
"""Gắn known_bug cho TC Failed ở lượt chính thức, ghi HW06/ci/known_bugs.md, render lại collection.

  python HW06/scripts/known_bugs.py                      mọi TC Failed đều gắn known_bug (bộ ổn định, commit A)
  python HW06/scripts/known_bugs.py --enable ORD-SCH-08  như trên, trừ TC này: CI chạy lại nó và fail (commit B)

Nhóm và quyết định lấy từ fail_groups.py. Cột Issue (bảng 1) do SV/AI điền URL sau khi tạo issue, chạy lại script thì được giữ
và chép vào tc.json. Chưa có issue → known_bug ghi "chờ issue: BUG-…"; nhóm SV không lập → "không lập bug: <nhóm>".
known_bug không thuộc phần Expected đã khoá (bước 5).
"""
import json
import re
import subprocess
import sys

from fail_groups import AX, BUGS, DC, GROUPS, HW, NO_BUG, OFFICIAL, die, load_tc, md_rows, read_newman

ROOT_OF = {"C02": "C01", "C04": "C03", "C12": "C05", "O02": "O01"}   # nhóm dây chuyền → nhóm gốc
OUT = HW / "ci" / "known_bugs.md"
URL = r"https://github\.com/\S+/issues/\d+"


def main():
    args = sys.argv[1:]
    on = args[1] if len(args) == 2 and args[0] == "--enable" else None
    if args and not on:
        die("dùng: known_bugs.py [--enable <mã TC>]")
    bug_of = {c: "BUG-" + "-".join(b) for b in BUGS for c in b}
    old = md_rows(OUT.read_text(encoding="utf-8"), r"BUG-[\w-]+")[0] if OUT.exists() else {}
    issue = {}
    for b, cells in old.items():
        if cells[1:] and cells[1]:
            if not re.fullmatch(URL, cells[1]):
                die(f"{OUT.name}: cột Issue của {b} không phải URL issue: {cells[1]}")
            issue[b] = cells[1]
    by_bug, rows, seen = {"BUG-" + "-".join(b): [] for b in BUGS}, [], set()
    for api, (px, _, groups) in GROUPS.items():
        path = HW / api / "tc.json"
        doc = load_tc(path)
        groups_of = {}
        for gid, kind, _, _, _, members in groups:
            if kind == DC and gid not in ROOT_OF or kind == AX and gid not in bug_of and gid not in NO_BUG:
                die(f"{gid}: chưa có nhóm gốc hoặc quyết định")
            for m in members:
                groups_of.setdefault(f"{px}-{m}", []).append(gid)
        js = OFFICIAL / f"{api}.json"
        if js.exists():
            res, _ = read_newman(js, {t["id"]: t for t in doc["tcs"]})
            if diff := {i for i, r in res.items() if r["status"] == "Failed"} ^ set(groups_of):
                die(f"{api}: danh sách nhóm khác TC Failed của lượt chính thức: {sorted(diff)}")
        for t in doc["tcs"]:
            i, gs = t["id"], groups_of.get(t["id"], [])
            bugs = list(dict.fromkeys(bug_of[ROOT_OF.get(g, g)] for g in gs if ROOT_OF.get(g, g) in bug_of))
            if not gs:
                t["known_bug"] = None
                t.pop("known_bug")
                continue
            seen.add(i)
            if bugs:
                urls = [issue.get(b) for b in bugs]
                text = ", ".join(urls) if all(urls) else "chờ issue: " + ", ".join(bugs)
            else:
                text = "không lập bug: " + ", ".join(gs)
            t["known_bug"] = None if i == on else text
            for b in bugs:
                by_bug[b].append(i)
            rows.append(f"| {i} | {', '.join(gs)} | {', '.join(bugs) or 'SV không lập'} | {'**chạy** (cố ý, để pipeline có 1 TC fail)' if i == on else 'bỏ qua'} |")
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    if on and on not in seen:
        die(f"{on} không phải TC đã biết lỗi")
    no = sum("SV không lập" in r for r in rows)
    OUT.write_text("\n".join([
        "# TC đã biết lỗi – CI bỏ qua khi `SKIP_KNOWN_BUGS=true`\n",
        "Sinh bằng `scripts/known_bugs.py` từ TC Failed của 3 lượt Newman chính thức và quyết định của SV trong `bugs/fail_groups.md`. "
        "Chỉ sửa tay cột Issue của bảng 1.\n",
        f"Tổng: **{len(rows)} TC** – {len(rows) - no} TC thuộc 16 bug, {no} TC thuộc nhóm SV không lập bug. "
        f"Pipeline bỏ qua {len(rows) - bool(on)} TC, nên \"pass hết\" nghĩa là pass hết trừ các TC này.\n",
        "## 1. Bug và issue\n", "| Bug | Issue | TC |", "|---|---|---|",
        *[f"| {b} | {issue.get(b, '')} | {', '.join(v)} |" for b, v in by_bug.items()], "",
        "## 2. Từng TC\n", "| TC | Nhóm | Bug | CI |", "|---|---|---|---|", *rows]) + "\n", encoding="utf-8", newline="\n")
    print(f"{OUT}: {len(rows)} TC đã biết lỗi ({no} TC không lập bug)" + (f", bật lại {on}" if on else ""))
    for api in GROUPS:
        p = subprocess.run([sys.executable, str(HW.parent / ".claude/skills/api-spec-testgen/scripts/render_postman.py"), str(HW / api)],
                           capture_output=True, text=True, encoding="utf-8")
        print(p.stdout.strip().splitlines()[-1])
        if p.returncode:
            die(p.stdout + p.stderr)


if __name__ == "__main__":
    main()

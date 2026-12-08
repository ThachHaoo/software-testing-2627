#!/usr/bin/env python3
"""Đọc report JSON của Newman: phân loại kết quả, gom dữ kiện TC Fail, ghi Excel incremental.

  python export_excel.py <api-dir> --newman <run.json> --triage
      chỉ in phân loại (bước 6), không ghi file; exit 2 nếu còn lỗi script/Blocked/chưa chạy
  python export_excel.py <api-dir> --newman <run.json> --xlsx <đích.xlsx> [--base <bản HW trước.xlsx>]
      ghi <api-dir>/fail_facts.md + sheet Test Cases, Test Summary Report (cần openpyxl)
  python export_excel.py <api-dir> --newman <run.json> --facts
      chỉ ghi <api-dir>/fail_facts.md, không đụng Excel (chế độ demo chỉ dùng được --triage và --facts)

Phân loại: assertion so Expected fail = Failed (kết quả thật). Setup không 2xx = Blocked.
Lỗi JS, request không gửi được, 0 assertion = ScriptError (ghi Excel là Blocked + lý do).
Ô SV: giá trị script đã ghi lần trước nằm ở <đích>.state.json. Ô khác giá trị đó = SV đã sửa → giữ nguyên.
"""
import argparse
import datetime as dt
import json
import re
import shutil
from pathlib import Path

from _common import die, enabled, expect_text, load_api, load_tc, md_rows, request_text

ID = re.compile(r"^\[([A-Z]{2,5}-[A-Z]+-\d{2,})\]")


# --- đọc Newman ----------------------------------------------------------
def body_of(msg):
    s = (msg or {}).get("stream")
    if isinstance(s, dict) and "data" in s:
        return bytes(s["data"]).decode("utf-8", "replace")
    return ""


def classify(exs):
    """(trạng thái, [lý do]) của một TC từ các request của nó (chính + đọc lại + dọn)."""
    errs, failed, real = [], [], 0
    for ex in exs:
        for k in ("prerequestScript", "testScript"):
            errs += [f"lỗi JS ({k}): {x['error'].get('message')}" for x in ex.get(k) or [] if x.get("error")]
        if ex.get("requestError"):
            errs.append(f"không gửi được request: {ex['requestError'].get('message') or ex['requestError'].get('code')}")
        for x in ex.get("assertions") or []:
            harness = re.search(r"\] (SETUP|CLEANUP) ", x["assertion"])
            real += not harness
            if x.get("error"):
                name, msg = x["error"].get("name"), x["error"].get("message", "")
                if not harness and name != "AssertionError":
                    errs.append(f"lỗi trong assertion, không phải so Expected: {x['assertion']}: {name}: {msg}")
                else:
                    failed.append((harness[1] if harness else "", f"{x['assertion']}: {msg}"))
    if errs:
        return "ScriptError", errs
    if setup := [m for h, m in failed if h == "SETUP"]:
        return "Blocked", setup
    if not real:
        return "ScriptError", ["0 assertion"]
    bad = [m for h, m in failed if not h]
    return ("Failed" if bad else "Passed"), bad + [f"(dọn dữ liệu lỗi) {m}" for h, m in failed if h]


def read_newman(path, tcs):
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    run = doc.get("run")
    if not run:
        die(f"{path} không phải report JSON của Newman")
    if run["stats"]["iterations"]["total"] > 1:
        die("report có nhiều iteration – tách thành từng lượt chạy")
    by = {}
    for ex in run["executions"]:
        m = ID.match(ex["item"]["name"])
        if m and m[1] in tcs:
            # pm.sendRequest làm Newman ghi lặp cùng một execution → giữ một bản mỗi item
            by.setdefault(m[1], {})[ex["item"]["id"]] = ex
    res = {}
    for i, d in by.items():
        exs = list(d.values())
        st, why = classify(exs)
        res[i] = {"status": st, "why": why, "ex": exs[0], "after": exs[1:]}
    # TC bị bỏ qua không để lại execution: suy từ biến của lượt chạy
    scopes = [doc.get("environment", {}).get("values"), doc.get("collection", {}).get("variable")]
    skip = next((str(v.get("value")).lower() for sc in scopes for v in sc or [] if v.get("key") == "SKIP_KNOWN_BUGS"), "") == "true"
    for i, t in tcs.items():
        if skip and i not in res and enabled(t) and t.get("known_bug"):
            res[i] = {"status": "Skipped", "why": [f"lỗi đã biết: {t['known_bug']}"], "ex": {}, "after": []}
    started = dt.datetime.fromtimestamp(run["timings"]["started"] / 1000).strftime("%Y-%m-%d %H:%M:%S")
    return {i: res[i] for i in tcs if i in res}, started


def actual_text(r):
    rs = r["ex"].get("response")
    s = f"{rs['code']} {rs.get('status', '')} {body_of(rs)[:500]}".strip() if rs else "(không gửi request)"
    return s + ("\n" + "\n".join(r["why"]) if r["why"] else "")


# --- dữ kiện Fail --------------------------------------------------------
NOISE = {"postman-token", "user-agent", "cache-control", "accept-encoding", "connection", "host", "content-length", "accept"}


def fence(text):
    f = "```"
    while f in text:
        f += "`"
    return f"{f}\n{text}\n{f}\n"


def sent_text(rq):
    url = rq.get("url") or {}
    port = f":{url['port']}" if url.get("port") else ""
    q = "&".join(f"{x['key']}={x.get('value') or ''}" for x in url.get("query") or [])
    s = f"{rq.get('method')} {url.get('protocol', 'http')}://{'.'.join(url.get('host') or [])}{port}/{'/'.join(url.get('path') or [])}"
    s += f"?{q}" if q else ""
    for h in rq.get("header") or []:
        v = h.get("value") or ""
        if h["key"].lower() in NOISE:
            continue
        s += f"\n{h['key']}: {v[:24] + '…' if h['key'].lower() == 'authorization' and len(v) > 24 else v}"
    raw = (rq.get("body") or {}).get("raw")
    return s + (f"\n\n{raw}" if raw else "")


def facts(api, tcs, res, newman, started):
    out = [f"# Dữ kiện TC Failed – {api['name']}\n",
           f"Script trích từ `{Path(newman).name}` (bắt đầu {started}). Chỉ có dữ kiện: không nguyên nhân, không severity, "
           "không mô tả bug. SV chạy lại để xác nhận rồi tự viết bug report.\n"]
    for i, r in res.items():
        if r["status"] != "Failed":
            continue
        t = tcs[i]
        out += [f"## {i} – {t['title']}\n",
                f"- Nguồn: {', '.join(t['source'])} · known_bug: {t.get('known_bug') or '-'}",
                f"- Tiền điều kiện: {t['precondition']}",
                f"- Expected (đã khoá): {t['expected_text']}",
                "- Assertion fail:", *[f"  - {w}" for w in r["why"]], ""]
        for ex in [r["ex"]] + [x for x in r["after"] if "] đọc lại " in x["item"]["name"]]:
            rs = ex.get("response")
            out += [f"`{ex['item']['name']}` – gửi:\n", fence(sent_text(ex.get("request") or {})), "nhận:\n",
                    fence(f"{rs['code']} {rs.get('status', '')}\n\n{body_of(rs)[:3000]}" if rs else "(không có response)")]
    return "\n".join(out)


# --- Excel ---------------------------------------------------------------
# Cột có sẵn ở bản HW03 (hàng 4) + cột mới thêm cuối. Cột "SV …" script chỉ tạo tiêu đề, không bao giờ ghi.
HEAD_ROW = 4
NEW_COLS = ["Nhóm", "Request / Test data", "Audit", "Bug (issue)", "SV ghi chú"]


def clean(v):
    from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
    return ILLEGAL_CHARACTERS_RE.sub("�", str(v))[:32000] if v not in (None, "") else None


def export(a, api, tcs, res, started):
    try:
        import openpyxl
    except ImportError:
        die("cần openpyxl")
    from copy import copy
    hw = a.api_dir.resolve().parent.name
    if not a.xlsx.exists():
        if not a.base:
            die(f"{a.xlsx} chưa có: chỉ bản HW trước bằng --base")
        a.xlsx.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(a.base, a.xlsx)
    state_path = a.xlsx.with_suffix(".state.json")
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    wb = openpyxl.load_workbook(a.xlsx)
    for s in ("Test Cases", "Test Summary Report"):
        if s not in wb.sheetnames:
            die(f"{a.xlsx} không có sheet {s}")
    ws, changed, kept = wb["Test Cases"], 0, []

    def put(sheet, cell, key, value):
        """Ghi ô nếu trống hoặc vẫn là giá trị script ghi lần trước; khác → của SV, giữ."""
        nonlocal changed
        value = clean(value) if isinstance(value, str) else value
        cur = cell.value
        if cur == value:
            if value is not None:
                state[key] = value
            return
        if key in state:
            mine = cur == state[key]      # SV xoá ô cũng là sửa
        else:
            mine = cur is None
        if not mine:
            kept.append(f"{sheet.title}!{cell.coordinate} ({key})")
            return
        cell.value = value
        if isinstance(value, str) and not key.startswith("F:"):
            cell.data_type = "s"          # payload bắt đầu bằng '=' không thành công thức
        state[key] = value
        changed += 1

    cols = {c.value: c.column for c in ws[HEAD_ROW] if c.value}
    for need in ("TC ID", "HW", "Objective", "Precondition", "Căn cứ", "Expected", "Kết quả P1", "Notes P1", "Ưu tiên", "Nguồn"):
        if need not in cols:
            die(f"sheet Test Cases thiếu cột {need!r} ở hàng {HEAD_ROW}")
    for h in NEW_COLS:
        if h not in cols:
            c = ws.cell(HEAD_ROW, ws.max_column + 1, h)
            c._style = copy(ws.cell(HEAD_ROW, 1)._style)
            ws.column_dimensions[c.column_letter].width = 60 if h.startswith("Request") else 22
            cols[h] = c.column
            changed += 1
    where = {(ws.cell(r, cols["HW"]).value, ws.cell(r, cols["TC ID"]).value): r for r in range(HEAD_ROW + 1, ws.max_row + 1)}
    last = max([r for (h, i), r in where.items() if i], default=HEAD_ROW)
    audit_p = a.api_dir / "audit.md"
    audit = md_rows(audit_p.read_text(encoding="utf-8"), r"[A-Z]{2,5}-[A-Z]+-\d{2,}")[0] if audit_p.exists() else {}
    for i, t in tcs.items():
        r = where.get((hw, i))
        if not r:
            last += 1
            r = last
            for c in range(1, ws.max_column + 1):
                ws.cell(r, c)._style = copy(ws.cell(HEAD_ROW + 1, min(c, cols["Nguồn"]))._style)
        x = res.get(i)
        if not enabled(t):
            status, note = "N/A", "TC tắt sau audit"
        elif not x:
            status, note = None, None
        else:
            status = "Blocked" if x["status"] == "ScriptError" else x["status"]
            note = f"[Newman {started}] " + ("LỖI SCRIPT: " if x["status"] == "ScriptError" else "") + actual_text(x)
        vals = {"TC ID": i, "HW": hw, "Objective": t["title"], "Màn hình": f"{api['method']} {api['endpoint']}",
                "Precondition": t["precondition"], "Căn cứ": ", ".join(t["source"]),
                "Expected": f"{t['expected_text']}\n[máy kiểm] {expect_text(t['expect'])}",
                "Kết quả P1": status, "Notes P1": note, "Ưu tiên": t["priority"], "Nguồn": t["origin"],
                "Nhóm": t["group"], "Request / Test data": request_text(t),
                "Audit": audit[i][6] if i in audit and len(audit[i]) > 6 else None, "Bug (issue)": t.get("known_bug")}
        if enabled(t) and not x:          # lượt này không chạy TC → giữ kết quả lượt trước
            del vals["Kết quả P1"], vals["Notes P1"]
        for h, v in vals.items():
            if h in cols:
                put(ws, ws.cell(r, cols[h]), f"{hw}/{i}/{h}", v)

    # Test Summary Report: mỗi API một khối, công thức đếm theo HW + tiền tố mã TC
    sm, title = wb["Test Summary Report"], f"{hw} – {a.api_dir.resolve().name}: {api['method']} {api['endpoint']}"
    top = next((r for r in range(1, sm.max_row + 1) if sm.cell(r, 1).value == title), None)
    if not top:
        top = sm.max_row + 2
    col = {k: openpyxl.utils.get_column_letter(v) for k, v in cols.items()}
    rng = lambda h: f"'Test Cases'!${col[h]}:${col[h]}"
    base = f"{rng('HW')},\"{hw}\",{rng('TC ID')},\"{api['prefix']}-*\""
    rows = [(title, None), ("TC AI sinh", f"=COUNTIFS({base},{rng('Nguồn')},\"AI\")+COUNTIFS({base},{rng('Nguồn')},\"Both\")"),
            ("TC SV tự viết", f"=COUNTIFS({base},{rng('Nguồn')},\"SV\")")]
    rows += [(s, f"=COUNTIFS({base},{rng('Kết quả P1')},\"{s}\")") for s in ("Passed", "Failed", "Blocked", "Skipped", "N/A")]
    rows += [("Đã chạy (Passed + Failed)", f"=B{top + 3}+B{top + 4}"), ("Lượt Newman", f"{started} · {Path(a.newman).name}")]
    for k, (label, v) in enumerate(rows):
        for c, val in ((1, label), (2, v)):
            if val is not None:
                key = ("F:" if str(val).startswith("=") else "") + f"{hw}/{api['prefix']}/summary/{k}/{c}"
                put(sm, sm.cell(top + k, c), key, val)
    sm.cell(top, 1)._style = copy(sm.cell(8, 1)._style)
    if changed:
        try:
            wb.save(a.xlsx)
        except PermissionError:
            die(f"{a.xlsx} đang mở trong Excel – đóng lại rồi chạy lại")
        state_path.write_text(json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(f"{a.xlsx}: ghi {changed} ô" + ("" if changed else " (không đổi, không lưu lại file)"))
    for k in kept:
        print(f"  giữ ô SV đã sửa: {k}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("api_dir", type=Path)
    ap.add_argument("--newman", type=Path, required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--triage", action="store_true")
    g.add_argument("--facts", action="store_true")
    g.add_argument("--xlsx", type=Path)
    ap.add_argument("--base", type=Path)
    a = ap.parse_args()
    api = load_api(a.api_dir)
    if api["demo"] and a.xlsx:
        die("chế độ demo không ghi Excel; dùng --facts")
    tcs = {t["id"]: t for t in load_tc(a.api_dir / "tc.json")["tcs"]}
    res, started = read_newman(a.newman, tcs)
    missing = [i for i, t in tcs.items() if enabled(t) and i not in res]
    count = {}
    for r in res.values():
        count[r["status"]] = count.get(r["status"], 0) + 1
    print(f"Lượt {started}: {count}" + (f" · chưa chạy {missing}" if missing else ""))
    for i, r in res.items():
        if r["status"] in ("ScriptError", "Blocked") or (a.triage and r["why"]):
            print(f"  {r['status']:<11} {i}")
            for w in r["why"]:
                print(f"              {w}")
    if a.triage:
        raise SystemExit(2 if missing or count.get("ScriptError") or count.get("Blocked") else 0)
    if a.xlsx:
        export(a, api, tcs, res, started)
    p = a.api_dir / "fail_facts.md"
    p.write_text(facts(api, tcs, res, a.newman, started), encoding="utf-8", newline="\n")
    print(f"{p}: {count.get('Failed', 0)} TC Failed")


if __name__ == "__main__":
    main()

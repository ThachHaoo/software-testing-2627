"""Sinh AI-02 / AI-03 / AI-05 của HW06 và khối §11, §12 của report. Không dùng AI khi chạy.

    python tools/hooks/on_stop.py --manual        # cập nhật prompt log trước
    python tools/forms_hw06.py --until <hash>     # lần đầu: đặt mốc cắt AI-02 (mốc lưu trong AI-02)
    python tools/forms_hw06.py                    # sinh lại, giữ mốc và mọi ô SV
    python tools/forms_hw06.py --check            # chỉ kiểm commit/đường dẫn trong form tồn tại

- Dùng lại hàm đọc log, #n, gộp ô SV của tools/forms_hw05.py; không sửa file đó.
- File chưa có → tạo từ khung. File đã có → chỉ ghi giữa <!-- FORMS:<tên>:BEGIN/END -->; chữ SV ngoài marker, ngày, chữ ký giữ nguyên.
- Verdict/Lý do SV điền trong bảng AI-02 được giữ theo hash (merge_sv).
- Mandatory Disclosure: nguồn duy nhất là report_plan.md §10 rồi §9. Sửa ở đó rồi chạy lại; report §12 khác AI-02 → dừng, không ghi.
- Tỉ lệ verdict TC đếm từ audit.md của 3 API; tỉ lệ artifact đếm từ cột Verdict của AI-02.
"""
import re
import subprocess
import sys
from collections import Counter

import forms_hw05 as F

REPO = F.REPO
HW = F.HW = REPO / "HW06"
FORMS = HW / "ai-forms"
AI02 = F.AI02 = FORMS / "AI-02_Audit_Report_23120255.md"
AI03 = FORMS / "AI-03_Disclosure_Form_23120255.md"
AI05 = FORMS / "AI-05_Privacy_Checklist_23120255.md"
REPORT = HW / "23120255_HW06_Report.md"
F.SINCE = "2026-12-03 17:00"
F.OFF_CC = set()
CLAUDE_AI = []  # lượt phiên thảo luận (C1, C2…); F.TURNS chỉ giữ lượt #n
git, nref, esc, blk = F.git, F.nref, F.esc, F.blk

PHASE = {
    "H": "Harness: khung bài, cấu hình prompt log, report_plan, CLAUDE.md, khai Audit",
    "K": "Agent Skill `api-spec-testgen`: viết theo thiết kế của em và các lần sửa",
    "S": "Skill bước 0, 2, 3: khảo sát đặc tả, sinh TC miền, trạng thái, bảo mật, schema (3 API)",
    "G": "Skill bước 4b: trả lời đã nghĩ / không nghĩ tới; đối chiếu dữ kiện gap analysis em viết",
    "T": "Skill bước 5: ghi quyết định của em, chép audit và TC của em vào `tc.json`, khoá Expected, render collection",
    "N": "Newman: lệnh chạy chính thức, gom TC Failed theo dấu hiệu",
    "B": "Bug: khung dữ kiện (ô mô tả để trống), tạo 16 issue từ file em viết",
    "C": "CI/CD: workflow, bộ TC đã biết lỗi, commit A, commit B, commit khôi phục",
    "X": "Excel incremental, folder data-driven",
    "P": "Report, README, CI report: khung, bảng số liệu, mô tả Postman features, pseudocode, kết quả E2E, link video",
    "F": "Biểu mẫu AI-02, AI-03, AI-05; prompt log và khung ghi chú",
}

# hash → (nhóm, việc giao cho AI). Commit không có ở đây và không có trong SV → dừng.
AI = {
    "c1ea116": ("H", "Dựng khung HW06, chuyển hook prompt log, cài Newman, kiểm SUT"),
    "14b7c6d": ("H", "Ghi quyết định D7, khai Audit bước 0"),
    "11de99a": ("C", "Dựng khung collection (X-Student-Id), environment, workflow CI"),
    "d3190b5": ("C", "Sửa bước checkout SUT của CI (dùng SHA đầy đủ)"),
    "09a8a96": ("H", "Đổi thư mục API 1 từ login sang profile theo quyết định D1"),
    "66e612c": ("H", "Sửa report_plan, CLAUDE.md theo D1 (có phần ngoài lệnh)"),
    "ec5d86b": ("H", "Khai Audit phần sửa ngoài lệnh"),
    "a6ddd2c": ("K", "Viết skill v1 theo sơ đồ và yêu cầu của em"),
    "ffadb99": ("H", "Bỏ qua thư mục Postman desktop trong .gitignore; commit ảnh console em chụp"),
    "67ed8a3": ("S", "Profile bước 0: khảo sát đặc tả"),
    "b9d1ebb": ("K", "Sửa check đếm nhầm ô chưa duyệt trong chú thích HTML (ngoài lệnh)"),
    "94ec57e": ("S", "Profile bước 2: sinh 38 TC miền và trạng thái"),
    "56c260d": ("H", "Khai Audit lần sửa skill b9d1ebb"),
    "ca443f5": ("S", "Profile bước 3: sinh 19 TC bảo mật và schema, dựng khung audit/extend"),
    "db4d43e": ("S", "Coupon bước 0: khảo sát đặc tả"),
    "ed4e46b": ("K", "Thêm biến ngày tương đối cho TC biên hạn dùng (ngoài lệnh)"),
    "14f7cb7": ("S", "Coupon bước 2: sinh 44 TC miền và trạng thái"),
    "2f59041": ("S", "Coupon bước 3: sinh 21 TC bảo mật và schema, dựng khung audit/extend"),
    "93270c9": ("S", "Admin status bước 0: khảo sát đặc tả"),
    "ce3eaf3": ("C", "Đặt múi giờ cho CI; ghi mâu thuẫn M8 vào report_plan"),
    "fde06ea": ("S", "Admin status bước 2: sinh 46 TC miền và trạng thái"),
    "aaa0fdd": ("S", "Admin status bước 3: sinh 23 TC bảo mật và schema, dựng khung audit/extend"),
    "1b957a2": ("G", "Admin status 4b: trả lời cho 5 TC của em"),
    "e26bc98": ("G", "Profile 4b: trả lời cho 5 TC của em"),
    "89e179d": ("G", "Coupon 4b: trả lời cho 5 TC của em"),
    "19ec5ce": ("G", "Profile 4b lần 2, theo TC em đã sửa"),
    "52bc761": ("G", "Coupon 4b lần 2, theo TC em đã sửa"),
    "750768f": ("G", "Admin status 4b lần 2, theo TC em đã sửa"),
    "3425053": ("G", "Sửa dòng ORD-SV-04 bị vỡ bảng trong bản 4b lần 2"),
    "7de8e05": ("G", "Coupon 4b lần 3: thêm SV-07, SV-08"),
    "e164769": ("G", "Đối chiếu dữ kiện trong gap analysis em viết"),
    "97ba23f": ("T", "Ghi quyết định của em thành A-xx mới, sửa Nguồn/Expected trong extend_sv theo quyết định đó"),
    "6b29f7e": ("K", "Thêm kiểm header không được có, tìm phần tử theo id (ngoài lệnh)"),
    "312484d": ("T", "Chép kết quả audit và TC của em vào tc.json"),
    "cf8781b": ("T", "Khoá Expected, render collection 3 API"),
    "7f0f60d": ("H", "Khai Audit sửa skill và extend_sv"),
    "c54089d": ("T", "Sửa tiêu đề CPN-SV-08, ORD-SV-03 cho khớp Expected, khoá lại"),
    "cf8d48e": ("N", "Viết lệnh npm để em chạy lượt chính thức"),
    "f45b3ff": ("N", "Gom TC Failed theo dấu hiệu, kiểm ổn định 2 lượt thử"),
    "db43e98": ("B", "Dựng khung 16 file bug (chỉ dữ kiện)"),
    "7565d62": ("B", "Sửa script gom nhóm để giữ ô lý do của em"),
    "5ca7502": ("B", "Ghi quyết định của em cho P13 và 4 nhóm dây chuyền"),
    "952ac50": ("H", "Ghi lịch việc sau lượt Coupon chính thức"),
    "e23c4f8": ("B", "Làm mới dữ kiện 16 file bug từ lượt chính thức"),
    "6b09901": ("C", "CI commit A: gắn known_bug, bỏ qua TC đã biết lỗi"),
    "7072fe6": ("X", "Xuất Excel incremental, dữ kiện TC Failed"),
    "c9f7f48": ("X", "Sửa đường dẫn hỏng trong recalc_excel.ps1"),
    "a859332": ("X", "Viết phần data-driven Coupon (CSV, folder, hướng dẫn)"),
    "d437e31": ("P", "Dựng khung report, README, CI report và script sinh bảng"),
    "2f9e9b5": ("B", "Tạo 16 issue từ file em viết, ghi link, bảng bug trong report"),
    "30257e8": ("C", "CI commit B: bật lại ORD-SCH-08"),
    "136f1ab": ("P", "CI report lượt B, mục Postman features; commit ảnh và lượt data-driven của em"),
    "3eef0e6": ("C", "CI khôi phục: bỏ qua lại TC đã biết lỗi"),
    "9688953": ("P", "Chép nguyên văn gap analysis của em vào report §4.3; ghi link lượt CI khôi phục"),
    "79d2463": ("P", "Chép bản nộp skill, nháp pseudocode ở report §9.2"),
    "e6d90e7": ("F", "Viết forms_hw06.py, sinh khung AI-02, AI-03, AI-05, report §11–§12"),
    "bba9542": ("F", "Sinh danh sách lượt prompt log, khung ghi chú theo mục report"),
    "bfcf3a0": ("F", "Thêm phiên claude.ai vào prompt log, đánh số riêng C1–C78; cập nhật AI-03"),
    "3cdfbb7": ("F", "Sửa lỗi --list --commits của extract_prompt_log.py"),
    "561e7c4": ("K", "Thêm mục Liên quan vào SKILL.md"),
    "75e0985": ("P", "Nháp report §9.3 kế thừa skill cũ, chép lại bản nộp skill"),
    "d289003": ("F", "Dựng khung ghi chú 78 lượt claude.ai"),
    "b13414f": ("K", "Skill v1.1: thêm chế độ demo"),
    "70e5819": ("K", "Skill v1.2: sửa hướng dẫn theo E3–E7 của lượt E2E"),
    "adfb227": ("P", "Ghi kết quả E2E v1.1 vào report §9.3, kèm E2E_REPORT"),
    "6a95956": ("F", "Đếm lại tỉ lệ verdict AI-02 theo em chấm, cập nhật report §11"),
    "b077deb": ("K", "Skill v1.3: cho bỏ qua phần điền ở điểm dừng SV, chỉ trong demo"),
    "987238b": ("K", "Skill v1.3.1: điểm dừng demo phải chờ em, bỏ cảnh báo gap thừa"),
    "8531913": ("P", "Ghi kết quả E2E v1.3 vào report §9.3, kèm E2E_REPORT_v13"),
    "dfb9092": ("P", "Ghi link video demo skill, dọn thư mục demo"),
}
SV = {
    "e6ab0d9": "Duyệt giả định Profile", "0e60769": "Duyệt giả định Coupon", "0db6832": "Duyệt giả định Admin status",
    "431e363": "Audit và tự viết TC – Admin status", "59a6d5d": "Audit và tự viết TC – Profile", "4262474": "Audit và tự viết TC – Coupon",
    "5f12875": "Sửa TC tự viết của 3 API", "4bc0934": "Thêm TC tự viết cho Coupon", "2bf9209": "Sửa TC tự viết, phạm vi FR của Admin status",
    "e16f28c": "Viết gap analysis 3 API", "8bb5621": "Sửa gap analysis",
    "a18825d": "Chạy Newman chính thức Profile, Admin status", "fb19b8b": "Chạy Newman chính thức Coupon", "b049995": "Chụp ảnh lượt Coupon",
    "4d67758": "Viết 16 bug, lý do không lập, chụp ảnh (AI ghép dọc ảnh)", "f577c3e": "Chụp lại ảnh, sửa trích dẫn (AI ghép dọc ảnh)",
    "ddebd03": "Viết AI Critique", "7950e1d": "Sửa AI Critique", "b03b51a": "Rút gọn AI Critique",
    "893a3b3": "Chấm AI-02", "216aa30": "Tự chấm điểm",
}
F.AI, F.SV = AI, SV  # cho các hàm dùng chung


def load_turns():
    """Đọc lượt đúng như hook (tools/hw.toml), kiểm khớp log đã ghi; #n vào F.TURNS, C<n> vào CLAUDE_AI."""
    import tomllib
    import extract_prompt_log as E
    cfg = tomllib.loads((REPO / "tools/hw.toml").read_text(encoding="utf-8"))
    d = REPO / cfg["transcripts"]
    turns = E.collect(sorted([*d.glob("*.jsonl"), *d.glob("claude-ai_*.json")]), str(REPO / cfg["extra"]),
                      cfg.get("since"), cfg.get("until"), cfg.get("exclude", []), sep=cfg["separate_claude_ai"],
                      base=E.load_base_log(cfg["base_log"]) if cfg.get("base_log") else None)
    want = [(x, f"{t['time']:%H:%M %d/%m/%Y}", t["tool"]) for x, t in zip(E.labels(turns, True), turns)]
    log = (HW / "appendix/A_prompt_log.md").read_text(encoding="utf-8")
    if re.findall(r"^## ([#C]\d+) \| (\d\d:\d\d \d\d/\d\d/\d{4}) \| ([^|]+?) \|", log, re.M) != want:
        raise SystemExit("Lượt đọc lại không khớp A_prompt_log.md – chạy on_stop.py --manual trước.")
    CLAUDE_AI[:] = [t for t in turns if t.get("origin") == "claude.ai"]
    F.TURNS = [t for t in turns if t.get("origin") != "claude.ai"]
    # lượt lấy từ log nền chỉ có giờ tới phút; #36 bắt đầu sau bfcf3a0, 3cdfbb7 (cùng phút 14:27, thuộc #35 theo bản form 8cc34ba)
    for t in F.TURNS:
        if t.get("lab") == "#36":
            t["time"] = t["time"].replace(second=59)


def claude_ai_span():
    return f"C1–C{len(CLAUDE_AI)}, bản xuất tới lượt {CLAUDE_AI[-1]['time']:%H:%M %d/%m/%Y}"


def build_rows(until):
    cs = F.commits()
    cut = next((i for i, c in enumerate(cs) if c[0] == until), None)
    if cut is None:
        raise SystemExit(f"mốc {until} không có trong git log từ {F.SINCE}")
    cs = cs[:cut + 1]
    if lost := [h for h, _, _ in cs if (h in AI) == (h in SV)]:
        raise SystemExit(f"commit chưa phân loại đúng một bên AI/SV: {lost}")
    keep, rows = F.old_cells(), []
    for i, (h, d, s) in enumerate(cs, 1):
        if h in SV:
            rows.append(dict(n=i, h=h, d=d, s=s, k="SV", phase="", prompt=SV[h], out="—", v=F.SVROW, why="—", fix="—"))
            continue
        phase, prompt = AI[h]
        fs = [f for f in F.files_of(h) if not f.endswith(".gitkeep")] or F.files_of(h)
        frozen = [f.removeprefix("HW06/appendix/") for f in fs if "/ai-outputs/" in f and not f.endswith("INDEX.md")]
        show = frozen or fs
        out = ", ".join(f"`{f}`" for f in show[:3]) + (f" … (+{len(show) - 3})" if len(show) > 3 else "") or "—"
        src = [f for f in fs if "/ai-outputs/" not in f and not f.endswith("report_plan.md")]
        later = [x.split(" ", 1) for x in git("log", "--reverse", "--format=%h %s", f"{h}..{until}", "--", *src).splitlines()] if src else []
        later = [f"[{'SV' if a in SV else 'AI'}] `{a}` {b}" for a, b in later]
        fix = "; ".join(later[:3]) + (f"; … (+{len(later) - 3})" if len(later) > 3 else "") or "không có"
        v, why = keep.get(h, (F.V0, F.L0))
        rows.append(dict(n=i, h=h, d=d, s=s, k="AI", phase=phase, prompt=f"{prompt} · {nref(h)}", out=out, v=v, why=why, fix=fix))
    return rows


def audit_lines(rows, until):
    out = ["| # | Thời điểm | Commit | Artifact (message) | (1) Prompt tóm tắt · #n | (2) Output (bản đóng băng hoặc file) | (3) Verdict | (4) Lý do | (5) Bản sửa sau đó ([SV] em sửa, [AI] AI sửa) |",
           "|" + "---|" * 9]
    out += [f"| {r['n']} | {r['d']} | `{r['h']}` | {esc(r['s'])} | {esc(r['prompt'])} | {esc(r['out'])} | {r['v']} | {r['why']} | {esc(r['fix'])} |" for r in rows]
    return out + ["", f"- Sau mốc `{until}`: không chấm từng commit. Gồm: dời mốc cắt, sơ đồ `skill/design.png`, cập nhật biểu mẫu và prompt log, đóng gói (PDF, commit log, zip). Danh sách: `git log {until}..HEAD -- HW06`."]


def ratio_lines(rows):
    sys.path.insert(0, str(REPO / ".claude/skills/api-spec-testgen/scripts"))
    from _common import load_api, md_rows
    out, tot = ["**TC do AI sinh** (em chấm từng TC trong `<api>/audit.md`):", "", "| API | VALID | INCOMPLETE | INVALID | Tổng |", "|---|---|---|---|---|"], Counter()
    order = ("VALID", "INCOMPLETE", "INVALID")
    for d in ("api1-profile", "api2-coupon", "api3-order-status"):
        c = Counter(x[6] for x in md_rows((HW / d / "audit.md").read_text(encoding="utf-8"), r"[A-Z]+-[A-Z]+-\d{2,}")[0].values())
        if set(c) - set(order):
            raise SystemExit(f"{d}/audit.md có verdict lạ: {c}")
        tot.update(c)
        out.append(f"| {load_api(HW / d)['name']} | " + " | ".join(str(c[v]) for v in order) + f" | {sum(c.values())} |")
    n = sum(tot.values())
    out += ["| **Tổng** | " + " | ".join(f"{tot[v]} ({tot[v] * 100 / n:.1f}%)" for v in order) + f" | {n} |", ""]
    ai = [r for r in rows if r["k"] == "AI"]
    c = Counter(r["v"].strip("`* ") for r in ai)
    done = sum(c[v] for v in order)
    return out + ["**Artifact theo commit** (AI-02 mục 3.1):", "", "| VALID | INCOMPLETE | INVALID | Chờ SV chấm | Tổng commit AI |", "|---|---|---|---|---|",
                  "| " + " | ".join(str(c[v]) for v in order) + f" | {len(ai) - done} | {len(ai)} |", "",
                  f"Không tính {len(rows) - len(ai)} commit do em làm."]


def freeze_lines():
    out = ["| Thời điểm | Bước | Bản đóng băng | sha256 | Ghi chú |", "|---|---|---|---|---|"]
    for line in (HW / "appendix/ai-outputs/INDEX.md").read_text(encoding="utf-8").splitlines():
        if m := re.match(r"- (\S+ \S+) · `([^`]+)` · bước (\w+) · (.+?) · sha256 (\w+)(?: · (.*))?$", line):
            out.append(f"| {m[1]} | {m[3]} | `ai-outputs/{m[2]}` | {m[5]} | {esc(m[6] or '')} |")
        elif line.startswith("- "):
            raise SystemExit(f"INDEX.md: không đọc được dòng {line!r}")
    return out


def nocommit_lines():
    rows = [("X1", "Kiểm script của skill bằng fixture nhỏ, đã xoá", ("a6ddd2c",)),
            ("X2", "Các lượt Newman thử (`newman/_trial/`, không commit) trước lượt chính thức", ("cf8781b", "f45b3ff")),
            ("X3", "Chạy thử local cấu hình CI trước commit A, B và khôi phục", ("6b09901", "30257e8", "3eef0e6"))]
    return ["| Mã | Việc | #n | Verdict | Lý do |", "|---|---|---|---|---|"] + [f"| {a} | {b} | {nref(*hs)} | {F.V0} | {F.L0} |" for a, b, hs in rows]


def plan_items(no):
    return [x for x in F.plan(no) if x.strip() != "- [...]"]


def disclosure_lines():
    return ["I use AI tools for the following tasks,", ""] + plan_items("10") + ["", "Việc AI làm ngoài lệnh, lỗi của AI và phần hỗ trợ khác (ghi dần trong lúc làm):", ""] + plan_items("9")


def phase_lines(rows):
    out = ["| Nhóm việc AI làm | Prompt log | Số commit | Commit |", "|---|---|---|---|"]
    for p, desc in PHASE.items():
        rs = [r["h"] for r in rows if r["phase"] == p]
        out.append(f"| {desc} | {nref(*rs)} | {len(rs)} | " + ", ".join(f"`{h}`" for h in rs[:4]) + (f" … (+{len(rs) - 4})" if len(rs) > 4 else "") + " |")
    return out + ["", f"Công cụ: Claude Code (#n). Phiên thảo luận claude.ai: {claude_ai_span()}."]


def ranges(ns):
    runs = []
    for n in ns:
        if runs and n == runs[-1][1] + 1:
            runs[-1][1] = n
        else:
            runs.append([n, n])
    return ", ".join(f"#{a}" if a == b else f"#{a}–#{b}" for a, b in runs)


def tool_rows():
    by = {}
    for i, x in enumerate(F.TURNS, 1):
        by.setdefault((x.get("origin"), x["tool"]), []).append(i)
    name = {"claude-code": "Claude Code", "extra": "công cụ khác"}
    out = ["| Kênh | Model ghi trong log | Số lượt | Dải #n |", "|---|---|---|---|"]
    out += [f"| {name.get(o, o)} | {t} | {len(ns)} | {ranges(ns)} |" for (o, t), ns in sorted(by.items(), key=lambda kv: kv[1][0])]
    out.append(f"| claude.ai (phiên thảo luận) | {' + '.join(sorted({t['tool'] for t in CLAUDE_AI}))} | {len(CLAUDE_AI)} | C1–C{len(CLAUDE_AI)} |")
    return out + [f"| **Tổng** | | **{len(F.TURNS) + len(CLAUDE_AI)}** | |", "",
                  "Cách đánh số: `#n` là lượt Claude Code, `C<n>` là lượt của phiên thảo luận claude.ai; hai dãy đánh số riêng theo thời gian.",
                  f"Lượt claude.ai lấy từ bản xuất dữ liệu tài khoản, {CLAUDE_AI[0]['time']:%H:%M %d/%m/%Y} đến {CLAUDE_AI[-1]['time']:%H:%M %d/%m/%Y}; bản xuất không ghi model. Số liệu theo `appendix/A_prompt_log.md`."]


def main_prompts():
    g = [("Viết Agent Skill theo thiết kế của em", ["a6ddd2c"]),
         ("Khảo sát đặc tả và sinh 191 TC cho 3 API", [h for h, v in AI.items() if v[0] == "S"]),
         ("Trả lời đã nghĩ / không nghĩ tới, đối chiếu gap analysis", [h for h, v in AI.items() if v[0] == "G"]),
         ("Chép TC, khoá Expected, render collection, chạy thử Newman", ["312484d", "cf8781b", "c54089d"]),
         ("Gom TC Failed, dựng khung bug, tạo issue từ file em viết", ["f45b3ff", "db43e98", "2f9e9b5"]),
         ("CI/CD, Excel, data-driven, khung report", ["11de99a", "6b09901", "7072fe6", "a859332", "d437e31", "30257e8", "3eef0e6"])]
    return [f"- {a}: {nref(*hs)}" for a, hs in g]


def skel02():
    return "\n".join(F.HEAD + [
        "# AI Audit Report — Mẫu 5 mục cho mỗi Artifact", "", "*Phụ lục bắt buộc đính kèm cho mọi bài tập có dùng AI (HW#01–HW#06, Seminar).*", "",
        "## 1. Thông tin Sinh viên", "", "| Mục | Giá trị |", "|---|---|", "| Họ tên sinh viên (in hoa): | LÊ TẤN HIỆP |", "| MSSV: | 23120255 |",
        "| Lớp / Khoá: | Software Testing - 23_3 |", "| Mã bài tập: | HW06-AI – API Testing on EShop |", "| Ngày làm bài: | 03/12/2026 – [...] |",
        "| Công cụ AI đã dùng: | Claude (Anthropic) qua Claude Code và claude.ai; model và số lượt ở AI-03 mục 1 |", "| Có sử dụng AI: | [x] Có [ ] Không |", "",
        "## 2. Cách ghi", "",
        "- Mỗi commit HW06 là một artifact, đủ 5 mục: (1) prompt, công cụ, thời gian; (2) output AI; (3) verdict; (4) lý do; (5) bản sửa. Công cụ là Claude Code.",
        "- Em chấm (3) và (4): VALID / INVALID / INCOMPLETE. Commit do em làm ghi \"— (SV làm…)\" và không tính tỉ lệ.",
        "- 191 TC do AI sinh được em chấm riêng từng TC, kèm lý do, trong `api1-profile/audit.md`, `api2-coupon/audit.md`, `api3-order-status/audit.md`.",
        "- Prompt và output nguyên văn: `appendix/A_prompt_log.md`. Bản đóng băng trước khi sửa: `appendix/ai-outputs/`.",
        "- Bảng sinh bằng `tools/forms_hw06.py`; ô em đã điền được giữ khi sinh lại.", "",
        "## 3. Bảng Audit", "", "### 3.1 Theo commit", "", *blk("audit"), "", "### 3.2 Tỉ lệ verdict (giống report §11)", "", *blk("ratio"), "",
        "### 3.3 Bản đóng băng output AI", "", *blk("freeze"), "", "### 3.4 Việc AI làm không có commit riêng", "", *blk("nocommit"), "",
        "### 3.5 Mandatory Disclosure (giống report §12)", "", *blk("disclosure"), "",
        "## 4. Kết luận chung", "", "`<SV viết>`", "", "## 5. AI Critique", "", "Xem report chính `23120255_HW06_Report.md` §10.", ""] + F.SIGN + F.REFS)


def skel03():
    return "\n".join(F.HEAD + [
        "# Biểu mẫu Khai báo Sử dụng AI", "", "*Đính kèm cho mọi bài tập có dùng AI ở bất kỳ mức nào.*", "",
        "## 1. Thông tin Môn học & Sinh viên", "", "| Mục | Giá trị |", "|---|---|", "| Môn học: | CSC13003 – Kiểm chứng Phần mềm |", "| Mã bài tập: | HW06-AI |",
        "| Tên bài tập: | API Testing on EShop |", "| Cấp độ AI (1–5): | 4 |", "| Ngày: | [...] |", "| Họ tên sinh viên: | Lê Tấn Hiệp |", "| MSSV: | 23120255 |", "",
        "## 2. Câu hỏi Khai báo", "", "### 1. Công cụ AI đã dùng:", "", *blk("tools"), "",
        "- Lượt không ghi model: lý do `<SV viết>`", "- Công cụ AI khác (nếu có): `<SV viết>`",
        "- Log được hook của Claude Code trích tự động bằng `tools/extract_prompt_log.py`, chép nguyên văn, giờ Việt Nam.", "",
        "### 2. Giai đoạn nào của bài tập có dùng AI:", "",
        "- [x] **Brainstorm** (phiên claude.ai: đề xuất bộ API, kế hoạch – `report_plan.md`)", "- [x] **Outline** (khung report, README, CI report, khung bug chỉ có dữ kiện)",
        "- [x] **Viết nháp** (mô tả quy trình, môi trường, Postman features, pseudocode trong report)", "- [x] **Phản hồi** (đối chiếu dữ kiện gap analysis em viết: `gap_review_ai.md`)",
        "- [x] **Sửa chữa** (sửa skill, script, CI)", "- [x] **Code** (Agent Skill, script, collection Postman, workflow CI)",
        "- [x] **Phân tích dữ liệu** (gom TC Failed theo dấu hiệu từ report Newman)", "- [ ] **Thiết kế đồ hoạ** (sơ đồ skill do em vẽ)",
        "- [x] **Khác:** sinh 191 TC; tạo 16 issue từ file em viết; ghép dọc ảnh em chụp", "",
        "### 3. Prompt / nhiệm vụ chính cho AI:", "", *blk("prompts"), "",
        "### 4. Phần cụ thể AI đóng góp:", "", *blk("parts"), "",
        "**Phần em tự làm** (commit SV ở AI-02 mục 3.1):", "",
        "- Thiết kế skill; duyệt giả định của 3 API.", "- Chấm 191 TC do AI sinh; tự viết 20 TC; viết gap analysis.",
        "- Chạy 3 lượt Newman chính thức và lượt data-driven; chụp ảnh.", "- Chọn nhóm lỗi để lập bug; viết 16 bug và lý do không lập.", "- `<SV bổ sung nếu thiếu>`", "",
        "### 5. Cách em rà soát / chỉnh sửa / xác minh đầu ra AI:", "", "`<SV viết>`", "",
        "### 6. Trích dẫn tool AI sử dụng:", "", "[1] Anthropic. (2026). *Claude Opus 5.5* [Large language model]. https://claude.ai", "",
        "[2] Anthropic. (2026). *Claude Code* [Software]. https://claude.com/claude-code", "",
        "## 3. Cam đoan Trung thực", "", "*Bằng việc ký tên dưới đây, em cam đoan thông tin khai báo ở trên là chính xác và đầy đủ.* [...]", ""] + F.SIGN + F.REFS)


def skel05():
    me = "(em tự xác nhận)"
    return "\n".join(F.HEAD + [
        "# Bảng Kiểm Quyền Riêng tư & Sử dụng AI Có Trách nhiệm", "", "**Bài tập:** HW06-AI – API Testing on EShop", "**Công cụ AI:** Claude Code, claude.ai (AI-03 mục 1)", "",
        "*Chỉ tick sẵn mục có bằng chứng trong repo. Mục cam kết cá nhân để trống.*", "",
        "## 1. Trước khi dùng AI", "", f"- [ ] Đã xác nhận Cấp độ AI cho bài tập này. {me}", f"- [ ] Dùng tài khoản Claude tự chọn. {me}", f"- [ ] Đã đọc Thoả thuận AI của môn học. {me}",
        f"- [ ] Hiểu rõ artifact nào KHÔNG được sinh bằng AI. {me}", "",
        "## 2. Trong khi dùng AI", "", f"- [ ] Không nhập dữ liệu cá nhân của bạn, khách hàng, bệnh nhân. {me}", f"- [ ] Không paste nguyên si tài liệu có bản quyền lên AI. {me}",
        f"- [ ] Không paste code công ty / code open-source giới hạn license. {me}",
        f"- [ ] Đã ghi mọi prompt + phản hồi AI vào prompt log có timestamp. — *`appendix/A_prompt_log.md`; chờ bản xuất claude.ai cuối trước khi nộp, chưa tick*", "",
        "## 3. Trước khi nộp bài", "", "- [x] Mọi artifact AI sinh đã được gắn tag trong AI Audit Report. — *AI-02 mục 3.1, 3.3, 3.4; `audit.md` của 3 API*",
        f"- [ ] Mọi trích dẫn AI đã được xác minh (nguồn thực sự tồn tại). {me}",
        "- [x] Mọi code AI sinh đã được thực thi và test. — *3 lượt Newman chính thức, lượt data-driven (`newman/official/`), CI run #6, #8, #9 (`ci/CI_CD_Report.md`)*",
        "- [ ] AI Critique 200–300 chữ đã có trong báo cáo. — *report §10, em viết ở `ddebd03`, sửa ở `7950e1d`, `b03b51a`*", "- [x] Đoạn Mandatory Disclosure ở cuối báo cáo. — *report §12*",
        "- [x] Đính kèm AI Use Disclosure Form. — *`ai-forms/AI-03_Disclosure_Form_23120255.md`*", f"- [ ] Sẵn sàng cho vấn đáp ngẫu nhiên 5–7 phút tuần kế nộp bài. {me}", "",
        "## 4. Cam đoan Cuối cùng", "", "`<SV xác nhận>`", ""] + F.SIGN + F.REFS)


def check():
    bad = []
    for p in (AI02, AI03, AI05, REPORT):
        t = p.read_text(encoding="utf-8")
        bad += [f"{p.name}: commit {h}" for h in sorted(set(re.findall(r"`([0-9a-f]{7})`", t))) if not git("cat-file", "-t", h)
                and not subprocess.run(["git", "-C", str(F.SUT), "cat-file", "-t", h], capture_output=True, text=True).stdout.strip()]
        for f in sorted(set(re.findall(r"`((?:HW06|tools|\.claude|\.github|context|ai-outputs|appendix|newman|bugs|ci|skills|ai-forms|evidence|postman|scripts|api\d-[a-z-]+)/[^`*<>\[\]… ]+)`", t))):
            f = re.sub(r":\d+(-\d+)?$", "", f)
            tries = [f, f"HW06/{f}", f"HW06/appendix/{f}"]
            if not any((REPO / x).exists() or git("log", "-1", "--format=%h", "--", x) for x in tries):
                bad.append(f"{p.name}: path {f}")
    print("\n".join(bad) or "OK: mọi commit/đường dẫn tồn tại")
    return 1 if bad else 0


def main():
    if "--check" in sys.argv:
        raise SystemExit(check())
    until = F.until_hash()
    if not until:
        raise SystemExit("chưa có mốc cắt: chạy với --until <hash>")
    load_turns()
    rows = build_rows(until)
    ratio, disc = ratio_lines(rows), disclosure_lines()
    plan = {
        AI02: (skel02, {"audit": audit_lines(rows, until), "ratio": ratio, "freeze": freeze_lines(), "nocommit": nocommit_lines(), "disclosure": disc}),
        AI03: (skel03, {"tools": tool_rows(), "prompts": main_prompts(), "parts": [f"- {d} ({sum(r['phase'] == p for r in rows)} commit)" for p, d in PHASE.items()]}),
        AI05: (skel05, {}),
        REPORT: (None, {"report11": phase_lines(rows), "report11ratio": ratio, "report12": disc}),
    }
    out = {}
    for f, (skel, blocks) in plan.items():
        t = f.read_text(encoding="utf-8") if f.exists() else skel()
        for name, lines in blocks.items():
            t = F.mark(t, name, lines)
        out[f] = t
    if F.SV_LOST:
        raise SystemExit("DỪNG, không ghi file nào – dòng SV sẽ bị thay:\n" + "\n".join(F.SV_LOST))
    part = lambda f, n: out[f].split(f"<!-- FORMS:{n}:BEGIN -->")[1].split(f"<!-- FORMS:{n}:END -->")[0]
    for a, b in (("ratio", "report11ratio"), ("disclosure", "report12")):
        if part(AI02, a) != part(REPORT, b):
            raise SystemExit(f"DỪNG, không ghi file nào – khối {a} của AI-02 khác report ({b})")
    FORMS.mkdir(exist_ok=True)
    for f, t in out.items():
        f.write_text(t, encoding="utf-8", newline="\n")
    print(f"AI-02: {len(rows)} commit tới mốc {until} ({sum(r['k'] == 'AI' for r in rows)} AI, {sum(r['k'] == 'SV' for r in rows)} SV); log {len(F.TURNS)} lượt #, {len(CLAUDE_AI)} lượt C")


if __name__ == "__main__":
    main()

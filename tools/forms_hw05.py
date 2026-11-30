"""Sinh khung AI-02 / AI-03 / AI-05 cho HW05 và khối §10, §11 của report. Không dùng AI khi chạy.

    python tools/forms_hw05.py            # ghi file
    python tools/forms_hw05.py --check    # chỉ kiểm commit/đường dẫn trong form tồn tại, không ghi

- Artifact = mỗi commit HW05 (git log từ mốc prompt log 2026-11-23 12:39). Phân loại AI / SV theo bảng AI, SV dưới đây;
  commit mới chưa có trong bảng: message có "SV" → SV, còn lại → AI (prompt = message, cần bổ sung tay vào bảng).
- Verdict / Lý do: ô `<SV chấm>` / `<SV viết>`. Khi chạy lại, ô SV đã điền trong AI-02 (theo hash) được giữ nguyên.
- Cột #n: `#[...]` (chưa chốt prompt log; điền sau lần trích cuối).
- "Bản sửa sau đó" = commit sau commit AI có chạm cùng file (bỏ prompt log), gắn [SV]/[AI], tối đa 3 + số còn lại.
- Chỉ ghi giữa marker <!-- FORMS:<tên>:BEGIN/END -->. File chưa có → tạo từ khung. File đã ký (có ảnh chữ ký
  hoặc ô Chữ ký khác [...]) → dừng, không ghi.
- Khai cho Audit: chép nguyên văn report_plan.md mục g, g2 và HW05/CLAUDE.md §5c "Ngoài lệnh".
  Mandatory Disclosure: chép nguyên văn report_plan.md mục h (giống nhau ở AI-02 và report §11).
- Mẫu định dạng: tools/forms_hw04.py, HW04/ai-forms (không chép số liệu HW04).
"""
import re
import subprocess
import sys
from pathlib import Path

for _s in (sys.stdout,):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

REPO = Path(__file__).resolve().parents[1]
HW = REPO / "HW05"
FORMS = HW / "ai-forms"
AI02 = FORMS / "AI-02_Audit_Report_23120255.md"
AI03 = FORMS / "AI-03_Disclosure_Form_23120255.md"
AI05 = FORMS / "AI-05_Privacy_Checklist_23120255.md"
REPORT = HW / "23120255_HW05_Report.md"
SINCE = "2026-11-23 12:39"
SK = ".claude/skills/jmeter-perf-testing"
V0, L0 = "`<SV chấm>`", "`<SV viết>`"
N0 = "#[...]"
SVROW = "— (SV làm, không thuộc phạm vi audit AI)"
VERDICTS = ("VALID", "INVALID", "INCOMPLETE")
UNCLASSIFIED = []

HEAD = ["**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**",
        "**CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**", "**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**", ""]
SIGN = ["## Chữ ký", "", "| Mục | Giá trị |", "|---|---|", "| Họ tên sinh viên (in hoa): | LÊ TẤN HIỆP |", "| MSSV: | 23120255 |",
        "| Lớp / Khoá: | Software Testing - 23_3 |", "| Môn học: | CSC13003 – Kiểm chứng Phần mềm |",
        "| Giảng viên: | Thầy Lâm Quang Vũ, Thầy Trần Duy Hoàng, Cô Trần Thị Bích Hạnh, Thầy Trương Phước Lộc, Thầy Hồ Tuấn Thanh |",
        "| Ngày: | [...] |", "| Chữ ký: | [...] |", ""]
REFS = ["## Tham khảo", "", "- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.",
        "- ISTQB Foundation Level Syllabus (latest version).", "- Hardman, P. (2025). A Post-AI Learning Taxonomy.",
        "- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.", ""]

# Nhóm (dùng cho bảng tóm tắt report §10)
PHASE = {
    "H": "Harness HW05: cấu hình prompt log, khảo sát SUT, report_plan, dàn ý report, CLAUDE.md",
    "S": "Agent Skill `jmeter-perf-testing` v1 + các bản vá harness/skill trong lúc làm Task 1",
    "D": "Task 1 – thiết kế: workflow + CSV (bước 1), tham số kịch bản (bước 2), sinh .jmx (bước 3) – bản đóng băng",
    "R": "Task 1 – smoke, đối chiếu review SV, sửa test plan theo review (bước 4–5)",
    "O": "Task 1 – hỗ trợ lượt chính thức: plan chính thức, html_full, plan Soak/Spike/Stress mở rộng, khung hardware.md",
    "T2": "Task 2 – AI phân tích jtl (bước 7), đề xuất tối ưu (bước 8) – bản đóng băng; khung bảng review",
    "T3": "Task 3 – khung bảng đề xuất CPT, vẽ Mermaid theo bảng 2.1 của SV",
    "P": "Report: điền dữ kiện, chép nguyên văn phần SV (AI chép), AI nháp 📝 (§1.1, §2.1, §7, §8), điền link video",
    "B": "Bug: khung BUG-104/105 (dữ kiện, ô trống), tạo issue #317/#318 từ file SV viết, ảnh trang Issues",
    "K": "Agent Skill: chạy thử E2E 3 lượt, ghi điểm vướng, vá skill (E1–E17, N1–N5, F1–F4)",
    "L": "Prompt log, trạng thái phiên (CLAUDE.md), biểu mẫu AI-02/03/05, README",
}

# hash → (nhóm, prompt tóm tắt, output: đường dẫn bản đóng băng / file chính; None = lấy từ git)
AI = {
    "2dbc8d3": ("H", "Chuyển hook prompt log sang HW05 (mốc since, notes/extra), thêm luật deny cho log và ai-outputs", "`tools/hw.toml`, `.claude/settings.json`"),
    "46d12b3": ("H", "Khảo sát SUT (endpoint, auth, lockout, schema, file:dòng) và môi trường máy", "`HW05/notes/sut_recon.md`"),
    "b67caae": ("H", "Chuyển notes/extra prompt log về `HW05/appendix/` (sửa lệnh đặt sai chỗ)", None),
    "bb89545": ("H", "Lập report_plan (biểu mẫu, rubric, danh sách nộp, mâu thuẫn đề) và dàn ý report", "`HW05/report_plan.md`, `HW05/23120255_HW05_Report.md`"),
    "5e9d58b": ("L", "Trích lại prompt log sau khi thêm transcript phiên thảo luận p1", "`HW05/appendix/A_prompt_log.md`"),
    "e07df0b": ("S", "Tạo Agent Skill `jmeter-perf-testing` v1 (SKILL.md bước 0–9, schema, practices, 7 script, example)", f"`{SK}/`"),
    "76abedc": ("S", "Vá run_scenario khi E2E lộ lỗi treo (handle pipe) và console UTF-16", None),
    "40103cd": ("H", "Khai skill v1 và nguồn perf-skills vào report_plan", None),
    "c363be6": ("S", "Vá theo review phiên thảo luận A1: bố cục `runs/<plan>_<ts>/`, `-Official`, smoke export-ignore", None),
    "9f513fc": ("S", "Vá theo review A2: listener không ghi file, bằng chứng report view qua GUI Browse jtl", None),
    "5a93817": ("S", "Vá theo review A3: monitor.csv theo PID backend + JMeter, RUN.md ghi heap + RAM trống", None),
    "88c7cf9": ("D", "Skill bước 1: thiết kế workflow C + sinh CSV", "`HW05/appendix/ai-outputs/step1/`"),
    "d47ce3a": ("S", "Vá gen_jmx: `think_scale` theo scenario (AI tự thêm khi làm bước 2)", None),
    "fa7cee5": ("D", "Skill bước 2: chọn tham số smoke/load/stress/soak/spike (Little's Law, rationale)", "`HW05/appendix/ai-outputs/step2/`"),
    "25c7029": ("D", "Skill bước 3: sinh 5 .jmx từ perf_plan.json + check_plan", "`HW05/appendix/ai-outputs/step3/`"),
    "b8c96ad": ("R", "Skill bước 4: sửa smoke – mẫu lockout 4xx bị tính lỗi (ignore_status)", None),
    "e23abba": ("R", "Skill bước 4: smoke lượt 2 sạch, ghi nhật ký smoke", "`HW05/design/04_smoke_log.md`"),
    "9feaab7": ("R", "Đối chiếu dữ kiện trong review_sv.md của SV với code/plan (không thêm điểm mới)", "`HW05/design/review_check.md`"),
    "f8dc7fa": ("R", "Đối chiếu lần 2 review_sv.md", "`HW05/design/review_check.md`"),
    "968200b": ("S", "Vá gen_jmx: delay_s cho Thread Group theo loops", None),
    "70619a1": ("R", "Bước 5 theo review SV: my-orders Substring → JSONPathAssertion", None),
    "209702c": ("R", "Bước 5: sửa perf_plan/script theo các điểm review SV", None),
    "4bca95c": ("R", "Sinh lại 5 .jmx sau review SV (check_plan 0 lỗi)", "`HW05/testplans/`"),
    "96eed11": ("R", "Sửa smoke – Invalid duration 0 ở Lockout TG, check_plan kiểm", None),
    "18d92ef": ("R", "Smoke lượt 4 sạch sau review SV", "`HW05/design/04_smoke_log.md`"),
    "7cd6b72": ("R", "Thử âm assertion my-orders (orderId sai → Fail 12/12)", None),
    "76aeb15": ("S", "Ghi bài học vào SKILL.md: delay_s không có duration, thử âm assertion mảng JSON", None),
    "53a55c5": ("O", "Sinh test plan chính thức ngày 20261129", "`HW05/testplans/`"),
    "969e982": ("O", "Viết bảng spec máy `env/hardware.md` (sau đó gỡ vì SV tự viết, §11 đề)", "`HW05/env/hardware.md`"),
    "93d2135": ("O", "Gỡ `env/hardware.md` do AI sinh", None),
    "8ce23f8": ("O", "Khung bảng `env/hardware.md` ô trống cho SV điền", "`HW05/env/hardware.md`"),
    "e5b0362": ("S", "Vá jtl_stats: `--window-s`, ghi chú statistic_window 20000", None),
    "048b596": ("S", "Vá run_scenario: `statistic_window=-1` khi sinh HTML report", None),
    "beb1e70": ("O", "Sinh `html_full/` cho Load/Stress từ jtl gốc (statistic_window=-1), so stats_truth", None),
    "ab0d377": ("O", "Chỉnh Soak 200 VU theo Stress chính thức; sinh lại plan Soak/Spike `_20261130`", None),
    "c660723": ("S", "Vá run_scenario: console JMeter trực tiếp, UTF-8", None),
    "7493c15": ("S", "Vá gen_jmx/check_plan: scenario bổ sung có `type`, chặn trùng tên plan", None),
    "bfc43cf": ("O", "Sinh plan Stress mở rộng 250→500 VU (`stress_ext`)", "`HW05/testplans/23120255_Stress_20261130.jmx`"),
    "91a8b44": ("S", "Vá gen_jmx: xếp JSON assertion cuối để jtl giữ failureMessage; bài học SKILL.md", None),
    "4d83729": ("L", "Trích lại prompt log sau các lượt chạy chính thức", "`HW05/appendix/A_prompt_log.md`"),
    "90272c9": ("P", "Điền dữ kiện Task 1 vào report (plan, tham số, stats_truth, cửa sổ, CPU/RAM, reset lockout); nhận định để SV viết", None),
    "1ee4d6b": ("L", "Kết thúc session chạy chính thức: cập nhật CLAUDE.md, report_plan, prompt log", None),
    "5c55523": ("T2", "Skill bước 7: AI phân tích jtl, đề xuất ngưỡng (đối chiếu stats_truth)", "`HW05/appendix/ai-outputs/step7/07_ai_analysis.md`"),
    "d365afb": ("T2", "Skill bước 8: AI đề xuất tối ưu, file:dòng", "`HW05/appendix/ai-outputs/step8/08_ai_optimizations.md`"),
    "1e7cba7": ("T2", "Dựng khung bảng `task2_review_sv.md` (ô trống cho SV)", "`HW05/analysis/task2_review_sv.md`"),
    "7118988": ("T3", "Dựng khung bảng `task3_cpt_sv.md` (ô trống cho SV)", "`HW05/analysis/task3_cpt_sv.md`"),
    "5b3fd36": ("T3", "Vẽ lưu đồ Mermaid theo bảng 2.1 SV viết", "`HW05/analysis/task3_cpt_sv.md`"),
    "0771dc8": ("P", "Chép nguyên văn Task 2, Task 3 của SV vào report §5, §6 (AI chép)", None),
    "51609d5": ("P", "Điền dữ kiện / chép phần SV vào §1–§4 report (AI điền/chép)", None),
    "789b959": ("P", "Bổ sung cột nguồn phát hiện §3.11, sửa trích dẫn §2.1, ghi quyết định workflow (GR)", None),
    "a9b4fc0": ("B", "Dựng khung BUG-104, BUG-105 (chỉ dữ kiện, ô mô tả trống)", "`HW05/bugs/`"),
    "db1fa86": ("P", "Điền link 5 clip YouTube vào report", None),
    "686d466": ("P", "Điền thời lượng clip §3.12 (SV cung cấp)", None),
    "1e9181f": ("B", "Tạo issue #317, #318 bằng `gh issue create --body-file` từ file SV viết; điền §4 (AI chép)", "issue #317, #318 trên `tkob-team/eshop-sut`"),
    "bd2ad89": ("B", "Chèn ảnh trang GitHub Issues vào §4", "`HW05/bugs/github_issues_page.png`"),
    "1ac5eb3": ("K", "Chạy thử E2E skill lần 1, ghi điểm vướng", "`HW05/notes/skill_e2e_issues.md`"),
    "3e8f01a": ("K", "Vá skill E4, E6: check_plan `--no-jmx`, `--scenarios`", None),
    "21bbc65": ("K", "Vá skill E12, E14: jtl_stats `--monitor`, render_md `--table`", None),
    "d00ede6": ("K", "Vá skill E5, E7–E10, E13: đường dẫn smoke_log/report, freeze CSV, thử âm, marker bước 9", None),
    "0936dc9": ("K", "Vá skill E1–E3, E15: chế độ demo E2E 0→9, kiểm git status", None),
    "0f36af1": ("K", "Ghi trạng thái vá vào skill_e2e_issues, ghi chú hồi quy gen_jmx", None),
    "a0c3134": ("K", "Chạy thử E2E skill lần 2, ghi điểm vướng", "`HW05/notes/skill_e2e_issues_2.md`"),
    "f946e1b": ("K", "Vá skill E16: sha256 bằng .NET", None),
    "aa0cb02": ("K", "Vá skill E17: render_md bỏ BOM, hạ cấp tiêu đề, `--keep-headings`", None),
    "4472f98": ("K", "Vá skill N1–N3: SKILL.md ghi đủ `--out`, tên report demo, giữ thư mục demo", None),
    "96fdf57": ("K", "Ghi trạng thái vá E16, E17, N1–N5", None),
    "d786e17": ("K", "Chạy E2E skill lần 3 (lượt quay video skill), ghi điểm vướng", "`HW05/notes/skill_e2e_issues_3.md`"),
    "0b5d094": ("K", "Vá skill F1: `--no-jmx` bỏ qua khoá chưa có ở bước 1", None),
    "9705d37": ("K", "Vá skill F2: kiểm file:dòng trước khi đóng băng", None),
    "acdfd8a": ("K", "Vá skill F3, F4: ghi chú chu kỳ monitor, mã hoá console Git Bash", None),
    "1252fa9": ("K", "check_refs tách LỆCH / CẦN XEM, freeze `--refs-reviewed` (ngoài lệnh, F2 sau hồi quy)", None),
    "69aeecb": ("K", "Ghi trạng thái vá F1–F4 và hồi quy", None),
    "0f56450": ("P", "Điền §7 Agent Skill (📝 AI nháp quy trình, giới hạn) + link video skill", None),
    "5dc9870": ("L", "Chốt trạng thái cuối session (CLAUDE.md §5c)", None),
    "fcaeebf": ("P", "📝 AI nháp §8 Kết luận từ §3–§7 + stats_truth (SV duyệt)", None),
}

# hash → ghi chú (SV làm; không tính tỉ lệ verdict)
SV = {
    "1c2ead2": "SV chạy `run_scenario.ps1 -Official` (Load); jtl/HTML do JMeter sinh, CC commit",
    "b287ae3": "SV chạy `run_scenario.ps1 -Official` (Stress); CC commit",
    "c32a12e": "SV chạy `run_scenario.ps1 -Official` (Soak); CC commit",
    "39ba054": "SV chạy `run_scenario.ps1 -Official` (Spike); CC commit",
    "68ed481": "SV chạy `run_scenario.ps1 -Official` (Stress mở rộng); CC commit",
    "ae48a97": "ảnh report view SV chụp (GUI Browse jtl)",
    "ac122ec": "ảnh JMeter + Task Manager SV lấy từ video",
    "5d5c988": "SV sửa §3.9",
}


def git(*a):
    return subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, encoding="utf-8").stdout.strip()


def commits():
    out = []
    for line in git("log", "--reverse", f"--since={SINCE}", "--format=%h|%ad|%s", "--date=format:%d/%m/%Y %H:%M").splitlines():
        h, d, s = line.split("|", 2)
        out.append((h, d, s))
    return out


def files_of(h):
    return [f for f in git("show", "--format=", "--name-only", h).splitlines() if f and not f.endswith("A_prompt_log.md")]


def kind(h, s):
    key = next((k for k in AI if h.startswith(k) or k.startswith(h)), None)
    if key:
        return "AI", AI[key]
    key = next((k for k in SV if h.startswith(k) or k.startswith(h)), None)
    if key:
        return "SV", SV[key]
    if re.search(r"\bSV\b", s):
        return "SV", ""
    UNCLASSIFIED.append(h)
    return "AI", ("L", s, None)


def esc(x):
    return x.replace("|", "\\|")


def old_cells():
    """Giữ Verdict/Lý do SV đã điền trong AI-02 (theo hash)."""
    keep = {}
    if not AI02.exists():
        return keep
    for line in AI02.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| \d+ \| [^|]+ \| `([0-9a-f]{7})` \|", line)
        if not m:
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) >= 9 and not cells[6].startswith("`<SV") and not cells[6].startswith("—"):
            keep[m.group(1)] = (cells[6], cells[7])
    return keep


def build_rows():
    cs = commits()
    kinds = {h: kind(h, s) for h, _, s in cs}
    keep = old_cells()
    rows = []
    for i, (h, d, s) in enumerate(cs, 1):
        k, info = kinds[h]
        if k == "SV":
            rows.append(dict(n=i, h=h, d=d, s=s, k="SV", phase="", prompt=info or "—", out="—", v=SVROW, why="—", fix="—"))
            continue
        phase, prompt, out = info
        fs = files_of(h)
        if out is None:
            out = ", ".join(f"`{f}`" for f in fs[:3]) + (f" … (+{len(fs) - 3})" if len(fs) > 3 else "") if fs else "—"
        later = []
        if fs:
            for line in git("log", "--reverse", "--format=%h %s", f"{h}..HEAD", "--", *fs).splitlines():
                h2, s2 = line.split(" ", 1)
                later.append(f"[{kinds.get(h2, ('AI',))[0]}] `{h2}` {s2}")
        fix = "; ".join(later[:3]) + (f"; … (+{len(later) - 3})" if len(later) > 3 else "") if later else "không có"
        v, why = keep.get(h, (V0, L0))
        rows.append(dict(n=i, h=h, d=d, s=s, k="AI", phase=phase, prompt=f"{prompt} · {N0}", out=out, v=v, why=why, fix=fix))
    return rows


def audit_lines(rows):
    out = ["| # | Thời điểm | Commit | Artifact (message) | Prompt tóm tắt · #n | Output (ai-outputs / file) | Verdict | Lý do | Bản sửa sau đó (git; [SV] em sửa, [AI] AI sửa theo review/lệnh) |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['n']} | {r['d']} | `{r['h']}` | {esc(r['s'])} | {esc(r['prompt'])} | {esc(r['out'])} | {r['v']} | {r['why']} | {esc(r['fix'])} |")
    return out


def ratio_lines(rows):
    ai = [r for r in rows if r["k"] == "AI"]
    c = {v: sum(1 for r in ai if r["v"].strip("`* ") == v) for v in VERDICTS}
    done = sum(c.values())
    pend = len(ai) - done
    pct = lambda x: f"{x * 100 / done:.0f}%" if done else "–"
    return ["| Verdict | Số artifact (commit AI) |", "|---|---|"] + [f"| {v} | {c[v]} ({pct(c[v])}) |" for v in VERDICTS] + [
        f"| Tổng có verdict | {done} |", f"| Chờ SV chấm | {pend} |", "",
        f"Tổng commit AI: {len(ai)}. Không tính: {len(rows) - len(ai)} commit SV làm (\"— (SV làm…)\"). "
        "Tỉ lệ đếm lại bằng `python tools/forms_hw05.py` sau khi em điền cột Verdict."]


def freeze_lines():
    out = ["| Bước | File gốc → bản đóng băng | Commit đóng băng | Commit sửa file gốc sau đó (git; [SV] em sửa, [AI] AI sửa theo review/lệnh) |", "|---|---|---|---|"]
    idx = (HW / "appendix" / "ai-outputs" / "INDEX.md").read_text(encoding="utf-8").splitlines()
    for line in idx:
        m = re.match(r"- (\S+ \S+) · bước (\d+) · `([^`]+)` → `([^`]+)` · sha256 (\w+) · (.+)", line)
        if not m:
            continue
        when, step, src, dst, sha, note = m.groups()
        src_path = src if src.startswith("HW05/") else f"HW05/{src}"
        fc = git("log", "-1", "--format=%h", "--", f"HW05/appendix/ai-outputs/{dst}")
        later = git("log", "--reverse", "--format=%h|%s", f"{fc}..HEAD", "--", src_path).splitlines() if fc else []
        sv = [x.split("|", 1) for x in later]
        sv = [f"`{a}` {b}" for a, b in sv if re.search(r"\bSV\b", b)]
        gone = "" if (REPO / src_path).exists() else " (file gốc không còn ở HEAD: sinh lại tên khác sau review)"
        out.append(f"| {step} | `{src_path}`{gone} → `ai-outputs/{dst}` (sha256 {sha}) | `{fc}` | {esc('; '.join(sv[:3]) + (f'; … (+{len(sv) - 3})' if len(sv) > 3 else '') if sv else 'không có commit sửa sau đó')} |")
    return out


NOCOMMIT = [
    "| X1 | Tự kiểm E2E skill v1 (23/11, `HW05/_e2e/`, đã xoá, không commit) | report_plan mục g | lỗi lộ ra → vá `76abedc` | `<SV chấm>` | `<SV viết>` |",
    "| X2 | Lượt thử `failureMessage` (`HW05/_fmtest`, đã xoá) | report_plan mục g | nguyên nhân thật → vá `91a8b44` | `<SV chấm>` | `<SV viết>` |",
    "| X3 | Demo skill khi quay video (E2E 0→9, nhóm Read-heavy, không commit) | `HW05/notes/skill_e2e_issues_3.md` | điểm F1–F4 → vá `0b5d094`, `9705d37`, `acdfd8a`, `1252fa9` | `<SV chấm>` | `<SV viết>` |",
    "| X4 | Script so số §8 với §1–§7 + stats_truth (scratchpad, không commit) | khối báo cáo lệnh §8 | 126 số, không thiếu | `<SV chấm>` | `<SV viết>` |",
]


def section(text, letter):
    m = re.search(rf"^## {letter}\. [^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1).strip("\n").splitlines() if m else [f"_(không thấy mục {letter})_"]


def plan(letter):
    return section((HW / "report_plan.md").read_text(encoding="utf-8"), letter)


def claude_5c_outside():
    t = (HW / "CLAUDE.md").read_text(encoding="utf-8")
    m = re.search(r"^- \*\*Ngoài lệnh, cần khai Audit:\*\*\n((?:  - .*\n)+)", t, re.M)
    return [l[2:] for l in m.group(1).splitlines()] if m else ["_(không thấy)_"]


def khai_lines():
    return (["**a. Chép nguyên văn `report_plan.md` mục g (Khai cho Audit):**", ""] + plan("g") +
            ["", "**b. Chép nguyên văn `report_plan.md` mục g2 (Nguồn tham khảo bên ngoài):**", ""] + plan("g2") +
            ["", "**c. Chép nguyên văn `HW05/CLAUDE.md` §5c – Ngoài lệnh, cần khai Audit (sau session 30/11 chiều):**", ""] + claude_5c_outside())


def disclosure_lines():
    return ["I use AI tools for the following tasks,", ""] + plan("h")


def phase_lines(rows):
    out = ["| # | Công cụ | Ngày giờ | Prompt (tóm tắt) | Output / artifact | Verdict 🔒 |", "|---|---|---|---|---|---|"]
    for i, (p, desc) in enumerate(PHASE.items(), 1):
        rs = [r for r in rows if r["k"] == "AI" and r["phase"] == p]
        if not rs:
            continue
        hs = ", ".join(f"`{r['h']}`" for r in rs[:6]) + (f" … (+{len(rs) - 6})" if len(rs) > 6 else "")
        span = rs[0]["d"] if rs[0]["d"] == rs[-1]["d"] else f"{rs[0]['d']} → {rs[-1]['d']}"
        out.append(f"| {i} | Claude Code | {span} | {desc} · {N0} | {len(rs)} commit: {hs} (AI-02 mục 3.1) | `<SV>` |")
    nsv = sum(1 for r in rows if r["k"] == "SV")
    return out + ["", f"- Bảng đủ 1 hàng / commit, cột Verdict + Lý do: `ai-forms/AI-02_Audit_Report_23120255.md` mục 3.1 ({sum(1 for r in rows if r['k'] == 'AI')} commit AI, {nsv} commit SV không tính tỉ lệ).",
                  "- Prompt log nguyên văn: `appendix/A_prompt_log.md` ([...] lượt).",
                  "- Harness do AI hỗ trợ tạo (CLAUDE.md, skill, script trích log, `tools/forms_hw05.py`) và việc AI làm ngoài lệnh: AI-02 mục 3.5."]


def mark(text, name, lines):
    b, e = f"<!-- FORMS:{name}:BEGIN -->", f"<!-- FORMS:{name}:END -->"
    if b not in text or e not in text:
        raise SystemExit(f"thiếu marker FORMS:{name}")
    return re.sub(re.escape(b) + r".*?" + re.escape(e), lambda _: "\n".join([b, *lines, e]), text, flags=re.S)


def blk(name):
    return [f"<!-- FORMS:{name}:BEGIN -->", f"<!-- FORMS:{name}:END -->"]


def ai02_skeleton():
    return "\n".join(HEAD + [
        "# AI Audit Report — Mẫu 5 mục cho mỗi Artifact", "",
        "*Phụ lục bắt buộc đính kèm cho mọi bài tập có dùng AI (HW#01–HW#06, Seminar).*", "",
        "## 1. Thông tin Sinh viên", "", "| Mục | Giá trị |", "|---|---|",
        "| Họ tên sinh viên (in hoa): | LÊ TẤN HIỆP |", "| MSSV: | 23120255 |", "| Lớp / Khoá: | Software Testing - 23_3 |",
        "| Mã bài tập: | HW05-AI – Performance Testing on EShop |", "| Ngày làm bài: | 23/11/2026 – [...] |",
        "| Công cụ AI đã dùng: | Claude (Anthropic) qua Claude Code và claude.ai — số lượt theo model: [...] (chờ chốt `appendix/A_prompt_log.md`) – AI-03 mục 1 |",
        "| Có sử dụng AI: | [x] Có [ ] Không |", "",
        "**Tuyên bố sử dụng AI (đề):** xem mục 3.6 và report chính §11 Mandatory Disclosure.", "",
        "## 2. Hướng dẫn", "",
        "- Mỗi commit HW05 (từ mốc prompt log 23/11/2026 12:39) là một artifact: (1) công cụ + thời gian + commit, (2) output = bản đóng băng `appendix/ai-outputs/` hoặc file trong commit, (5) bản sửa = commit sau đó chạm cùng file, gắn [SV] (em sửa) hoặc [AI] (AI sửa theo review/lệnh của em); (3) Verdict và (4) Lý do do em viết.",
        "- Prompt và output nguyên văn: `appendix/A_prompt_log.md` (cột #n điền sau khi chốt log); bản đóng băng: `appendix/ai-outputs/` (`INDEX.md`).",
        "- Commit do em làm (viết/sửa/chạy chính thức/chụp ảnh) ghi \"— (SV làm…)\" và không tính vào tỉ lệ verdict.",
        "- Bảng 3.1–3.4 sinh bằng `python tools/forms_hw05.py` (chỉ ghi giữa marker; ô Verdict/Lý do em đã điền được giữ khi sinh lại).", "",
        "## 3. Bảng Audit — 1 hàng / artifact", "", "### 3.1 Theo commit", ""] + blk("audit") + [
        "", "### 3.2 Tỉ lệ verdict", ""] + blk("ratio") + [
        "", "### 3.3 Bản đóng băng (`appendix/ai-outputs/INDEX.md`)", ""] + blk("freeze") + [
        "", "### 3.4 Artifact AI không có commit (chạy thử / demo / kiểm, đã dọn)", ""] + blk("nocommit") + [
        "", "### 3.5 Khai cho Audit", ""] + blk("khai") + [
        "", "### 3.6 Mandatory Disclosure (giống report §11)", ""] + blk("disclosure") + [
        "", "## 4. Kết luận chung", "", "`<SV viết: verdict tổng + lý do>`", "",
        "## 5. AI Critique", "", "Xem report chính `23120255_HW05_Report.md` §9.", ""] + SIGN + REFS)


def totals_hint():
    f = HW / "appendix" / "A_prompt_log.md"
    m = re.search(r"^\*\*Tổng:\*\* (\d+) lượt", f.read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else "?"


def ai03_text(rows):
    groups = [f"- {desc} ({sum(1 for r in rows if r['k'] == 'AI' and r['phase'] == p)} commit)" for p, desc in PHASE.items()
              if any(r["k"] == "AI" and r["phase"] == p for r in rows)]
    return "\n".join(HEAD + [
        "# Biểu mẫu Khai báo Sử dụng AI", "", "*Đính kèm cho mọi bài tập có dùng AI ở bất kỳ mức nào.*", "",
        "## 1. Thông tin Môn học & Sinh viên", "", "| Mục | Giá trị |", "|---|---|",
        "| Môn học: | CSC13003 – Kiểm chứng Phần mềm |", "| Mã bài tập: | HW05-AI |", "| Tên bài tập: | Performance Testing on EShop |",
        "| Cấp độ AI (1–5): | [...] |", "| Ngày: | [...] |", "| Họ tên sinh viên: | Lê Tấn Hiệp |", "| MSSV: | 23120255 |", "",
        "## 2. Câu hỏi Khai báo", "", "### 1. Công cụ AI đã dùng:", "",
        "- **Claude Opus 5.5** (Claude Code) – [...] lượt (#[...])",
        "- **Claude (không rõ model)** – [...] lượt (#[...]):",
        "  - lượt phiên thảo luận claude.ai: bản xuất dữ liệu không ghi model; model em xác nhận: `<SV điền>` (ghi ở `appendix/prompt_log_notes.toml`). Log giữ nguyên nhãn \"không rõ model\".",
        "  - lượt Claude Code không ghi model (vd lượt hết limit): lý do em ghi trong `appendix/prompt_log_notes.toml`.",
        "- Tổng [...] lượt theo dòng \"Tổng\" của `appendix/A_prompt_log.md` (chờ trích lần cuối sau khi có transcript claude.ai p1 + p2).",
        "- Kênh: Claude Code (khảo sát SUT, chạy skill/script, sửa file, commit) và claude.ai (phiên thảo luận \"Homework Testing Software\": lập kế hoạch, soạn lệnh, review).",
        "- Cách tạo prompt log: hook Stop (`tools/hooks/on_stop.py`) chép transcript vào `.transcripts/` (không nộp) và chạy `tools/extract_prompt_log.py` (chép nguyên văn, lọc khối hệ thống, giờ Asia/Saigon, model từng lượt); phiên claude.ai đọc từ bản xuất dữ liệu.", "",
        "### 2. Giai đoạn nào của bài tập có dùng AI:", "",
        "- [x] **Brainstorm** (phương án workflow, tham số kịch bản, mức Soak, Stress mở rộng – quyết định ở `HW05/CLAUDE.md` §5)",
        "- [x] **Outline** (`report_plan.md`, dàn ý report, khung AI-02/03/05, khung bảng Task 2/Task 3)",
        "- [x] **Viết nháp** (📝 AI nháp – SV duyệt: report §1.1 cột Lý do, §2.1 Giới hạn, §7, §8)",
        "- [x] **Phản hồi** (đối chiếu dữ kiện review SV: `design/review_check.md`; nhận định trên task2/task3/BUG theo lệnh)",
        "- [x] **Sửa chữa** (sửa perf_plan/.jmx theo review SV, vá skill sau 3 lượt E2E)",
        "- [x] **Code** (Agent Skill `jmeter-perf-testing`: gen_csv, gen_jmx, check_plan, run_scenario, jtl_stats, freeze, render_md, check_refs; `tools/forms_hw05.py`)",
        "- [x] **Phân tích dữ liệu** (stats_truth từ jtl, cửa sổ thời gian, CPU/RAM từ monitor.csv; bước 7 phân tích, bước 8 đề xuất tối ưu)",
        "- [x] **Thiết kế đồ hoạ** (lưu đồ Mermaid Task 3 vẽ theo bảng 2.1 em viết, `5b3fd36`)",
        "- [x] **Khác:** chạy `gh issue create --body-file` cho #317, #318 từ file em viết.", "",
        "### 3. Prompt / nhiệm vụ chính cho AI:", "",
        "- **Lượt #[...] (23/11/2026, Claude Code):** khảo sát SUT, lập report_plan, tạo Agent Skill `jmeter-perf-testing` v1 (`46d12b3`, `bb89545`, `e07df0b`).",
        "- **Lượt #[...] (23–29/11/2026, Claude Code):** skill bước 1–5: workflow C + CSV, tham số kịch bản, sinh .jmx, smoke, sửa theo review em (`88c7cf9`, `fa7cee5`, `25c7029`, `4bca95c`).",
        "- **Lượt #[...] (30/11/2026, Claude Code):** skill bước 7–8: phân tích jtl, đề xuất ngưỡng và tối ưu (`5c55523`, `d365afb`).",
        "- **Lượt #[...] (30/11/2026, Claude Code):** chạy thử E2E skill 3 lượt và vá (`1ac5eb3` → `69aeecb`).", "",
        "### 4. Phần cụ thể AI đóng góp:", "", "Theo nhóm artifact của AI-02 (mục 3.1, report §10):"] + groups + [
        "", "**Phần AI KHÔNG đóng góp (em tự làm; liệt kê theo commit SV ở AI-02 mục 3.1):**",
        "- Review test plan AI sinh: `design/review_sv.md` (`91051ae` → `e297c55`).",
        "- Chạy 5 lượt chính thức bằng `run_scenario.ps1 -Official` (`1c2ead2`, `b287ae3`, `c32a12e`, `39ba054`, `68ed481`); bảng phần cứng `env/hardware.md` (`ca7ae63`); ảnh report view và ảnh JMeter + Task Manager (`ae48a97`, `ac122ec`).",
        "- Task 2: tìm chỗ AI đọc sai, review ngưỡng, phân loại đề xuất tối ưu – `analysis/task2_review_sv.md` (`8709b47` → `22a5a7b`).",
        "- Task 3: đề xuất CPT – `analysis/task3_cpt_sv.md` (`61bc777` → `04d42c3`).",
        "- Nội dung BUG-104, BUG-105 (`8d37707` → `60ea56a`); §3.11 \"Vì sao AI sai\" (`f1dfb80`); AI Critique §9 (`5d45bd9`, `5610942`); nhận định trong §8 (`3ebd8b9`, `b2fe569`).",
        "- Quay và thuyết minh 5 clip demo + video skill.",
        "- `<SV bổ sung nếu thiếu>`", "",
        "**Danh mục AI không được làm (CLAUDE.md mục 3, HW05/CLAUDE.md mục 6):** không viết/nháp mô tả bug và nội dung issue; không viết AI Critique, \"vì sao AI sai\", phần SV của Task 2 (đọc sai ở đâu, khả thi hay bịa), verdict Audit; không chạy lượt chính thức thay em, không sinh/sửa jtl/HTML report, không đặt tên file theo ngày chưa chạy; không sửa `appendix/ai-outputs/` và prompt log.", "",
        "### 5. Cách em rà soát / chỉnh sửa / xác minh đầu ra AI:", "",
        "📝 AI nháp – SV duyệt (chỉ cơ chế có trong repo):",
        "- Đóng băng output AI bước 1, 2, 3, 7, 8 vào `appendix/ai-outputs/` (sha256 trong `INDEX.md`) trước khi sửa.",
        "- Số liệu đối chiếu `stats_truth` tính từ jtl gốc (`jtl_stats.py`), so với `html/statistics.json`; phát hiện lệch `statistic_window = 20000` → `html_full/`.",
        "- Review test plan (`design/review_sv.md`), smoke + thử âm assertion trước lượt chính thức; Task 2 đối chiếu với `stats_truth`, `monitor.csv` và code SUT `file:dòng`.",
        "- Chạy thử E2E skill 3 lượt, ghi điểm vướng (`notes/skill_e2e_issues*.md`).",
        "- `<SV viết thêm / sửa>`", "",
        "### 6. Trích dẫn tool AI sử dụng:", "",
        "[1] Anthropic. (2026). *Claude Opus 5.5* [Large language model]. https://claude.ai", "",
        "[2] Anthropic. (2026). *Claude Code* [Software]. https://claude.com/claude-code", "",
        "## 3. Cam đoan Trung thực", "", "*Bằng việc ký tên dưới đây, em cam đoan thông tin khai báo ở trên là chính xác và đầy đủ.* [...]", ""] + SIGN + REFS)


def ai05_text():
    return "\n".join(HEAD + [
        "# Bảng Kiểm Quyền Riêng tư & Sử dụng AI Có Trách nhiệm", "",
        "**Bài tập:** HW05-AI – Performance Testing on EShop",
        "**Công cụ AI:** Claude (Anthropic) qua Claude Code và claude.ai — số lượt theo model: [...] (khớp AI-03 mục 1 sau khi chốt log)", "",
        "*Chỉ tick mục có bằng chứng trong repo (ghi ở cuối dòng). Mục cam kết cá nhân để trống \"(em tự xác nhận)\".*", "",
        "## 1. Trước khi dùng AI", "",
        "- [ ] Đã xác nhận Cấp độ AI cho bài tập này. (em tự xác nhận – report_plan, AI-03 đang để `[...]`)",
        "- [ ] Dùng tài khoản Claude tự chọn. (em tự xác nhận)",
        "- [ ] Đã đọc Thoả thuận AI của môn học. (em tự xác nhận)",
        "- [x] Hiểu rõ artifact nào KHÔNG được sinh bằng AI. — *AI-03 mục 4 \"Danh mục AI không được làm\"; `CLAUDE.md` §3, `HW05/CLAUDE.md` §6*", "",
        "## 2. Trong khi dùng AI", "",
        "- [ ] Không nhập dữ liệu cá nhân của bạn, khách hàng, bệnh nhân. (em tự xác nhận)",
        "- [ ] Không paste nguyên si tài liệu có bản quyền lên AI. (em tự xác nhận)",
        "- [ ] Không paste code công ty / code open-source giới hạn license. (em tự xác nhận) — *ghi chú: nguồn MIT `QAInsights/perf-skills` chỉ diễn đạt lại ý, kèm thông báo MIT (report_plan mục g2)*",
        "- [x] Đã ghi mọi prompt + phản hồi AI vào prompt log có timestamp. — *`appendix/A_prompt_log.md` (trích tự động, giờ Asia/Saigon; số lượt chốt sau: [...])*", "",
        "## 3. Trước khi nộp bài", "",
        "- [x] Mọi artifact AI sinh đã được gắn tag trong AI Audit Report. — *AI-02 mục 3.1 (1 hàng / commit), 3.3 (bản đóng băng), 3.4 (không commit); report §10*",
        "- [ ] Mọi trích dẫn AI đã được xác minh (nguồn thực sự tồn tại). (em tự xác nhận)",
        "- [x] Mọi code AI sinh đã được thực thi và test. — *check_plan 0 lỗi + smoke + thử âm (`design/04_smoke_log.md`); 5 lượt chính thức `runs/*/RUN.md`; skill chạy E2E 3 lượt (`notes/skill_e2e_issues*.md`)*",
        "- [x] AI Critique 200–300 chữ đã có trong báo cáo. — *report §9*",
        "- [x] Đoạn Mandatory Disclosure ở cuối báo cáo. — *report §11*",
        "- [x] Đính kèm AI Use Disclosure Form. — *`ai-forms/AI-03_Disclosure_Form_23120255.md`*",
        "- [ ] Sẵn sàng cho vấn đáp ngẫu nhiên 5–7 phút tuần kế nộp bài. (em tự xác nhận)", "",
        "## 4. Cam đoan Cuối cùng", "", "*Em xác nhận đã rà soát danh sách trên; các mục chưa tick do em tự xác nhận trước khi ký.*", ""] + SIGN + REFS)


def signed(p):
    if not p.exists():
        return False
    t = p.read_text(encoding="utf-8")
    m = re.search(r"^\| Chữ ký: \| (.*?) \|", t, re.M)
    return "signature" in t or (m is not None and m.group(1).strip() != "[...]")


DELETED_OK = {"HW05/_e2e", "HW05/_fmtest"}  # thư mục tạm đã xoá, nêu trong report_plan mục g (chép nguyên văn)
SUT = REPO.parent / "eshop-sut"


def exists_or_history(f2):
    if (REPO / f2).exists() or f2 in DELETED_OK:
        return True
    return bool(git("log", "-1", "--format=%h", "--", f2))  # file có trong lịch sử git (đã đổi tên/xoá sau)


def check_refs(paths):
    bad = []
    for p in paths:
        t = p.read_text(encoding="utf-8")
        for h in set(re.findall(r"`([0-9a-f]{7})`", t)):
            sut = subprocess.run(["git", "-C", str(SUT), "cat-file", "-t", h], capture_output=True, text=True).stdout.strip()
            if not git("cat-file", "-t", h) and not sut:
                bad.append(f"{p.name}: commit {h}")
        for f in set(re.findall(r"`((?:HW05|tools|\.claude|context)/[^`*<>\[\]]+?)`", t)):
            f2 = re.sub(r":\d+(-\d+)?$", "", f.split(" ")[0].rstrip("/"))
            if any(ch in f2 for ch in "{}<>"):
                continue
            if not exists_or_history(f2):
                bad.append(f"{p.name}: path {f}")
        for f in set(re.findall(r"`((?:ai-outputs|appendix|analysis|design|notes|runs|bugs|env|data|testplans|ai-forms|evidence)/[^`*<>\[\]]+?)`", t)):
            f2 = re.sub(r":\d+(-\d+)?$", "", f.split(" ")[0].rstrip("/"))
            if "*" in f2 or "<" in f2:
                continue
            rel = "HW05/" + ("appendix/" + f2 if f2.startswith("ai-outputs/") else f2)
            if not exists_or_history(rel):
                bad.append(f"{p.name}: path {f}")
    return bad


def main():
    if "--check" in sys.argv:
        bad = check_refs([p for p in (AI02, AI03, AI05, REPORT, HW / "README.md") if p.exists()])
        print("\n".join(bad) or "OK: mọi commit/đường dẫn tồn tại")
        sys.exit(1 if bad else 0)
    for f in (AI02, AI03, AI05):
        if signed(f):
            raise SystemExit(f"{f.name} đã ký – không ghi đè; sửa tay.")
    FORMS.mkdir(exist_ok=True)
    rows = build_rows()
    t = AI02.read_text(encoding="utf-8") if AI02.exists() else ai02_skeleton()
    for name, lines in (("audit", audit_lines(rows)), ("ratio", ratio_lines(rows)), ("freeze", freeze_lines()),
                        ("nocommit", ["| Mã | Việc | Nguồn | Kết quả | Verdict | Lý do |", "|---|---|---|---|---|---|"] + NOCOMMIT),
                        ("khai", khai_lines()), ("disclosure", disclosure_lines())):
        t = mark(t, name, lines)
    AI02.write_text(t, encoding="utf-8")
    made = []
    for f, txt in ((AI03, lambda: ai03_text(rows)), (AI05, ai05_text)):
        if not f.exists():
            f.write_text(txt(), encoding="utf-8")
            made.append(f.name[:5])
    r = REPORT.read_text(encoding="utf-8")
    ok = "<!-- FORMS:report10:BEGIN -->" in r
    if ok:
        r = mark(r, "report10", phase_lines(rows))
        r = mark(r, "report11", disclosure_lines())
        REPORT.write_text(r, encoding="utf-8")
    nai = sum(1 for x in rows if x["k"] == "AI")
    print(f"AI-02: {len(rows)} commit ({nai} AI, {len(rows) - nai} SV); log hiện {totals_hint()} lượt; "
          f"tạo mới: {made or 'không (AI-03/05 đã có, giữ nguyên)'}; chưa phân loại: {UNCLASSIFIED or 'không'}; report §10–§11: {'đã ghi' if ok else 'CHƯA CÓ MARKER'}")


if __name__ == "__main__":
    main()

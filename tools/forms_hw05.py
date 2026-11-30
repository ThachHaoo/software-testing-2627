"""Sinh khung AI-02 / AI-03 / AI-05 cho HW05 và khối §10, §11 của report. Không dùng AI khi chạy.

    python tools/forms_hw05.py            # ghi file
    python tools/forms_hw05.py --check    # chỉ kiểm commit/đường dẫn trong form tồn tại, không ghi
    python tools/forms_hw05.py --until <hash>  # mốc cắt AI-02: commit sau mốc gom 1 dòng, không chấm (mốc lưu trong AI-02)

- Artifact = mỗi commit HW05 (git log từ mốc prompt log 2026-11-23 12:39). Phân loại AI / SV theo bảng AI, SV dưới đây;
  commit mới chưa có trong bảng: message có "SV" → SV, còn lại → AI (prompt = message, cần bổ sung tay vào bảng).
- Verdict / Lý do: ô `<SV chấm>` / `<SV viết>`. Khi chạy lại, ô SV đã điền trong AI-02 (theo hash) được giữ nguyên.
- Cột #n: lượt Claude Code đang chạy khi tạo commit (lượt CC cuối cùng bắt đầu trước giờ commit), đánh số như A_prompt_log.md;
  script đọc lại transcript bằng tools/extract_prompt_log.py và dừng nếu không khớp log (chạy on_stop.py --manual trước).
- AI-02/03/05: tạo lại toàn bộ nếu chưa có commit SV nào chạm file; đã có → chỉ ghi giữa marker (AI-02).
- Mọi vùng marker: ô script sinh là placeholder ([...], <SV …>) mà file đã có chữ → giữ chữ trong file (merge_sv);
  dòng SV_LINES ("- Bảng đủ…", "- SV xem xét và sửa" + dòng con) giữ nguyên văn. Dòng SV sắp bị thay, hoặc §11 report
  khác AI-02 → dừng, không ghi file nào.
- "Bản sửa sau đó" = commit sau commit AI có chạm cùng file (bỏ prompt log), gắn [SV]/[AI], tối đa 3 + số còn lại.
- Chỉ ghi giữa marker <!-- FORMS:<tên>:BEGIN/END -->. File chưa có → tạo từ khung. File đã ký (có ảnh chữ ký
  hoặc ô Chữ ký khác [...]) → dừng, không ghi.
- Khai cho Audit: chép nguyên văn report_plan.md mục g, g2 và HW05/CLAUDE.md §5c "Ngoài lệnh".
  Mandatory Disclosure: chép nguyên văn report_plan.md mục h (giống nhau ở AI-02 và report §11).
- Mẫu định dạng: tools/forms_hw04.py, HW04/ai-forms (không chép số liệu HW04).

Mẫu cho HW sau (bài học HW05):
- Mọi ô/dòng SV nằm trong vùng marker phải đi qua merge_sv (mark() gọi sẵn): ô script sinh là placeholder mà file đã có
  chữ → giữ chữ; dòng SV_LINES giữ nguyên văn. Thêm loại dòng SV mới → bổ sung SV_LINES, không ghi đè trực tiếp.
- Sắp đè dòng SV (SV_LOST) hoặc §11 report khác AI-02 → dừng, không ghi file nào (lần chạy d80369d của HW05 đã đè §3.1, §10, §11).
- --until <hash>: mốc cắt AI-02; commit đóng gói sau mốc gom 1 dòng "Sau mốc …", không thành hàng chấm (mốc lưu lại trong AI-02).
- Kiểm hồi quy sau mỗi lần sửa script: chạy 2 lần liên tiếp → AI-02/03/05 + report không đổi byte; ô SV so với HEAD không đổi.
- Không coi 'signature' (ảnh chữ ký) là "đã ký → chặn chạy": file SV đã sửa chỉ được ghi giữa marker, chữ ký nằm ngoài marker
  (chặn chạy làm SV phải xoá chữ ký để cho tool cập nhật – HW05 d80369d).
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
    "1e7cba7": ("T2", "claude.ai (phiên thảo luận) dựng khung bảng `task2_review_sv.md` (ô trống cho SV); em commit", "`HW05/analysis/task2_review_sv.md`"),
    "7118988": ("T3", "claude.ai (phiên thảo luận) dựng khung bảng `task3_cpt_sv.md` (ô trống cho SV); em commit", "`HW05/analysis/task3_cpt_sv.md`"),
    "5b3fd36": ("T3", "Vẽ lưu đồ Mermaid theo bảng 2.1 SV viết", "`HW05/analysis/task3_cpt_sv.md`"),
    "0771dc8": ("P", "Chép nguyên văn Task 2, Task 3 của SV vào report §5, §6 (AI chép)", None),
    "51609d5": ("P", "Điền dữ kiện / chép phần SV vào §1–§4 report (AI điền/chép)", None),
    "789b959": ("P", "Bổ sung cột nguồn phát hiện §3.11, sửa trích dẫn §2.1, ghi quyết định workflow (GR)", None),
    "a9b4fc0": ("B", "claude.ai (phiên thảo luận) dựng khung BUG-104, BUG-105 (chỉ dữ kiện, ô mô tả trống); em commit", "`HW05/bugs/`"),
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
    "cc78d0f": ("L", "Viết script sinh khung AI-02/03/05 và §10–§11 (chỉ ghi giữa marker, dừng nếu đã ký)", "`tools/forms_hw05.py`"),
    "6172dc2": ("L", "Sinh khung AI-02: 1 hàng/commit, bản đóng băng, khai Audit (verdict/lý do để SV)", None),
    "d46422f": ("L", "Sinh khung AI-03 (số lượt/#n chờ chốt log)", None),
    "57292e3": ("L", "Sinh AI-05: tick mục có bằng chứng, mục cam kết để SV", None),
    "b2fa39a": ("P", "Điền report §10 (tóm tắt Audit theo nhóm) và §11 (chép report_plan mục h)", None),
    "d5b36ed": ("L", "Viết README: tự chấm (ô SV), test summary, cấu trúc thư mục, cách chạy lại", None),
    "89268d7": ("K", "Chép snapshot skill @1252fa9 vào HW05/skills + VideoLinks; ghi đường dẫn ở §7, README", "`HW05/skills/`"),
    "f9c495e": ("L", "Trích lại prompt log với transcript claude.ai p1 + p2 từ bản xuất dữ liệu", "`HW05/appendix/A_prompt_log.md`"),
    "f8f18da": ("L", "Sinh lại forms sau trích log theo notes SV (phân loại commit mới, #n lượt đang chạy)", None),
    "6c3bced": ("L", "Sửa report_plan mục h: thay dòng 'Dự kiến' bằng artifact AI theo git (R2)", None),
    "3f993af": ("L", "Script forms: điền #n theo prompt log (đối chiếu log), bảng §3.1, #n §5.1, số lượt; R1", "`tools/forms_hw05.py`"),
    "9f17435": ("L", "Sinh lại AI-02 có #n, số lượt, R1", None),
    "91a4085": ("L", "Sinh lại AI-03 có số lượt theo model/nguồn, #n lượt chính", None),
    "1e609f9": ("L", "Sinh lại AI-05 có số lượt", None),
    "5e51d2b": ("P", "Điền report §3.1 (bảng bước + #n), §5.1 #n, §10 dải #, §11 theo report_plan h mới", None),
    "a5574ee": ("L", "Sửa cú pháp khoá notes #99 (10:42#1 → 10:42) theo quyết định SV, không đổi chữ SV", "`HW05/appendix/prompt_log_notes.toml`"),
    "ca851a0": ("L", "Trích lại prompt log theo notes SV (0 khoá không khớp)", "`HW05/appendix/A_prompt_log.md`"),
    "05f588a": ("L", "Trích lại prompt log (181 lượt, gồm lượt đang chạy) để forms khớp log", "`HW05/appendix/A_prompt_log.md`"),
    "fe7b3e1": ("L", "AI-02 Khai cho Audit thêm nhóm lỗi phiên thảo luận 30/11 (10 dữ kiện), đếm lại verdict", None),
    "637e46f": ("L", "report_plan mục g điền dòng lỗi do AI (trỏ AI-02 nhóm d, e); sinh lại forms", None),
    "8a2a8d9": ("L", "md2pdf vẽ khối mermaid khi đặt MERMAID_JS", "`tools/md2pdf.js`"),
    "a5aaec6": ("P", "Xuất PDF report (có sơ đồ mermaid) + AI-02/03/05", None),
    "50b7282": ("P", "report_plan điền điểm theo report §12, cấp độ AI 4, link repo, trạng thái theo ls", None),
    "653aab0": ("L", "Commit log (git log -- HW05) + ghi chú tiền tố gõ nhầm, commit sửa nhầm HW04", "`HW05/commit_log.txt`"),
    "38bb4f0": ("L", "Trích lại prompt log từ bản xuất claude.ai cuối (204 lượt)", "`HW05/appendix/A_prompt_log.md`"),
    "6b0f171": ("L", "forms_hw05.py thêm --until (mốc cắt AI-02)", "`tools/forms_hw05.py`"),
    "d7b00cb": ("L","Sinh lại forms: phân loại 5 commit mới, đếm verdict", None),
    "d0aaac5": ("L", "Chèn ảnh chữ ký SV (signature.png) vào ô Chữ ký AI-02/03/05 theo lệnh SV", None),
    "aad5fbd": ("L","AI-02 khai lỗi forms_hw05.py ghi đè ở d80369d, thêm hàng commit mới", None),
    "df01432": ("P", "Loại html_full Load (giống byte html/) khỏi zip bằng export-ignore; report §3.7 ghi dữ kiện", None),
    "7614c68": ("P", "Nén 11 ảnh evidence (PNG 256 màu, giữ tên) cho giới hạn 20 MB", None),
    "a8c0951": ("P", "Report §10 dòng 'Bảng đủ': sửa số verdict theo SV đồng ý", None),
    "6d6bfaf": ("L", "Trích lại prompt log (lượt đang chạy)", "`HW05/appendix/A_prompt_log.md`"),
    "5424fb2": ("L","Vá forms_hw05.py: giữ ô/dòng SV trong vùng marker, kiểm §11 report = AI-02", None),
    "b8e6588": ("P","Khôi phục chữ SV bị ghi đè ở d80369d: AI chép nguyên văn từ f1cbf36 (report §3.1, §10, §11; report_plan mục h)", None),
}

# hash → ghi chú (SV làm; không tính tỉ lệ verdict)
SV = {
    "1c2ead2": "SV chạy (H2) `run_scenario.ps1 -Official` (Load), CC commit kết quả",
    "b287ae3": "SV chạy (H2) `run_scenario.ps1 -Official` (Stress), CC commit kết quả",
    "c32a12e": "SV chạy (H2) `run_scenario.ps1 -Official` (Soak), CC commit kết quả",
    "39ba054": "SV chạy (H2) `run_scenario.ps1 -Official` (Spike), CC commit kết quả",
    "68ed481": "SV chạy (H2) `run_scenario.ps1 -Official` (Stress mở rộng), CC commit kết quả",
    "ae48a97": "ảnh report view SV chụp (GUI Browse jtl)",
    "ac122ec": "ảnh JMeter + Task Manager SV lấy từ video",
    "5d5c988": "SV sửa §3.9",
    "46d373c": "SV chạy `tools/forms_hw05.py`, SV commit",
    "d80369d": "SV chạy `tools/forms_hw05.py`, SV commit (lần chạy ghi đè §3.1, §10, §11 của SV; khôi phục `b8e6588`)",
}


def git(*a):
    return subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, encoding="utf-8").stdout.strip()


def load_turns():
    """Danh sách lượt giống hệt A_prompt_log.md (cùng bộ đọc, since/until/exclude theo tools/hw.toml), kèm nguồn."""
    import datetime as dt
    import tomllib
    sys.path.insert(0, str(REPO / "tools"))
    import extract_prompt_log as E
    cfg = tomllib.loads((REPO / "tools" / "hw.toml").read_text(encoding="utf-8"))
    tdir = REPO / cfg.get("transcripts", ".transcripts")
    paths = sorted([*tdir.glob("*.jsonl"), *tdir.glob("claude-ai_*.json")])
    turns = [x for q in paths for x in E.load_session(q)]
    for e in E.load_toml(str(REPO / cfg["extra"])).get("entry", []):
        turns.append({"time": dt.datetime.fromisoformat(e["time"]).replace(tzinfo=E.LOCAL_TZ), "tool": e["tool"],
                      "prompt": e["prompt"].strip(), "output": [e["output"].strip()], "origin": "extra"})
    for x in turns:
        x["tool"] = x.get("tool") or E.NO_MODEL
    uniq = {}
    for x in turns:
        k = (x["time"], x["prompt"])
        if k not in uniq or len("".join(x["output"])) > len("".join(uniq[k]["output"])):
            uniq[k] = x
    turns = sorted(uniq.values(), key=lambda x: x["time"])
    if cfg.get("since"):
        turns = [x for x in turns if x["time"] >= E.parse_bound(cfg["since"], end=False)]
    if cfg.get("until"):
        turns = [x for x in turns if x["time"] < E.parse_bound(cfg["until"], end=True)]
    turns = E.apply_exclude(turns, cfg.get("exclude", []))
    # đối chiếu với log đã ghi: số lượt, giờ, model từng lượt phải khớp
    log = (HW / "appendix" / "A_prompt_log.md").read_text(encoding="utf-8")
    heads = re.findall(r"^## #(\d+) \| (\d\d:\d\d \d\d/\d\d/\d{4}) \| ([^|]+?) \|", log, re.M)
    if len(heads) != len(turns) or any(h[1] != x["time"].strftime("%H:%M %d/%m/%Y") or h[2] != x["tool"] for h, x in zip(heads, turns)):
        raise SystemExit(f"Lượt đọc lại ({len(turns)}) không khớp A_prompt_log.md ({len(heads)}) – chạy on_stop.py --manual trước.")
    return turns


TURNS = None
# Commit AI không thuộc lượt Claude Code nào (session CC không hoạt động quanh giờ commit): nội dung do claude.ai
# sinh, em commit tay → #n = lượt claude.ai cuối cùng trước giờ commit.
OFF_CC = {"1e7cba7", "7118988", "a9b4fc0"}
# Commit tạo trong lượt chưa có trong log lúc trích (lượt đang chạy; hook ghi vào log sau lượt đó).
PENDING_N = {}  # trống: transcript đã chép trước khi chạy (on_stop.py --manual) nên lượt đang chạy đã có trong log


def turn_of(h):
    """#n của lượt Claude Code đang chạy khi commit h được tạo (lượt CC cuối cùng bắt đầu trước giờ commit);
    commit trong OFF_CC → lượt claude.ai cuối cùng trước giờ commit."""
    import datetime as dt
    global TURNS
    if TURNS is None:
        TURNS = load_turns()
    when = dt.datetime.fromisoformat(git("log", "-1", "--format=%aI", h))
    best = None
    for i, x in enumerate(TURNS, 1):
        want = "claude.ai" if h[:7] in OFF_CC else "claude-code"
        if x.get("origin") == want and x["time"] <= when:
            best = i
    return best


def nref(*hs):
    pend = sorted({PENDING_N[h[:7]] for h in hs if h[:7] in PENDING_N})
    hs = [h for h in hs if h[:7] not in PENDING_N]
    tail = "".join(f", #{n} (lượt đang chạy lúc trích log, hook ghi vào log sau)" for n in pend)
    if not hs:
        return tail[2:] if tail else "#–"
    return _nref(*hs) + tail


def _nref(*hs):
    ns = sorted({n for n in (turn_of(h) for h in hs) if n})
    if not ns:
        return "#–"
    if len(ns) == 1:
        return f"#{ns[0]}"
    runs, a, b = [], ns[0], ns[0]
    for n in ns[1:]:
        if n == b + 1:
            b = n
        else:
            runs.append((a, b)); a = b = n
    runs.append((a, b))
    return ", ".join(f"#{a}" if a == b else f"#{a}–#{b}" for a, b in runs)


def log_total():
    m = re.search(r"^\*\*Tổng:\*\* (.+)$", (HW / "appendix" / "A_prompt_log.md").read_text(encoding="utf-8"), re.M)
    line = m.group(1) if m else ""
    n = int(re.match(r"(\d+) lượt", line).group(1))
    parts = {name: (int(k), lst) for name, k, lst in re.findall(r"(Claude [^;]+?) (\d+) lượt \(([^)]*)\)", line)}
    return n, parts


def by_origin():
    global TURNS
    if TURNS is None:
        TURNS = load_turns()
    from collections import Counter
    return Counter((x.get("origin"), x["tool"]) for x in TURNS)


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


AFTER = []  # commit sau mốc cắt (không thành hàng chấm)


def until_hash():
    """Mốc cắt AI-02: --until <hash>; không truyền → đọc lại dòng "Sau mốc `<hash>`" đã ghi trong AI-02 (giữ mốc giữa các lần chạy)."""
    if "--until" in sys.argv:
        return git("rev-parse", "--short=7", sys.argv[sys.argv.index("--until") + 1])
    if AI02.exists():
        m = re.search(r"^- Sau mốc `([0-9a-f]{7})`", AI02.read_text(encoding="utf-8"), re.M)
        if m:
            return m.group(1)
    return None


def build_rows():
    cs = commits()
    u = until_hash()
    if u:
        cut = next((i for i, (h, _, _) in enumerate(cs) if h.startswith(u) or u.startswith(h)), None)
        if cut is None:
            raise SystemExit(f"mốc {u} không có trong git log từ {SINCE}")
        AFTER[:] = [(u, cs[cut + 1:])]
        cs = cs[:cut + 1]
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
        rows.append(dict(n=i, h=h, d=d, s=s, k="AI", phase=phase, prompt=f"{prompt} · {nref(h)}", out=out, v=v, why=why, fix=fix))
    return rows


def audit_lines(rows):
    out = ["| # | Thời điểm | Commit | Artifact (message) | Prompt tóm tắt · #n | Output (ai-outputs / file) | Verdict | Lý do | Bản sửa sau đó (git; [SV] em sửa, [AI] AI sửa theo review/lệnh) |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['n']} | {r['d']} | `{r['h']}` | {esc(r['s'])} | {esc(r['prompt'])} | {esc(r['out'])} | {r['v']} | {r['why']} | {esc(r['fix'])} |")
    if AFTER:
        u, rest = AFTER[0]
        hs = ", ".join(f"`{h}`" for h, _, _ in rest) or "chưa có"
        out += ["", f"- Sau mốc `{u}`: các commit đóng gói (PDF, commit log, zip) – không chấm từng commit ({len(rest)} commit: {hs})."]
    return out


def ratio_lines(rows):
    ai = [r for r in rows if r["k"] == "AI"]
    xs = list(old_x().values())
    c = {v: sum(1 for r in ai if r["v"].strip("`* ") == v) for v in VERDICTS}
    cx = {v: sum(1 for x in xs if x[0].strip("`* ") == v) for v in VERDICTS}
    done = sum(c.values())
    pend = len(ai) - done
    pct = lambda x: f"{x * 100 / done:.0f}%" if done else "–"
    return ["| Verdict | Số artifact (commit AI) |", "|---|---|"] + [f"| {v} | {c[v]} ({pct(c[v])}) |" for v in VERDICTS] + [
        f"| Tổng có verdict | {done} |", f"| Chờ SV chấm | {pend} |", "",
        f"Artifact không commit (mục 3.4, X1–X4): VALID {cx['VALID']}, INVALID {cx['INVALID']}, INCOMPLETE {cx['INCOMPLETE']}; "
        f"gộp với commit: VALID {c['VALID'] + cx['VALID']}, INVALID {c['INVALID'] + cx['INVALID']}, INCOMPLETE {c['INCOMPLETE'] + cx['INCOMPLETE']} / {done + sum(cx.values())}.", "",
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


def nocommit_lines():
    rows = [
        ("X1", "Tự kiểm E2E skill v1 (23/11, `HW05/_e2e/`, đã xoá, không commit)", "report_plan mục g", "lỗi lộ ra → vá `76abedc`", ("76abedc",)),
        ("X2", "Lượt thử `failureMessage` (`HW05/_fmtest`, đã xoá)", "report_plan mục g", "nguyên nhân thật → vá `91a8b44`", ("91a8b44",)),
        ("X3", "Demo skill khi quay video (E2E 0→9, nhóm Read-heavy, không commit)", "`HW05/notes/skill_e2e_issues_3.md`", "điểm F1–F4 → vá `0b5d094`, `9705d37`, `acdfd8a`, `1252fa9`", ("d786e17",)),
        ("X4", "Script so số §8 với §1–§7 + stats_truth (scratchpad, không commit)", "khối báo cáo lệnh §8", "126 số, không thiếu", ("fcaeebf",)),
    ]
    keep = old_x()
    return ["| Mã | Việc | Nguồn | Kết quả | #n | Verdict | Lý do |", "|---|---|---|---|---|---|---|"] + [
        f"| {c} | {w} | {src} | {res} | {nref(*hs)} | {keep.get(c, (V0, L0))[0]} | {keep.get(c, (V0, L0))[1]} |" for c, w, src, res, hs in rows]


def old_x():
    """Giữ Verdict/Lý do SV đã điền cho X1–X4."""
    keep = {}
    if AI02.exists():
        for line in AI02.read_text(encoding="utf-8").splitlines():
            if re.match(r"^\| X\d \|", line):
                cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
                if len(cells) >= 7 and not cells[5].startswith("`<SV"):
                    keep[cells[0]] = (cells[5], cells[6])
    return keep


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
            ["", "**c. Chép nguyên văn `HW05/CLAUDE.md` §5c – Ngoài lệnh, cần khai Audit (sau session 30/11 chiều):**", ""] + claude_5c_outside() +
            ["", "**d. Phiên thảo luận (claude.ai) – 30/11 (lỗi của phiên thảo luận, dữ kiện):**", ""] + [f"- {x}" for x in DISCUSS_30_11] +
            ["", "**e. Script biểu mẫu (Claude Code) – 30/11 (dữ kiện):**", ""] + [f"- {x}" for x in SCRIPT_30_11])


SCRIPT_30_11 = [
    "`tools/forms_hw05.py` (`cc78d0f`/`3f993af`) đặt ô SV trong vùng marker → lần chạy `d80369d` ghi đè §3.1, §10, §11 của SV; "
    "khôi phục ở `b8e6588` và vá ở `5424fb2`.",
    "`6226c06` (ngoài lệnh): vá forms_hw05.py xếp nhầm `a8c0951` là commit SV.",
]


DISCUSS_30_11 = [
    "Khung `task2_review_sv.md` (`1e7cba7`) đánh số ngưỡng T1–T5 theo báo cáo của CC, lệch với T1–T7 trong `07_ai_analysis.md`.",
    "Lệnh chép report bỏ sót mục 7 của `task3_cpt_sv.md`; CC dừng hỏi, SV chọn đặt cuối §6.4.",
    "Phiên thảo luận nói nhầm report §1–§4 còn ô `<SV viết>` (dựa ghi chú cũ, không kiểm repo); SV phản bác.",
    "Lệnh ghi sai đường dẫn `analysis/review_sv.md` (đúng: `design/review_sv.md`).",
    "Đưa dòng \"bạn Hoàng chọn workflow A\" vào lệnh khi repo chưa có nguồn; SV xác nhận sau (`789b959`).",
    "Kết luận sai rằng trích dẫn `sut_recon.md` §7 bị lệch (thực ra đúng, dòng 85).",
    "Lệnh chạy thử E2E skill lần 1 thiếu định nghĩa nhóm DEMO → CC chạy nhóm auth.",
    "Lệnh ghi sai tên file xuất dữ liệu `conversation.json` (đúng: `conversations.json`).",
    "Khoá notes `\"2026-11-30 10:42#1\"` sai cú pháp (sửa ở `a5574ee`).",
    "Bảng lỗi gửi SV gán nhầm `b67caae` là commit lỗi (lỗi đặt sai chỗ notes/extra ở `2dbc8d3`; `b67caae` là commit sửa).",
]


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
        tool = "Claude Code + claude.ai" if any(r["h"][:7] in OFF_CC for r in rs) else "Claude Code"
        out.append(f"| {i} | {tool} | {span} | {desc} · {nref(*[r['h'] for r in rs])} | {len(rs)} commit: {hs} (AI-02 mục 3.1) | `<SV>` |")
    nsv = sum(1 for r in rows if r["k"] == "SV")
    return out + ["", f"- Bảng đủ 1 hàng / commit, cột Verdict + Lý do: `ai-forms/AI-02_Audit_Report_23120255.md` mục 3.1 ({sum(1 for r in rows if r['k'] == 'AI')} commit AI, {nsv} commit SV không tính tỉ lệ).",
                  f"- Prompt log nguyên văn: `appendix/A_prompt_log.md` ({log_total()[0]} lượt).",
                  "- Harness do AI hỗ trợ tạo (CLAUDE.md, skill, script trích log, `tools/forms_hw05.py`) và việc AI làm ngoài lệnh: AI-02 mục 3.5."]


def is_ph(c):
    """Ô placeholder (script sinh, chờ SV): rỗng, [...] hoặc <SV …>."""
    c = c.strip()
    return c == "" or "[...]" in c or "<SV" in c


def _cells(line):
    return re.split(r"(?<![\\])\|", line)


def _rowkey(cs):
    """Khoá hàng: hash commit nếu có (bảng AI-02 3.1), không thì ô đầu."""
    h = next((c.strip() for c in cs[1:4] if re.fullmatch(r"`[0-9a-f]{7}`", c.strip())), None)
    return h or cs[1].strip()


# Dòng ngoài bảng thuộc SV (SV đã sửa/viết) – giữ nguyên văn cùng các dòng con thụt lề đi kèm.
SV_LINES = ("- Bảng đủ 1 hàng / commit", "- SV xem xét và sửa")


def _with_children(lines, i):
    j = i + 1
    while j < len(lines) and lines[j].startswith("  "):
        j += 1
    return lines[i:j], j


def merge_sv(old, new):
    """Giữ mọi ô/dòng SV đã điền: ô script sinh là placeholder mà bản cũ đã có chữ → lấy bản cũ; dòng SV_LINES → lấy bản cũ
    (trừ khi nguồn mới đã có chữ không phải placeholder và bản cũ là placeholder)."""
    orow = {}
    for l in old:
        if l.startswith("| ") and not l.startswith("|---"):
            cs = _cells(l)
            orow.setdefault(_rowkey(cs), cs)
    out, i = [], 0
    while i < len(new):
        l = new[i]
        if l.startswith("| ") and not l.startswith("|---"):
            cs = _cells(l)
            oc = orow.get(_rowkey(cs))
            if oc and len(oc) == len(cs):
                # ô cũ "— (SV làm…)" / "—" là ô script sinh cho hàng SV, không phải chữ SV → không giữ khi hàng đổi sang AI
                cs = [o if is_ph(c) and not is_ph(o) and o.strip() not in (SVROW, "—") else c for c, o in zip(cs, oc)]
            out.append("|".join(cs))
            i += 1
            continue
        p = next((p for p in SV_LINES if l.startswith(p)), None)
        if p:
            nb, i2 = _with_children(new, i)
            oi = next((k for k, x in enumerate(old) if x.startswith(p)), None)
            if oi is not None:
                ob, _ = _with_children(old, oi)
                old_sv = not (len(ob) == 1 and is_ph(ob[0]))
                new_ph = len(nb) == 1 and is_ph(nb[0])
                # "SV xem xét và sửa": nguồn là report_plan mục h; nguồn còn placeholder → giữ chữ SV trong file
                # dòng khác (vd "- Bảng đủ…"): SV đã sửa → luôn giữ bản trong file
                if old_sv and (new_ph or p != "- SV xem xét và sửa"):
                    nb = ob
            out += nb
            i = i2
            continue
        out.append(l)
        i += 1
    return out


def sv_items(lines):
    """Ô/dòng SV (không placeholder) để kiểm hồi quy: (khoá hàng, cột, chữ) và dòng SV_LINES."""
    s = set()
    for l in lines:
        if l.startswith("| ") and not l.startswith("|---"):
            cs = _cells(l)
            s |= {(_rowkey(cs), k, c) for k, c in enumerate(cs) if not is_ph(c)}
    for k, l in enumerate(lines):
        if l.startswith(SV_LINES) and not is_ph(l):
            s.add(("line", "\n".join(_with_children(lines, k)[0])))
    return s


SV_LOST = []


def mark(text, name, lines):
    b, e = f"<!-- FORMS:{name}:BEGIN -->", f"<!-- FORMS:{name}:END -->"
    if b not in text or e not in text:
        raise SystemExit(f"thiếu marker FORMS:{name}")
    old = text.split(b, 1)[1].split(e, 1)[0].strip("\n").split("\n")
    lines = merge_sv(old, lines)
    # ô SV cũ (cột không phải placeholder ở cả bản mới) mất → báo; ô do script sinh (số liệu) được phép đổi
    newset = sv_items(lines)
    for it in sv_items(old):
        if it[0] == "line" and it not in newset:
            SV_LOST.append(f"{name}: {it[1][:60]}")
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
        f"| Công cụ AI đã dùng: | {tool_summary()} – AI-03 mục 1 |",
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


def tool_summary():
    n, parts = log_total()
    c = by_origin()
    ai = sum(v for (o, _), v in c.items() if o == "claude.ai")
    cc_nm = sum(v for (o, m), v in c.items() if o == "claude-code" and "không rõ" in m)
    body = "; ".join(f"{name} {k} lượt" for name, (k, _) in parts.items())
    return (f"Claude (Anthropic) qua Claude Code và claude.ai — {body} (tổng {n} lượt theo dòng Tổng của `appendix/A_prompt_log.md`; "
            f"claude.ai {ai} lượt, Claude Code {n - ai} lượt, trong đó {cc_nm} lượt Claude Code không ghi model)")


def ai03_text(rows):
    n, parts = log_total()
    c = by_origin()
    ai = sum(v for (o, _), v in c.items() if o == "claude.ai")
    opus = parts.get("Claude Opus 5.5", (0, ""))
    nm = parts.get("Claude (không rõ model)", (0, ""))
    cc_nm = [f"#{i}" for i, x in enumerate(TURNS, 1) if x.get("origin") == "claude-code" and "không rõ" in x["tool"]]
    ai_rng = [i for i, x in enumerate(TURNS, 1) if x.get("origin") == "claude.ai"]
    groups = [f"- {desc} ({sum(1 for r in rows if r['k'] == 'AI' and r['phase'] == p)} commit)" for p, desc in PHASE.items()
              if any(r["k"] == "AI" and r["phase"] == p for r in rows)]
    return "\n".join(HEAD + [
        "# Biểu mẫu Khai báo Sử dụng AI", "", "*Đính kèm cho mọi bài tập có dùng AI ở bất kỳ mức nào.*", "",
        "## 1. Thông tin Môn học & Sinh viên", "", "| Mục | Giá trị |", "|---|---|",
        "| Môn học: | CSC13003 – Kiểm chứng Phần mềm |", "| Mã bài tập: | HW05-AI |", "| Tên bài tập: | Performance Testing on EShop |",
        "| Cấp độ AI (1–5): | [...] |", "| Ngày: | [...] |", "| Họ tên sinh viên: | Lê Tấn Hiệp |", "| MSSV: | 23120255 |", "",
        "## 2. Câu hỏi Khai báo", "", "### 1. Công cụ AI đã dùng:", "",
        f"- **Claude Opus 5.5** (Claude Code) – {opus[0]} lượt (danh sách #n ở dòng Tổng của log)",
        f"- **Claude (không rõ model)** – {nm[0]} lượt:",
        f"  - {ai} lượt phiên thảo luận claude.ai (#{ai_rng[0]}–#{ai_rng[-1]}, xen theo giờ với lượt Claude Code; 2 hội thoại p1, p2 lấy từ bản xuất dữ liệu): bản xuất không ghi model; em xác nhận Claude Opus 5.5 `<SV ghi vào appendix/prompt_log_notes.toml>`. Log giữ nguyên nhãn \"không rõ model\".",
        f"  - {len(cc_nm)} lượt Claude Code không ghi model ({', '.join(cc_nm)}): lý do `<SV ghi vào appendix/prompt_log_notes.toml>`.",
        f"- Tổng {n} lượt theo dòng \"Tổng\" của `appendix/A_prompt_log.md` (claude.ai {ai}, Claude Code {n - ai}).",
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
        f"- **Lượt {nref('46d12b3', 'bb89545', 'e07df0b')} (23/11/2026, Claude Code):** khảo sát SUT, lập report_plan, tạo Agent Skill `jmeter-perf-testing` v1 (`46d12b3`, `bb89545`, `e07df0b`).",
        f"- **Lượt {nref('88c7cf9', 'fa7cee5', '25c7029', '4bca95c')} (23–29/11/2026, Claude Code):** skill bước 1–5: workflow C + CSV, tham số kịch bản, sinh .jmx, smoke, sửa theo review em (`88c7cf9`, `fa7cee5`, `25c7029`, `4bca95c`).",
        f"- **Lượt {nref('5c55523', 'd365afb')} (30/11/2026, Claude Code):** skill bước 7–8: phân tích jtl, đề xuất ngưỡng và tối ưu (`5c55523`, `d365afb`).",
        f"- **Lượt {nref('1ac5eb3', '0f36af1', 'a0c3134', '96fdf57', 'd786e17', '69aeecb')} (30/11/2026, Claude Code):** chạy thử E2E skill 3 lượt và vá (`1ac5eb3` → `69aeecb`).", "",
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
        f"**Công cụ AI:** {tool_summary()}; khớp AI-03 mục 1", "",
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
        f"- [x] Đã ghi mọi prompt + phản hồi AI vào prompt log có timestamp. — *`appendix/A_prompt_log.md` ({log_total()[0]} lượt, trích tự động, giờ Asia/Saigon; claude.ai p1 + p2 từ bản xuất dữ liệu)*", "",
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


DELETED_OK = {"HW05/_e2e", "HW05/_fmtest",  # thư mục tạm đã xoá, nêu trong report_plan mục g (chép nguyên văn)
              "HW05/analysis/review_sv.md",  # đường dẫn sai được trích có chủ đích trong mục khai lỗi phiên thảo luận
              "HW05/notes/extra"}  # cụm "notes/extra" (tên khoá cấu hình), không phải đường dẫn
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


def sv_touched(f):
    if not f.exists():
        return False
    for line in git("log", "--format=%h|%s", "--", str(f.relative_to(REPO)).replace("\\", "/")).splitlines():
        h, s = line.split("|", 1)
        if kind(h, s)[0] == "SV":
            return True
    return False


def task2_prompts():
    """Các lượt Claude Code có prompt là lệnh Task 2 bước 7–8 (cùng lệnh dán nhiều lần)."""
    global TURNS
    if TURNS is None:
        TURNS = load_turns()
    ns = [f"#{i}" for i, x in enumerate(TURNS, 1) if x.get("origin") == "claude-code" and x["prompt"].startswith("NHIỆM VỤ: HW05 Task 2")]
    return ", ".join(ns) or "–"


STEPS = [
    ("0 – khảo sát SUT", ("46d12b3",), "`notes/sut_recon.md`", "`<SV viết>`"),
    ("1 – workflow C + CSV", ("88c7cf9",), "`appendix/ai-outputs/step1/` (perf_plan.json, 01_workflow_design.md, 3 CSV)", "review trong `design/review_sv.md` (`91051ae` → `e297c55`)"),
    ("2 – tham số kịch bản", ("fa7cee5",), "`appendix/ai-outputs/step2/` (perf_plan.json, 02_scenarios.md, users.csv)", "review trong `design/review_sv.md`"),
    ("3 – sinh .jmx + check_plan", ("25c7029",), "`appendix/ai-outputs/step3/` (5 .jmx ngày tạm 20261125, CSV)", "review trong `design/review_sv.md`"),
    ("4 – smoke + thử âm", ("b8c96ad", "e23abba", "18d92ef", "7cd6b72"), "`design/04_smoke_log.md`", "`<SV viết>`"),
    ("5 – sửa theo review SV, sinh lại .jmx", ("70619a1", "209702c", "4bca95c", "96eed11"), "`testplans/`, `design/review_check.md` (đối chiếu dữ kiện)", "điểm sửa do em chốt: `design/review_sv.md` mục \"Sửa theo review\" (`e297c55`)"),
    ("6 – chạy chính thức", ("53a55c5", "beb1e70", "ab0d377", "bfc43cf"), "plan chính thức `_20261129` / `_20261130`, `RUN.md` + `stats_truth.md` do script sinh", "em chạy (H2) 5 lượt `-Official`: `1c2ead2`, `b287ae3`, `c32a12e`, `39ba054`, `68ed481`"),
    ("7 – AI phân tích jtl", ("5c55523",), "`appendix/ai-outputs/step7/07_ai_analysis.md`", "`analysis/task2_review_sv.md` (`8709b47` → `22a5a7b`)"),
    ("8 – AI đề xuất tối ưu", ("d365afb",), "`appendix/ai-outputs/step8/08_ai_optimizations.md`", "`analysis/task2_review_sv.md` mục 4"),
    ("9 – đưa bảng vào report", ("90272c9", "51609d5"), "report §1–§4 (dữ kiện)", "em viết nhận định: `c5c2d00`, `f1dfb80`"),
]


def step_lines():
    return ["| Bước | Prompt (# trong prompt log) | Output AI | SV xử lý |", "|---|---|---|---|"] + [
        f"| {b} | {nref(*hs)} | {o} | {s} |" for b, hs, o, s in STEPS]


def main():
    if "--check" in sys.argv:
        bad = check_refs([p for p in (AI02, AI03, AI05, REPORT, HW / "README.md") if p.exists()])
        print("\n".join(bad) or "OK: mọi commit/đường dẫn tồn tại")
        sys.exit(1 if bad else 0)
    # File SV đã sửa: chỉ ghi giữa marker (chữ ký nằm ngoài marker) → không cần chặn khi đã ký.
    for f in (AI02, AI03, AI05):
        if signed(f) and not sv_touched(f):
            raise SystemExit(f"{f.name} đã ký – không ghi đè; sửa tay.")
    FORMS.mkdir(exist_ok=True)
    rows = build_rows()
    out = {}
    t = AI02.read_text(encoding="utf-8") if sv_touched(AI02) else ai02_skeleton()
    for name, lines in (("audit", audit_lines(rows)), ("ratio", ratio_lines(rows)), ("freeze", freeze_lines()),
                        ("nocommit", nocommit_lines()),
                        ("khai", khai_lines()), ("disclosure", disclosure_lines())):
        t = mark(t, name, lines)
    out[AI02] = t
    made = []
    for f, txt in ((AI03, lambda: ai03_text(rows)), (AI05, ai05_text)):
        if not sv_touched(f):
            out[f] = txt()
            made.append(f.name[:5])
    r = REPORT.read_text(encoding="utf-8")
    ok = "<!-- FORMS:report10:BEGIN -->" in r
    if ok:
        r = mark(r, "report10", phase_lines(rows))
        r = mark(r, "report31", step_lines())
        r = re.sub(r"(từ phiên thảo luận \(prompt log )[^)]*\)", lambda m: m.group(1) + task2_prompts() + ")", r)
        r = mark(r, "report11", disclosure_lines())
        out[REPORT] = r
    if SV_LOST:
        raise SystemExit("DỪNG, không ghi file nào – dòng SV sẽ bị thay:\n" + "\n".join(SV_LOST))
    d02 = out[AI02].split("<!-- FORMS:disclosure:BEGIN -->")[1].split("<!-- FORMS:disclosure:END -->")[0]
    if ok:
        d11 = r.split("<!-- FORMS:report11:BEGIN -->")[1].split("<!-- FORMS:report11:END -->")[0]
        if d02 != d11:
            raise SystemExit("DỪNG, không ghi file nào – §11 report khác AI-02 mục Mandatory Disclosure")
    for f, txt in out.items():
        if not f.exists() or f.read_text(encoding="utf-8") != txt:
            f.write_text(txt, encoding="utf-8")
    nai = sum(1 for x in rows if x["k"] == "AI")
    print(f"AI-02: {len(rows)} commit ({nai} AI, {len(rows) - nai} SV); log {log_total()[0]} lượt; "
          f"tạo lại: {made or 'không (SV đã sửa AI-03/05, giữ nguyên)'}; chưa phân loại: {UNCLASSIFIED or 'không'}; report §10–§11: {'đã ghi' if ok else 'CHƯA CÓ MARKER'}")


if __name__ == "__main__":
    main()

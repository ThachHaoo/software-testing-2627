**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**
**CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**
**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

# Biểu mẫu Khai báo Sử dụng AI

*Đính kèm cho mọi bài tập có dùng AI ở bất kỳ mức nào.*

## 1. Thông tin Môn học & Sinh viên

| Mục | Giá trị |
|---|---|
| Môn học: | CSC13003 – Kiểm chứng Phần mềm |
| Mã bài tập: | HW05-AI |
| Tên bài tập: | Performance Testing on EShop |
| Cấp độ AI (1–5): | 4 |
| Ngày: | 30/11/2026 |
| Họ tên sinh viên: | Lê Tấn Hiệp |
| MSSV: | 23120255 |

## 2. Câu hỏi Khai báo

### 1. Công cụ AI đã dùng:

- **Claude Opus 5.5** (Claude Code) – 73 lượt (danh sách #n ở dòng Tổng của log)
- **Claude (không rõ model)** – 132 lượt:
  - 128 lượt phiên thảo luận claude.ai (#1–#203, xen theo giờ với lượt Claude Code; 2 hội thoại p1, p2 lấy từ bản xuất dữ liệu): bản xuất không ghi model; em xác nhận sử dụng model Claude Opus 5.5 (ghi chi tiết tại `appendix/prompt_log_notes.toml`, hiển thị kèm ở `appendix/A_prompt_log.md`). Log giữ nguyên nhãn "không rõ model".
  - 4 lượt Claude Code không ghi model (#27, #43, #98, #99): bản ghi transcript của hệ thống không gắn nhãn model cho các lượt này; lý do và xác nhận model thực tế đã được em ghi chú trực tiếp tại `appendix/prompt_log_notes.toml` (khớp với các mục `#27`, `#43`, `#98`, `#99` trong `appendix/A_prompt_log.md`).
- Tổng 205 lượt theo dòng "Tổng" của `appendix/A_prompt_log.md` (claude.ai 128, Claude Code 77).
- Kênh: Claude Code (khảo sát SUT, chạy skill/script, sửa file, commit) và claude.ai (phiên thảo luận "Homework Testing Software": lập kế hoạch, soạn lệnh, review).
- Cách tạo prompt log: hook Stop (`tools/hooks/on_stop.py`) chép transcript vào `.transcripts/` (không nộp) và chạy `tools/extract_prompt_log.py` (chép nguyên văn, lọc khối hệ thống, giờ Asia/Saigon, model từng lượt); phiên claude.ai đọc từ bản xuất dữ liệu.
- **Mốc chốt log claude.ai:** Dữ liệu hội thoại `claude.ai` trong `appendix/A_prompt_log.md` được tính đến lần xuất dữ liệu cuối cùng với lượt cuối của `p2` tại mốc **23:06:45 ngày 30/11/2026**; các lượt trao đổi phát sinh sau thời điểm này (phục vụ bước đóng gói và nộp bài) không nằm trong tệp log trích xuất.

### 2. Giai đoạn nào của bài tập có dùng AI:

- [x] **Brainstorm** (phương án workflow, tham số kịch bản, mức Soak, Stress mở rộng – quyết định ở `HW05/CLAUDE.md` §5)
- [x] **Outline** (`report_plan.md`, dàn ý report, khung AI-02/03/05, khung bảng Task 2/Task 3)
- [x] **Viết nháp** (📝 AI nháp – SV duyệt: report §1.1 cột Lý do, §2.1 Giới hạn, §7, §8)
- [x] **Phản hồi** (đối chiếu dữ kiện review SV: `design/review_check.md`; nhận định trên task2/task3/BUG theo lệnh)
- [x] **Sửa chữa** (sửa perf_plan/.jmx theo review SV, vá skill sau 3 lượt E2E)
- [x] **Code** (Agent Skill `jmeter-perf-testing`: gen_csv, gen_jmx, check_plan, run_scenario, jtl_stats, freeze, render_md, check_refs; `tools/forms_hw05.py`)
- [x] **Phân tích dữ liệu** (stats_truth từ jtl, cửa sổ thời gian, CPU/RAM từ monitor.csv; bước 7 phân tích, bước 8 đề xuất tối ưu)
- [x] **Thiết kế đồ hoạ** (lưu đồ Mermaid Task 3 vẽ theo bảng 2.1 em viết, `5b3fd36`)
- [x] **Khác:** chạy `gh issue create --body-file` cho #317, #318 từ file em viết.

### 3. Prompt / nhiệm vụ chính cho AI:

- **Lượt #5, #9, #15 (23/11/2026, Claude Code):** khảo sát SUT, lập report_plan, tạo Agent Skill `jmeter-perf-testing` v1 (`46d12b3`, `bb89545`, `e07df0b`).
- **Lượt #17, #19, #30 (23–29/11/2026, Claude Code):** skill bước 1–5: workflow C + CSV, tham số kịch bản, sinh .jmx, smoke, sửa theo review em (`88c7cf9`, `fa7cee5`, `25c7029`, `4bca95c`).
- **Lượt #100 (30/11/2026, Claude Code):** skill bước 7–8: phân tích jtl, đề xuất ngưỡng và tối ưu (`5c55523`, `d365afb`).
- **Lượt #142, #144, #147, #154 (30/11/2026, Claude Code):** chạy thử E2E skill 3 lượt và vá (`1ac5eb3` → `69aeecb`).

### 4. Phần cụ thể AI đóng góp:

Theo nhóm artifact của AI-02 (mục 3.1, report §10):
- Harness HW05: cấu hình prompt log, khảo sát SUT, report_plan, dàn ý report, CLAUDE.md (5 commit)
- Agent Skill `jmeter-perf-testing` v1 + các bản vá harness/skill trong lúc làm Task 1 (13 commit)
- Task 1 – thiết kế: workflow + CSV (bước 1), tham số kịch bản (bước 2), sinh .jmx (bước 3) – bản đóng băng (3 commit)
- Task 1 – smoke, đối chiếu review SV, sửa test plan theo review (bước 4–5) (10 commit)
- Task 1 – hỗ trợ lượt chính thức: plan chính thức, html_full, plan Soak/Spike/Stress mở rộng, khung hardware.md (7 commit)
- Task 2 – AI phân tích jtl (bước 7), đề xuất tối ưu (bước 8) – bản đóng băng; khung bảng review (3 commit)
- Task 3 – khung bảng đề xuất CPT, vẽ Mermaid theo bảng 2.1 của SV (2 commit)
- Report: điền dữ kiện, chép nguyên văn phần SV (AI chép), AI nháp 📝 (§1.1, §2.1, §7, §8), điền link video (10 commit)
- Bug: khung BUG-104/105 (dữ kiện, ô trống), tạo issue #317/#318 từ file SV viết, ảnh trang Issues (3 commit)
- Agent Skill: chạy thử E2E 3 lượt, ghi điểm vướng, vá skill (E1–E17, N1–N5, F1–F4) (18 commit)
- Prompt log, trạng thái phiên (CLAUDE.md), biểu mẫu AI-02/03/05, README (20 commit)

**Phần AI KHÔNG đóng góp (em tự làm; liệt kê theo commit SV ở AI-02 mục 3.1):**
- Review test plan AI sinh: `design/review_sv.md` (`91051ae` → `e297c55`).
- Chạy 5 lượt chính thức bằng `run_scenario.ps1 -Official` (`1c2ead2`, `b287ae3`, `c32a12e`, `39ba054`, `68ed481`); bảng phần cứng `env/hardware.md` (`ca7ae63`); ảnh report view và ảnh JMeter + Task Manager (`ae48a97`, `ac122ec`).
- Task 2: tìm chỗ AI đọc sai, review ngưỡng, phân loại đề xuất tối ưu – `analysis/task2_review_sv.md` (`8709b47` → `22a5a7b`).
- Task 3: đề xuất CPT – `analysis/task3_cpt_sv.md` (`61bc777` → `04d42c3`).
- Nội dung BUG-104, BUG-105 (`8d37707` → `60ea56a`); §3.11 "Vì sao AI sai" (`f1dfb80`); AI Critique §9 (`5d45bd9`, `5610942`); nhận định trong §8 (`3ebd8b9`, `b2fe569`).
- Quay và thuyết minh 5 clip demo + video skill.
- Viết các phần nhận định ở §1–§3 và chỉnh sửa §3.9 trong báo cáo chính (`c5c2d00`, `5d5c988`).
- Viết ghi chú đối chiếu model/lượt prompt tại `appendix/prompt_log_notes.toml` (`bebd1ea`, `37068ed`), trực tiếp chấm toàn bộ verdict, lý do và kết luận chung trong `AI-02`, hoàn thiện `AI-03`, `AI-05` và bảng tự đánh giá (`c1e72c7`, `d3cc92b`).

**Danh mục AI không được làm (CLAUDE.md mục 3, HW05/CLAUDE.md mục 6):** không viết/nháp mô tả bug và nội dung issue; không viết AI Critique, "vì sao AI sai", phần SV của Task 2 (đọc sai ở đâu, khả thi hay bịa), verdict Audit; không chạy lượt chính thức thay em, không sinh/sửa jtl/HTML report, không đặt tên file theo ngày chưa chạy; không sửa `appendix/ai-outputs/` và prompt log.

### 5. Cách em rà soát / chỉnh sửa / xác minh đầu ra AI:

📝 AI nháp – SV duyệt (chỉ cơ chế có trong repo):
- Đóng băng output AI bước 1, 2, 3, 7, 8 vào `appendix/ai-outputs/` (sha256 trong `INDEX.md`) trước khi sửa.
- Số liệu đối chiếu `stats_truth` tính từ jtl gốc (`jtl_stats.py`), so với `html/statistics.json`; phát hiện lệch `statistic_window = 20000` → `html_full/`.
- Review test plan (`design/review_sv.md`), smoke + thử âm assertion trước lượt chính thức; Task 2 đối chiếu với `stats_truth`, `monitor.csv` và code SUT `file:dòng`.
- Chạy thử E2E skill 3 lượt, ghi điểm vướng (`notes/skill_e2e_issues*.md`).
- Kiểm soát ranh giới tự thực hiện: phát hiện và gỡ bỏ tệp cấu hình phần cứng `env/hardware.md` do AI tự sinh (`969e982` → `93d2135`), tự đo đạc thực tế trên máy cục bộ và điền vào khung bảng trống (`ca7ae63`).
- Duyệt và sửa trực tiếp các đoạn văn bản do AI nháp (`📝`) trong báo cáo chính: đối chiếu nguồn trích dẫn ở §2.1 (`789b959`), chỉnh sửa nhận định *"trần 1 nhân"* viết ngược với phát hiện `E3` trong bản nháp kết luận §8 (`fcaeebf` → `b2fe569`), và trực tiếp thẩm định, chấm verdict toàn bộ các biểu mẫu `AI-02`, `AI-03`, `AI-05`.

### 6. Trích dẫn tool AI sử dụng:

[1] Anthropic. (2026). *Claude Opus 5.5* [Large language model]. https://claude.ai

[2] Anthropic. (2026). *Claude Code* [Software]. https://claude.com/claude-code

## 3. Cam đoan Trung thực

*Bằng việc ký tên dưới đây, em cam đoan thông tin khai báo ở trên là chính xác và đầy đủ.* 

## Chữ ký

| Mục | Giá trị |
|---|---|
| Họ tên sinh viên (in hoa): | LÊ TẤN HIỆP |
| MSSV: | 23120255 |
| Lớp / Khoá: | Software Testing - 23_3 |
| Môn học: | CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên: | Thầy Lâm Quang Vũ, Thầy Trần Duy Hoàng, Cô Trần Thị Bích Hạnh, Thầy Trương Phước Lộc, Thầy Hồ Tuấn Thanh |
| Ngày: | 30/11/2026 |
| Chữ ký: | ![Chữ ký](signature.png) |

## Tham khảo

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.
- ISTQB Foundation Level Syllabus (latest version).
- Hardman, P. (2025). A Post-AI Learning Taxonomy.
- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

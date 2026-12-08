**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**
**CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**
**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

# Biểu mẫu Khai báo Sử dụng AI

*Đính kèm cho mọi bài tập có dùng AI ở bất kỳ mức nào.*

## 1. Thông tin Môn học & Sinh viên

| Mục | Giá trị |
|---|---|
| Môn học: | CSC13003 – Kiểm chứng Phần mềm |
| Mã bài tập: | HW06-AI |
| Tên bài tập: | API Testing on EShop |
| Cấp độ AI (1–5): | 4 |
| Ngày: | 08/12/2026 |
| Họ tên sinh viên: | Lê Tấn Hiệp |
| MSSV: | 23120255 |

## 2. Câu hỏi Khai báo

### 1. Công cụ AI đã dùng:

<!-- FORMS:tools:BEGIN -->
| Kênh | Model ghi trong log | Số lượt | Dải #n |
|---|---|---|---|
| Claude Code | Claude Opus 5.5 | 54 | #1, #3–#8, #10–#56 |
| Claude Code | Claude (không rõ model) | 2 | #2, #9 |
| claude.ai (phiên thảo luận) | Claude (không rõ model) | 103 | C1–C103 |
| **Tổng** | | **159** | |

Cách đánh số: `#n` là lượt Claude Code, `C<n>` là lượt của phiên thảo luận claude.ai; hai dãy đánh số riêng theo thời gian.
Lượt claude.ai lấy từ bản xuất dữ liệu tài khoản, 17:06 03/12/2026 đến 17:17 08/12/2026; bản xuất không ghi model. Số liệu theo `appendix/A_prompt_log.md`.
<!-- FORMS:tools:END -->

- Lượt không ghi model: lý do
  - 103 lượt `claude.ai` (`C1–C103`): dữ liệu trích xuất từ bản xuất tài khoản (Export data) của nền tảng web `claude.ai` không đính kèm trường metadata tên model; sinh viên xác nhận sử dụng **Claude Opus 5.5** cho toàn bộ phiên thảo luận này.
  - Lượt `#2` (`2026-12-03 17:25#2`): người dùng chủ động ngắt ngang tác vụ ngay sau khi gửi lệnh (`[Request interrupted by user]`) nên công cụ không ghi nhận phản hồi AI hay nhãn model.
  - Lượt `#9` (`2026-12-07 14:51`): thông báo tự động của hệ thống Claude Code (`<task-notification>` báo tiến trình nền của phiên cũ đã dừng), không phải câu trả lời từ mô hình AI.
- Công cụ AI khác (nếu có): Không.
- Log được hook của Claude Code trích tự động bằng `tools/extract_prompt_log.py`, chép nguyên văn, giờ Việt Nam.

### 2. Giai đoạn nào của bài tập có dùng AI:

- [x] **Brainstorm** (phiên claude.ai: đề xuất bộ API, kế hoạch – `report_plan.md`)
- [x] **Outline** (khung report, README, CI report, khung bug chỉ có dữ kiện)
- [x] **Viết nháp** (mô tả quy trình, môi trường, Postman features, pseudocode trong report)
- [x] **Phản hồi** (đối chiếu dữ kiện gap analysis em viết: `gap_review_ai.md`)
- [x] **Sửa chữa** (sửa skill, script, CI)
- [x] **Code** (Agent Skill, script, collection Postman, workflow CI)
- [x] **Phân tích dữ liệu** (gom TC Failed theo dấu hiệu từ report Newman)
- [ ] **Thiết kế đồ hoạ** (sơ đồ skill do em vẽ)
- [x] **Khác:** sinh 191 TC; tạo 16 issue từ file em viết; ghép dọc ảnh em chụp

### 3. Prompt / nhiệm vụ chính cho AI:

<!-- FORMS:prompts:BEGIN -->
- Viết Agent Skill theo thiết kế của em: #10
- Khảo sát đặc tả và sinh 191 TC cho 3 API: #11–#15
- Trả lời đã nghĩ / không nghĩ tới, đối chiếu gap analysis: #16–#21
- Chép TC, khoá Expected, render collection, chạy thử Newman: #22–#23
- Gom TC Failed, dựng khung bug, tạo issue từ file em viết: #23–#24, #32
- CI/CD, Excel, data-driven, khung report: #5, #27, #32–#33
<!-- FORMS:prompts:END -->

### 4. Phần cụ thể AI đóng góp:

<!-- FORMS:parts:BEGIN -->
- Harness: khung bài, cấu hình prompt log, report_plan, CLAUDE.md, khai Audit (9 commit)
- Agent Skill `api-spec-testgen`: viết theo thiết kế của em và các lần sửa (9 commit)
- Skill bước 0, 2, 3: khảo sát đặc tả, sinh TC miền, trạng thái, bảo mật, schema (3 API) (9 commit)
- Skill bước 4b: trả lời đã nghĩ / không nghĩ tới; đối chiếu dữ kiện gap analysis em viết (9 commit)
- Skill bước 5: ghi quyết định của em, chép audit và TC của em vào `tc.json`, khoá Expected, render collection (4 commit)
- Newman: lệnh chạy chính thức, gom TC Failed theo dấu hiệu (2 commit)
- Bug: khung dữ kiện (ô mô tả để trống), tạo 16 issue từ file em viết (5 commit)
- CI/CD: workflow, bộ TC đã biết lỗi, commit A, commit B, commit khôi phục (6 commit)
- Excel incremental, folder data-driven (3 commit)
- Report, README, CI report: khung, bảng số liệu, mô tả Postman features, pseudocode, kết quả E2E, link video (8 commit)
- Biểu mẫu AI-02, AI-03, AI-05; prompt log và khung ghi chú (6 commit)
<!-- FORMS:parts:END -->

**Phần em tự làm** (commit SV ở AI-02 mục 3.1):

- Thiết kế skill; duyệt giả định của 3 API.
- Chấm 191 TC do AI sinh; tự viết 20 TC; viết gap analysis.
- Chạy 3 lượt Newman chính thức và lượt data-driven; chụp ảnh.
- Chọn nhóm lỗi để lập bug; viết 16 bug và lý do không lập.
- Thiết kế và vẽ sơ đồ kiến trúc Agent Skill (`skill/design.png`), chạy thử nghiệm và quay video demo skill (`https://youtu.be/S0WWND6SJN8`), tự viết đánh giá AI Critique (§10) và chấm kiểm toán toàn bộ biểu mẫu `AI-02`, `AI-03`, `AI-05`.

### 5. Cách em rà soát / chỉnh sửa / xác minh đầu ra AI:

- **Đối chiếu đặc tả và chốt giả định trước khi sinh test (Bước 1):** Rà soát toàn bộ biến đầu vào, trạng thái và các giả định `A-xx` đối với những điểm đặc tả im lặng hoặc mâu thuẫn (`M1–M8`); trực tiếp chỉnh sửa căn cứ theo chuẩn HTTP RFC 9110 (`A-06`, `A-07`, `A-09` của Profile và `A-07` của Coupon) trước khi cho phép AI sinh test case.
- **Đóng băng đầu ra và kiểm toán độc lập từng test case (Bước 4):** Sử dụng cơ chế đóng băng (`appendix/ai-outputs/`) trước khi chỉnh sửa; trực tiếp chấm từng test case trong 191 TC AI sinh (`165 VALID`, `21 INCOMPLETE`, `5 INVALID`), sửa chữa các assertion còn thiếu hoặc loại bỏ ca trùng lặp, đồng thời tự viết 20 test case mở rộng (`extend_sv.md`) và biên soạn báo cáo phân tích khoảng trống (`gap_analysis_sv.md`) mà không nhận gợi ý trước từ AI.
- **Thực thi thực tế và thẩm định lỗi (Bước 6–7):** Tự chạy các lượt Newman chính thức và lượt data-driven trên backend cục bộ (`localhost:3000`), tự chụp toàn bộ ảnh bằng chứng (đã kiểm duyệt loại bỏ token JWT và thông tin nhạy cảm), phân loại các nhóm lỗi thất bại (`fail_groups.md`) để tách biệt lỗi trái đặc tả với lỗi lệch giả định, và tự viết nội dung 16 báo cáo lỗi (`BUG-*.md`) trước khi đẩy lên GitHub Issues (`#319–#334`).
- **Kiểm tra chéo tài liệu và tự động hóa:** Dùng script tất định (`check_api_tc.py`, `forms_hw06.py`, `extract_prompt_log.py`) để kiểm tra tính nhất quán số liệu, đối chiếu lịch sử commit trong `AI-02` (70 commit AI, 21 commit SV) và rà soát lại toàn bộ các đoạn văn bản do AI nháp trước khi đưa vào báo cáo.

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
| Ngày: | 08/12/2026 |
| Chữ ký: | ![Chữ ký](signature.png) |

## Tham khảo

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.
- ISTQB Foundation Level Syllabus (latest version).
- Hardman, P. (2025). A Post-AI Learning Taxonomy.
- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

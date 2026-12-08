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
| Ngày: | [...] |
| Họ tên sinh viên: | Lê Tấn Hiệp |
| MSSV: | 23120255 |

## 2. Câu hỏi Khai báo

### 1. Công cụ AI đã dùng:

<!-- FORMS:tools:BEGIN -->
| Kênh | Model ghi trong log | Số lượt | Dải #n |
|---|---|---|---|
| Claude Code | Claude Opus 5.5 | 47 | #1, #3–#8, #10–#49 |
| Claude Code | Claude (không rõ model) | 2 | #2, #9 |
| claude.ai (phiên thảo luận) | Claude (không rõ model) | 78 | C1–C78 |
| **Tổng** | | **127** | |

Cách đánh số: `#n` là lượt Claude Code, `C<n>` là lượt của phiên thảo luận claude.ai; hai dãy đánh số riêng theo thời gian.
Lượt claude.ai lấy từ bản xuất dữ liệu tài khoản, 17:06 03/12/2026 đến 14:12 08/12/2026; bản xuất không ghi model. Số liệu theo `appendix/A_prompt_log.md`.
<!-- FORMS:tools:END -->

- Lượt không ghi model: lý do `<SV viết>`
- Công cụ AI khác (nếu có): `<SV viết>`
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
- `<SV bổ sung nếu thiếu>`

### 5. Cách em rà soát / chỉnh sửa / xác minh đầu ra AI:

`<SV viết>`

### 6. Trích dẫn tool AI sử dụng:

[1] Anthropic. (2026). *Claude Opus 5.5* [Large language model]. https://claude.ai

[2] Anthropic. (2026). *Claude Code* [Software]. https://claude.com/claude-code

## 3. Cam đoan Trung thực

*Bằng việc ký tên dưới đây, em cam đoan thông tin khai báo ở trên là chính xác và đầy đủ.* [...]

## Chữ ký

| Mục | Giá trị |
|---|---|
| Họ tên sinh viên (in hoa): | LÊ TẤN HIỆP |
| MSSV: | 23120255 |
| Lớp / Khoá: | Software Testing - 23_3 |
| Môn học: | CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên: | Thầy Lâm Quang Vũ, Thầy Trần Duy Hoàng, Cô Trần Thị Bích Hạnh, Thầy Trương Phước Lộc, Thầy Hồ Tuấn Thanh |
| Ngày: | [...] |
| Chữ ký: | [...] |

## Tham khảo

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.
- ISTQB Foundation Level Syllabus (latest version).
- Hardman, P. (2025). A Post-AI Learning Taxonomy.
- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

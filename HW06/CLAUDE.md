# HW06/CLAUDE.md — API Testing on EShop (đang làm)

Phần chung (vai trò, khối báo cáo, giới hạn AI, prompt log, git, zip, SUT) ở `CLAUDE.md` gốc. File này chỉ giữ phần riêng HW06.
Chi tiết kế hoạch, danh sách nộp (§4), mâu thuẫn trong đề (§6 M1–M8), lịch, mục khai Audit: `HW06/report_plan.md` (không nộp).

## 1. Đề, slide, rubric

- Đề: `context/HW06_assignment.md` (PDF gốc ngoài repo: `../HW06/2026.HW06.API Testing_En.pdf`).
- Ghi chú slide: `context/HW06_slide_notes.md` (artifact AI do phiên thảo luận tóm tắt — khai Audit; trích dẫn ghi tên slide gốc).
- Cá nhân, cấp độ AI 4. Bloom-AI: G9.2 · G9.3 · G9.4 · G9.5.
- **Hạn thật (Moodle): 09:00 thứ Tư 09/12/2026.** Nộp bản an toàn tối 08/12.
- Rubric: API 1 = 30 · API 2 = 30 · API 3 = 30 · Agent Skill = 10. Thiếu tài liệu bắt buộc nào → cả bài 0 điểm (§17).
- Tên zip: `23120255_HW06_AI_API_<XXX>.zip` (XXX = tổng tự chấm, 3 chữ số).
- Câu tuyên bố nguyên văn: *"I use AI tools for the following tasks,"*
- Form: AI-02 Audit, AI-03 Disclosure, AI-05 Privacy (làm cuối) → `HW06/ai-forms/`. Mẫu định dạng lấy từ HW05, không chép số liệu.

## 2. Phạm vi: 3 API (D1)

| API | Endpoint | Căn cứ | Thư mục |
|---|---|---|---|
| A – Update profile | `PUT /api/users/me` | FR-04, SEC-06 | `api1-profile/` |
| B – Apply coupon | `POST /api/apply-coupon` | FR-09 | `api2-coupon/` |
| C – Admin order status | `PUT /api/admin/orders/:id/status` | FR-18 + FR-10 | `api3-order-status/` |

Mỗi API 5 bước, **mỗi bước 1 commit**:

1. **Generate** (G9.2): dẫn AI từng bước, ≥ 35 TC/API. Phủ phân hoạch miền mọi tham số · chuyển trạng thái · bảo mật SEC-01..07 · schema response.
2. **Audit** (G9.3): VALID / INVALID / INCOMPLETE + lý do; sửa TC sai/thiếu. Output AI đóng băng ở `appendix/ai-outputs/` **trước** khi sửa.
3. **Extend** 🔒: ≥ 5 TC SV tự viết/API (ưu tiên bảo mật + chuyển trạng thái) + giải thích vì sao AI sót. SV tự tìm, hỏi AI sau.
4. **Execute**: Postman + Newman; mọi request có header `X-Student-Id: 23120255` (pre-request script cấp collection); report HTML ở `newman/`.
5. **Bugs** 🔒: SV viết; issue tại `tkob-team/eshop-sut`, tài khoản ThachHaoo.

File mỗi API: `tc.json`, `audit.md`, `extend_sv.md`, `gap_analysis_sv.md`.

## 3. Test basis (ngoại lệ so với CLAUDE.md gốc §1)

- Dùng **cả** `../eshop-sut/api_specification.md` và `../eshop-sut/README.md` (SEC-01..07 ở README §9, FR-xx ở README). Mâu thuẫn → README thắng + ghi giả định (vd M3: FR-10 thắng api_spec §4.6).
- Spec gần như không mô tả response (M2) → SV chốt giả định schema trước khi chạy: `spec/schema_assumptions.md` hoặc `spec/openapi.yaml`.

## 4. Quyết định đã chốt (nguồn: report_plan §7)

| Mã | Quyết định | Ngày |
|---|---|---|
| D1 | 3 API như §2 trên; đã báo nhóm. Đổi A từ `POST /api/login` sang `PUT /api/users/me` ngày 03/12 để giảm trùng với bạn cùng nhóm (trùng 1/3, hợp lệ). Login vẫn dùng ở folder `00-setup` để lấy token | 03/12 |
| D2 | CI hướng (a): commit A chạy bộ ổn định (TC đã biết lỗi gắn cờ `SKIP_KNOWN_BUGS`, kèm link issue) → pass hết; commit B bật lại 1 TC có bug → 1 fail. Report ghi "pass hết trừ N TC đã biết lỗi" | 03/12 |
| D3 | Postman + Newman + `newman-reporter-htmlextra`; schema bằng `pm.response.to.have.jsonSchema`. Schemathesis chỉ làm thêm nếu còn thời gian | 03/12 |
| D4 | Agent Skill tự xây (không cài nguyên skill công khai); đoạn mượn ghi nguồn + giấy phép. SV phác thiết kế + sơ đồ trước, Claude Code viết skill theo thiết kế đó | 03/12 |
| D5 | **Hộp đen**: sinh/thiết kế test chỉ dựa vào `api_specification.md` + `README.md`; **không đọc logic route trong `server.js`**. Chỉ đọc setup/seed (`setup_guide.md`, `database.js` phần seed) để dựng môi trường | 03/12 |
| D6 | Thứ tự: khung + môi trường → SV phác skill → skill v1 → chạy thử trên Profile (= Generate API 1) → sửa skill → Coupon, Admin status | 03/12 |
| L | Prompt log HW06 lấy lượt từ **2026-12-03 17:00**; notes/extra ở `HW06/appendix/` | 03/12 |

## 5. Môi trường

- SUT: `../eshop-sut` @ `de0f48f`, backend `http://localhost:3000` (`cd backend; node server.js`). Mỗi lần khởi động: xoá + seed lại CSDL; giỏ trong RAM.
- Tài khoản: user `test@eshop.com` / `Test1234!`, admin `admin@eshop.com` / `Admin123!` (setup_guide ghi `admin123` — sai so với seed).
- Login sai mật khẩu làm tăng bộ đếm khoá (HW05: sai 2 lần → khoá 180 s, đang khoá thì mật khẩu đúng cũng 403) → TC lockout cần reset (chờ hoặc restart backend) trong precondition/cleanup.
- Node v24.15.0, npm 11.12.1. Newman **6.2.3**, newman-reporter-htmlextra **1.23.1** (`HW06/package.json`, devDependencies ghim version). Chạy: `npx newman run …` trong `HW06/`.
- Excel incremental bản mới nhất: `HW03/excel/23120255_HW03_Checklist.xlsx` (sheet Test Cases / Checklist / Test Summary Report). HW04, HW05 không có Excel.

## 6. Giới hạn riêng HW06 (bổ sung mục 3 của `CLAUDE.md` gốc)

- Không đọc logic route `server.js` khi sinh/audit test (D5). Cần biết hành vi thật → gọi API (hộp đen), không đọc code.
- 🔒 SV làm: Extend (≥ 5 TC/API), gap analysis "vì sao AI sót", bug + issue, AI Critique (200–300 từ), sơ đồ bộ sinh test `skill/design.png`, ảnh console `X-Student-Id`.
- AI không chạy lượt Newman chính thức thay SV khi chưa có lệnh; report HTML không sửa tay.
- Output AI của bước Generate đóng băng ở `appendix/ai-outputs/` trước khi audit; không sửa file trong đó.

## 7. Mẫu commit

`HW06: <API> bước <k> – <mô tả>` — vd `HW06: Profile bước 1 – generate 38 TC`, `HW06: Coupon bước 2 – audit`.
Việc chung: `HW06: <mô tả>` (vd `HW06: khung bài, cập nhật harness, môi trường Newman`).

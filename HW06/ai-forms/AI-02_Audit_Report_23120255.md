**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**
**CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**
**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

# AI Audit Report — Mẫu 5 mục cho mỗi Artifact

*Phụ lục bắt buộc đính kèm cho mọi bài tập có dùng AI (HW#01–HW#06, Seminar).*

## 1. Thông tin Sinh viên

| Mục | Giá trị |
|---|---|
| Họ tên sinh viên (in hoa): | LÊ TẤN HIỆP |
| MSSV: | 23120255 |
| Lớp / Khoá: | Software Testing - 23_3 |
| Mã bài tập: | HW06-AI – API Testing on EShop |
| Ngày làm bài: | 03/12/2026 – [...] |
| Công cụ AI đã dùng: | Claude (Anthropic) qua Claude Code và claude.ai; model và số lượt ở AI-03 mục 1 |
| Có sử dụng AI: | [x] Có [ ] Không |

## 2. Cách ghi

- Mỗi commit HW06 là một artifact, đủ 5 mục: (1) prompt, công cụ, thời gian; (2) output AI; (3) verdict; (4) lý do; (5) bản sửa. Công cụ là Claude Code.
- Em chấm (3) và (4): VALID / INVALID / INCOMPLETE. Commit do em làm ghi "— (SV làm…)" và không tính tỉ lệ.
- 191 TC do AI sinh được em chấm riêng từng TC, kèm lý do, trong `api1-profile/audit.md`, `api2-coupon/audit.md`, `api3-order-status/audit.md`.
- Prompt và output nguyên văn: `appendix/A_prompt_log.md`. Bản đóng băng trước khi sửa: `appendix/ai-outputs/`.
- Bảng sinh bằng `tools/forms_hw06.py`; ô em đã điền được giữ khi sinh lại.

## 3. Bảng Audit

### 3.1 Theo commit

<!-- FORMS:audit:BEGIN -->
| # | Thời điểm | Commit | Artifact (message) | (1) Prompt tóm tắt · #n | (2) Output (bản đóng băng hoặc file) | (3) Verdict | (4) Lý do | (5) Bản sửa sau đó ([SV] em sửa, [AI] AI sửa) |
|---|---|---|---|---|---|---|---|---|
| 1 | 03/12/2026 17:35 | `c1ea116` | HW06: khung bài, cập nhật harness, môi trường Newman | Dựng khung HW06, chuyển hook prompt log, cài Newman, kiểm SUT · #3 | `.claude/settings.json`, `CLAUDE.md`, `HARNESS_SETUP.md` … (+10) | `<SV chấm>` | `<SV viết>` | [AI] `66e612c` HW06: đổi API A sang PUT /api/users/me (D1) – report_plan, CLAUDE.md; [AI] `ce3eaf3` HW06: CI đặt TZ Asia/Ho_Chi_Minh, khai Audit ed4e46b, thêm M8 (shipping → canceled); [AI] `cf8d48e` HW06: lệnh npm chạy Newman chính thức cho 3 API |
| 2 | 03/12/2026 17:37 | `14b7c6d` | HW06: ghi quyết định D7, khai Audit bước 0 | Ghi quyết định D7, khai Audit bước 0 · #4 | `HW06/report_plan.md` | `<SV chấm>` | `<SV viết>` | không có |
| 3 | 03/12/2026 17:39 | `11de99a` | HW06: khung Postman (X-Student-Id, env, setup) + CI Newman | Dựng khung collection (X-Student-Id), environment, workflow CI · #5 | `.github/workflows/hw06-newman.yml`, `HW06/postman/HW06_API.postman_collection.json`, `HW06/postman/env.ci.json` … (+1) | `<SV chấm>` | `<SV viết>` | [AI] `d3190b5` HW06: CI dùng SHA đầy đủ của SUT; [AI] `ce3eaf3` HW06: CI đặt TZ Asia/Ho_Chi_Minh, khai Audit ed4e46b, thêm M8 (shipping → canceled); [AI] `cf8781b` HW06: 3 API bước 5 – khoá Expected, render Postman collection; … (+6) |
| 4 | 03/12/2026 17:43 | `d3190b5` | HW06: CI dùng SHA đầy đủ của SUT | Sửa bước checkout SUT của CI (dùng SHA đầy đủ) · #6 | `.github/workflows/hw06-newman.yml` | `<SV chấm>` | `<SV viết>` | [AI] `ce3eaf3` HW06: CI đặt TZ Asia/Ho_Chi_Minh, khai Audit ed4e46b, thêm M8 (shipping → canceled); [AI] `6b09901` HW06: CI commit A – bộ ổn định (bỏ qua TC đã biết lỗi) |
| 5 | 03/12/2026 17:48 | `09a8a96` | HW06: đổi API A sang PUT /api/users/me (D1) | Đổi thư mục API 1 từ login sang profile theo quyết định D1 · #7 | `HW06/api1-profile/.gitkeep` | `<SV chấm>` | `<SV viết>` | [AI] `67ed8a3` HW06: Profile bước 0 – khảo sát đặc tả, biến/trạng thái/giả định |
| 6 | 03/12/2026 17:48 | `66e612c` | HW06: đổi API A sang PUT /api/users/me (D1) – report_plan, CLAUDE.md | Sửa report_plan, CLAUDE.md theo D1 (có phần ngoài lệnh) · #7 | `HW06/CLAUDE.md`, `HW06/report_plan.md` | `<SV chấm>` | `<SV viết>` | [AI] `ce3eaf3` HW06: CI đặt TZ Asia/Ho_Chi_Minh, khai Audit ed4e46b, thêm M8 (shipping → canceled) |
| 7 | 03/12/2026 17:51 | `ec5d86b` | HW06: khai Audit, cập nhật prompt log | Khai Audit phần sửa ngoài lệnh · #8 | `HW06/report_plan.md` | `<SV chấm>` | `<SV viết>` | không có |
| 8 | 07/12/2026 15:10 | `a6ddd2c` | HW06: Agent Skill v1 api-spec-testgen (thiết kế SV, AI viết) | Viết skill v1 theo sơ đồ và yêu cầu của em · #10 | `.claude/skills/api-spec-testgen/SKILL.md`, `.claude/skills/api-spec-testgen/references/assumptions_template.md`, `.claude/skills/api-spec-testgen/references/checklist_7_attributes.md` … (+10) | `<SV chấm>` | `<SV viết>` | [AI] `67ed8a3` HW06: Profile bước 0 – khảo sát đặc tả, biến/trạng thái/giả định; [AI] `b9d1ebb` HW06: skill api-spec-testgen – check bỏ qua chú thích HTML khi đếm ô SV chưa duyệt; [AI] `db4d43e` HW06: Coupon bước 0 – khảo sát đặc tả, biến/trạng thái/giả định; … (+7) |
| 9 | 07/12/2026 15:12 | `ffadb99` | HW06: ảnh console X-Student-Id (SV chụp), bỏ qua thư mục Postman desktop | Bỏ qua thư mục Postman desktop trong .gitignore; commit ảnh console em chụp · #11 | `.gitignore`, `HW06/evidence/console_x_student_id.png` | `<SV chấm>` | `<SV viết>` | không có |
| 10 | 07/12/2026 15:14 | `67ed8a3` | HW06: Profile bước 0 – khảo sát đặc tả, biến/trạng thái/giả định | Profile bước 0: khảo sát đặc tả · #11 | `ai-outputs/api1-profile_step0_20261207-151435_assumptions.md` | `<SV chấm>` | `<SV viết>` | [SV] `e6ab0d9` HW06: Profile bước 1 – SV duyệt giả định; [AI] `97ba23f` HW06: ghi quyết định của SV sau bước 4 (A-xx mới 3 API), khai Audit gap_ai_answers |
| 11 | 07/12/2026 15:28 | `e6ab0d9` | HW06: Profile bước 1 – SV duyệt giả định | Duyệt giả định Profile | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 12 | 07/12/2026 15:28 | `b9d1ebb` | HW06: skill api-spec-testgen – check bỏ qua chú thích HTML khi đếm ô SV chưa duyệt | Sửa check đếm nhầm ô chưa duyệt trong chú thích HTML (ngoài lệnh) · #12 | `.claude/skills/api-spec-testgen/scripts/check_api_tc.py` | `<SV chấm>` | `<SV viết>` | không có |
| 13 | 07/12/2026 15:29 | `94ec57e` | HW06: Profile bước 2 – sinh 38 TC (31 miền, 7 trạng thái) | Profile bước 2: sinh 38 TC miền và trạng thái · #12 | `ai-outputs/api1-profile_step2_20261207-152903_tc.json` | `<SV chấm>` | `<SV viết>` | [AI] `ca443f5` HW06: Profile bước 3 – thêm 19 TC (11 bảo mật, 8 schema), khung audit và extend cho SV; [AI] `312484d` HW06: tc.json theo audit + TC SV (AI chép); [AI] `6b09901` HW06: CI commit A – bộ ổn định (bỏ qua TC đã biết lỗi); … (+1) |
| 14 | 07/12/2026 15:31 | `56c260d` | HW06: khai Audit sửa skill b9d1ebb, cập nhật prompt log | Khai Audit lần sửa skill b9d1ebb · #13 | `HW06/report_plan.md` | `<SV chấm>` | `<SV viết>` | không có |
| 15 | 07/12/2026 15:32 | `ca443f5` | HW06: Profile bước 3 – thêm 19 TC (11 bảo mật, 8 schema), khung audit và extend cho SV | Profile bước 3: sinh 19 TC bảo mật và schema, dựng khung audit/extend · #13 | `ai-outputs/api1-profile_step3_20261207-153147_tc.json` | `<SV chấm>` | `<SV viết>` | [SV] `59a6d5d` HW06: api1-profile bước 4 – SV audit + TC bổ sung; [SV] `5f12875` HW06: SV sửa TC bổ sung 3 API (thay TC trùng); [SV] `2bf9209` HW06: Profile, Admin status – SV sửa Expected/tiêu đề TC bổ sung, thêm FR-19 vào api.toml; … (+4) |
| 16 | 07/12/2026 15:33 | `db4d43e` | HW06: Coupon bước 0 – khảo sát đặc tả, biến/trạng thái/giả định | Coupon bước 0: khảo sát đặc tả · #13 | `ai-outputs/api2-coupon_step0_20261207-153317_assumptions.md` | `<SV chấm>` | `<SV viết>` | [SV] `0e60769` HW06: Coupon bước 1 – SV duyệt giả định; [SV] `4bc0934` HW06: Coupon – SV thêm TC bổ sung SV-07; [AI] `97ba23f` HW06: ghi quyết định của SV sau bước 4 (A-xx mới 3 API), khai Audit gap_ai_answers |
| 17 | 07/12/2026 15:44 | `0e60769` | HW06: Coupon bước 1 – SV duyệt giả định | Duyệt giả định Coupon | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 18 | 07/12/2026 15:46 | `ed4e46b` | HW06: skill api-spec-testgen – biến ngày tương đối {{$day±N}} cho TC biên hạn dùng | Thêm biến ngày tương đối cho TC biên hạn dùng (ngoài lệnh) · #14 | `.claude/skills/api-spec-testgen/SKILL.md`, `.claude/skills/api-spec-testgen/scripts/render_postman.py` | `<SV chấm>` | `<SV viết>` | [AI] `6b29f7e` HW06: skill api-spec-testgen – kiểm header không được có, tìm phần tử danh sách theo id; [AI] `6b09901` HW06: CI commit A – bộ ổn định (bỏ qua TC đã biết lỗi) |
| 19 | 07/12/2026 15:46 | `14f7cb7` | HW06: Coupon bước 2 – sinh 44 TC (34 miền, 10 trạng thái) | Coupon bước 2: sinh 44 TC miền và trạng thái · #14 | `ai-outputs/api2-coupon_step2_20261207-154619_tc.json` | `<SV chấm>` | `<SV viết>` | [AI] `2f59041` HW06: Coupon bước 3 – thêm 21 TC (11 bảo mật, 10 schema), khung audit và extend cho SV; [AI] `312484d` HW06: tc.json theo audit + TC SV (AI chép); [AI] `c54089d` HW06: Coupon, Admin status bước 5 – sửa tiêu đề CPN-SV-08, ORD-SV-03 (rebase, không đổi oracle); … (+2) |
| 20 | 07/12/2026 15:47 | `2f59041` | HW06: Coupon bước 3 – thêm 21 TC (11 bảo mật, 10 schema), khung audit và extend cho SV | Coupon bước 3: sinh 21 TC bảo mật và schema, dựng khung audit/extend · #14 | `ai-outputs/api2-coupon_step3_20261207-154717_tc.json` | `<SV chấm>` | `<SV viết>` | [SV] `4262474` HW06: api2-coupon bước 4 – SV audit + TC bổ sung; [SV] `5f12875` HW06: SV sửa TC bổ sung 3 API (thay TC trùng); [SV] `4bc0934` HW06: Coupon – SV thêm TC bổ sung SV-07; … (+5) |
| 21 | 07/12/2026 15:47 | `93270c9` | HW06: Admin status bước 0 – khảo sát đặc tả, biến/trạng thái/giả định | Admin status bước 0: khảo sát đặc tả · #14 | `ai-outputs/api3-order-status_step0_20261207-154718_assumptions.md` | `<SV chấm>` | `<SV viết>` | [SV] `0db6832` HW06: Admin status bước 1 – SV duyệt giả định; [SV] `2bf9209` HW06: Profile, Admin status – SV sửa Expected/tiêu đề TC bổ sung, thêm FR-19 vào api.toml; [AI] `97ba23f` HW06: ghi quyết định của SV sau bước 4 (A-xx mới 3 API), khai Audit gap_ai_answers |
| 22 | 07/12/2026 15:53 | `0db6832` | HW06: Admin status bước 1 – SV duyệt giả định | Duyệt giả định Admin status | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 23 | 07/12/2026 15:55 | `ce3eaf3` | HW06: CI đặt TZ Asia/Ho_Chi_Minh, khai Audit ed4e46b, thêm M8 (shipping → canceled) | Đặt múi giờ cho CI; ghi mâu thuẫn M8 vào report_plan · #15 | `.github/workflows/hw06-newman.yml`, `HW06/CLAUDE.md`, `HW06/report_plan.md` | `<SV chấm>` | `<SV viết>` | [AI] `6b09901` HW06: CI commit A – bộ ổn định (bỏ qua TC đã biết lỗi) |
| 24 | 07/12/2026 15:55 | `fde06ea` | HW06: Admin status bước 2 – sinh 46 TC (21 miền, 25 trạng thái) | Admin status bước 2: sinh 46 TC miền và trạng thái · #15 | `ai-outputs/api3-order-status_step2_20261207-155531_tc.json` | `<SV chấm>` | `<SV viết>` | [AI] `aaa0fdd` HW06: Admin status bước 3 – thêm 23 TC (13 bảo mật, 10 schema), khung audit và extend cho SV; [AI] `312484d` HW06: tc.json theo audit + TC SV (AI chép); [AI] `c54089d` HW06: Coupon, Admin status bước 5 – sửa tiêu đề CPN-SV-08, ORD-SV-03 (rebase, không đổi oracle); … (+4) |
| 25 | 07/12/2026 15:55 | `aaa0fdd` | HW06: Admin status bước 3 – thêm 23 TC (13 bảo mật, 10 schema), khung audit và extend cho SV | Admin status bước 3: sinh 23 TC bảo mật và schema, dựng khung audit/extend · #15 | `ai-outputs/api3-order-status_step3_20261207-155531_tc.json` | `<SV chấm>` | `<SV viết>` | [SV] `431e363` HW06: Admin status bước 4 – SV audit + TC bổ sung; [SV] `5f12875` HW06: SV sửa TC bổ sung 3 API (thay TC trùng); [SV] `2bf9209` HW06: Profile, Admin status – SV sửa Expected/tiêu đề TC bổ sung, thêm FR-19 vào api.toml; … (+7) |
| 26 | 07/12/2026 16:25 | `431e363` | HW06: Admin status bước 4 – SV audit + TC bổ sung | Audit và tự viết TC – Admin status | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 27 | 07/12/2026 16:25 | `1b957a2` | HW06: Admin status bước 4b – AI trả lời đã nghĩ / không nghĩ tới 5 TC của SV | Admin status 4b: trả lời cho 5 TC của em · #16 | `ai-outputs/api3-order-status_step4b_20261207-162540_gap_ai_answers.md` | `<SV chấm>` | `<SV viết>` | [AI] `750768f` HW06: api3-order-status bước 4b lần 2 – AI trả lời theo 6 TC SV đã sửa; [AI] `3425053` HW06: api3-order-status bước 4b lần 2 – sửa dòng ORD-SV-04 bị vỡ bảng |
| 28 | 07/12/2026 16:42 | `59a6d5d` | HW06: api1-profile bước 4 – SV audit + TC bổ sung | Audit và tự viết TC – Profile | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 29 | 07/12/2026 16:42 | `e26bc98` | HW06: api1-profile bước 4b – AI trả lời đã nghĩ / không nghĩ tới 5 TC của SV | Profile 4b: trả lời cho 5 TC của em · #17 | `ai-outputs/api1-profile_step4b_20261207-164233_gap_ai_answers.md` | `<SV chấm>` | `<SV viết>` | [AI] `19ec5ce` HW06: api1-profile bước 4b lần 2 – AI trả lời theo 6 TC SV đã sửa |
| 30 | 07/12/2026 16:52 | `4262474` | HW06: api2-coupon bước 4 – SV audit + TC bổ sung | Audit và tự viết TC – Coupon | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 31 | 07/12/2026 16:52 | `89e179d` | HW06: api2-coupon bước 4b – AI trả lời đã nghĩ / không nghĩ tới 5 TC của SV | Coupon 4b: trả lời cho 5 TC của em · #18 | `ai-outputs/api2-coupon_step4b_20261207-165225_gap_ai_answers.md` | `<SV chấm>` | `<SV viết>` | [AI] `52bc761` HW06: api2-coupon bước 4b lần 2 – AI trả lời theo 6 TC SV đã sửa; [AI] `7de8e05` HW06: api2-coupon bước 4b lần 3 – AI trả lời thêm SV-07, SV-08 |
| 32 | 07/12/2026 17:06 | `5f12875` | HW06: SV sửa TC bổ sung 3 API (thay TC trùng) | Sửa TC tự viết của 3 API | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 33 | 07/12/2026 17:07 | `19ec5ce` | HW06: api1-profile bước 4b lần 2 – AI trả lời theo 6 TC SV đã sửa | Profile 4b lần 2, theo TC em đã sửa · #19 | `ai-outputs/api1-profile_step4b_20261207-170716_gap_ai_answers.md` | `<SV chấm>` | `<SV viết>` | không có |
| 34 | 07/12/2026 17:07 | `52bc761` | HW06: api2-coupon bước 4b lần 2 – AI trả lời theo 6 TC SV đã sửa | Coupon 4b lần 2, theo TC em đã sửa · #19 | `ai-outputs/api2-coupon_step4b_20261207-170717_gap_ai_answers.md` | `<SV chấm>` | `<SV viết>` | [AI] `7de8e05` HW06: api2-coupon bước 4b lần 3 – AI trả lời thêm SV-07, SV-08 |
| 35 | 07/12/2026 17:07 | `750768f` | HW06: api3-order-status bước 4b lần 2 – AI trả lời theo 6 TC SV đã sửa | Admin status 4b lần 2, theo TC em đã sửa · #19 | `ai-outputs/api3-order-status_step4b_20261207-170717_gap_ai_answers.md` | `<SV chấm>` | `<SV viết>` | [AI] `3425053` HW06: api3-order-status bước 4b lần 2 – sửa dòng ORD-SV-04 bị vỡ bảng |
| 36 | 07/12/2026 17:07 | `3425053` | HW06: api3-order-status bước 4b lần 2 – sửa dòng ORD-SV-04 bị vỡ bảng | Sửa dòng ORD-SV-04 bị vỡ bảng trong bản 4b lần 2 · #19 | `ai-outputs/api3-order-status_step4b_20261207-170737_gap_ai_answers.md` | `<SV chấm>` | `<SV viết>` | không có |
| 37 | 07/12/2026 17:18 | `4bc0934` | HW06: Coupon – SV thêm TC bổ sung SV-07 | Thêm TC tự viết cho Coupon | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 38 | 07/12/2026 17:18 | `2bf9209` | HW06: Profile, Admin status – SV sửa Expected/tiêu đề TC bổ sung, thêm FR-19 vào api.toml | Sửa TC tự viết, phạm vi FR của Admin status | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 39 | 07/12/2026 17:18 | `7de8e05` | HW06: api2-coupon bước 4b lần 3 – AI trả lời thêm SV-07, SV-08 | Coupon 4b lần 3: thêm SV-07, SV-08 · #20 | `ai-outputs/api2-coupon_step4b_20261207-171828_gap_ai_answers.md` | `<SV chấm>` | `<SV viết>` | không có |
| 40 | 07/12/2026 17:28 | `e16f28c` | HW06: SV viết gap analysis 3 API | Viết gap analysis 3 API | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 41 | 07/12/2026 17:29 | `e164769` | HW06: AI review dữ kiện gap analysis | Đối chiếu dữ kiện trong gap analysis em viết · #21 | `HW06/api1-profile/gap_review_ai.md`, `HW06/api2-coupon/gap_review_ai.md`, `HW06/api3-order-status/gap_review_ai.md` | `<SV chấm>` | `<SV viết>` | không có |
| 42 | 07/12/2026 17:39 | `8bb5621` | HW06: SV sửa gap analysis theo review | Sửa gap analysis | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 43 | 07/12/2026 17:39 | `97ba23f` | HW06: ghi quyết định của SV sau bước 4 (A-xx mới 3 API), khai Audit gap_ai_answers | Ghi quyết định của em thành A-xx mới, sửa Nguồn/Expected trong extend_sv theo quyết định đó · #22 | `HW06/api1-profile/assumptions.md`, `HW06/api1-profile/extend_sv.md`, `HW06/api2-coupon/api.toml` … (+5) | `<SV chấm>` | `<SV viết>` | [AI] `c54089d` HW06: Coupon, Admin status bước 5 – sửa tiêu đề CPN-SV-08, ORD-SV-03 (rebase, không đổi oracle) |
| 44 | 07/12/2026 17:40 | `6b29f7e` | HW06: skill api-spec-testgen – kiểm header không được có, tìm phần tử danh sách theo id | Thêm kiểm header không được có, tìm phần tử theo id (ngoài lệnh) · #22 | `.claude/skills/api-spec-testgen/SKILL.md`, `.claude/skills/api-spec-testgen/references/tc_schema.json`, `.claude/skills/api-spec-testgen/scripts/render_postman.py` | `<SV chấm>` | `<SV viết>` | [AI] `6b09901` HW06: CI commit A – bộ ổn định (bỏ qua TC đã biết lỗi) |
| 45 | 07/12/2026 17:40 | `312484d` | HW06: tc.json theo audit + TC SV (AI chép) | Chép kết quả audit và TC của em vào tc.json · #22 | `HW06/api1-profile/tc.json`, `HW06/api2-coupon/tc.json`, `HW06/api3-order-status/tc.json` | `<SV chấm>` | `<SV viết>` | [AI] `c54089d` HW06: Coupon, Admin status bước 5 – sửa tiêu đề CPN-SV-08, ORD-SV-03 (rebase, không đổi oracle); [AI] `6b09901` HW06: CI commit A – bộ ổn định (bỏ qua TC đã biết lỗi); [AI] `2f9e9b5` HW06: 16 issue (#319–#334), bảng bug trong report, CI report commit A; … (+2) |
| 46 | 07/12/2026 17:40 | `cf8781b` | HW06: 3 API bước 5 – khoá Expected, render Postman collection | Khoá Expected, render collection 3 API · #22 | `ai-outputs/api1-profile_step5_20261207-174050_tc.json`, `ai-outputs/api2-coupon_step5_20261207-174051_tc.json`, `ai-outputs/api3-order-status_step5_20261207-174051_tc.json` | `<SV chấm>` | `<SV viết>` | [AI] `c54089d` HW06: Coupon, Admin status bước 5 – sửa tiêu đề CPN-SV-08, ORD-SV-03 (rebase, không đổi oracle); [AI] `6b09901` HW06: CI commit A – bộ ổn định (bỏ qua TC đã biết lỗi); [AI] `a859332` HW06: data-driven Coupon (CSV + folder Collection Runner, RUNNER.md); … (+3) |
| 47 | 08/12/2026 01:06 | `7f0f60d` | HW06: khai Audit – AI sửa skill ngoài lệnh, sửa extend_sv theo quyết định SV | Khai Audit sửa skill và extend_sv · #23 | `HW06/report_plan.md` | `<SV chấm>` | `<SV viết>` | không có |
| 48 | 08/12/2026 01:06 | `c54089d` | HW06: Coupon, Admin status bước 5 – sửa tiêu đề CPN-SV-08, ORD-SV-03 (rebase, không đổi oracle) | Sửa tiêu đề CPN-SV-08, ORD-SV-03 cho khớp Expected, khoá lại · #23 | `ai-outputs/api2-coupon_step5_20261208-010640_tc.json`, `ai-outputs/api3-order-status_step5_20261208-010640_tc.json` | `<SV chấm>` | `<SV viết>` | [AI] `6b09901` HW06: CI commit A – bộ ổn định (bỏ qua TC đã biết lỗi); [AI] `a859332` HW06: data-driven Coupon (CSV + folder Collection Runner, RUNNER.md); [AI] `2f9e9b5` HW06: 16 issue (#319–#334), bảng bug trong report, CI report commit A; … (+2) |
| 49 | 08/12/2026 01:09 | `cf8d48e` | HW06: lệnh npm chạy Newman chính thức cho 3 API | Viết lệnh npm để em chạy lượt chính thức · #23 | `HW06/package.json`, `HW06/scripts/run_newman.mjs` | `<SV chấm>` | `<SV viết>` | không có |
| 50 | 08/12/2026 01:11 | `f45b3ff` | HW06: bước 7 – gom dữ kiện TC Failed theo dấu hiệu (3 API), kiểm ổn định 2 lượt | Gom TC Failed theo dấu hiệu, kiểm ổn định 2 lượt thử · #23 | `HW06/bugs/fail_groups.md`, `HW06/scripts/fail_groups.py` | `<SV chấm>` | `<SV viết>` | [AI] `db43e98` HW06: khung bug 16 issue (dữ kiện, AI chép); [AI] `7565d62` HW06: fail_groups.py giữ trọn ô lý do của SV khi chạy lại; [AI] `5ca7502` HW06: fail_groups – quyết định SV cho P13 và 4 nhóm dây chuyền; … (+3) |
| 51 | 08/12/2026 01:33 | `db43e98` | HW06: khung bug 16 issue (dữ kiện, AI chép) | Dựng khung 16 file bug (chỉ dữ kiện) · #24 | `HW06/bugs/BUG-C01.md`, `HW06/bugs/BUG-C03.md`, `HW06/bugs/BUG-C05.md` … (+15) | `<SV chấm>` | `<SV viết>` | [AI] `7565d62` HW06: fail_groups.py giữ trọn ô lý do của SV khi chạy lại; [AI] `5ca7502` HW06: fail_groups – quyết định SV cho P13 và 4 nhóm dây chuyền; [AI] `e23c4f8` HW06: fail_groups.py làm mới dữ kiện 16 file BUG từ lượt Newman chính thức; … (+3) |
| 52 | 08/12/2026 01:33 | `7565d62` | HW06: fail_groups.py giữ trọn ô lý do của SV khi chạy lại | Sửa script gom nhóm để giữ ô lý do của em · #24 | `HW06/scripts/fail_groups.py` | `<SV chấm>` | `<SV viết>` | [AI] `5ca7502` HW06: fail_groups – quyết định SV cho P13 và 4 nhóm dây chuyền; [AI] `e23c4f8` HW06: fail_groups.py làm mới dữ kiện 16 file BUG từ lượt Newman chính thức |
| 53 | 08/12/2026 01:40 | `5ca7502` | HW06: fail_groups – quyết định SV cho P13 và 4 nhóm dây chuyền | Ghi quyết định của em cho P13 và 4 nhóm dây chuyền · #25 | `HW06/bugs/fail_groups.md`, `HW06/scripts/fail_groups.py` | `<SV chấm>` | `<SV viết>` | [AI] `e23c4f8` HW06: fail_groups.py làm mới dữ kiện 16 file BUG từ lượt Newman chính thức; [SV] `4d67758` HW06: SV viết 16 bug + lý do không lập + ảnh bug; [SV] `f577c3e` HW06: SV thay ảnh bug C05/C06/P05-P06, sửa trích dẫn; ảnh CI commit A |
| 54 | 08/12/2026 01:40 | `a18825d` | HW06: lượt Newman chính thức Profile + Admin status (SV chạy 01:32–01:35) | Chạy Newman chính thức Profile, Admin status | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 55 | 08/12/2026 01:40 | `952ac50` | HW06: lịch – việc sau lượt Coupon chính thức | Ghi lịch việc sau lượt Coupon chính thức · #25 | `HW06/report_plan.md` | `<SV chấm>` | `<SV viết>` | không có |
| 56 | 08/12/2026 10:44 | `fb19b8b` | HW06: lượt Newman chính thức Coupon (SV chạy 10:42) | Chạy Newman chính thức Coupon | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 57 | 08/12/2026 10:45 | `e23c4f8` | HW06: fail_groups.py làm mới dữ kiện 16 file BUG từ lượt Newman chính thức | Làm mới dữ kiện 16 file bug từ lượt chính thức · #26 | `HW06/bugs/BUG-C01.md`, `HW06/bugs/BUG-C03.md`, `HW06/bugs/BUG-C05.md` … (+15) | `<SV chấm>` | `<SV viết>` | [SV] `4d67758` HW06: SV viết 16 bug + lý do không lập + ảnh bug; [SV] `f577c3e` HW06: SV thay ảnh bug C05/C06/P05-P06, sửa trích dẫn; ảnh CI commit A; [AI] `2f9e9b5` HW06: 16 issue (#319–#334), bảng bug trong report, CI report commit A |
| 58 | 08/12/2026 10:48 | `b049995` | HW06: ảnh lượt Newman chính thức Coupon (SV chụp) | Chụp ảnh lượt Coupon | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 59 | 08/12/2026 10:50 | `6b09901` | HW06: CI commit A – bộ ổn định (bỏ qua TC đã biết lỗi) | CI commit A: gắn known_bug, bỏ qua TC đã biết lỗi · #27 | `.claude/skills/api-spec-testgen/SKILL.md`, `.claude/skills/api-spec-testgen/references/tc_schema.json`, `.github/workflows/hw06-newman.yml` … (+6) | `<SV chấm>` | `<SV viết>` | [AI] `a859332` HW06: data-driven Coupon (CSV + folder Collection Runner, RUNNER.md); [AI] `2f9e9b5` HW06: 16 issue (#319–#334), bảng bug trong report, CI report commit A; [AI] `30257e8` HW06: CI commit B – bật lại ORD-SCH-08 (BUG-O01, issue #325) → 1 TC fail; … (+1) |
| 60 | 08/12/2026 10:53 | `7072fe6` | HW06: bước 7 – Excel incremental từ lượt chính thức (211 TC), dữ kiện TC Failed | Xuất Excel incremental, dữ kiện TC Failed · #27 | `HW06/api1-profile/fail_facts.md`, `HW06/api2-coupon/fail_facts.md`, `HW06/api3-order-status/fail_facts.md` … (+3) | `<SV chấm>` | `<SV viết>` | [AI] `c9f7f48` HW06: sửa đường dẫn trong recalc_excel.ps1; [AI] `2f9e9b5` HW06: 16 issue (#319–#334), bảng bug trong report, CI report commit A |
| 61 | 08/12/2026 10:54 | `c9f7f48` | HW06: sửa đường dẫn trong recalc_excel.ps1 | Sửa đường dẫn hỏng trong recalc_excel.ps1 · #27 | `HW06/scripts/recalc_excel.ps1` | `<SV chấm>` | `<SV viết>` | không có |
| 62 | 08/12/2026 10:55 | `a859332` | HW06: data-driven Coupon (CSV + folder Collection Runner, RUNNER.md) | Viết phần data-driven Coupon (CSV, folder, hướng dẫn) · #27 | `HW06/postman/HW06_API.postman_collection.json`, `HW06/postman/RUNNER.md`, `HW06/postman/data/coupon_dom.csv` … (+1) | `<SV chấm>` | `<SV viết>` | [AI] `2f9e9b5` HW06: 16 issue (#319–#334), bảng bug trong report, CI report commit A; [AI] `30257e8` HW06: CI commit B – bật lại ORD-SCH-08 (BUG-O01, issue #325) → 1 TC fail; [AI] `136f1ab` HW06: CI report lượt B, Postman features, lượt data-driven, ảnh Issues (SV chụp); … (+1) |
| 63 | 08/12/2026 10:56 | `d437e31` | HW06: khung report, README, CI report (bảng số liệu sinh bằng script) | Dựng khung report, README, CI report và script sinh bảng · #27 | `HW06/23120255_HW06_Report.md`, `HW06/README.md`, `HW06/ci/CI_CD_Report.md` … (+2) | `<SV chấm>` | `<SV viết>` | [AI] `2f9e9b5` HW06: 16 issue (#319–#334), bảng bug trong report, CI report commit A; [AI] `30257e8` HW06: CI commit B – bật lại ORD-SCH-08 (BUG-O01, issue #325) → 1 TC fail; [AI] `136f1ab` HW06: CI report lượt B, Postman features, lượt data-driven, ảnh Issues (SV chụp); … (+1) |
| 64 | 08/12/2026 13:27 | `4d67758` | HW06: SV viết 16 bug + lý do không lập + ảnh bug | Viết 16 bug, lý do không lập, chụp ảnh (AI ghép dọc ảnh) | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 65 | 08/12/2026 13:36 | `f577c3e` | HW06: SV thay ảnh bug C05/C06/P05-P06, sửa trích dẫn; ảnh CI commit A | Chụp lại ảnh, sửa trích dẫn (AI ghép dọc ảnh) | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 66 | 08/12/2026 13:42 | `2f9e9b5` | HW06: 16 issue (#319–#334), bảng bug trong report, CI report commit A | Tạo 16 issue từ file em viết, ghi link, bảng bug trong report · #32 | `HW06/23120255_HW06_Report.md`, `HW06/README.md`, `HW06/api1-profile/fail_facts.md` … (+28) | `<SV chấm>` | `<SV viết>` | [AI] `30257e8` HW06: CI commit B – bật lại ORD-SCH-08 (BUG-O01, issue #325) → 1 TC fail; [AI] `136f1ab` HW06: CI report lượt B, Postman features, lượt data-driven, ảnh Issues (SV chụp); [AI] `3eef0e6` HW06: CI khôi phục – bỏ qua lại TC đã biết lỗi |
| 67 | 08/12/2026 13:43 | `30257e8` | HW06: CI commit B – bật lại ORD-SCH-08 (BUG-O01, issue #325) → 1 TC fail | CI commit B: bật lại ORD-SCH-08 · #32 | `HW06/api3-order-status/tc.json`, `HW06/ci/CI_CD_Report.md`, `HW06/ci/known_bugs.md` … (+1) | `<SV chấm>` | `<SV viết>` | [AI] `136f1ab` HW06: CI report lượt B, Postman features, lượt data-driven, ảnh Issues (SV chụp); [AI] `3eef0e6` HW06: CI khôi phục – bỏ qua lại TC đã biết lỗi |
| 68 | 08/12/2026 14:11 | `136f1ab` | HW06: CI report lượt B, Postman features, lượt data-driven, ảnh Issues (SV chụp) | CI report lượt B, mục Postman features; commit ảnh và lượt data-driven của em · #33 | `HW06/23120255_HW06_Report.md`, `HW06/README.md`, `HW06/ci/CI_CD_Report.md` … (+11) | `<SV chấm>` | `<SV viết>` | [AI] `3eef0e6` HW06: CI khôi phục – bỏ qua lại TC đã biết lỗi |
| 69 | 08/12/2026 14:12 | `3eef0e6` | HW06: CI khôi phục – bỏ qua lại TC đã biết lỗi | CI khôi phục: bỏ qua lại TC đã biết lỗi · #33 | `HW06/api3-order-status/tc.json`, `HW06/ci/CI_CD_Report.md`, `HW06/ci/known_bugs.md` … (+1) | `<SV chấm>` | `<SV viết>` | không có |

- Sau mốc `3eef0e6`: không chấm từng commit. Gồm: chép gap analysis vào report, bản nộp skill, pseudocode, biểu mẫu AI-02/03/05, prompt log, đóng gói (PDF, commit log, zip). Danh sách: `git log 3eef0e6..HEAD -- HW06`.
<!-- FORMS:audit:END -->

### 3.2 Tỉ lệ verdict (giống report §11)

<!-- FORMS:ratio:BEGIN -->
**TC do AI sinh** (em chấm từng TC trong `<api>/audit.md`):

| API | VALID | INCOMPLETE | INVALID | Tổng |
|---|---|---|---|---|
| Update profile | 48 | 7 | 2 | 57 |
| Apply coupon | 56 | 7 | 2 | 65 |
| Admin order status | 61 | 7 | 1 | 69 |
| **Tổng** | 165 (86.4%) | 21 (11.0%) | 5 (2.6%) | 191 |

**Artifact theo commit** (AI-02 mục 3.1):

| VALID | INCOMPLETE | INVALID | Chờ SV chấm | Tổng commit AI |
|---|---|---|---|---|
| 0 | 0 | 0 | 53 | 53 |

Không tính 16 commit do em làm.
<!-- FORMS:ratio:END -->

### 3.3 Bản đóng băng output AI

<!-- FORMS:freeze:BEGIN -->
| Thời điểm | Bước | Bản đóng băng | sha256 | Ghi chú |
|---|---|---|---|---|
| 15:14 07/12/2026 | 0 | `ai-outputs/api1-profile_step0_20261207-151435_assumptions.md` | 7c993c2e9918 |  |
| 15:29 07/12/2026 | 2 | `ai-outputs/api1-profile_step2_20261207-152903_tc.json` | 01dfddc26f5f |  |
| 15:31 07/12/2026 | 3 | `ai-outputs/api1-profile_step3_20261207-153147_tc.json` | 5c97207bc419 |  |
| 15:33 07/12/2026 | 0 | `ai-outputs/api2-coupon_step0_20261207-153317_assumptions.md` | 5c8d1edae26e |  |
| 15:46 07/12/2026 | 2 | `ai-outputs/api2-coupon_step2_20261207-154619_tc.json` | c2d4bdad3152 |  |
| 15:47 07/12/2026 | 3 | `ai-outputs/api2-coupon_step3_20261207-154717_tc.json` | 208864985c2b |  |
| 15:47 07/12/2026 | 0 | `ai-outputs/api3-order-status_step0_20261207-154718_assumptions.md` | 77ca39f5e9a2 |  |
| 15:55 07/12/2026 | 2 | `ai-outputs/api3-order-status_step2_20261207-155531_tc.json` | 382abc8d6d4e |  |
| 15:55 07/12/2026 | 3 | `ai-outputs/api3-order-status_step3_20261207-155531_tc.json` | fa691c6d27fc |  |
| 16:25 07/12/2026 | 4b | `ai-outputs/api3-order-status_step4b_20261207-162540_gap_ai_answers.md` | 582eb030fa56 |  |
| 16:42 07/12/2026 | 4b | `ai-outputs/api1-profile_step4b_20261207-164233_gap_ai_answers.md` | 7b76e4933193 |  |
| 16:52 07/12/2026 | 4b | `ai-outputs/api2-coupon_step4b_20261207-165225_gap_ai_answers.md` | 2eb6c652e718 |  |
| 17:07 07/12/2026 | 4b | `ai-outputs/api1-profile_step4b_20261207-170716_gap_ai_answers.md` | 5a2ab053394a |  |
| 17:07 07/12/2026 | 4b | `ai-outputs/api2-coupon_step4b_20261207-170717_gap_ai_answers.md` | 5b5b6a7ca43d |  |
| 17:07 07/12/2026 | 4b | `ai-outputs/api3-order-status_step4b_20261207-170717_gap_ai_answers.md` | bd9e8ba4b2a5 |  |
| 17:07 07/12/2026 | 4b | `ai-outputs/api3-order-status_step4b_20261207-170737_gap_ai_answers.md` | 2fcd9ed794e5 |  |
| 17:18 07/12/2026 | 4b | `ai-outputs/api2-coupon_step4b_20261207-171828_gap_ai_answers.md` | 1db1d0ea2821 |  |
| 17:40 07/12/2026 | 5 | `ai-outputs/api1-profile_step5_20261207-174050_tc.json` | de776eeecb6e |  |
| 17:40 07/12/2026 | 5 | `ai-outputs/api2-coupon_step5_20261207-174051_tc.json` | 2877ff38e201 |  |
| 17:40 07/12/2026 | 5 | `ai-outputs/api3-order-status_step5_20261207-174051_tc.json` | 251884c3a624 |  |
| 01:06 08/12/2026 | 5 | `ai-outputs/api2-coupon_step5_20261208-010640_tc.json` | 5dbf9c326275 | REBASE: sửa tiêu đề cho khớp Expected, không đổi oracle |
| 01:06 08/12/2026 | 5 | `ai-outputs/api3-order-status_step5_20261208-010640_tc.json` | 5955b1412903 | REBASE: sửa tiêu đề cho khớp Expected, không đổi oracle |
<!-- FORMS:freeze:END -->

### 3.4 Việc AI làm không có commit riêng

<!-- FORMS:nocommit:BEGIN -->
| Mã | Việc | #n | Verdict | Lý do |
|---|---|---|---|---|
| X1 | Kiểm script của skill bằng fixture nhỏ, đã xoá | #10 | `<SV chấm>` | `<SV viết>` |
| X2 | Các lượt Newman thử (`newman/_trial/`, không commit) trước lượt chính thức | #22–#23 | `<SV chấm>` | `<SV viết>` |
| X3 | Chạy thử local cấu hình CI trước commit A, B và khôi phục | #27, #32–#33 | `<SV chấm>` | `<SV viết>` |
<!-- FORMS:nocommit:END -->

### 3.5 Mandatory Disclosure (giống report §12)

<!-- FORMS:disclosure:BEGIN -->
I use AI tools for the following tasks,

- AI (phiên claude.ai): đọc đề, tóm tắt slide, đề xuất bộ API, lập `report_plan.md`, soạn tin nhắn báo nhóm, soạn lệnh cho Claude Code.
- AI (Claude Code) viết Agent Skill `api-spec-testgen` theo thiết kế của SV – `a6ddd2c`.
- AI khảo sát đặc tả, lập biến, trạng thái, giả định của 3 API (SV duyệt) và sinh 191 TC (SV chấm từng TC).
- AI trả lời đã nghĩ / không nghĩ tới các TC SV tự viết, đối chiếu dữ kiện trong gap analysis SV viết.
- AI chép kết quả audit và 20 TC của SV vào `tc.json`, khoá Expected, render Postman collection, chạy các lượt Newman thử.
- AI gom TC Failed theo dấu hiệu, dựng khung 16 file bug chỉ có dữ kiện. SV viết tiêu đề, các bước, mô tả, nhận định, severity, priority.
- AI viết workflow CI, các script trong `HW06/scripts/`, phần data-driven, xuất Excel.
- AI nháp phần mô tả của report, README, CI report và pseudocode của skill; chép nguyên văn phần SV viết vào report.
- SV xem xét và sửa: `<SV viết>`

Việc AI làm ngoài lệnh, lỗi của AI và phần hỗ trợ khác (ghi dần trong lúc làm):

- AI (Claude Code) cập nhật harness: `CLAUDE.md`, `HARNESS_SETUP.md`, `tools/hw.toml`, `.claude/settings.json` – `c1ea116`.
- AI (Claude Code) viết `HW06/CLAUDE.md` (tóm từ report_plan) – `c1ea116`.
- AI (phiên claude.ai) tóm tắt slide (`context/HW06_slide_notes.md`), chuyển đề sang `.md` (`context/HW06_assignment.md`), lập `report_plan.md`.
- AI sửa ngoài lệnh cho nhất quán: D6, §8 (Login→Profile) – `66e612c`.
- AI sửa skill ngoài lệnh: check bỏ qua chú thích HTML – `b9d1ebb`.
- AI sửa skill ngoài lệnh: biến `{{$day±N}}` – `ed4e46b`.
- AI sai trong gap_ai_answers.md: PRO-SV-06 ("mỗi TC chỉ sai một thứ"), CPN-SV-07 (thiếu S-06), ORD-SV-04 (mô tả bản cũ) – ghi ở gap_review_ai.md, giữ nguyên bản đóng băng.
- AI sửa skill ngoài lệnh: kiểm header không được có, tìm phần tử theo id – `6b29f7e`.
- AI sửa extend_sv.md theo quyết định SV (Nguồn 10 TC, Expected CPN-SV-05/08) – `97ba23f` (chép sang tc.json ở `312484d`).
- AI nới schema `known_bug` của skill (nhận `chờ issue: …`, `không lập bug: …`) và viết `scripts/known_bugs.py`, `ci/known_bugs.md`, sửa workflow – `6b09901`.
- AI xuất Excel, `fail_facts.md`, viết `scripts/recalc_excel.ps1` – `7072fe6`, `c9f7f48`.
- AI viết phần data-driven: `scripts/data_driven.py`, CSV, folder `04-data-driven-coupon`, `RUNNER.md` – `a859332`.
- AI dựng khung report, README, CI report (phần mô tả quy trình, môi trường, Postman features do AI nháp, SV duyệt) và `scripts/render_report.py` – commit "HW06: khung report, README, CI report".
- AI ghép dọc ảnh bug SV chụp (không chỉnh nội dung), chạy `gh issue create` cho 16 issue #319–#334 từ file SV viết, ghi link vào `BUG-*.md`, `ISSUES.md`, `known_bugs.md`.
- AI xuất lại Excel ngoài lệnh sau khi có link issue – `2f9e9b5`.
- AI viết mục Postman features của report, phần cảnh báo và giới hạn của CI report; viết lại `RUNNER.md` và sửa 2 dòng README ngoài lệnh – `136f1ab`.
- AI viết `tools/forms_hw06.py`, sinh khung AI-02, AI-03, AI-05, report §11–§12; khung section trong `prompt_log_notes.toml`.
- AI sửa `tools/extract_prompt_log.py`: đánh số riêng lượt claude.ai (C1, C2…) theo quyết định SV; giữ cả tin chỉ gửi ảnh (ngoài lệnh).
- AI thêm mục "Liên quan" vào `SKILL.md` (`561e7c4`), nháp report §9.3 kế thừa skill cũ (SV duyệt).
- AI thêm chế độ demo cho skill (v1.1). Khi kiểm lại, AI chạy nhầm `freeze.py` trên 3 API thật, sinh 3 bản đóng băng thừa; đã xoá ngay, `ai-outputs/` giữ nguyên như commit trước.
- AI chạy E2E skill v1.1 ở phiên mới (08/12), viết `skill/E2E_REPORT.md`. Wrapper `skip_sv_gate.py` do AI viết chỉ dùng trong E2E để bỏ lỗi "SV chưa làm"; không thuộc skill, không nộp, đã xoá sau khi chạy.
- AI sửa `SKILL.md` lên v1.2 theo E3–E7 (`70e5819`), nháp phần E2E ở report §9.3 (SV duyệt).
<!-- FORMS:disclosure:END -->

## 4. Kết luận chung

`<SV viết>`

## 5. AI Critique

Xem report chính `23120255_HW06_Report.md` §10.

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

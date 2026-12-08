# HW06 – API Testing – Kế hoạch nộp bài (report_plan)

> File nội bộ, **không nộp** (bài học HW02: zip chỉ chứa file phải nộp).
> Cập nhật: 03/12/2026 17:25 · Hạn nộp thật (Moodle): **09:00 thứ Tư 09/12/2026**.

## 1. Thông tin bài
| Mục | Giá trị |
|---|---|
| Bài | HW06-AI – API Testing, cá nhân, ước tính 10 giờ |
| Cấp độ AI (AI-01) | Cấp 4 – AI hỗ trợ sản xuất; SV thiết kế, audit, tích hợp |
| Bloom-AI | G9.2 Apply · G9.3 Analyse · G9.4 Collaborate · G9.5 Create (theo Learning Outcomes và §8; bảng đầu đề ghi chung "G9.1→G9.6") |
| SUT | EShop – `tkob-team/eshop-sut` (fork nhóm của `ttbhanh/eshop-sut`), Base URL `http://localhost:3000` |
| Tên zip | `23120255_HW06_AI_API_<XXX>.zip` (XXX = tổng điểm tự chấm, 3 chữ số) |
| Câu tuyên bố nguyên văn | *"I use AI tools for the following tasks,"* |

## 2. Rubric
| # | Tiêu chí | Tối đa | Tự chấm |
|---|---|---|---|
| 1 | API 1 – Update profile (`PUT /api/users/me`): generate + audit + extend + execute + bugs | 30 | [...] |
| 2 | API 2 – Apply coupon: như trên | 30 | [...] |
| 3 | API 3 – Admin order status: như trên | 30 | [...] |
| 4 | Agent Skill – bộ sinh test API dùng AI | 10 | [...] |
| | **Tổng** | 100 | [...] |

Lưu ý: CI/CD, Postman features, Audit và Critique không có điểm riêng, nhưng **thiếu bất kỳ tài liệu bắt buộc nào thì cả bài 0 điểm** (§17).

## 3. Biểu mẫu AI
| Mã | Bắt buộc | File | Trạng thái |
|---|---|---|---|
| AI-01 | Đọc, không nộp | – | – |
| AI-02 Audit Report | Có (phụ lục) | `ai-forms/AI-02_Audit_Report_23120255.md/.pdf` | THIẾU |
| AI-03 Disclosure | Có | `ai-forms/AI-03_Disclosure_23120255.md/.pdf` | THIẾU |
| AI-04 Reflective | Không (chỉ project/seminar/đồ án) | – | – |
| AI-05 Privacy Checklist | Có, làm cuối | `ai-forms/AI-05_Privacy_Checklist_23120255.md/.pdf` | THIẾU |
| AI-06 Acknowledgement | Đã nộp tuần 1 | – | – |

Mẫu định dạng lấy từ bản .md của HW05, **không chép số liệu**.

## 4. Danh sách nộp (đối chiếu đề §14)
Trạng thái do Claude Code kiểm bằng `ls`, không đoán. Lần kiểm gần nhất: 03/12/2026 (bước 0, sau khi dựng khung). "Thư mục trống" = chỉ có `.gitkeep`.

| # | Mục | Đường dẫn dự kiến | Trạng thái |
|---|---|---|---|
| 1 | Report chính (MD + PDF), gồm API-testing report và AI audit | `23120255_HW06_Report.md/.pdf` | THIẾU |
| 2 | Link repo GitHub public (collection, script, report) | README + report | THIẾU |
| 3 | Postman collection `.json` + environment | `postman/` | THIẾU (thư mục trống, có `postman/data/`) |
| 4 | Newman report HTML (lượt chính thức) | `newman/` | THIẾU (thư mục trống). Newman 6.2.3 + htmlextra 1.23.1 đã cài (`package.json`) |
| 5 | Danh sách Postman features đã dùng | report §Postman features | THIẾU |
| 6 | CI/CD report: cấu hình pipeline + 2 lượt chạy (pass hết / 1 fail), ảnh + link | `ci/CI_CD_Report.md` + `.github/workflows/hw06-newman.yml` | THIẾU (`ci/` trống, chưa có workflow) |
| 7 | Excel test cases + test summary (incremental: 3 sheet Test Cases / Checklist / Test Summary Report, cột HW, dòng lịch sử) | `excel/` | THIẾU (thư mục trống). Bản mới nhất của HW trước: `HW03/excel/23120255_HW03_Checklist.xlsx` (3 sheet đúng tên); HW04, HW05 không có Excel |
| 8 | Sơ đồ bộ sinh test (**SV tự vẽ**) + pseudocode | `skill/design.png` + `skill/pseudocode.md` | THIẾU 🔒 |
| 9 | Agent Skill (khuyến khích) + video YouTube (khuyến khích) | `.claude/skills/<tên>/` + VideoLinks | THIẾU |
| 10 | OpenAPI (tuỳ chọn; AI sinh thì phải audit) | `spec/openapi.yaml` | THIẾU |
| 11 | Bug report trong .md + issue trên GitHub (mỗi issue 1 ảnh) + ảnh trang Issues | `bugs/` | THIẾU 🔒 |
| 12 | AI Critique (200–300 từ) + AI Audit Report (MD + PDF) | report + `ai-forms/` | THIẾU 🔒 (Critique) |
| 13 | Commit log (text) | `appendix/commit_log.txt` | THIẾU |
| 14 | README.md: bảng tự chấm + test summary (số API; TC generated / added / executed / passed / failed; số bug) | `README.md` | THIẾU |
| 15 | Prompt log trích tự động | `appendix/A_prompt_log.md` | ĐANG GHI – hook đã chuyển sang HW06 (since 2026-12-03 17:00); ghi chú SV ở `appendix/prompt_log_notes.toml` |
| 16 | Ảnh console pre-request script có `X-Student-Id: 23120255` (**SV tự chụp**) | `evidence/` | THIẾU 🔒 |

## 5. Yêu cầu theo từng API (×3)
1. **Generate (G9.2):** dẫn AI từng bước, ≥ 35 TC/API. Phủ: phân hoạch miền mọi tham số · chuyển trạng thái · bảo mật SEC-01..07 · schema response.
2. **Audit (G9.3):** VALID / INVALID / INCOMPLETE + lý do; sửa TC sai/thiếu. Output AI đóng băng ở `appendix/ai-outputs/` **trước** khi sửa.
3. **Extend (G9.3):** ≥ 5 TC SV tự viết/API, ưu tiên bảo mật + chuyển trạng thái; giải thích vì sao AI sót. 🔒 SV tự tìm, hỏi AI sau.
4. **Execute:** Postman + Newman; mọi request có header `X-Student-Id: 23120255` (pre-request script cấp collection); report HTML.
5. **Bugs:** SV viết; issue tại `tkob-team/eshop-sut` dưới tài khoản ThachHaoo.

Mỗi bước của mỗi API = 1 commit.

## 6. Mâu thuẫn / chỗ dễ sót trong đề
| Mã | Vấn đề | Cách xử lý |
|---|---|---|
| M1 | Đề nói SEC-01..07 nằm trong `api_specification.md`, thực tế nằm ở `README.md` §9; luật nghiệp vụ FR-xx cũng ở README | Đầu vào cho AI = cả hai file; ghi rõ trong report |
| M2 | Spec gần như không mô tả response (chỉ register, forgot-password, apply-coupon có field) → "schema khớp spec" thiếu căn cứ | SV chốt giả định schema trước khi chạy, ghi trong `spec/schema_assumptions.md` hoặc OpenAPI |
| M3 | api_spec §4.6 "huỷ khi chưa giao" vs FR-10 "shipping thì user không huỷ" | Theo FR-10 (chi tiết hơn), ghi giả định |
| M4 | SUT cài sẵn bug (demo CI của thầy: 12 pass / 27 fail) → lượt CI "pass hết" | Quyết định D2 |
| M5 | Monitor Postman chạy trên cloud, không gọi được localhost; gói free có thể giới hạn lượt Runner/monitor | Lượt chính thức chạy bằng Newman; monitor/mock minh hoạ, ghi giới hạn |
| M6 | "≥ 5 TC tự viết" nằm trong pipeline "cho mỗi API" → hiểu là ≥ 5/API (≥ 15 tổng) | Làm ≥ 5/API |
| M7 | Hostname Newman phải khớp nơi chạy (localhost / 127.0.0.1 được chấp nhận) | Chạy local + CI đều là localhost |
| M8 | FR-10: sơ đồ không có shipping → canceled, nhưng README:161 ghi khi `shipping` "chỉ Admin mới có thể thao tác" (đọc được là Admin huỷ được) | Theo sơ đồ: Admin huỷ đơn `shipping` là không hợp lệ, 400 (A-15 của `api3-order-status`, SV duyệt) |

## 7. Quyết định đã chốt
| Mã | Quyết định | Ngày |
|---|---|---|
| D1 | 3 API: A `PUT /api/users/me` (FR-04, SEC-06) – đổi A từ login sang users/me ngày 03/12 để giảm trùng với bạn cùng nhóm (trùng 1/3, hợp lệ) · B `POST /api/apply-coupon` (FR-09) · C `PUT /api/admin/orders/:id/status` (FR-18 + FR-10). Đã báo nhóm | 03/12 |
| D2 | CI hướng (a): commit A chạy bộ ổn định (TC đã biết lỗi gắn cờ `SKIP_KNOWN_BUGS`, kèm link issue) → pass hết; commit B bật lại 1 TC có bug → 1 fail. Report ghi rõ "pass hết trừ N TC đã biết lỗi" | 03/12 |
| D3 | Công cụ: Postman + Newman + `newman-reporter-htmlextra`; schema bằng `pm.response.to.have.jsonSchema`. Schemathesis chỉ làm thêm nếu còn thời gian | 03/12 |
| D4 | Agent Skill tự xây (không cài nguyên skill công khai); ý/đoạn mượn từ nguồn ngoài thì ghi nguồn + giấy phép. SV tự phác thiết kế + sơ đồ trước, Claude Code viết skill theo thiết kế đó | 03/12 |
| D5 | Sinh test theo hộp đen: chỉ dựa vào `api_specification.md` + `README.md`; không đọc logic route trong `server.js` khi sinh/thiết kế test (chỉ đọc setup/seed để dựng môi trường) | 03/12 |
| D6 | Thứ tự: khung + môi trường → SV phác skill → skill v1 → chạy thử trên Profile (= Generate API 1) → sửa skill → Coupon, Admin status | 03/12 |
| D7 | HW05-LOG: revert lượt #208 (sau khi nộp) về HEAD | 03/12 |

## 8. Lịch (đường găng: hạn 09:00 09/12)
| Ngày | Việc |
|---|---|
| T5 03/12 tối | Khung HW06, SUT chạy, hook log; SV phác thiết kế skill |
| T6 04/12 | Skill v1; API 1 Profile: generate → audit |
| T7 05/12 | API 2, API 3: generate → audit |
| CN 06/12 | Extend 3 API; chạy Newman; SV viết bug + issue |
| T2 07/12 | Postman features, CI (2 commit), Excel, OpenAPI/schema |
| T3 08/12 | Report, Critique, forms, video skill; **nộp bản an toàn tối 08/12** |
| T3 08/12 sáng (từ 07:00) | SV chạy `npm run official:coupon` → AI chạy lại `scripts/fail_groups.py` với JSON của lượt **chính thức** (`newman/_trial/official/`); chỉ làm mới phần "Dữ kiện" của 16 file `bugs/BUG-*.md` khi các ô `<SV viết>` còn trống (script hiện bỏ qua mọi file BUG đã có, cần thêm chế độ làm mới) |
| T4 09/12 | Trước 09:00: chỉ nộp thay nếu cần |

## 9. Khai cho Audit (ghi dần)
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
- AI sửa skill lên v1.3 theo quyết định của SV về cách quay video: trong demo, điểm dừng SV được ghi "bỏ qua (demo)" sau khi SV gõ "tiếp"; API thật ghi chuỗi này là lỗi – commit "HW06: skill v1.3 – bỏ qua điểm dừng SV chỉ trong demo". Ngoài lệnh: AI thêm lệnh `--skip-sv`, khoá `real` trong `api.toml` của demo, và sửa các dòng về v1.2 ở report §9 cho khớp.
- AI chạy E2E skill v1.3 ở phiên mới, viết `skill/E2E_REPORT_v13.md`. Lượt này AI tự trả lời "tiếp" theo lệnh cho sẵn và đã đọc báo cáo E2E cũ.
- AI sửa skill lên v1.3.1 theo F1, F2, F5 (`987238b`), nháp phần E2E v1.3 ở report §9.3 (SV duyệt).
- Lượt demo quay video (#45–#47): AI chạy skill v1.3.1 trên `_demo/profile-mini`, bước 0 tới 6 – chế độ demo, không commit, file sinh ra đã xoá. SV quay và đăng video.
- AI chép câu "SV xem xét và sửa" SV viết trong AI-02 sang `report_plan.md` §10 và report §12, nguyên văn, ngoài lệnh – `6a95956`.
- AI sai: workflow CI dùng SHA rút gọn của SUT nên bước checkout fail – `11de99a`, sửa ở `d3190b5`.
- AI sai: `git add` dùng đường dẫn cũ nên việc đổi API 1 bị tách thành 2 commit – `09a8a96`, `66e612c`.
- AI diễn giải khi chép audit: chỗ audit chỉ ghi "thêm kiểm tra X", AI nối thêm vế tương ứng vào Expected và thêm A-xx vào Nguồn của 4 TC (PRO-DOM-03, CPN-SEC-02, ORD-DOM-01, ORD-SEC-12) – `312484d`.
- AI sai: `fail_groups.py` bản đầu cắt mất phần sau dấu `|` trong ô lý do của SV khi chạy lại – `f45b3ff`, còn khi dựng khung bug ở `db43e98`, sửa ở `7565d62`.
- AI sai: đánh số riêng lượt claude.ai làm hỏng `--list --commits` của `extract_prompt_log.py` – `bfcf3a0`, sửa ở `3cdfbb7`.
- AI sửa `extract_prompt_log.py`, `on_stop.py`, `forms_hw06.py`, `hw.toml` khi đổi nơi làm việc: giữ #1–#51 từ log đã commit `8cc34ba`, đánh số tiếp từ #52, thêm lượt claude.ai C79–C103 – `c5eb8e3`.
- AI rà soát gói nộp, sinh lại biểu mẫu, xuất PDF, commit log, zip; xoá `.gitkeep` thừa; bỏ các dòng chú thích khung đã hết tác dụng trong report, CI report, AI-05. Prompt log trong gói nộp chốt tới lượt 19:56 08/12/2026.

## 10. Danh sách cho Mandatory Disclosure (ghi dần)
- AI (phiên claude.ai): đọc đề, tóm tắt slide, đề xuất bộ API, lập `report_plan.md`, soạn tin nhắn báo nhóm, soạn lệnh cho Claude Code.
- AI (Claude Code) viết Agent Skill `api-spec-testgen` theo thiết kế của SV – `a6ddd2c`.
- AI khảo sát đặc tả, lập biến, trạng thái, giả định của 3 API (SV duyệt) và sinh 191 TC (SV chấm từng TC).
- AI trả lời đã nghĩ / không nghĩ tới các TC SV tự viết, đối chiếu dữ kiện trong gap analysis SV viết.
- AI chép kết quả audit và 20 TC của SV vào `tc.json`, khoá Expected, render Postman collection, chạy các lượt Newman thử.
- AI gom TC Failed theo dấu hiệu, dựng khung 16 file bug chỉ có dữ kiện. SV viết tiêu đề, các bước, mô tả, nhận định, severity, priority.
- AI viết workflow CI, các script trong `HW06/scripts/`, phần data-driven, xuất Excel.
- AI nháp phần mô tả của report, README, CI report và pseudocode của skill; chép nguyên văn phần SV viết vào report.
- SV xem xét và sửa: duyệt toàn bộ giả định bước 1 (`assumptions.md`), chấm 191 TC AI sinh (`audit.md`), tự viết 20 TC mở rộng và phân tích khoảng trống (`extend_sv.md`, `gap_analysis_sv.md`), chạy 3 lượt Newman chính thức, tự viết 16 báo cáo lỗi (`BUG-*.md`) kèm lý do nhóm không lập bug (`fail_groups.md`), viết phần đánh giá AI Critique (§10) và chấm biểu mẫu Audit (`AI-02`).

## 11. Cây thư mục dự kiến
```
HW06/
├── README.md                       # tự chấm + test summary
├── 23120255_HW06_Report.md/.pdf
├── spec/                           # openapi.yaml (tuỳ chọn), schema_assumptions.md
├── api1-profile/  api2-coupon/  api3-order-status/
│   └── tc.json, audit.md, extend_sv.md, gap_analysis_sv.md
├── postman/                        # collection.json, environment.json, data/*.csv
├── newman/                         # report HTML lượt chính thức
├── ci/                             # CI_CD_Report.md, ảnh
├── bugs/                           # bug do SV viết + ảnh
├── excel/                          # Excel incremental
├── skill/                          # design.png (SV vẽ), pseudocode.md
├── evidence/                       # ảnh console X-Student-Id, ảnh trang Issues
├── ai-forms/                       # AI-02, AI-03, AI-05 (.md + .pdf)
└── appendix/                       # A_prompt_log.md, ai-outputs/, commit_log.txt
```

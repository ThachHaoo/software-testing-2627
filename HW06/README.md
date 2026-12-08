# HW06 – API Testing on EShop

Lê Tấn Hiệp – 23120255 – Software Testing 23_3. Repo: https://github.com/ThachHaoo/software-testing-2627 (thư mục `HW06/`).

Báo cáo chính: `23120255_HW06_Report.md` (+ `.pdf`). Biểu mẫu AI: `ai-forms/`. CI/CD: `ci/CI_CD_Report.md`.

Video demo Agent Skill (YouTube, Unlisted): https://youtu.be/S0WWND6SJN8. Chi tiết: `VideoLinks.md`.

## Bảng tự chấm 🔒

| No. | Tiêu chí (đề §15) | Điểm | Tự đánh giá |
|---|---|---|---|
| 1 | API 1 – Update profile (`PUT /api/users/me`): generate + audit + extend + execute + bugs | 30 | 29 |
| 2 | API 2 – Apply coupon (`POST /api/apply-coupon`): như trên | 30 | 29 |
| 3 | API 3 – Admin order status (`PUT /api/admin/orders/:id/status`): như trên | 30 | 30 |
| 4 | Agent Skills – bộ sinh test API dùng AI | 10 | 9 |
| | Tổng | 100 | **97** |

## Test summary

<!-- AUTO:summary -->
| Chỉ số | Giá trị |
|---|---|
| Số API | 3 |
| TC do AI sinh (generated) | 191 |
| TC SV tự viết thêm (added) | 20 |
| TC bị tắt sau audit | 5 |
| TC đã chạy (executed) | 206 |
| Passed | 109 |
| Failed | 97 |
| Blocked | 0 |
| Bug SV quyết định lập | 16 (đã tạo issue: 16) |
<!-- /AUTO:summary -->

Số liệu từ 3 lượt Newman chính thức (report §5). Excel: `excel/23120255_HW06_TestCases.xlsx`, sheet Test Summary Report.

## Chạy lại

Trong `HW06/` (cần `../../eshop-sut/backend` đã `npm install`; lệnh tự khởi động lại backend, chạy trên Windows):

```
npm ci
npm run official:profile -- --force
npm run official:coupon -- --force     # 07:00–24:00 giờ Việt Nam (A-19 của Coupon)
npm run official:order -- --force
```

`--force` ghi đè report trong `newman/official/`. Data-driven bằng Newman và file CSV: `postman/RUNNER.md`.

## Cấu trúc thư mục

```
HW06/
├── 23120255_HW06_Report.md / .pdf   báo cáo chính
├── commit_log.txt                   git commit log
├── README.md                        file này
├── VideoLinks.md                    link video
├── api1-profile/ api2-coupon/ api3-order-status/
│                                    api.toml, assumptions, tc.json, audit, extend_sv, gap_*, fail_facts
├── postman/                         collection, environment, data/coupon_dom.csv, RUNNER.md
├── newman/official/                 report HTML + log của 3 lượt chính thức, lượt data-driven
├── bugs/                            fail_groups.md, BUG-*.md
├── ci/                              CI_CD_Report.md, known_bugs.md
├── excel/                           Excel incremental (từ bản HW03)
├── evidence/                        ảnh
├── skill/                           sơ đồ thiết kế (design.png), báo cáo E2E
├── skills/api-spec-testgen/         Agent Skill (bản nộp)
├── scripts/                         script chạy Newman, gom fail, known_bug, data-driven, số liệu report
├── ai-forms/                        AI-02, AI-03, AI-05 (.md + .pdf)
└── appendix/                        prompt log, ai-outputs/ (output AI đóng băng)
```

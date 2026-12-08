# CI/CD Report – HW06 API Testing

Lê Tấn Hiệp – 23120255. `[...]` là ô chưa điền.

## 1. Cấu hình pipeline

File: `.github/workflows/hw06-newman.yml` (GitHub Actions, repo `ThachHaoo/software-testing-2627`).

| Mục | Cấu hình |
|---|---|
| Kích hoạt | push đổi `HW06/postman/**`, `HW06/package.json`, `HW06/package-lock.json` hoặc file workflow; chạy tay (`workflow_dispatch`) |
| Runner | `ubuntu-latest`, Node 24, `TZ=Asia/Ho_Chi_Minh`, tối đa 15 phút |
| SUT | checkout `tkob-team/eshop-sut` tại SHA đầy đủ của `de0f48f`, `npm ci`, chạy `node server.js` nền, chờ cổng 3000 tối đa 60 giây |
| Test | Newman chạy `00-setup` và 3 folder API với `postman/env.ci.json`, `SKIP_KNOWN_BUGS=true` |
| Kết quả | Có assertion fail → Newman exit 1 → job đỏ. Report HTML và log server được upload thành artifact `hw06-newman-report`, kể cả khi fail |
| Secret | Không dùng; tài khoản trong `env.ci.json` là tài khoản seed công khai của SUT |

## 2. TC đã biết lỗi

EShop có lỗi sẵn nên chạy toàn bộ TC thì pipeline luôn đỏ. TC Failed ở lượt chính thức được gắn `known_bug`; khi `SKIP_KNOWN_BUGS=true` collection bỏ qua chúng. "Pass hết" ở commit A nghĩa là **pass hết trừ các TC này**. Danh sách: `ci/known_bugs.md`.

<!-- AUTO:ci -->
| Chỉ số | Giá trị |
|---|---|
| TC đang bật | 206 |
| TC đã biết lỗi, CI bỏ qua | 96 |
| TC CI thực sự chạy | 110 |
<!-- /AUTO:ci -->

## 3. Hai commit mẫu

| | Commit A – pass hết | Commit B – một TC fail |
|---|---|---|
| Commit | [`6b09901`](https://github.com/ThachHaoo/software-testing-2627/commit/6b09901) | [...] |
| Thay đổi | Gắn `known_bug` cho TC đã biết lỗi (bỏ qua 97 TC, chạy 109), workflow bật `SKIP_KNOWN_BUGS` | Bật lại đúng 1 TC đã biết lỗi: `ORD-SCH-08` (BUG-O01, [issue #325](https://github.com/tkob-team/eshop-sut/issues/325)); bỏ qua 96 TC, chạy 110 |
| Link lượt chạy | [run #6](https://github.com/ThachHaoo/software-testing-2627/actions/runs/47995982024) | [...] |
| Kết quả trên GitHub | Success, 40 giây; 708 request, 1042 assertion, 0 fail | [...] |
| Ảnh | ![CI commit A](ci_run_A.png) | [...] |

## 4. Nhận xét

[...]

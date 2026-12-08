# BUG-C05
- Tiêu đề: [API Coupon] POST /api/apply-coupon bỏ qua xác thực JWT Token (cho phép không gửi token, sai chữ ký, alg:none hoặc sai định dạng Bearer và vẫn áp mã trả 200 OK)
- Severity: Critical
- Priority: High
- Ảnh: `HW06/evidence/bug_C05.png` (SV chụp)
- Issue: [#324](https://github.com/tkob-team/eshop-sut/issues/324)

## Mô tả

Khi gọi `POST /api/apply-coupon` mà không đính kèm header `Authorization` hoặc gửi kèm token JWT không hợp lệ, hệ thống không từ chối yêu cầu bằng mã lỗi xác thực **HTTP 401 Unauthorized** mà vẫn xử lý bình thường và trả về **HTTP 200 OK** kèm thông báo áp dụng mã thành công (`"Áp dụng thành công! Giảm 10%"`).

Hiện tượng này tái hiện trên toàn bộ 8 test case thuộc nhóm C05 với nhiều dạng vi phạm xác thực khác nhau:
- **Không gửi header `Authorization`:** `CPN-STA-06`, `CPN-SCH-09`.
- **Token là chuỗi rác hoặc sai cấu trúc JWT:** `Bearer invalid-token-string` (`CPN-DOM-32`), `Bearer abc.def.ghi` (`CPN-SCH-10`).
- **Token thật bị sửa chữ ký:** thêm ký tự vào cuối chữ ký (`CPN-SEC-01`).
- **Token không có chữ ký (`alg: none`):** payload tự tạo với `id: 999999999` (`CPN-SEC-02`).
- **Sai định dạng header `Authorization`:** gửi token trực tiếp không có tiền tố `Bearer` (`CPN-SEC-03`) hoặc chỉ gửi chữ `Bearer` không kèm token (`CPN-SEC-04`).

Hành vi này vi phạm trực tiếp yêu cầu chức năng **FR-09** điều kiện **C4** (`README:119`: *"Đã đăng nhập: Người dùng phải có JWT Token hợp lệ"*) và yêu cầu bảo mật **SEC-02** (`README:279`: *"Các API có tính bảo mật phải yêu cầu JWT Token hợp lệ"*).

(Ghi nhận thêm từ dữ kiện: lỗi thiếu xác thực này cũng kéo theo hệ quả dây chuyền ở nhóm `C12` gồm `CPN-SEC-05` và `CPN-SV-01` khi hệ thống không chặn yêu cầu ở bước kiểm tra danh tính người dùng).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` để tạo một tài khoản người dùng mới và lấy `user_id` (ví dụ `user_id = 41`).
3. Gửi request `POST http://localhost:3000/api/apply-coupon` với header `Content-Type: application/json`, `X-Student-Id: 23120255` nhưng **không gửi header `Authorization`** (`CPN-STA-06`, `CPN-SCH-09`):
   ```json
   {"code": "SAVE10", "total_amount": 500000, "user_id": 41}
   ```
4. Quan sát HTTP Status Code và nội dung phản hồi (Expected: `401 Unauthorized` và không trả về `discount_amount`, `final_amount`; Actual: `200 OK` với `"success": true`, `"message": "Áp dụng thành công! Giảm 10%"`).
5. Tái hiện tương tự bằng cách gửi header `Authorization` chứa token không hợp lệ như `Bearer invalid-token-string` (`CPN-DOM-32`), `Bearer abc.def.ghi` (`CPN-SCH-10`), token bị sửa chữ ký (`CPN-SEC-01`), token `alg: none` (`CPN-SEC-02`), hoặc thiếu/rỗng giá trị sau `Bearer` (`CPN-SEC-03`, `CPN-SEC-04`).

## Nhận định

- **Quan sát hành vi hộp đen:** Endpoint `POST /api/apply-coupon` chấp nhận và thực thi nghiệp vụ áp mã giảm giá ngay cả khi request không có header `Authorization` hoặc chứa token bị giả mạo/hỏng chữ ký. Điều này cho thấy endpoint này không áp dụng kiểm tra xác thực JWT hợp lệ trước khi xử lý yêu cầu.
- **Tác động:** Bất kỳ client bên ngoài nào chưa đăng nhập hoặc dùng token giả đều có thể gọi trực tiếp API kiểm tra và áp dụng mã giảm giá của hệ thống (đồng thời có thể truyền `user_id` bất kỳ trong body), vi phạm yêu cầu **FR-09** điều kiện **C4** (`README:119`) và **SEC-02** (`README:279`).
- **Lưu ý phạm vi:** Giá trị `discount_amount = -4500000` và `final_amount = 5000000` xuất hiện trong phản hồi của các test case này là dấu hiệu của lỗi tính công thức mã phần trăm thuộc nhóm gốc `C01` (`BUG-C01`).

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C05.

Report:

- api2-coupon: lượt chính thức (SV chạy) 2026-12-08 10:42:49 – `HW06/newman/official/api2-coupon.html`

### C05 – `POST /api/apply-coupon`

- TC (8): CPN-DOM-32, CPN-STA-06, CPN-SEC-01, CPN-SEC-02, CPN-SEC-03, CPN-SEC-04, CPN-SCH-09, CPN-SCH-10
- Nguồn của Expected: FR-09 C4 (README:119), SEC-02 (README:279). Mã 401: A-05, A-06; không có số tiền trong response lỗi: A-03

#### CPN-DOM-32

- Nguồn: FR-09, SEC-02, A-06, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "invalid-token-string"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response
- Assertion fail:
  - `status 401: expected 200 to be one of [ 401 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer invalid-token-str…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 34}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-STA-06

- Nguồn: FR-09, SEC-02, A-05, A-20, A-01, A-22, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); request gửi không có header Authorization
- Request (tc.json): `POST /api/apply-coupon · auth=none · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 401; S-01 giữ nguyên: áp lại có token được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - `status 401: expected 200 to be one of [ 401 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 41}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-01

- Nguồn: SEC-02, FR-09, A-06, A-20, A-01, A-22, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}x"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - `status 401: expected 200 to be one of [ 401 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 47}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-02

- Nguồn: SEC-02, FR-09, A-06, A-20, A-01, A-22, A-02, A-03, A-04
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJpZCI6OTk5OTk5OTk5LCJlbWFpbCI6Im5vYm9keUBleGFtcGxlLmNvbSIsInJvbGUiOiJ1c2VyIn0."} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000); response không chứa SQLITE, node_modules, .js:
- Assertion fail:
  - `status 401: expected 200 to be one of [ 401 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJub25lI…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 48}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-03

- Nguồn: SEC-02, FR-09, A-06, A-20, A-01, A-22, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Request (tc.json): `POST /api/apply-coupon · auth={"raw": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - `status 401: expected 200 to be one of [ 401 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: eyJhbGciOiJIUzI1NiIsInR5…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 49}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-04

- Nguồn: SEC-02, FR-09, A-06, A-20, A-01, A-22, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Request (tc.json): `POST /api/apply-coupon · auth={"raw": "Bearer"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - `status 401: expected 200 to be one of [ 401 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 50}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SCH-09

- Nguồn: FR-09, SEC-02, A-05, A-02, A-03, A-04
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Request (tc.json): `POST /api/apply-coupon · auth=none · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - `status 401: expected 200 to be one of [ 401 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 67}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SCH-10

- Nguồn: FR-09, SEC-02, A-06, A-02, A-03, A-04
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "abc.def.ghi"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - `status 401: expected 200 to be one of [ 401 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer abc.def.ghi
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 68}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

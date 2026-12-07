# BUG-C05

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_C05.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C05.

Report:

- api2-coupon: lượt thử 2026-12-08 01:07:37 – `HW06/newman/_trial/run2/api2-coupon.html` (không commit); lượt chính thức – `HW06/newman/official/api2-coupon.html` (chưa có lúc tạo file này)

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

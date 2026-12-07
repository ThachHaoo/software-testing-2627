# BUG-C06

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_C06.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C06.

Report:

- api2-coupon: lượt thử 2026-12-08 01:07:37 – `HW06/newman/_trial/run2/api2-coupon.html` (không commit); lượt chính thức – `HW06/newman/official/api2-coupon.html` (chưa có lúc tạo file này)

### C06 – `POST /api/apply-coupon`

- TC (10): CPN-DOM-31, CPN-STA-01, CPN-STA-03, CPN-STA-04, CPN-STA-09, CPN-SEC-06, CPN-SEC-07, CPN-SEC-11, CPN-SCH-06, CPN-SV-07
- Nguồn của Expected: A-17 (mỗi lần áp thành công là một lần dùng), cùng FR-09 C5 (README:120); A-15 cho SEC-06, SEC-07, SEC-11, DOM-31; mã 400: A-07

#### CPN-DOM-31

- Nguồn: FR-09, A-15, A-17, A-01, A-22, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); có thêm user B chưa dùng mã; gọi bằng token của A, gửi user_id của B
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}}`
- Expected (đã khoá): Trả 200 với discount_amount = 50000, final_amount = 450000; sau đó user B vẫn áp được SAVE10 (200), còn user A áp lại bị từ chối (400)
- Assertion fail:
  - `đọc lại user A áp lại: status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại user A áp lại: discount_amount not_exists: expected -4500000 to equal undefined`
  - `đọc lại user A áp lại: final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 33}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

Đã gửi (đọc lại user A áp lại):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 32}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-STA-01

- Nguồn: FR-09, A-17, A-01, A-22, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000), 1 lượt mỗi user
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200 (discount_amount = 50000, final_amount = 450000); S-01 ⇒ S-03: áp lại cùng mã bị từ chối 400; lần áp lại có message hoặc error không rỗng
- Assertion fail:
  - `đọc lại áp mã thêm một lần: status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại áp mã thêm một lần: discount_amount not_exists: expected -4500000 to equal undefined`
  - `đọc lại áp mã thêm một lần: final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 36}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

Đã gửi (đọc lại áp mã thêm một lần):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 36}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-STA-03

- Nguồn: FR-09, A-17, A-01, A-22, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu VIP100 (giảm 100.000, ngưỡng 300.000, 2 lượt); đã dùng 1 lượt (S-02)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "VIP100", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Lần hai trả 200 (discount_amount = 100000, final_amount = 400000); S-02 ⇒ S-03: lần ba bị từ chối 400
- Assertion fail:
  - `đọc lại áp lần ba: status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại áp lần ba: discount_amount not_exists: expected 100000 to equal undefined`
  - `đọc lại áp lần ba: final_amount not_exists: expected 400000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "VIP100", "total_amount": 500000, "user_id": 38}
```

Actual:

```
200 OK

{"success":true,"coupon_id":3,"discount_amount":100000,"final_amount":400000,"message":"Áp dụng thành công! Giảm 100,000 ₫"}
```

Đã gửi (đọc lại áp lần ba):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "VIP100", "total_amount": 500000, "user_id": 38}
```

Actual:

```
200 OK

{"success":true,"coupon_id":3,"discount_amount":100000,"final_amount":400000,"message":"Áp dụng thành công! Giảm 100,000 ₫"}
```

#### CPN-STA-04

- Nguồn: FR-09, A-17, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); đã dùng hết 1 lượt (S-03), sau đó đăng nhập lại lấy token mới
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok2}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 400 dù dùng token mới; S-03 giữ nguyên; không có discount_amount và final_amount trong response; gọi lại bằng token cũ cũng trả 400
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`
  - `đọc lại áp lại bằng token cũ: status 400: expected 200 to be one of [ 400 ]`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 39}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

Đã gửi (đọc lại áp lại bằng token cũ):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 39}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-STA-09

- Nguồn: FR-09, A-17, A-01, A-22, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); user A đã dùng hết lượt (S-03), user B chưa dùng
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tokB}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}}`
- Expected (đã khoá): User B được 200 (discount_amount = 50000, final_amount = 450000); user A áp lại vẫn bị từ chối 400
- Assertion fail:
  - `đọc lại user A áp lại: status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại user A áp lại: discount_amount not_exists: expected -4500000 to equal undefined`
  - `đọc lại user A áp lại: final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 45}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

Đã gửi (đọc lại user A áp lại):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 44}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-06

- Nguồn: SEC-02, FR-09, A-15, A-17, A-07, A-01, A-22, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user A đã dùng hết lượt, user B chưa dùng; gọi bằng token của A, gửi user_id của B
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}}`
- Expected (đã khoá): Trả 400; không có discount_amount và final_amount trong response; user B không mất lượt: B áp mã được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 53}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-07

- Nguồn: SEC-02, FR-09, A-15, A-16, A-17, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết lượt
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000}`
- Expected (đã khoá): Trả 400; không có discount_amount và final_amount trong response
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-11

- Nguồn: SEC-05, FR-09, A-07, A-04, A-15, A-17, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết lượt
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": "0 OR 1=0"}`
- Expected (đã khoá): Trả 400 vì user đã dùng hết lượt, user_id không ảnh hưởng kết quả; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": "0 OR 1=0"}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SCH-06

- Nguồn: FR-09, A-17, A-07, A-02, A-03, A-04
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết lượt
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 64}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SV-07

- Nguồn: FR-09, API-5.1, A-07, A-02, A-03, A-17
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết 1 lượt của SAVE10
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}, "max_uses_per_user": 99, "used_count": 0, "is_active": 1}`
- Expected (đã khoá): Trả 400 vì user đã dùng hết lượt theo dữ liệu CSDL, bỏ qua các thuộc tính cấu hình mã giả mạo trong body; không có discount_amount và final_amount trong response
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 75, "max_uses_per_user": 99, "used_count": 0, "is_active": 1}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

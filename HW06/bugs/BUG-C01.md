# BUG-C01

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_C01.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C01.

Report:

- api2-coupon: lượt thử 2026-12-08 01:07:37 – `HW06/newman/_trial/run2/api2-coupon.html` (không commit); lượt chính thức – `HW06/newman/official/api2-coupon.html` (chưa có lúc tạo file này)

### C01 – `POST /api/apply-coupon`

- TC (3): CPN-DOM-01, CPN-DOM-16, CPN-DOM-17
- Nguồn của Expected: FR-09 (README:124, README:126)

#### CPN-DOM-01

- Nguồn: FR-09, API-5.1, A-01, A-22
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 50000, final_amount = 450000; header Content-Type: application/json
- Assertion fail:
  - `discount_amount equals 50000: expected -4500000 to deeply equal 50000`
  - `final_amount equals 450000: expected 5000000 to deeply equal 450000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 3}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-DOM-16

- Nguồn: FR-09, A-01, A-22, A-24
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng: 1%, ngưỡng 100.000
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 300000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 3000, final_amount = 297000
- Assertion fail:
  - `discount_amount equals 3000: expected +0 to deeply equal 3000`
  - `final_amount equals 297000: expected 300000 to deeply equal 297000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN1796666862960", "total_amount": 300000, "user_id": 18}
```

Actual:

```
200 OK

{"success":true,"coupon_id":7,"discount_amount":0,"final_amount":300000,"message":"Áp dụng thành công! Giảm 1%"}
```

#### CPN-DOM-17

- Nguồn: FR-09, A-01, A-22, A-24
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng: 100%, ngưỡng 100.000
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 200000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 200000, final_amount = 0
- Assertion fail:
  - `discount_amount equals 200000: expected -19800000 to deeply equal 200000`
  - `final_amount equals 0: expected 20000000 to deeply equal +0`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN179666686262", "total_amount": 200000, "user_id": 19}
```

Actual:

```
200 OK

{"success":true,"coupon_id":8,"discount_amount":-19800000,"final_amount":20000000,"message":"Áp dụng thành công! Giảm 100%"}
```

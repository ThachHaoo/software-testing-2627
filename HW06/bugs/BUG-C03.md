# BUG-C03

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_C03.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C03.

Report:

- api2-coupon: lượt thử 2026-12-08 01:07:37 – `HW06/newman/_trial/run2/api2-coupon.html` (không commit); lượt chính thức – `HW06/newman/official/api2-coupon.html` (chưa có lúc tạo file này)

### C03 – `POST /api/apply-coupon`

- TC (3): CPN-DOM-04, CPN-DOM-06, CPN-DOM-08
- Nguồn của Expected: FR-09 C3 (README:118 ">= (lớn hơn hoặc bằng)")

#### CPN-DOM-04

- Nguồn: FR-09, A-01, A-22
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 300000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 30000, final_amount = 270000
- Assertion fail:
  - `status 200: expected 400 to be one of [ 200 ]`
  - `discount_amount equals 30000: expected undefined to deeply equal 30000`
  - `final_amount equals 270000: expected undefined to deeply equal 270000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 300000, "user_id": 6}
```

Actual:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}
```

#### CPN-DOM-06

- Nguồn: FR-09, A-01, A-22
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu BIGBUY (giảm 50.000, ngưỡng 500.000)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "BIGBUY", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 50000, final_amount = 450000
- Assertion fail:
  - `status 200: expected 400 to be one of [ 200 ]`
  - `discount_amount equals 50000: expected undefined to deeply equal 50000`
  - `final_amount equals 450000: expected undefined to deeply equal 450000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "BIGBUY", "total_amount": 500000, "user_id": 8}
```

Actual:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 500,000 ₫ để áp dụng mã này"}
```

#### CPN-DOM-08

- Nguồn: FR-09, A-01, A-22
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu VIP100 (giảm 100.000, ngưỡng 300.000, 2 lượt)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "VIP100", "total_amount": 300000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 100000, final_amount = 200000
- Assertion fail:
  - `status 200: expected 400 to be one of [ 200 ]`
  - `discount_amount equals 100000: expected undefined to deeply equal 100000`
  - `final_amount equals 200000: expected undefined to deeply equal 200000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "VIP100", "total_amount": 300000, "user_id": 10}
```

Actual:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}
```

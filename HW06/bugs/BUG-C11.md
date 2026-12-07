# BUG-C11

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_C11.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C11.

Report:

- api2-coupon: lượt thử 2026-12-08 01:07:37 – `HW06/newman/_trial/run2/api2-coupon.html` (không commit); lượt chính thức – `HW06/newman/official/api2-coupon.html` (chưa có lúc tạo file này)

### C11 – `POST /api/apply-coupon`

- TC (1): CPN-DOM-19
- Nguồn của Expected: A-18; README:126 chỉ có phép trừ, không nói khi giảm nhiều hơn tổng

#### CPN-DOM-19

- Nguồn: A-18, A-01, A-22, A-24
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng: giảm 50.000, ngưỡng 0
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 49999, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; final_amount = 0, không âm; discount_amount có type number
- Assertion fail:
  - `final_amount equals 0: expected -1 to deeply equal +0`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN1796666863633", "total_amount": 49999, "user_id": 21}
```

Actual:

```
200 OK

{"success":true,"coupon_id":10,"discount_amount":50000,"final_amount":-1,"message":"Áp dụng thành công! Giảm 50,000 ₫"}
```

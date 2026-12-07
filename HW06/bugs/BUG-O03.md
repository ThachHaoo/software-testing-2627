# BUG-O03

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_O03.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: O03.

Report:

- api3-order-status: lượt thử 2026-12-08 01:08:13 – `HW06/newman/_trial/run2/api3-order-status.html` (không commit); lượt chính thức – `HW06/newman/official/api3-order-status.html` (chưa có lúc tạo file này)

### O03 – `PUT /api/admin/orders/:id/status`

- TC (1): ORD-STA-24
- Nguồn của Expected: FR-10 (README:160, README:162), FR-18 (README:221). Mã 400: A-17

#### ORD-STA-24

- Nguồn: FR-10, FR-18, A-17, A-04, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở canceled
- Request (tc.json): `PUT /api/admin/orders/{{oid}}/status · auth=admin · body: {"status": "delivered"}`
- Expected (đã khoá): Trả 400 vì canceled là trạng thái kết thúc; đọc lại đơn: vẫn là canceled
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại đơn: status equals "canceled": expected 'delivered' to deeply equal 'canceled'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/admin/orders/45/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "delivered"
}
```

Actual:

```
200 OK

{"message":"Order status updated"}
```

Đã gửi (đọc lại đơn):

```
GET http://localhost:3000/api/orders/45
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

{"id":45,"user_id":47,"total_amount":200000,"status":"delivered","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:08:33"}
```

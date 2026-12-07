# BUG-O05

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_O05.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: O05.

Report:

- api3-order-status: lượt thử 2026-12-08 01:08:13 – `HW06/newman/_trial/run2/api3-order-status.html` (không commit); lượt chính thức – `HW06/newman/official/api3-order-status.html` (chưa có lúc tạo file này)

### O05 – `PUT /api/orders/:id/cancel`

- TC (1): ORD-SV-02
- Nguồn của Expected: FR-10 (README:161). Mã 400/403: A-24

#### ORD-SV-02

- Nguồn: FR-10, FR-18, API-4.6, A-04, A-18, A-20, A-24
- Tiền điều kiện: User riêng có một đơn riêng được admin chuyển lần lượt pending -> confirmed -> shipping qua PUT /api/admin/orders/:id/status
- Request (tc.json): `PUT /api/orders/{{oid}}/cancel · auth={"bearer": "{{tok}}"}`
- Expected (đã khoá): Trả 400 hoặc 403 vì đơn đã ở trạng thái shipping nên user không được tự hủy; đọc lại đơn qua GET /api/orders/{{oid}}: vẫn là shipping
- Assertion fail:
  - `status 400/403: expected 200 to be one of [ 400, 403 ]`
  - `đọc lại đơn: status equals "shipping": expected 'canceled' to deeply equal 'shipping'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/orders/73/cancel
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

{"message":"Order canceled successfully"}
```

Đã gửi (đọc lại đơn):

```
GET http://localhost:3000/api/orders/73
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

{"id":73,"user_id":75,"total_amount":200000,"status":"canceled","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:08:42"}
```

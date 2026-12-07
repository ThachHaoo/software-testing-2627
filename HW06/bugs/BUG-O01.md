# BUG-O01

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_O01.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: O01.

Report:

- api3-order-status: lượt thử 2026-12-08 01:08:13 – `HW06/newman/_trial/run2/api3-order-status.html` (không commit); lượt chính thức – `HW06/newman/official/api3-order-status.html` (chưa có lúc tạo file này)

### O01 – `PUT /api/admin/orders/:id/status`

- TC (5): ORD-DOM-17, ORD-SEC-05, ORD-SEC-06, ORD-SEC-07, ORD-SCH-08
- Nguồn của Expected: SEC-03 (README:280), FR-12 (README:177-179). Mã 403: A-07

#### ORD-DOM-17

- Nguồn: FR-18, SEC-03, A-07, A-04, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Request (tc.json): `PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tok}}"} · body: {"status": "confirmed"}`
- Expected (đã khoá): Trả 403 vì user thường không có role admin; đọc lại đơn: vẫn là pending
- Assertion fail:
  - `status 403: expected 200 to be one of [ 403 ]`
  - `đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/admin/orders/17/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

Actual:

```
200 OK

{"message":"Order status updated"}
```

Đã gửi (đọc lại đơn):

```
GET http://localhost:3000/api/orders/17
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

{"id":17,"user_id":19,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:08:21"}
```

#### ORD-SEC-05

- Nguồn: SEC-03, FR-18, A-07, A-04, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending; user B cũng có một đơn pending; gọi bằng token của B lên đơn của A
- Request (tc.json): `PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tokB}}"} · body: {"status": "confirmed"}`
- Expected (đã khoá): Trả 403 vì user B không có role admin; đọc lại: cả đơn A và đơn B vẫn là pending
- Assertion fail:
  - `status 403: expected 200 to be one of [ 403 ]`
  - `đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/admin/orders/51/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

Actual:

```
200 OK

{"message":"Order status updated"}
```

Đã gửi (đọc lại đơn):

```
GET http://localhost:3000/api/orders/51
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

{"id":51,"user_id":53,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:08:35"}
```

#### ORD-SEC-06

- Nguồn: SEC-03, FR-18, A-07, A-04, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Request (tc.json): `PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tok}}"} · body: {"status": "canceled"}`
- Expected (đã khoá): Trả 403 vì user thường không được gọi API Admin, dù đơn pending được phép huỷ; đọc lại đơn: vẫn là pending
- Assertion fail:
  - `status 403: expected 200 to be one of [ 403 ]`
  - `đọc lại đơn: status equals "pending": expected 'canceled' to deeply equal 'pending'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/admin/orders/53/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "canceled"
}
```

Actual:

```
200 OK

{"message":"Order status updated"}
```

Đã gửi (đọc lại đơn):

```
GET http://localhost:3000/api/orders/53
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

{"id":53,"user_id":55,"total_amount":200000,"status":"canceled","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:08:35"}
```

#### ORD-SEC-07

- Nguồn: SEC-03, FR-18, A-07, A-04, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Request (tc.json): `PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tok}}"} · body: {"status": "confirmed", "role": "admin"}`
- Expected (đã khoá): Trả 403 vì vai trò lấy từ token, không lấy từ body; đọc lại đơn: vẫn là pending
- Assertion fail:
  - `status 403: expected 200 to be one of [ 403 ]`
  - `đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/admin/orders/54/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed",
  "role": "admin"
}
```

Actual:

```
200 OK

{"message":"Order status updated"}
```

Đã gửi (đọc lại đơn):

```
GET http://localhost:3000/api/orders/54
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

{"id":54,"user_id":56,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:08:36"}
```

#### ORD-SCH-08

- Nguồn: SEC-03, A-07, A-02, A-03, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Request (tc.json): `PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tok}}"} · body: {"status": "confirmed"}`
- Expected (đã khoá): Trả 403; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - `status 403: expected 200 to be one of [ 403 ]`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/admin/orders/70/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

Actual:

```
200 OK

{"message":"Order status updated"}
```

# BUG-O01

- Tiêu đề: [API Admin Orders] PUT /api/admin/orders/:id/status cho phép tài khoản user thường cập nhật trạng thái đơn hàng (trả 200 OK thay vì 403)
- Severity: Critical
- Priority: High
- Ảnh: `HW06/evidence/bug_O01.png` (SV chụp)
- Issue: [#325](https://github.com/tkob-team/eshop-sut/issues/325)

## Mô tả

Khi tài khoản người dùng thường (`role = "user"`) đã đăng nhập gọi API quản trị `PUT /api/admin/orders/:id/status` để thay đổi trạng thái đơn hàng, hệ thống không từ chối bằng mã lỗi phân quyền **HTTP 403 Forbidden** mà vẫn thực thi thành công, trả về **HTTP 200 OK** (`{"message":"Order status updated"}`) và cập nhật trạng thái đơn hàng trong CSDL.

Hiện tượng này tái hiện nhất quán trên toàn bộ 5 test case thuộc nhóm O01:

- **User thường tự cập nhật đơn của chính mình từ `pending` sang `confirmed` (`ORD-DOM-17`, `ORD-SCH-08`) hoặc `canceled` (`ORD-SEC-06`):** hệ thống đều trả `200 OK` và đọc lại qua `GET /api/orders/:id` xác nhận trạng thái đơn đã đổi sang `confirmed` / `canceled`.
- **User thường B cập nhật trạng thái đơn hàng của user khác (`ORD-SEC-05`):** gọi bằng token của user B lên đơn hàng `pending` của user A vẫn trả `200 OK` và đổi trạng thái đơn của A thành `confirmed`.
- **User thường gửi kèm `"role": "admin"` trong body (`ORD-SEC-07`):** hệ thống vẫn trả `200 OK` và chuyển đơn sang `confirmed`.

Hành vi này vi phạm trực tiếp yêu cầu chức năng **FR-12** (`README:176`: *"Phân hệ Admin chỉ dành cho tài khoản có `role = 'admin'`. Tất cả các API Admin (`/api/admin/*`) ... đều phải yêu cầu: 1. Token JWT hợp lệ. 2. `role = 'admin'` trong Token"*) và yêu cầu bảo mật **SEC-03** (`README:280`: *"API Admin phải kiểm tra `role = 'admin'` trong Token, không chỉ kiểm tra sự tồn tại của Token"*).

(Ghi nhận thêm từ `fail_groups.md`: lỗi thiếu kiểm tra phân quyền này cũng kéo theo hệ quả dây chuyền ở nhóm `O02` gồm `ORD-SEC-08`, `ORD-SEC-09` và `ORD-SV-03` khi hệ thống không chặn yêu cầu ngay tại bước kiểm tra quyền truy cập).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng thường (`role = "user"`), lấy JWT `token`, sau đó tạo một đơn hàng ở trạng thái `pending` (ví dụ `id = 17` trong `ORD-DOM-17`).
3. Gửi request `PUT http://localhost:3000/api/admin/orders/17/status` kèm header `Authorization: Bearer <token>` (của tài khoản `role = "user"`), `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON:

```json
{
  "status": "confirmed"
}
```

4. Quan sát HTTP Status Code và nội dung phản hồi (Expected: `403 Forbidden`; Actual: `200 OK` với `{"message":"Order status updated"}`).
5. Gọi `GET http://localhost:3000/api/orders/17` với token của chủ đơn để kiểm tra lại trạng thái đơn hàng (Actual: `"status": "confirmed"`).
6. Tái hiện tương tự khi dùng token của một user thường B khác để cập nhật đơn của user A (`ORD-SEC-05`), hoặc cập nhật sang `"canceled"` (`ORD-SEC-06`).

## Nhận định

- **Quan sát hành vi hộp đen:** Endpoint `PUT /api/admin/orders/:id/status` chấp nhận mọi JWT token của người dùng thường (kể cả khi user đó không phải chủ đơn hàng như ở `ORD-SEC-05`), cho thấy API không kiểm tra ràng buộc `role = 'admin'` của token trước khi cho phép thay đổi trạng thái đơn hàng.
- **Tác động:** Mọi người dùng thông thường đã đăng nhập đều có thể gọi trực tiếp API quản trị để tự ý chuyển trạng thái đơn hàng từ `pending` sang `confirmed` hoặc `canceled` cho chính mình lẫn cho người dùng khác (`ORD-DOM-17`, `ORD-SEC-05`, `ORD-SEC-06`, `ORD-SEC-07`, `ORD-SCH-08`), vi phạm nghiêm trọng **FR-12** (`README:177-179`) và **SEC-03** (`README:280`).

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: O01.

Report:

- api3-order-status: lượt chính thức (SV chạy) 2026-12-08 01:33:30 – `HW06/newman/official/api3-order-status.html`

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

{"id":17,"user_id":19,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:34"}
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

{"id":51,"user_id":53,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:44"}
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

{"id":53,"user_id":55,"total_amount":200000,"status":"canceled","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:44"}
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

{"id":54,"user_id":56,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:45"}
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

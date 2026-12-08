# BUG-O03

- Tiêu đề: [API Admin Orders] PUT /api/admin/orders/:id/status cho phép Admin chuyển đơn hàng đã ở trạng thái kết thúc `canceled` sang `delivered` (trả 200 OK thay vì 400)
- Severity: High
- Priority: High
- Ảnh: `HW06/evidence/bug_O03.png` (SV chụp)
- Issue: [#326](https://github.com/tkob-team/eshop-sut/issues/326)

## Mô tả

Khi tài khoản quản trị (`role = "admin"`) gọi API `PUT /api/admin/orders/:id/status` với body `{"status": "delivered"}` đối với một đơn hàng đã ở trạng thái kết thúc `canceled`, hệ thống không từ chối bằng mã lỗi **HTTP 400 Bad Request** mà vẫn chấp nhận cập nhật, trả về **HTTP 200 OK** (`{"message":"Order status updated"}`) và ghi đè trạng thái đơn hàng thành `delivered` trong CSDL.

Hiện tượng này thể hiện rõ ở test case `ORD-STA-24` thuộc nhóm O03: với đơn hàng `id = 45` của người dùng thường đang ở trạng thái `canceled`, request cập nhật sang `delivered` bằng token Admin trả về `200 OK`, và khi đọc lại qua `GET /api/orders/45` thì trường `"status"` đã chuyển sang `"delivered"`.

Hành vi này vi phạm trực tiếp quy tắc máy trạng thái đơn hàng (Order State Machine) tại yêu cầu chức năng **FR-10** (`README:160, 162`: *"Trạng thái `delivered` và `canceled` là trạng thái kết thúc — không được phép chuyển sang bất kỳ trạng thái nào khác"* và *"Mọi chuyển đổi không hợp lệ phải trả về lỗi với thông báo phù hợp"*) cùng yêu cầu **FR-18** (`README:221`: *"Admin có thể chuyển đổi trạng thái đơn hàng theo đúng State Machine đã định nghĩa ở FR-10"*).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Tạo một tài khoản người dùng thường, tạo một đơn hàng ở trạng thái `pending` và hủy đơn hàng đó để đưa về trạng thái `canceled` (ví dụ `id = 45` trong `ORD-STA-24`).
3. Gọi `POST /api/login` bằng tài khoản quản trị (`admin@eshop.com`) để lấy JWT `token` của Admin.
4. Gửi request `PUT http://localhost:3000/api/admin/orders/45/status` kèm header `Authorization: Bearer <admin_token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON:

```json
{
  "status": "delivered"
}
```

5. Quan sát HTTP Status Code và nội dung phản hồi (Expected: `400 Bad Request`; Actual: `200 OK` với `{"message":"Order status updated"}`).
6. Gọi `GET http://localhost:3000/api/orders/45` với token hợp lệ để kiểm tra lại trạng thái đơn hàng (Actual: `"status": "delivered"`).

## Nhận định

- **Quan sát hành vi hộp đen:** Endpoint `PUT /api/admin/orders/:id/status` không kiểm tra ràng buộc bất biến của trạng thái kết thúc `canceled` trước khi cập nhật, cho phép chuyển thẳng từ `canceled` sang `delivered` mà không báo lỗi chuyển đổi trạng thái không hợp lệ.
- **Tác động:** Làm phá vỡ tính toàn vẹn của máy trạng thái đơn hàng theo **FR-10** (`README:160, 162`) và **FR-18** (`README:221`), đồng thời có thể làm sai lệch số liệu thống kê doanh thu trên Dashboard (**FR-13** tính tổng `total_amount` của các đơn có `status = 'delivered'`).

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: O03.

Report:

- api3-order-status: lượt chính thức (SV chạy) 2026-12-08 01:33:30 – `HW06/newman/official/api3-order-status.html`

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

{"id":45,"user_id":47,"total_amount":200000,"status":"delivered","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:42"}
```

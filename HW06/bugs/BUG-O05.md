# BUG-O05

- Tiêu đề: [API Orders] PUT /api/orders/:id/cancel cho phép người dùng tự hủy đơn hàng đã ở trạng thái `shipping` (trả 200 OK thay vì 400/403)
- Severity: High
- Priority: High
- Ảnh: `HW06/evidence/bug_O05.png` (SV chụp)
- Issue: [#327](https://github.com/tkob-team/eshop-sut/issues/327)

## Mô tả

Khi tài khoản người dùng thường (`role = "user"`) gọi API `PUT /api/orders/:id/cancel` để hủy một đơn hàng của chính mình nhưng đơn đã được chuyển sang trạng thái `shipping`, hệ thống không từ chối bằng mã lỗi **HTTP 400 Bad Request** hoặc **HTTP 403 Forbidden** mà vẫn thực thi thành công, trả về **HTTP 200 OK** (`{"message":"Order canceled successfully"}`) và đổi trạng thái đơn hàng thành `canceled`.

Hiện tượng này thể hiện rõ ở test case `ORD-SV-02` thuộc nhóm O05: với đơn hàng `id = 73` đã được Admin chuyển lần lượt từ `pending` sang `confirmed` và sang `shipping`, khi chủ đơn hàng gọi `PUT /api/orders/73/cancel` bằng token của mình, hệ thống trả về `200 OK` và đọc lại qua `GET /api/orders/73` ghi nhận `"status": "canceled"`.

Hành vi này vi phạm trực tiếp ràng buộc phân quyền thao tác theo trạng thái trong yêu cầu chức năng **FR-10** (`README:161–162`: *"Khi đơn hàng đã ở trạng thái `shipping`, User không được phép tự hủy — chỉ Admin mới có thể thao tác"* và *"Mọi chuyển đổi không hợp lệ phải trả về lỗi với thông báo phù hợp"*).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng thường (`role = "user"`), lấy JWT `token`, sau đó tạo một đơn hàng ở trạng thái `pending` (ví dụ `id = 73` trong `ORD-SV-02`).
3. Đăng nhập bằng tài khoản Admin (`admin@eshop.com`) và gọi `PUT /api/admin/orders/73/status` hai lần để chuyển trạng thái đơn hàng từ `pending` sang `confirmed`, rồi từ `confirmed` sang `shipping`.
4. Dùng token của tài khoản người dùng thường (chủ đơn hàng), gửi request `PUT http://localhost:3000/api/orders/73/cancel` kèm header `Authorization: Bearer <token>` và `X-Student-Id: 23120255`.
5. Quan sát HTTP Status Code và nội dung phản hồi (Expected: `400 Bad Request` hoặc `403 Forbidden`; Actual: `200 OK` với `{"message":"Order canceled successfully"}`).
6. Gọi `GET http://localhost:3000/api/orders/73` với token của chủ đơn để kiểm tra lại trạng thái đơn hàng (Actual: `"status": "canceled"`).

## Nhận định

- **Quan sát hành vi hộp đen:** Khi người dùng thường (chủ đơn hàng) gọi `PUT /api/orders/:id/cancel` đối với đơn hàng đang ở trạng thái `shipping`, hệ thống vẫn chấp nhận yêu cầu và trả về `200 OK` (`{"message":"Order canceled successfully"}`) kèm cập nhật trạng thái đơn sang `canceled` (giả thuyết khả dĩ là endpoint chưa kiểm tra ràng buộc điều kiện trạng thái đơn phải ở `pending` hoặc `confirmed` trước khi cho phép chủ đơn hủy).
- **Tác động:** Người dùng có thể tự hủy đơn hàng ngay cả khi đơn đã được bàn giao vận chuyển (`shipping`), vi phạm quy trình xử lý đơn hàng tại **FR-10** (`README:161`) và gây sai lệch trong quản lý giao nhận thực tế.

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: O05.

Report:

- api3-order-status: lượt chính thức (SV chạy) 2026-12-08 01:33:30 – `HW06/newman/official/api3-order-status.html`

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

{"id":73,"user_id":75,"total_amount":200000,"status":"canceled","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:49"}
```

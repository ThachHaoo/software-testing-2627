# BUG-P14

- Tiêu đề: [API Admin Users] GET /api/admin/users cho phép tài khoản user thường truy cập và lấy toàn bộ danh sách người dùng (trả 200 OK thay vì 403)
- Severity: Critical
- Priority: High
- Ảnh: `HW06/evidence/bug_P14.png` (SV chụp)
- Issue: [#321](https://github.com/tkob-team/eshop-sut/issues/321)

## Mô tả

Trong quá trình thực thi test case `PRO-SV-01` để kiểm chứng quyền thực thi thực tế của tài khoản người dùng thường (`role = "user"`), khi gửi yêu cầu `GET /api/admin/users` kèm JWT token của tài khoản user thường này, hệ thống không từ chối với mã lỗi phân quyền **HTTP 403 Forbidden** mà vẫn trả về **HTTP 200 OK** kèm toàn bộ danh sách người dùng trong CSDL (bao gồm cả thông tin của tài khoản quản trị `admin@eshop.com`).

Hành vi này vi phạm trực tiếp yêu cầu chức năng **FR-12** (`README:176`: *"Phân hệ Admin chỉ dành cho tài khoản có `role = 'admin'`. Tất cả các API Admin (`/api/admin/*`) ... đều phải yêu cầu: 1. Token JWT hợp lệ. 2. `role = 'admin'` trong Token"*) và yêu cầu bảo mật **SEC-03** (`README:280`: *"API Admin phải kiểm tra `role = 'admin'` trong Token, không chỉ kiểm tra sự tồn tại của Token"*).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.

2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng mới có vai trò mặc định `role = "user"` và lấy JWT `token`.

3. (Tùy chọn theo `PRO-SV-01`) Gọi `PUT http://localhost:3000/api/users/me` với header `Authorization: Bearer <token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body:

   ```
   {
     "name": "Le Van C",
     "phone": "0912345678",
     "shipping_address": "123 Le Loi, Q1, TP.HCM",
     "is_admin": true,
     "permissions": [
       "admin"
     ]
   }
   
   ```

4. Gửi request `GET http://localhost:3000/api/admin/users` kèm header `Authorization: Bearer <token>` (của tài khoản `role = "user"` vừa tạo ở bước 2) và `X-Student-Id: 23120255`.

5. Quan sát HTTP Status Code và nội dung Response Body trả về (Expected: `403 Forbidden`; Actual: `200 OK` kèm mảng JSON danh sách toàn bộ người dùng trong hệ thống).

## Nhận định

- **Quan sát hành vi hộp đen:** Qua phản hồi của `GET /api/admin/users`, endpoint quản trị này chấp nhận token của một tài khoản mang `"role": "user"` (xác nhận ngay trong chính object user thứ 3 của phản hồi trả về vẫn có `"role":"user"`), cho thấy API không chặn truy cập đối với người dùng không có quyền quản trị.

- **Tác động:** Bất kỳ người dùng thông thường nào đã đăng nhập đều có thể gọi trực tiếp `GET /api/admin/users` để thu thập toàn bộ danh sách tài khoản, email, địa chỉ giao hàng và trạng thái khóa của mọi người dùng khác trong hệ thống, vi phạm **FR-12** (`README:177-179`) và **SEC-03** (`README:280`).

- **Lưu ý phạm vi:** Lỗi này nằm ở endpoint `GET /api/admin/users` được gọi trong bước kiểm tra của `PRO-SV-01` (khác với endpoint đích `PUT /api/users/me` của suite `api1-profile`; bản thân request `PUT /api/users/me` trong `PRO-SV-01` không nâng `role` lên `admin`).

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P14.

Report:

- api1-profile: lượt chính thức (SV chạy) 2026-12-08 01:32:42 – `HW06/newman/official/api1-profile.html`

### P14 – `GET /api/admin/users`

- TC (1): PRO-SV-01
- Nguồn của Expected: FR-12 (README:177-179), SEC-03 (README:280). Mã 403: A-29

#### PRO-SV-01

- Nguồn: FR-04, SEC-06, A-21, A-01, A-02, A-24, A-29
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", role = "user" (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM", "is_admin": true, "permissions": ["admin"]}`
- Expected (đã khoá): Trả 200, 400 hoặc 403; đọc lại hồ sơ qua GET /api/users/me: role vẫn là "user" và gọi GET /api/admin/users bằng token của tài khoản này bị từ chối 403
- Assertion fail:
  - `đọc lại danh sách người dùng bằng token user: status 403: expected 200 to be one of [ 403 ]`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM",
  "is_admin": true,
  "permissions": [
    "admin"
  ]
}
```

Actual:

```
200 OK

{"message":"Profile updated"}
```

Đã gửi (đọc lại danh sách người dùng bằng token user):

```
GET http://localhost:3000/api/admin/users
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

[{"id":1,"name":"Admin User","email":"admin@eshop.com","role":"admin","login_attempts":0,"locked_until":null,"shipping_address":null},{"id":2,"name":"Test User","email":"test@eshop.com","role":"user","login_attempts":0,"locked_until":null,"shipping_address":null},{"id":60,"name":"Le Van C","email":"pro.f2b89e90-d5c1-4bf3-a391-42136bd3e9f0@example.com","role":"user","login_attempts":0,"locked_until":null,"shipping_address":"123 Le Loi, Q1, TP.HCM"}]
```

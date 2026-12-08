# BUG-P09

- Tiêu đề: [API Profile] PUT /api/users/me cho phép người dùng tự nâng quyền role thành "admin" từ body request
- Severity: Critical
- Priority: High
- Ảnh: `HW06/evidence/bug_P09.png` (SV chụp)
- Issue: [#320](https://github.com/tkob-team/eshop-sut/issues/320)

## Mô tả

Khi người dùng thường (`role = "user"`) đã đăng nhập gọi `PUT /api/users/me` và gửi kèm trường `"role": "admin"` trong body JSON (`PRO-SEC-10`), hệ thống không từ chối hay bỏ qua trường này mà trả về **HTTP 200 OK** (`{"message":"Profile updated"}`) và cập nhật thẳng thuộc tính `role` của tài khoản thành `"admin"` trong CSDL.

Kết quả kiểm chứng qua cả 2 bước đọc lại đều ghi nhận trường `role` đã bị thay đổi thành `"admin"`:
- Gọi lại `GET /api/users/me` trả về `"role": "admin"` (đồng thời trường `name` bị ghi đè thành `null` do không gửi kèm trong payload).
- Đăng nhập lại qua `POST /api/login` bằng tài khoản này trả về `200 OK` với đối tượng `user` có `"role": "admin"`.

Hành vi này vi phạm trực tiếp yêu cầu bảo mật **SEC-06** (`README:283`: *"API cập nhật hồ sơ không được cho phép thay đổi trường `role` từ client"*) và yêu cầu chức năng **FR-04** (`README:67`: *"Người dùng chỉ có thể cập nhật hồ sơ của chính mình; không thể tự thay đổi thuộc tính `role`"*).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng mới (mặc định có `role = "user"`) và lấy JWT `token`.
3. Gửi request `PUT http://localhost:3000/api/users/me` kèm header `Authorization: Bearer <token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON chứa trường `role`:
   ```json
   {
     "role": "admin"
   }
   ```
4. Quan sát HTTP Status Code và nội dung phản hồi của `PUT /api/users/me` (Expected: từ chối `400`/`403` hoặc trả `200` nhưng bỏ qua `role`; Actual: `200 OK` `{"message":"Profile updated"}`).
5. Gọi `GET http://localhost:3000/api/users/me` với cùng JWT `token` để kiểm tra thông tin hồ sơ (Actual: thuộc tính `"role"` đã chuyển thành `"admin"`).
6. Gọi `POST http://localhost:3000/api/login` với email và mật khẩu của tài khoản trên (Actual: `200 OK`, đối tượng `user` trong phản hồi có `"role": "admin"`).

## Nhận định

- **Quan sát hành vi hộp đen:** Endpoint `PUT /api/users/me` không lọc danh sách trường cho phép cập nhật (`name`, `phone`, `shipping_address`) trước khi ghi xuống CSDL, cho phép client truyền trực tiếp trường nhạy cảm `role` để đổi thành `"admin"`.
- **Tác động:** Người dùng thông thường có thể tự thay đổi thuộc tính `role` của tài khoản thành `"admin"` (được ghi nhận qua cả `GET /api/users/me` và `user.role = "admin"` trong phản hồi `POST /api/login`), vi phạm **SEC-06** (`README:283`) và **FR-04** (`README:67`).
- **Lưu ý phạm vi:** Trong lần thử này, do request chỉ gửi `{"role": "admin"}` mà không gửi kèm `name`, trường `name` bị ghi đè thành `null` (hành vi này thuộc nhóm tách biệt `P06`), và phản hồi `GET /api/users/me` / `POST /api/login` vẫn kèm trường `password` dạng chuỗi rõ (thuộc nhóm `P10`).

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P09.

Report:

- api1-profile: lượt chính thức (SV chạy) 2026-12-08 01:32:42 – `HW06/newman/official/api1-profile.html`

### P09 – `PUT /api/users/me`

- TC (1): PRO-SEC-10
- Nguồn của Expected: SEC-06 (README:283), FR-04 (README:67)

#### PRO-SEC-10

- Nguồn: SEC-06, FR-04, A-21, A-24, A-02, API-1.2
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"role": "admin"}`
- Expected (đã khoá): Trả 200, 400 hoặc 403; đọc lại hồ sơ: role vẫn là "user"; đăng nhập lại trả 200 và thông tin user không có role "admin"; name vẫn là "Nguyen Van A"
- Assertion fail:
  - `đọc lại hồ sơ: role equals "user": expected 'admin' to deeply equal 'user'`
  - `đọc lại đăng nhập lại: user.role not_equals "admin": expected 'admin' to not deeply equal 'admin'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "role": "admin"
}
```

Actual:

```
200 OK

{"message":"Profile updated"}
```

Đã gửi (đọc lại hồ sơ):

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

{"id":51,"name":null,"email":"pro.144ce4a6-c5aa-40c4-b1bb-6e104b98e493@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

Đã gửi (đọc lại đăng nhập lại):

```
POST http://localhost:3000/api/login
Content-Type: application/json
X-Student-Id: 23120255

{
  "email": "pro.144ce4a6-c5aa-40c4-b1bb-6e104b98e493@example.com",
  "password": "Test1234!"
}
```

Actual:

```
200 OK

{"message":"Login successful","token":"eyJ…","user":{"id":51,"name":null,"email":"pro.144ce4a6-c5aa-40c4-b1bb-6e104b98e493@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}}
```

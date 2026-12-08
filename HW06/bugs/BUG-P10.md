# BUG-P10

- Tiêu đề: [API Users Profile] GET /api/users/me trả về nguyên văn trường `password` của người dùng trong response JSON
- Severity: High
- Priority: High
- Ảnh: `HW06/evidence/bug_P10.png` (SV chụp)
- Issue: [#329](https://github.com/tkob-team/eshop-sut/issues/329)

## Mô tả

Khi người dùng đã đăng nhập gọi API đọc thông tin hồ sơ cá nhân `GET /api/users/me`, hệ thống trả về đối tượng JSON đại diện cho tài khoản kèm theo thuộc tính `"password"` chứa nguyên văn chuỗi mật khẩu đã đăng ký (`"Test1234!"`) thay vì loại bỏ hoặc ẩn trường nhạy cảm này khỏi dữ liệu phản hồi.

Hiện tượng này thể hiện rõ ở test case `PRO-SCH-03` thuộc nhóm P10: sau khi tài khoản `id = 55` đăng ký với mật khẩu `Test1234!`, đăng nhập và cập nhật hồ sơ qua `PUT /api/users/me` thành công (`200 OK`), request đọc lại hồ sơ `GET /api/users/me` trả về đầy đủ cả thuộc tính `"password":"Test1234!"` trong response body.

Hành vi này trái với giả định **A-04** (quy định schema phản hồi của `GET /api/users/me` không được chứa các trường nhạy cảm như `password`, `resetToken` và không được chứa chuỗi mật khẩu của tài khoản trong nội dung trả về).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` để tạo một tài khoản người dùng mới với mật khẩu `Test1234!`, sau đó gọi `POST /api/login` để lấy JWT `token` (ví dụ tài khoản `id = 55` trong `PRO-SCH-03`).
3. Gửi request `PUT http://localhost:3000/api/users/me` kèm header `Authorization: Bearer <token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON:

```json
{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

4. Quan sát phản hồi của `PUT /api/users/me` (`200 OK` với `{"message":"Profile updated"}`).
5. Gọi tiếp request `GET http://localhost:3000/api/users/me` kèm header `Authorization: Bearer <token>` và `X-Student-Id: 23120255`.
6. Quan sát Response Body trả về (Expected: đối tượng JSON thông tin hồ sơ không tồn tại trường `password` và không chứa chuỗi `Test1234!`; Actual: `200 OK` kèm trường `"password":"Test1234!"` hiển thị công khai trong JSON).

## Nhận định

- **Quan sát hành vi hộp đen:** Endpoint `GET /api/users/me` trả về toàn bộ các cột của bản ghi người dùng dưới dạng JSON mà không lọc bỏ trường `password` trước khi gửi phản hồi về phía client.
- **Tác động:** Làm lộ thông tin xác thực nhạy cảm (mật khẩu dạng rõ) qua giao tiếp mạng, nhật ký trình duyệt hoặc công cụ gỡ lỗi phía client, gia tăng rủi ro chiếm đoạt tài khoản nếu phiên làm việc hoặc lưu lượng phản hồi bị rò rỉ, đồng thời trái với giả định **A-04**.

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P10.

Report:

- api1-profile: lượt chính thức (SV chạy) 2026-12-08 01:32:42 – `HW06/newman/official/api1-profile.html`

### P10 – `GET /api/users/me`

- TC (1): PRO-SCH-03
- Nguồn của Expected: A-04; README:226 chỉ nói về danh sách người dùng của admin

#### PRO-SCH-03

- Nguồn: A-04, A-01, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 200; response của PUT và của GET đọc lại đều đúng schema, không có field password, resetToken và không chứa chuỗi mật khẩu của tài khoản
- Assertion fail:
  - `đọc lại hồ sơ: password not_exists: expected 'Test1234!' to equal undefined`
  - `đọc lại hồ sơ: body không chứa Test1234!: expected '{"id":55,"name":"Le Van C","email":"p…' to not include 'Test1234!'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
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

{"id":55,"name":"Le Van C","email":"pro.b8fe4712-be02-4004-aff4-1589c7c7e73c@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}
```

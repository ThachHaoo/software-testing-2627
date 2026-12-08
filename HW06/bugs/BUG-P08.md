# BUG-P08

- Tiêu đề: [API Users Profile] PUT /api/users/me và GET /api/users/me vẫn chấp nhận JWT token của tài khoản đã bị xóa (trả 200 OK thay vì 401)
- Severity: High
- Priority: High
- Ảnh: `HW06/evidence/bug_P08.png` (SV chụp)
- Issue: [#331](https://github.com/tkob-team/eshop-sut/issues/331)

## Mô tả

Khi một tài khoản người dùng đã đăng nhập (nhận JWT token) nhưng sau đó bị Admin xóa khỏi hệ thống, nếu client tiếp tục sử dụng JWT token cũ đó để gọi `PUT /api/users/me` hoặc `GET /api/users/me`, hệ thống không từ chối bằng mã lỗi xác thực **HTTP 401 Unauthorized** mà vẫn chấp nhận token hợp lệ về mặt chữ ký và trả về **HTTP 200 OK**.

Hiện tượng này thể hiện rõ ở test case `PRO-STA-07` thuộc nhóm P08:

- Khi gửi `PUT /api/users/me` bằng token của tài khoản đã bị xóa với dữ liệu cập nhật hợp lệ, backend trả về `200 OK` (`{"message":"Profile updated"}`) thay vì từ chối `401`.
- Khi gọi tiếp `GET /api/users/me` bằng chính token cũ đó để đọc lại hồ sơ, backend tiếp tục trả về `200 OK` kèm body rỗng thay vì trả về `401`.

Hành vi này trái với giả định **A-11** (mở rộng cho yêu cầu bảo mật **SEC-02** tại `README:279`), trong đó quy định rằng token gắn với tài khoản không còn tồn tại trong CSDL phải bị coi là không hợp lệ và bị từ chối bằng mã lỗi `401`.

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng thường và lưu lại JWT `token` của tài khoản này.
3. Đăng nhập bằng tài khoản Admin (`admin@eshop.com`) và gọi API xóa người dùng đối với tài khoản vừa tạo ở bước 2 (đưa hệ thống về trạng thái tiền điều kiện S-04 của `PRO-STA-07`).
4. Sử dụng lại JWT `token` cũ của tài khoản đã bị xóa để gửi request `PUT http://localhost:3000/api/users/me` kèm header `Authorization: Bearer <deleted_user_token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON:

```json
{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

5. Quan sát HTTP Status Code và nội dung phản hồi (Expected: `401 Unauthorized`; Actual: `200 OK` với `{"message":"Profile updated"}`).
6. Tiếp tục dùng token cũ đó gửi `GET http://localhost:3000/api/users/me` kèm header `Authorization: Bearer <deleted_user_token>` và `X-Student-Id: 23120255` (Expected: `401 Unauthorized`; Actual: `200 OK` với body rỗng).

## Nhận định

- **Quan sát hành vi hộp đen:** Các endpoint `PUT /api/users/me` và `GET /api/users/me` chỉ xác thực chữ ký và thời hạn của JWT token ở tầng middleware mà không đối chiếu xem bản ghi người dùng tương ứng trong CSDL còn tồn tại hay không (dẫn đến việc `PUT` vẫn báo cập nhật thành công và `GET` trả về `200 OK` với body rỗng khi không tìm thấy bản ghi).
- **Tác động:** Token của tài khoản đã bị Admin thu hồi hoặc xóa khỏi hệ thống vẫn vượt qua bước kiểm tra xác thực trong suốt thời gian sống của JWT, làm sai lệch phản hồi API và trái với giả định **A-11** (chi tiết hóa yêu cầu **SEC-02**).

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P08.

Report:

- api1-profile: lượt chính thức (SV chạy) 2026-12-08 01:32:42 – `HW06/newman/official/api1-profile.html`

### P08 – `PUT /api/users/me, GET /api/users/me`

- TC (1): PRO-STA-07
- Nguồn của Expected: A-11; README:279 (SEC-02) không nói token này còn hợp lệ không

#### PRO-STA-07

- Nguồn: SEC-02, A-11
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, sau đó bị admin xoá; client còn giữ token cũ (S-04)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 401; danh sách người dùng của admin không có email của tài khoản đã xoá; GET /api/users/me bằng token cũ trả 401
- Assertion fail:
  - `status 401: expected 200 to be one of [ 401 ]`
  - `đọc lại hồ sơ bằng token cũ: status 401: expected 200 to be one of [ 401 ]`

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

Đã gửi (đọc lại hồ sơ bằng token cũ):

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

Actual:

```
200 OK

(body rỗng)
```

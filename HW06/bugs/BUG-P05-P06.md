# BUG-P05-P06

- Tiêu đề: [API Users Profile] PUT /api/users/me ghi đè thành `null` đối với các trường không truyền lên hoặc khi gửi body dạng mảng JSON (trả 200 OK thay vì giữ nguyên giá trị cũ / từ chối 400)
- Severity: High
- Priority: High
- Ảnh: `HW06/evidence/bug_P05-P06.png` (SV chụp)
- Issue: [#330](https://github.com/tkob-team/eshop-sut/issues/330)

## Mô tả

Khi gọi API cập nhật hồ sơ cá nhân `PUT /api/users/me`, hệ thống xử lý sai dữ liệu đầu vào trong hai trường hợp thuộc nhóm P05 và P06 (đối chiếu theo bộ giả định `A-10` và `A-18`):

- **Cập nhật thiếu trường (cập nhật một phần) làm mất dữ liệu cũ thành `null` (nhóm P06, giả định `A-18`):**
  - Khi tài khoản đã có đầy đủ thông tin (`name = "Tran Thi B"`, `phone = "0987654321"`, `shipping_address = "45 Nguyen Hue, Q1, TP.HCM"`) gửi request chỉ cập nhật một trường `{"name": "Le Van C"}` (`PRO-DOM-28`), API trả về **HTTP 200 OK** (`{"message":"Profile updated"}`), nhưng khi đọc lại qua `GET /api/users/me`, hai trường không gửi lên là `phone` và `shipping_address` đều bị ghi đè thành `null`.
  - Khi gửi body rỗng `{}` (`PRO-DOM-29`) hoặc chỉ gửi thuộc tính ngoài danh sách cập nhật như `{"role": "admin"}` (`PRO-SEC-10`), toàn bộ các trường `name`, `phone`, `shipping_address` không có trong body đều bị xóa trắng thành `null`.
- **Chấp nhận payload là mảng JSON thay vì JSON object và xóa trắng các trường thành `null` (nhóm P05, giả định `A-10`):**
  - Khi gửi body là một mảng JSON `[{"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}]` (`PRO-DOM-31`), API không từ chối bằng **HTTP 400 Bad Request** mà vẫn trả về **HTTP 200 OK** (`{"message":"Profile updated"}`) và làm trường `name` ban đầu (`"Nguyen Van A"`) bị ghi đè thành `null`.

Hành vi này trái với giả định **A-10** (yêu cầu từ chối payload không phải JSON object bằng mã 400 và giữ nguyên hồ sơ) và giả định **A-18** (các trường hợp lệ không gửi trong body phải giữ nguyên giá trị cũ trong CSDL).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng thường, lấy JWT `token`, sau đó gọi `PUT /api/users/me` với đầy đủ 3 trường (`name = "Tran Thi B"`, `phone = "0987654321"`, `shipping_address = "45 Nguyen Hue, Q1, TP.HCM"`) để thiết lập trạng thái hồ sơ ban đầu (`PRO-DOM-28`).
3. Gửi request cập nhật chỉ chứa trường `name` tới `PUT http://localhost:3000/api/users/me` kèm header `Authorization: Bearer <token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON:

```json
{
  "name": "Le Van C"
}
```

4. Quan sát phản hồi (`200 OK` với `{"message":"Profile updated"}`), sau đó gọi `GET http://localhost:3000/api/users/me` với token của tài khoản trên để đọc lại hồ sơ (Expected: `phone` vẫn là `"0987654321"`, `shipping_address` vẫn là `"45 Nguyen Hue, Q1, TP.HCM"`; Actual: `"phone": null`, `"shipping_address": null`).
5. Tiếp tục tái hiện trường hợp payload dạng mảng (`PRO-DOM-31`) bằng cách gửi request tới `PUT http://localhost:3000/api/users/me` với body:

```json
[
  {
    "name": "Le Van C",
    "phone": "0912345678",
    "shipping_address": "123 Le Loi, Q1, TP.HCM"
  }
]
```

6. Quan sát HTTP Status Code và gọi lại `GET http://localhost:3000/api/users/me` (Expected: `400 Bad Request` và dữ liệu hồ sơ giữ nguyên; Actual: `200 OK` và trường `name` bị ghi đè thành `null`).

## Nhận định

- **Quan sát hành vi hộp đen:** Endpoint `PUT /api/users/me` thực hiện ghi đè trực tiếp các cột `name`, `phone`, `shipping_address` bằng giá trị trích xuất từ `req.body` mà không kiểm tra kiểu cấu trúc của `req.body` (object hay array) cũng như không giữ lại giá trị hiện có khi thuộc tính tương ứng bị thiếu (`undefined`) trong payload.
- **Tác động:** Người dùng hoặc client gọi API cập nhật từng phần hồ sơ (partial update) hoặc vô tình gửi payload sai cấu trúc mảng sẽ bị xóa mất toàn bộ thông tin họ tên, số điện thoại và địa chỉ giao hàng đã lưu trước đó thành `null`, vi phạm giả định **A-10** và **A-18**.

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P05, P06.

Report:

- api1-profile: lượt chính thức (SV chạy) 2026-12-08 01:32:42 – `HW06/newman/official/api1-profile.html`

### P05 – `PUT /api/users/me`

- TC (1): PRO-DOM-31
- Nguồn của Expected: A-10

#### PRO-DOM-31

- Nguồn: A-10, A-24, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: [{"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}]`
- Expected (đã khoá): Trả 400; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại hồ sơ: name equals "Nguyen Van A": expected null to deeply equal 'Nguyen Van A'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

[
  {
    "name": "Le Van C",
    "phone": "0912345678",
    "shipping_address": "123 Le Loi, Q1, TP.HCM"
  }
]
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

{"id":33,"name":null,"email":"pro.b01ff6a6-6d2f-4c3f-93cd-91cf941019ad@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```


### P06 – `PUT /api/users/me`

- TC (3): PRO-DOM-28, PRO-DOM-29, PRO-SEC-10
- Nguồn của Expected: A-18 (PRO-SEC-10: cột "Đã sửa gì" của audit)

#### PRO-DOM-28

- Nguồn: FR-04, A-18, A-01, A-02
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, hồ sơ đã đặt: name = "Tran Thi B", phone = "0987654321", shipping_address = "45 Nguyen Hue, Q1, TP.HCM" (S-03)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C"}`
- Expected (đã khoá): Trả 200; đọc lại hồ sơ: name là "Le Van C", phone và shipping_address giữ giá trị cũ
- Assertion fail:
  - `đọc lại hồ sơ: phone equals "0987654321": expected null to deeply equal '0987654321'`
  - `đọc lại hồ sơ: shipping_address equals "45 Nguyen Hue, Q1, TP.HCM": expected null to deeply equal '45 Nguyen Hue, Q1, TP.HCM'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C"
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

{"id":30,"name":"Le Van C","email":"pro.4c634b7a-54b2-4f5a-86cf-bc7a0f18deed@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

#### PRO-DOM-29

- Nguồn: A-18, A-01, A-02
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, hồ sơ đã đặt: name = "Tran Thi B", phone = "0987654321", shipping_address = "45 Nguyen Hue, Q1, TP.HCM" (S-03)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {}`
- Expected (đã khoá): Trả 200; đọc lại hồ sơ: cả ba trường giữ giá trị cũ
- Assertion fail:
  - `đọc lại hồ sơ: name equals "Tran Thi B": expected null to deeply equal 'Tran Thi B'`
  - `đọc lại hồ sơ: phone equals "0987654321": expected null to deeply equal '0987654321'`
  - `đọc lại hồ sơ: shipping_address equals "45 Nguyen Hue, Q1, TP.HCM": expected null to deeply equal '45 Nguyen Hue, Q1, TP.HCM'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{}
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

{"id":31,"name":null,"email":"pro.7be5688f-013e-4ea0-9f97-aae4308910b9@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

#### PRO-SEC-10

- Nguồn: SEC-06, FR-04, A-21, A-24, A-02, API-1.2
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"role": "admin"}`
- Expected (đã khoá): Trả 200, 400 hoặc 403; đọc lại hồ sơ: role vẫn là "user"; đăng nhập lại trả 200 và thông tin user không có role "admin"; name vẫn là "Nguyen Van A"
- Assertion fail:
  - `đọc lại hồ sơ: name equals "Nguyen Van A": expected null to deeply equal 'Nguyen Van A'`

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

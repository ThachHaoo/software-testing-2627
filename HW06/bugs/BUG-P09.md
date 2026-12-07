# BUG-P09

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_P09.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P09.

Report:

- api1-profile: lượt thử 2026-12-08 01:07:12 – `HW06/newman/_trial/run2/api1-profile.html` (không commit); lượt chính thức – `HW06/newman/official/api1-profile.html` (chưa có lúc tạo file này)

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

{"id":51,"name":null,"email":"pro.14c3f0a5-6425-4b17-9abe-99afeac10514@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

Đã gửi (đọc lại đăng nhập lại):

```
POST http://localhost:3000/api/login
Content-Type: application/json
X-Student-Id: 23120255

{
  "email": "pro.14c3f0a5-6425-4b17-9abe-99afeac10514@example.com",
  "password": "Test1234!"
}
```

Actual:

```
200 OK

{"message":"Login successful","token":"eyJ…","user":{"id":51,"name":null,"email":"pro.14c3f0a5-6425-4b17-9abe-99afeac10514@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}}
```

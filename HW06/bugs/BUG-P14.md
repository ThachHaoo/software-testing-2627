# BUG-P14

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_P14.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P14.

Report:

- api1-profile: lượt thử 2026-12-08 01:07:12 – `HW06/newman/_trial/run2/api1-profile.html` (không commit); lượt chính thức – `HW06/newman/official/api1-profile.html` (chưa có lúc tạo file này)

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

[{"id":1,"name":"Admin User","email":"admin@eshop.com","role":"admin","login_attempts":0,"locked_until":null,"shipping_address":null},{"id":2,"name":"Test User","email":"test@eshop.com","role":"user","login_attempts":0,"locked_until":null,"shipping_address":null},{"id":60,"name":"Le Van C","email":"pro.6b48301a-d2e9-49b6-9498-89de8f83397a@example.com","role":"user","login_attempts":0,"locked_until":null,"shipping_address":"123 Le Loi, Q1, TP.HCM"}]
```

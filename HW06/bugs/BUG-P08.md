# BUG-P08

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_P08.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P08.

Report:

- api1-profile: lượt thử 2026-12-08 01:07:12 – `HW06/newman/_trial/run2/api1-profile.html` (không commit); lượt chính thức – `HW06/newman/official/api1-profile.html` (chưa có lúc tạo file này)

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

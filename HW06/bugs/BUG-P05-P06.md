# BUG-P05-P06

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_P05-P06.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P05, P06.

Report:

- api1-profile: lượt thử 2026-12-08 01:07:12 – `HW06/newman/_trial/run2/api1-profile.html` (không commit); lượt chính thức – `HW06/newman/official/api1-profile.html` (chưa có lúc tạo file này)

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

{"id":33,"name":null,"email":"pro.fa408a6b-7c36-4a9b-bbde-e24d66b5caf7@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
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

{"id":30,"name":"Le Van C","email":"pro.50942787-a935-40c1-9b0e-e0d451922e39@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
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

{"id":31,"name":null,"email":"pro.96cc9936-0f3b-4c63-8527-29b71ef265a8@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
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

{"id":51,"name":null,"email":"pro.14c3f0a5-6425-4b17-9abe-99afeac10514@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

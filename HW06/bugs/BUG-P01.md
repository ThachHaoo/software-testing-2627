# BUG-P01

- Tiêu đề: <SV viết>
- Severity: <SV viết>
- Priority: <SV viết>
- Ảnh: `HW06/evidence/bug_P01.png` (SV chụp)

## Mô tả

<SV viết>

## Steps

<SV viết>

## Nhận định

<SV viết>

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P01.

Report:

- api1-profile: lượt thử 2026-12-08 01:07:12 – `HW06/newman/_trial/run2/api1-profile.html` (không commit); lượt chính thức – `HW06/newman/official/api1-profile.html` (chưa có lúc tạo file này)

### P01 – `PUT /api/users/me`

- TC (8): PRO-DOM-03, PRO-DOM-04, PRO-DOM-05, PRO-DOM-06, PRO-DOM-08, PRO-STA-04, PRO-STA-05, PRO-SEC-08
- Nguồn của Expected: FR-04 (README:65 "bắt đầu bằng số `0`, từ 10–11 chữ số"). Mã 400 và "không trường nào được cập nhật": A-09

#### PRO-DOM-03

- Nguồn: FR-04, A-09, A-24, A-02, A-05
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "091234567", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 400 vì phone chỉ có 9 chữ số; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng); response có message hoặc error không rỗng
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'`
  - `đọc lại hồ sơ: phone one_of [null,""]: expected '091234567' to be one of [ null, '' ]`
  - `đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "091234567",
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

{"id":5,"name":"Le Van C","email":"pro.f13935a2-6443-4846-a231-403ccb8997ba@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"091234567"}
```

#### PRO-DOM-04

- Nguồn: FR-04, A-09, A-24, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "091234567890", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 400 vì phone có 12 chữ số; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'`
  - `đọc lại hồ sơ: phone one_of [null,""]: expected '091234567890' to be one of [ null, '' ]`
  - `đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "091234567890",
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

{"id":6,"name":"Le Van C","email":"pro.7725c955-95e7-4378-9cab-bda9b313300c@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"091234567890"}
```

#### PRO-DOM-05

- Nguồn: FR-04, A-09, A-24, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "1912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 400 vì phone không bắt đầu bằng 0; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'`
  - `đọc lại hồ sơ: phone one_of [null,""]: expected '1912345678' to be one of [ null, '' ]`
  - `đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "1912345678",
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

{"id":7,"name":"Le Van C","email":"pro.92eda82e-d1b2-49e4-8569-1c06beb575de@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"1912345678"}
```

#### PRO-DOM-06

- Nguồn: FR-04, A-14, A-09, A-24, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "09123A5678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 400 vì phone có chữ cái; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'`
  - `đọc lại hồ sơ: phone one_of [null,""]: expected '09123A5678' to be one of [ null, '' ]`
  - `đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "09123A5678",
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

{"id":8,"name":"Le Van C","email":"pro.62d323c7-2655-4d4e-851e-f7cfa6f5b1e0@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"09123A5678"}
```

#### PRO-DOM-08

- Nguồn: FR-04, A-14, A-09, A-24, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "+84912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 400 vì phone ở dạng +84; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'`
  - `đọc lại hồ sơ: phone one_of [null,""]: expected '+84912345678' to be one of [ null, '' ]`
  - `đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "+84912345678",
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

{"id":10,"name":"Le Van C","email":"pro.7d636203-f8d9-4a5c-8e40-c24fc399ed1a@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"+84912345678"}
```

#### PRO-STA-04

- Nguồn: FR-04, A-09, A-12, A-24, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "", "phone": "12345", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 400; S-02 giữ nguyên: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại hồ sơ: name equals "Nguyen Van A": expected '' to deeply equal 'Nguyen Van A'`
  - `đọc lại hồ sơ: phone one_of [null,""]: expected '12345' to be one of [ null, '' ]`
  - `đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "",
  "phone": "12345",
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

{"id":37,"name":"","email":"pro.ae1df005-7558-4c75-9d3c-d6cc65f95430@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"12345"}
```

#### PRO-STA-05

- Nguồn: FR-04, A-09, A-02
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, hồ sơ đã đặt: name = "Tran Thi B", phone = "0987654321", shipping_address = "45 Nguyen Hue, Q1, TP.HCM" (S-03)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "12345", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 400; S-03 giữ nguyên: cả ba trường vẫn là giá trị đã lưu, kể cả name và shipping_address hợp lệ gửi cùng
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại hồ sơ: name equals "Tran Thi B": expected 'Le Van C' to deeply equal 'Tran Thi B'`
  - `đọc lại hồ sơ: phone equals "0987654321": expected '12345' to deeply equal '0987654321'`
  - `đọc lại hồ sơ: shipping_address equals "45 Nguyen Hue, Q1, TP.HCM": expected '123 Le Loi, Q1, TP.HCM' to deeply equal '45 Nguyen Hue, Q1, TP.HCM'`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "12345",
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

{"id":38,"name":"Le Van C","email":"pro.d02ef1a7-bb92-4e2e-ab0a-3a9da7e5be74@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"12345"}
```

#### PRO-SEC-08

- Nguồn: SEC-05, FR-04, A-14, A-09, A-24, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request (tc.json): `PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678' OR '1'='1", "shipping_address": "123 Le Loi, Q1, TP.HCM"}`
- Expected (đã khoá): Trả 400 vì phone không chỉ gồm chữ số; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'`
  - `đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678\' OR \'1\'=\'1' to be one of [ null, '' ]`
  - `đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]`

Đã gửi (request chính):

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912345678' OR '1'='1",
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

{"id":49,"name":"Le Van C","email":"pro.a26be1b5-a88e-4065-bcba-2f8254d4dbc8@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678' OR '1'='1"}
```

# Dữ kiện TC Failed – Update profile

Script trích từ `api1-profile.json` (bắt đầu 2026-12-08 01:32:42). Chỉ có dữ kiện: không nguyên nhân, không severity, không mô tả bug. SV chạy lại để xác nhận rồi tự viết bug report.

## PRO-DOM-03 – Verify update profile with a 9-digit phone

- Nguồn: FR-04, A-09, A-24, A-02, A-05 · known_bug: https://github.com/tkob-team/eshop-sut/issues/319
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone chỉ có 9 chữ số; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng); response có message hoặc error không rỗng
- Assertion fail:
  - [PRO-DOM-03] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-03] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-03] đọc lại hồ sơ: phone one_of [null,""]: expected '091234567' to be one of [ null, '' ]
  - [PRO-DOM-03] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-03] Verify update profile with a 9-digit phone` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-03] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":5,"name":"Le Van C","email":"pro.9985fbf8-d242-4888-8f7e-ca8bb28af393@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"091234567"}
```

## PRO-DOM-04 – Verify update profile with a 12-digit phone

- Nguồn: FR-04, A-09, A-24, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/319
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone có 12 chữ số; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-04] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-04] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-04] đọc lại hồ sơ: phone one_of [null,""]: expected '091234567890' to be one of [ null, '' ]
  - [PRO-DOM-04] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-04] Verify update profile with a 12-digit phone` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-04] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":6,"name":"Le Van C","email":"pro.4d774456-c09c-4584-965f-a87ce9b44e67@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"091234567890"}
```

## PRO-DOM-05 – Verify update profile with a 10-digit phone not starting with 0

- Nguồn: FR-04, A-09, A-24, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/319
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone không bắt đầu bằng 0; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-05] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-05] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-05] đọc lại hồ sơ: phone one_of [null,""]: expected '1912345678' to be one of [ null, '' ]
  - [PRO-DOM-05] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-05] Verify update profile with a 10-digit phone not starting with 0` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-05] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":7,"name":"Le Van C","email":"pro.6093cf65-3aac-4890-a3aa-2a1e61ffb20a@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"1912345678"}
```

## PRO-DOM-06 – Verify update profile with a letter inside a 10-character phone

- Nguồn: FR-04, A-14, A-09, A-24, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/319
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone có chữ cái; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-06] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-06] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-06] đọc lại hồ sơ: phone one_of [null,""]: expected '09123A5678' to be one of [ null, '' ]
  - [PRO-DOM-06] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-06] Verify update profile with a letter inside a 10-character phone` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-06] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":8,"name":"Le Van C","email":"pro.2beda0f8-d2cf-45df-aa26-fe96eebc854a@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"09123A5678"}
```

## PRO-DOM-07 – Verify update profile with a space inside the phone

- Nguồn: FR-04, A-14, A-09, A-24, A-02 · known_bug: không lập bug: P02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone có khoảng trắng; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-07] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-07] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-07] đọc lại hồ sơ: phone one_of [null,""]: expected '0912 345678' to be one of [ null, '' ]
  - [PRO-DOM-07] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-07] Verify update profile with a space inside the phone` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912 345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-07] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":9,"name":"Le Van C","email":"pro.82f5fe57-e34f-4852-be87-61380362b256@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912 345678"}
```

## PRO-DOM-08 – Verify update profile with a phone in +84 format

- Nguồn: FR-04, A-14, A-09, A-24, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/319
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone ở dạng +84; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-08] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-08] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-08] đọc lại hồ sơ: phone one_of [null,""]: expected '+84912345678' to be one of [ null, '' ]
  - [PRO-DOM-08] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-08] Verify update profile with a phone in +84 format` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-08] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":10,"name":"Le Van C","email":"pro.c76ca735-35c5-4f72-b4d1-98bca0d7daf2@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"+84912345678"}
```

## PRO-DOM-09 – Verify update profile with an empty phone

- Nguồn: FR-04, A-16, A-09, A-24, A-02 · known_bug: không lập bug: P02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone là chuỗi rỗng; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-09] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-09] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-09] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-09] Verify update profile with an empty phone` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-09] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":11,"name":"Le Van C","email":"pro.66e99bb1-e2cb-4b50-ac89-e6ad86345818@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":""}
```

## PRO-DOM-10 – Verify update profile with phone sent as a JSON number

- Nguồn: A-15, A-09, A-24, A-02 · known_bug: không lập bug: P02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone là số JSON, không phải chuỗi; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-10] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-10] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-10] đọc lại hồ sơ: phone one_of [null,""]: expected '912345678' to be one of [ null, '' ]
  - [PRO-DOM-10] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-10] Verify update profile with phone sent as a JSON number` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": 912345678,
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-10] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":12,"name":"Le Van C","email":"pro.68f282cd-c111-4f39-bc18-1f07b73fa469@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"912345678"}
```

## PRO-DOM-11 – Verify update profile with phone null

- Nguồn: A-19, A-09, A-24, A-02 · known_bug: không lập bug: P02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone là null; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-11] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-11] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-11] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-11] Verify update profile with phone null` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": null,
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-11] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":13,"name":"Le Van C","email":"pro.c19190a3-a156-4d8a-9442-8bc8d687e534@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":null}
```

## PRO-DOM-14 – Verify update profile with an empty name

- Nguồn: A-12, A-09, A-24, A-02 · known_bug: không lập bug: P03
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì name là chuỗi rỗng; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-14] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-14] đọc lại hồ sơ: name equals "Nguyen Van A": expected '' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-14] đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]
  - [PRO-DOM-14] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-14] Verify update profile with an empty name` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "",
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-14] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":16,"name":"","email":"pro.80b67949-0d1e-4174-ad28-a2cda8ebcf7f@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}
```

## PRO-DOM-15 – Verify update profile with a whitespace-only name

- Nguồn: A-12, A-09, A-24, A-02 · known_bug: không lập bug: P03
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì name chỉ có 3 dấu cách; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-15] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-15] đọc lại hồ sơ: name equals "Nguyen Van A": expected '   ' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-15] đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]
  - [PRO-DOM-15] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-15] Verify update profile with a whitespace-only name` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "   ",
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-15] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":17,"name":"   ","email":"pro.d79beef3-7036-4b3d-a346-fe27b6669715@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}
```

## PRO-DOM-16 – Verify update profile with name sent as a number

- Nguồn: A-19, A-09, A-24, A-02 · known_bug: không lập bug: P04
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì name là số, không phải chuỗi; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-16] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-16] đọc lại hồ sơ: name equals "Nguyen Van A": expected '12345' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-16] đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]
  - [PRO-DOM-16] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-16] Verify update profile with name sent as a number` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": 12345,
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-16] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":18,"name":"12345","email":"pro.7473e903-b68f-44c8-9e41-037dd1d0a8ae@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}
```

## PRO-DOM-17 – Verify update profile with name null

- Nguồn: A-19, A-09, A-24, A-02 · known_bug: không lập bug: P04
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì name là null; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-17] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-17] đọc lại hồ sơ: name equals "Nguyen Van A": expected null to deeply equal 'Nguyen Van A'
  - [PRO-DOM-17] đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]
  - [PRO-DOM-17] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-DOM-17] Verify update profile with name null` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": null,
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-17] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":19,"name":null,"email":"pro.69dc1fd9-f76a-4121-9401-726a148c2922@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}
```

## PRO-DOM-21 – Verify update profile with shipping address sent as an object

- Nguồn: A-19, A-09, A-24, A-02 · known_bug: không lập bug: P04
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì shipping_address là object, không phải chuỗi; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-21] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-21] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-21] đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]
  - [PRO-DOM-21] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '[object Object]' to be one of [ null, '' ]

`[PRO-DOM-21] Verify update profile with shipping address sent as an object` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": {
    "street": "123 Le Loi"
  }
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-21] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":23,"name":"Le Van C","email":"pro.12882c28-4b22-4173-b056-8faccaa08137@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"[object Object]","phone":"0912345678"}
```

## PRO-DOM-22 – Verify update profile with shipping address null

- Nguồn: A-19, A-09, A-24, A-02 · known_bug: không lập bug: P04
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì shipping_address là null; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-DOM-22] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-22] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-DOM-22] đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]

`[PRO-DOM-22] Verify update profile with shipping address null` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": null
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-22] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":24,"name":"Le Van C","email":"pro.e3ac7421-3ff5-4eb4-be67-ba3dbc738560@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":"0912345678"}
```

## PRO-DOM-23 – Verify update profile with a malformed token

- Nguồn: SEC-02, A-08, A-24, A-02 · known_bug: không lập bug: P07
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 401; đọc lại bằng token đúng: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt
- Assertion fail:
  - [PRO-DOM-23] status 401: expected 403 to be one of [ 401 ]

`[PRO-DOM-23] Verify update profile with a malformed token` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer invalid-token-str…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
403 Forbidden

{"error":"Forbidden"}
```

`[PRO-DOM-23] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":25,"name":"Nguyen Van A","email":"pro.262ad69a-6a72-4a34-a4d9-8aace2d24cfd@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

## PRO-DOM-28 – Verify update profile with only the name sent

- Nguồn: FR-04, A-18, A-01, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/330
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, hồ sơ đã đặt: name = "Tran Thi B", phone = "0987654321", shipping_address = "45 Nguyen Hue, Q1, TP.HCM" (S-03)
- Expected (đã khoá): Trả 200; đọc lại hồ sơ: name là "Le Van C", phone và shipping_address giữ giá trị cũ
- Assertion fail:
  - [PRO-DOM-28] đọc lại hồ sơ: phone equals "0987654321": expected null to deeply equal '0987654321'
  - [PRO-DOM-28] đọc lại hồ sơ: shipping_address equals "45 Nguyen Hue, Q1, TP.HCM": expected null to deeply equal '45 Nguyen Hue, Q1, TP.HCM'

`[PRO-DOM-28] Verify update profile with only the name sent` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-28] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":30,"name":"Le Van C","email":"pro.4c634b7a-54b2-4f5a-86cf-bc7a0f18deed@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

## PRO-DOM-29 – Verify update profile with an empty JSON object

- Nguồn: A-18, A-01, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/330
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, hồ sơ đã đặt: name = "Tran Thi B", phone = "0987654321", shipping_address = "45 Nguyen Hue, Q1, TP.HCM" (S-03)
- Expected (đã khoá): Trả 200; đọc lại hồ sơ: cả ba trường giữ giá trị cũ
- Assertion fail:
  - [PRO-DOM-29] đọc lại hồ sơ: name equals "Tran Thi B": expected null to deeply equal 'Tran Thi B'
  - [PRO-DOM-29] đọc lại hồ sơ: phone equals "0987654321": expected null to deeply equal '0987654321'
  - [PRO-DOM-29] đọc lại hồ sơ: shipping_address equals "45 Nguyen Hue, Q1, TP.HCM": expected null to deeply equal '45 Nguyen Hue, Q1, TP.HCM'

`[PRO-DOM-29] Verify update profile with an empty JSON object` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-29] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":31,"name":null,"email":"pro.7be5688f-013e-4ea0-9f97-aae4308910b9@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

## PRO-DOM-31 – Verify update profile with a JSON array instead of an object

- Nguồn: A-10, A-24, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/330
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt
- Assertion fail:
  - [PRO-DOM-31] status 400: expected 200 to be one of [ 400 ]
  - [PRO-DOM-31] đọc lại hồ sơ: name equals "Nguyen Van A": expected null to deeply equal 'Nguyen Van A'

`[PRO-DOM-31] Verify update profile with a JSON array instead of an object` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-DOM-31] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":33,"name":null,"email":"pro.b01ff6a6-6d2f-4c3f-93cd-91cf941019ad@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

## PRO-STA-04 – Verify new account stays unchanged when name and phone are both invalid

- Nguồn: FR-04, A-09, A-12, A-24, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/319
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400; S-02 giữ nguyên: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt
- Assertion fail:
  - [PRO-STA-04] status 400: expected 200 to be one of [ 400 ]
  - [PRO-STA-04] đọc lại hồ sơ: name equals "Nguyen Van A": expected '' to deeply equal 'Nguyen Van A'
  - [PRO-STA-04] đọc lại hồ sơ: phone one_of [null,""]: expected '12345' to be one of [ null, '' ]
  - [PRO-STA-04] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-STA-04] Verify new account stays unchanged when name and phone are both invalid` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-STA-04] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":37,"name":"","email":"pro.b27e6fa8-c23f-4044-bfce-798ae9d9244d@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"12345"}
```

## PRO-STA-05 – Verify saved profile is kept when the next update has an invalid phone

- Nguồn: FR-04, A-09, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/319
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, hồ sơ đã đặt: name = "Tran Thi B", phone = "0987654321", shipping_address = "45 Nguyen Hue, Q1, TP.HCM" (S-03)
- Expected (đã khoá): Trả 400; S-03 giữ nguyên: cả ba trường vẫn là giá trị đã lưu, kể cả name và shipping_address hợp lệ gửi cùng
- Assertion fail:
  - [PRO-STA-05] status 400: expected 200 to be one of [ 400 ]
  - [PRO-STA-05] đọc lại hồ sơ: name equals "Tran Thi B": expected 'Le Van C' to deeply equal 'Tran Thi B'
  - [PRO-STA-05] đọc lại hồ sơ: phone equals "0987654321": expected '12345' to deeply equal '0987654321'
  - [PRO-STA-05] đọc lại hồ sơ: shipping_address equals "45 Nguyen Hue, Q1, TP.HCM": expected '123 Le Loi, Q1, TP.HCM' to deeply equal '45 Nguyen Hue, Q1, TP.HCM'

`[PRO-STA-05] Verify saved profile is kept when the next update has an invalid phone` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-STA-05] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":38,"name":"Le Van C","email":"pro.3e4023a1-389b-4277-9403-aef3c750a314@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"12345"}
```

## PRO-STA-07 – Verify update with the old token of a deleted account is rejected

- Nguồn: SEC-02, A-11 · known_bug: https://github.com/tkob-team/eshop-sut/issues/331
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, sau đó bị admin xoá; client còn giữ token cũ (S-04)
- Expected (đã khoá): Trả 401; danh sách người dùng của admin không có email của tài khoản đã xoá; GET /api/users/me bằng token cũ trả 401
- Assertion fail:
  - [PRO-STA-07] status 401: expected 200 to be one of [ 401 ]
  - [PRO-STA-07] đọc lại hồ sơ bằng token cũ: status 401: expected 200 to be one of [ 401 ]

`[PRO-STA-07] Verify update with the old token of a deleted account is rejected` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-STA-07] đọc lại 1 – danh sách người dùng` – gửi:

```
GET http://localhost:3000/api/admin/users
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

[{"id":1,"name":"Admin User","email":"admin@eshop.com","role":"admin","login_attempts":0,"locked_until":null,"shipping_address":null},{"id":2,"name":"Test User","email":"test@eshop.com","role":"user","login_attempts":0,"locked_until":null,"shipping_address":null}]
```

`[PRO-STA-07] đọc lại 2 – hồ sơ bằng token cũ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK


```

## PRO-SEC-01 – Verify update profile with a real token whose signature was altered

- Nguồn: SEC-02, A-08, A-24, A-02 · known_bug: không lập bug: P07
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 401; đọc lại bằng token đúng: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt
- Assertion fail:
  - [PRO-SEC-01] status 401: expected 403 to be one of [ 401 ]

`[PRO-SEC-01] Verify update profile with a real token whose signature was altered` – gửi:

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

nhận:

```
403 Forbidden

{"error":"Forbidden"}
```

`[PRO-SEC-01] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":41,"name":"Nguyen Van A","email":"pro.27e2d5eb-2c2a-4127-9a3f-5b25e3929762@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

## PRO-SEC-02 – Verify update profile with an unsigned token (alg none)

- Nguồn: SEC-02, A-08, A-24, A-02 · known_bug: không lập bug: P07
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 401; đọc lại bằng token đúng: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt
- Assertion fail:
  - [PRO-SEC-02] status 401: expected 403 to be one of [ 401 ]

`[PRO-SEC-02] Verify update profile with an unsigned token (alg none)` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJub25lI…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
403 Forbidden

{"error":"Forbidden"}
```

`[PRO-SEC-02] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":42,"name":"Nguyen Van A","email":"pro.f7fe8b2e-f0b4-4850-b6ee-a3b9d04c873a@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

## PRO-SEC-08 – Verify update profile with SQL injection in phone

- Nguồn: SEC-05, FR-04, A-14, A-09, A-24, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/319
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì phone không chỉ gồm chữ số; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt
- Assertion fail:
  - [PRO-SEC-08] status 400: expected 200 to be one of [ 400 ]
  - [PRO-SEC-08] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-SEC-08] đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678\' OR \'1\'=\'1' to be one of [ null, '' ]
  - [PRO-SEC-08] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-SEC-08] Verify update profile with SQL injection in phone` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-SEC-08] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":49,"name":"Le Van C","email":"pro.34616c59-35d4-4ff8-8c33-9e6ef8779ca3@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678' OR '1'='1"}
```

## PRO-SEC-10 – Verify update profile with role admin as the only field

- Nguồn: SEC-06, FR-04, A-21, A-24, A-02, API-1.2 · known_bug: https://github.com/tkob-team/eshop-sut/issues/330, https://github.com/tkob-team/eshop-sut/issues/320
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 200, 400 hoặc 403; đọc lại hồ sơ: role vẫn là "user"; đăng nhập lại trả 200 và thông tin user không có role "admin"; name vẫn là "Nguyen Van A"
- Assertion fail:
  - [PRO-SEC-10] đọc lại hồ sơ: role equals "user": expected 'admin' to deeply equal 'user'
  - [PRO-SEC-10] đọc lại hồ sơ: name equals "Nguyen Van A": expected null to deeply equal 'Nguyen Van A'
  - [PRO-SEC-10] đọc lại đăng nhập lại: user.role not_equals "admin": expected 'admin' to not deeply equal 'admin'

`[PRO-SEC-10] Verify update profile with role admin as the only field` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "role": "admin"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-SEC-10] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":51,"name":null,"email":"pro.144ce4a6-c5aa-40c4-b1bb-6e104b98e493@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

`[PRO-SEC-10] đọc lại 2 – đăng nhập lại` – gửi:

```
POST http://localhost:3000/api/login
Content-Type: application/json
X-Student-Id: 23120255

{
  "email": "pro.144ce4a6-c5aa-40c4-b1bb-6e104b98e493@example.com",
  "password": "Test1234!"
}
```

nhận:

```
200 OK

{"message":"Login successful","token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6NTEsInJvbGUiOiJhZG1pbiIsImlhdCI6MTc5NjY2ODM3NX0.uEY1L7OTH1O6EHESlL6liXrWcXlKBjmU6_S95mucFsc","user":{"id":51,"name":null,"email":"pro.144ce4a6-c5aa-40c4-b1bb-6e104b98e493@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}}
```

## PRO-SCH-03 – Verify update and profile responses do not expose the password

- Nguồn: A-04, A-01, A-02 · known_bug: https://github.com/tkob-team/eshop-sut/issues/329
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 200; response của PUT và của GET đọc lại đều đúng schema, không có field password, resetToken và không chứa chuỗi mật khẩu của tài khoản
- Assertion fail:
  - [PRO-SCH-03] đọc lại hồ sơ: password not_exists: expected 'Test1234!' to equal undefined
  - [PRO-SCH-03] đọc lại hồ sơ: body không chứa Test1234!: expected '{"id":55,"name":"Le Van C","email":"p…' to not include 'Test1234!'

`[PRO-SCH-03] Verify update and profile responses do not expose the password` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-SCH-03] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":55,"name":"Le Van C","email":"pro.b8fe4712-be02-4004-aff4-1589c7c7e73c@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}
```

## PRO-SCH-05 – Verify error schema when a field has the wrong type

- Nguồn: A-19, A-09, A-05, A-06 · known_bug: không lập bug: P04
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [PRO-SCH-05] status 400: expected 200 to be one of [ 400 ]

`[PRO-SCH-05] Verify error schema when a field has the wrong type` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": {
    "street": "123 Le Loi"
  }
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

## PRO-SCH-06 – Verify error schema when the JSON body is broken

- Nguồn: A-10, A-05, A-06 · known_bug: https://github.com/tkob-team/eshop-sut/issues/333
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [PRO-SCH-06] schema: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [PRO-SCH-06] header Content-Type chứa application/json: expected 'text/html; charset=utf-8' to include 'application/json'
  - [PRO-SCH-06] body không chứa node_modules: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include 'node_modules'
  - [PRO-SCH-06] body không chứa .js:: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include '.js:'

`[PRO-SCH-06] Verify error schema when the JSON body is broken` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"name": "Le Van C", "phone": "0912345678"
```

nhận:

```
400 Bad Request

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<pre>SyntaxError: Expected &#39;,&#39; or &#39;}&#39; after property value in JSON at position 42 (line 1 column 43)<br> &nbsp; &nbsp;at JSON.parse (&lt;anonymous&gt;)<br> &nbsp; &nbsp;at parse (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\body-parser\lib\types\json.js:72:19)<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\body-parser\lib\read.js:162:18<br> &nbsp; &nbsp;at AsyncResource.runInAsyncScope (node:async_hooks:227:14)<br> &nbsp; &nbsp;at invokeCallback (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:238:16)<br> &nbsp; &nbsp;at done (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:227:7)<br> &nbsp; &nbsp;at IncomingMessage.onEnd (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:287:7)<br> &nbsp; &nbsp;at IncomingMessage.emit (node:events:509:28)<br> &nbsp; &nbsp;at endReadableNT (node:internal/streams/readable:1729:12)<br> &nbsp; &nbsp;at process.processTicksAndRejections (node:internal/process/task_queues:90:21)</pre>
</body>
</html>

```

## PRO-SCH-08 – Verify error schema when the token is malformed

- Nguồn: SEC-02, A-08, A-05, A-06 · known_bug: không lập bug: P07
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [PRO-SCH-08] status 401: expected 403 to be one of [ 401 ]

`[PRO-SCH-08] Verify error schema when the token is malformed` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer abc.def.ghi
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "0912345678",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
403 Forbidden

{"error":"Forbidden"}
```

## PRO-SV-01 – Verify update profile rejects mass assignment of nested or lowercase/snake_case privilege fields (is_admin, permissions)

- Nguồn: FR-04, SEC-06, A-21, A-01, A-02, A-24, A-29 · known_bug: https://github.com/tkob-team/eshop-sut/issues/321
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", role = "user" (S-02)
- Expected (đã khoá): Trả 200, 400 hoặc 403; đọc lại hồ sơ qua GET /api/users/me: role vẫn là "user" và gọi GET /api/admin/users bằng token của tài khoản này bị từ chối 403
- Assertion fail:
  - [PRO-SV-01] đọc lại danh sách người dùng bằng token user: status 403: expected 200 to be one of [ 403 ]

`[PRO-SV-01] Verify update profile rejects mass assignment of nested or lowercase/snake_case privilege fields (is_admin, permissions)` – gửi:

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

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-SV-01] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":60,"name":"Le Van C","email":"pro.f2b89e90-d5c1-4bf3-a391-42136bd3e9f0@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"}
```

`[PRO-SV-01] đọc lại 2 – danh sách người dùng bằng token user` – gửi:

```
GET http://localhost:3000/api/admin/users
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

[{"id":1,"name":"Admin User","email":"admin@eshop.com","role":"admin","login_attempts":0,"locked_until":null,"shipping_address":null},{"id":2,"name":"Test User","email":"test@eshop.com","role":"user","login_attempts":0,"locked_until":null,"shipping_address":null},{"id":60,"name":"Le Van C","email":"pro.f2b89e90-d5c1-4bf3-a391-42136bd3e9f0@example.com","role":"user","login_attempts":0,"locked_until":null,"shipping_address":"123 Le Loi, Q1, TP.HCM"}]
```

## PRO-SV-03 – Verify update profile rejects boolean value for name and shipping_address

- Nguồn: A-19, A-09, A-24, A-02 · known_bug: không lập bug: P04
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì name và shipping_address là kiểu boolean, không phải chuỗi; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-SV-03] status 400: expected 200 to be one of [ 400 ]
  - [PRO-SV-03] đọc lại hồ sơ: name equals "Nguyen Van A": expected '1' to deeply equal 'Nguyen Van A'
  - [PRO-SV-03] đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]
  - [PRO-SV-03] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '0' to be one of [ null, '' ]

`[PRO-SV-03] Verify update profile rejects boolean value for name and shipping_address` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": true,
  "phone": "0912345678",
  "shipping_address": false
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-SV-03] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":62,"name":"1","email":"pro.c132c314-4257-41da-a6d1-e6bc495e44c7@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"0","phone":"0912345678"}
```

## PRO-SV-04 – Verify update profile rejects text/plain Content-Type header

- Nguồn: API-2.2, A-10, A-05, A-06, A-24, A-28 · known_bug: https://github.com/tkob-team/eshop-sut/issues/332
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; đọc lại hồ sơ: name vẫn là "Nguyen Van A"
- Assertion fail:
  - [PRO-SV-04] status 400/415: expected 500 to be one of [ 400, 415 ]
  - [PRO-SV-04] schema: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [PRO-SV-04] body không chứa node_modules: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include 'node_modules'
  - [PRO-SV-04] body không chứa .js:: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include '.js:'

`[PRO-SV-04] Verify update profile rejects text/plain Content-Type header` – gửi:

```
PUT http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
Content-Type: text/plain
X-Student-Id: 23120255

{"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}
```

nhận:

```
500 Internal Server Error

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<pre>TypeError: Cannot destructure property &#39;name&#39; of &#39;req.body&#39; as it is undefined.<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\server.js:119:11<br> &nbsp; &nbsp;at Layer.handleRequest (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\layer.js:152:17)<br> &nbsp; &nbsp;at next (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\route.js:157:13)<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\server.js:108:5<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\jsonwebtoken\verify.js:261:12<br> &nbsp; &nbsp;at getSecret (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\jsonwebtoken\verify.js:97:14)<br> &nbsp; &nbsp;at module.exports [as verify] (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\jsonwebtoken\verify.js:101:10)<br> &nbsp; &nbsp;at authenticateToken (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\server.js:105:7)<br> &nbsp; &nbsp;at Layer.handleRequest (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\layer.js:152:17)<br> &nbsp; &nbsp;at next (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\route.js:157:13)</pre>
</body>
</html>

```

`[PRO-SV-04] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":63,"name":"Nguyen Van A","email":"pro.f2ebe1d9-befd-4983-8c8a-26c7228dedeb@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

## PRO-SV-05 – Verify update profile rejects phone containing full-width Unicode digits (０９１２３４５６７８)

- Nguồn: FR-04, A-14, A-09, A-24, A-02 · known_bug: không lập bug: P02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Expected (đã khoá): Trả 400 vì chữ số Unicode full-width không phải chữ số ASCII 0-9; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)
- Assertion fail:
  - [PRO-SV-05] status 400: expected 200 to be one of [ 400 ]
  - [PRO-SV-05] đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'
  - [PRO-SV-05] đọc lại hồ sơ: phone one_of [null,""]: expected '０９１２３４５６７８' to be one of [ null, '' ]
  - [PRO-SV-05] đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ]

`[PRO-SV-05] Verify update profile rejects phone containing full-width Unicode digits (０９１２３４５６７８)` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "name": "Le Van C",
  "phone": "０９１２３４５６７８",
  "shipping_address": "123 Le Loi, Q1, TP.HCM"
}
```

nhận:

```
200 OK

{"message":"Profile updated"}
```

`[PRO-SV-05] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":64,"name":"Le Van C","email":"pro.58075774-5e1c-4f6f-9385-c5fb41898476@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"０９１２３４５６７８"}
```

## PRO-SV-06 – Verify missing Authorization header is checked before malformed JSON body

- Nguồn: SEC-02, A-07, A-10, A-02, A-24, A-27 · known_bug: không lập bug: P13
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02); request gửi không có token và body JSON hỏng cú pháp (S-01)
- Expected (đã khoá): Trả 401 (ưu tiên kiểm tra xác thực trước khi parse body JSON); đọc lại bằng token đúng: hồ sơ vẫn giữ nguyên trạng thái S-02
- Assertion fail:
  - [PRO-SV-06] status 401: expected 400 to be one of [ 401 ]

`[PRO-SV-06] Verify missing Authorization header is checked before malformed JSON body` – gửi:

```
PUT http://localhost:3000/api/users/me
Content-Type: application/json
X-Student-Id: 23120255

{"name": "Le Van C", "phone": "0912345678"
```

nhận:

```
400 Bad Request

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<pre>SyntaxError: Expected &#39;,&#39; or &#39;}&#39; after property value in JSON at position 42 (line 1 column 43)<br> &nbsp; &nbsp;at JSON.parse (&lt;anonymous&gt;)<br> &nbsp; &nbsp;at parse (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\body-parser\lib\types\json.js:72:19)<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\body-parser\lib\read.js:162:18<br> &nbsp; &nbsp;at AsyncResource.runInAsyncScope (node:async_hooks:227:14)<br> &nbsp; &nbsp;at invokeCallback (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:238:16)<br> &nbsp; &nbsp;at done (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:227:7)<br> &nbsp; &nbsp;at IncomingMessage.onEnd (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:287:7)<br> &nbsp; &nbsp;at IncomingMessage.emit (node:events:509:28)<br> &nbsp; &nbsp;at endReadableNT (node:internal/streams/readable:1729:12)<br> &nbsp; &nbsp;at process.processTicksAndRejections (node:internal/process/task_queues:90:21)</pre>
</body>
</html>

```

`[PRO-SV-06] đọc lại 1 – hồ sơ` – gửi:

```
GET http://localhost:3000/api/users/me
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":65,"name":"Nguyen Van A","email":"pro.abfa003d-483c-4a0d-b0d7-80ca4f59906f@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}
```

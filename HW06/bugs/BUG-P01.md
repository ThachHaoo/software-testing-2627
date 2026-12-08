# BUG-P01

- Tiêu đề: [API Profile] PUT /api/users/me chấp nhận số điện thoại sai định dạng FR-04 (trả 200 OK và lưu vào CSDL kèm các trường hợp lệ gửi cùng)
- Severity: High
- Priority: High
- Ảnh: `HW06/evidence/bug_P01.png` (SV chụp)
- Issue: [#319](https://github.com/tkob-team/eshop-sut/issues/319)

## Mô tả

Khi người dùng đã đăng nhập gọi `PUT /api/users/me` để cập nhật hồ sơ với trường `phone` vi phạm quy tắc định dạng của **FR-04** (`README:65` quy định: *"Số điện thoại hợp lệ: bắt đầu bằng số `0`, từ 10–11 chữ số"*), hệ thống không từ chối yêu cầu với mã `400` mà vẫn trả về **HTTP 200 OK** (`{"message":"Profile updated"}`).

Kết quả đọc lại qua `GET /api/users/me` cho thấy giá trị `phone` không hợp lệ đã bị lưu thẳng vào CSDL ở cả 8 test case thuộc nhóm P01:
- **Sai độ dài:** chuỗi 9 chữ số `"091234567"` (`PRO-DOM-03`), chuỗi 12 chữ số `"091234567890"` (`PRO-DOM-04`), chuỗi 5 chữ số `"12345"` (`PRO-STA-04`, `PRO-STA-05`).
- **Sai đầu số:** chuỗi 10 chữ số không bắt đầu bằng số `0` là `"1912345678"` (`PRO-DOM-05`).
- **Chứa ký tự ngoài chữ số:** chuỗi có chữ cái `"09123A5678"` (`PRO-DOM-06`), chuỗi có mã vùng quốc tế `"+84912345678"` (`PRO-DOM-08`), và chuỗi chứa ký tự SQL `"0912345678' OR '1'='1"` (`PRO-SEC-08`).

Ngoài ra, khi gửi kèm các trường hợp lệ khác trong cùng request (`name`, `shipping_address`) hoặc gửi đồng thời `name` rỗng (`""` ở `PRO-STA-04`), hệ thống vẫn ghi đè toàn bộ các trường này vào hồ sơ người dùng thay vì từ chối nguyên tử (vi phạm giả định `A-09`).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng mới (mặc định chưa có số điện thoại và địa chỉ giao hàng) và lấy JWT `token`.
3. Gửi request `PUT http://localhost:3000/api/users/me` kèm header `Authorization: Bearer <token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON có trường `phone` sai quy tắc FR-04 (ví dụ `PRO-DOM-03`):
   ```json
   {
     "name": "Le Van C",
     "phone": "091234567",
     "shipping_address": "123 Le Loi, Q1, TP.HCM"
   }
   ```
4. Quan sát HTTP Status Code và nội dung phản hồi của request `PUT /api/users/me` (Expected: `400 Bad Request`; Actual: `200 OK` `{"message":"Profile updated"}`).
5. Gọi `GET http://localhost:3000/api/users/me` với cùng JWT `token` để kiểm tra lại dữ liệu hồ sơ đã lưu (Actual: trường `phone` đã bị cập nhật thành `"091234567"`, đồng thời `name` và `shipping_address` cũng bị ghi đè).
6. Tái hiện tương tự với các giá trị `phone` không hợp lệ khác trong nhóm P01: `"091234567890"` (`PRO-DOM-04`), `"1912345678"` (`PRO-DOM-05`), `"09123A5678"` (`PRO-DOM-06`), `"+84912345678"` (`PRO-DOM-08`), `"12345"` (`PRO-STA-04`, `PRO-STA-05`) và `"0912345678' OR '1'='1"` (`PRO-SEC-08`).

## Nhận định

- **Quan sát hành vi hộp đen:** Qua phản hồi của `PUT /api/users/me` và dữ liệu đọc lại từ `GET /api/users/me`, endpoint cập nhật hồ sơ không thực hiện kiểm tra ràng buộc định dạng đối với trường `phone` ở tầng backend trước khi ghi xuống CSDL (kể cả khi `phone` chứa ký tự chữ cái, dấu `+`, dấu nháy đơn `'` hay sai độ dài 10–11 chữ số bắt đầu bằng `0`).
- **Tác động:** Làm sai lệch tính toàn vẹn dữ liệu hồ sơ khách hàng theo yêu cầu nghiệp vụ **FR-04** (`README:65`), khiến hệ thống lưu trữ các số điện thoại không liên lạc được hoặc chứa ký tự bất thường vào CSDL, đồng thời ghi đè dữ liệu hồ sơ hiện có ngay cả khi payload chứa trường không hợp lệ.
- **Lưu ý phạm vi:** Trong `PRO-STA-04`, request gửi đồng thời `name: ""` và `phone: "12345"` nên ngoài lỗi định dạng số điện thoại của nhóm P01 còn làm lộ hiện tượng chấp nhận `name` rỗng (thuộc nhóm P03); còn hành vi để lộ trường `password` trong phản hồi `GET /api/users/me` thuộc nhóm tách biệt P10.

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: P01.

Report:

- api1-profile: lượt chính thức (SV chạy) 2026-12-08 01:32:42 – `HW06/newman/official/api1-profile.html`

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

{"id":5,"name":"Le Van C","email":"pro.9985fbf8-d242-4888-8f7e-ca8bb28af393@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"091234567"}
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

{"id":6,"name":"Le Van C","email":"pro.4d774456-c09c-4584-965f-a87ce9b44e67@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"091234567890"}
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

{"id":7,"name":"Le Van C","email":"pro.6093cf65-3aac-4890-a3aa-2a1e61ffb20a@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"1912345678"}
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

{"id":8,"name":"Le Van C","email":"pro.2beda0f8-d2cf-45df-aa26-fe96eebc854a@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"09123A5678"}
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

{"id":10,"name":"Le Van C","email":"pro.c76ca735-35c5-4f72-b4d1-98bca0d7daf2@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"+84912345678"}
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

{"id":37,"name":"","email":"pro.b27e6fa8-c23f-4044-bfce-798ae9d9244d@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"12345"}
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

{"id":38,"name":"Le Van C","email":"pro.3e4023a1-389b-4277-9403-aef3c750a314@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"12345"}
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

{"id":49,"name":"Le Van C","email":"pro.34616c59-35d4-4ff8-8c33-9e6ef8779ca3@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678' OR '1'='1"}
```

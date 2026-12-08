# BUG-C06

- Tiêu đề: [API Coupon] POST /api/apply-coupon không ghi nhận lượt sử dụng và không giới hạn số lần áp mã tối đa mỗi người dùng (`max_uses_per_user`) (trả 200 OK thay vì 400)
- Severity: High
- Priority: High
- Ảnh: `HW06/evidence/bug_C06.png` (SV chụp)
- Issue: [#328](https://github.com/tkob-team/eshop-sut/issues/328)

## Mô tả

Khi tài khoản người dùng đã áp dụng thành công một mã giảm giá và đạt tới giới hạn `max_uses_per_user` (ví dụ `SAVE10` có `max_uses_per_user = 1` hoặc `VIP100` có `max_uses_per_user = 2`), nếu người dùng đó tiếp tục gọi API `POST /api/apply-coupon` để áp lại chính mã giảm giá này, hệ thống không từ chối bằng mã lỗi **HTTP 400 Bad Request** mà vẫn chấp nhận áp mã không giới hạn số lần và trả về **HTTP 200 OK**.

Hiện tượng này tái hiện nhất quán trên toàn bộ 10 test case thuộc nhóm C06:

- **Áp lại mã có giới hạn 1 lượt/người (`SAVE10`):**
  - Sau khi user áp dụng thành công `SAVE10` ở lần thứ nhất, gọi lại `POST /api/apply-coupon` với cùng token và cùng `user_id` (`CPN-STA-01`, `CPN-SCH-06`), đăng nhập lại lấy token mới rồi áp tiếp (`CPN-STA-04`), hoặc gọi xen kẽ sau khi user B áp mã (`CPN-DOM-31`, `CPN-STA-09`) đều tiếp tục trả về `200 OK` thay vì từ chối `400`.
  - Khi user đã hết lượt nhưng gửi kèm các trường cấu hình giả mạo trong body như `"max_uses_per_user": 99, "used_count": 0, "is_active": 1` (`CPN-SV-07`), gửi thiếu `user_id` (`CPN-SEC-07`), gửi `user_id` của user B (`CPN-SEC-06`), hoặc gửi `user_id` dạng chuỗi `"0 OR 1=0"` (`CPN-SEC-11`), hệ thống vẫn trả về `200 OK`.
- **Áp lại mã có giới hạn 2 lượt/người (`VIP100`):**
  - Ở `CPN-STA-03`, sau khi user đã sử dụng đủ 2 lượt của `VIP100`, lần gọi thứ ba tiếp tục trả về `200 OK` (`discount_amount: 100000`, `final_amount: 400000`) thay vì bị chặn với mã lỗi `400`.

Hành vi này trái với giả định **A-17** (quy định chi tiết điều kiện C5 của **FR-09** tại `README:120` rằng mỗi lần gọi `POST /api/apply-coupon` thành công được tính là một lần sử dụng mã của người dùng và phải bị từ chối bằng mã `400` theo giả định **A-07** khi số lượt đã chạm ngưỡng `max_uses_per_user`), đồng thời liên quan đến giả định **A-15** về xác định danh tính người dùng từ JWT token thay vì tin cậy `user_id` trong body.

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng thường mới (chưa từng sử dụng mã giảm giá), lưu lại JWT `token` và `user_id` (ví dụ `user_id = 36` trong `CPN-STA-01`).
3. Gửi request lần thứ nhất tới `POST http://localhost:3000/api/apply-coupon` kèm header `Authorization: Bearer <token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON:

```json
{
  "code": "SAVE10",
  "total_amount": 500000,
  "user_id": 36
}
```

4. Quan sát phản hồi lần 1 (`200 OK`, mã `SAVE10` có `max_uses_per_user = 1` đã được áp dụng 1 lần).
5. Tiếp tục gửi request lần thứ hai với cùng token và cùng body như bước 3 tới `POST http://localhost:3000/api/apply-coupon`.
6. Quan sát HTTP Status Code và nội dung phản hồi (Expected: `400 Bad Request` kèm thông báo lỗi, không chứa `discount_amount` và `final_amount`; Actual: `200 OK` và hệ thống vẫn cho áp dụng mã `SAVE10` thêm lần nữa).
7. Tái hiện tương tự với mã `VIP100` (`max_uses_per_user = 2` ở `CPN-STA-03`): gọi thành công 2 lần liên tiếp và gọi tiếp lần thứ 3 vẫn nhận về `200 OK` thay vì `400 Bad Request`.

## Nhận định

- **Quan sát hành vi hộp đen:** Endpoint `POST /api/apply-coupon` không tăng bộ đếm lượt sử dụng theo từng người dùng khi áp mã thành công (hoặc không kiểm tra điều kiện số lượt đã dùng so với `max_uses_per_user`), cho phép cùng một tài khoản gọi API áp dụng cùng một mã giảm giá lặp lại vô hạn lần dù đăng nhập lại hay truyền các giá trị `user_id` khác nhau.
- **Tác động:** Quy tắc giới hạn số lần sử dụng mã trên mỗi người dùng (`max_uses_per_user`) hoàn toàn vô hiệu ở tầng API áp dụng mã, cho phép người dùng lạm dụng mã giảm giá vượt quá số lượt quy định, trái với giả định **A-17** (cụ thể hóa điều kiện C5 của **FR-09**) và giả định **A-07**, **A-15**.

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C06.

Report:

- api2-coupon: lượt chính thức (SV chạy) 2026-12-08 10:42:49 – `HW06/newman/official/api2-coupon.html`

### C06 – `POST /api/apply-coupon`

- TC (10): CPN-DOM-31, CPN-STA-01, CPN-STA-03, CPN-STA-04, CPN-STA-09, CPN-SEC-06, CPN-SEC-07, CPN-SEC-11, CPN-SCH-06, CPN-SV-07
- Nguồn của Expected: A-17 (mỗi lần áp thành công là một lần dùng), cùng FR-09 C5 (README:120); A-15 cho SEC-06, SEC-07, SEC-11, DOM-31; mã 400: A-07

#### CPN-DOM-31

- Nguồn: FR-09, A-15, A-17, A-01, A-22, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); có thêm user B chưa dùng mã; gọi bằng token của A, gửi user_id của B
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}}`
- Expected (đã khoá): Trả 200 với discount_amount = 50000, final_amount = 450000; sau đó user B vẫn áp được SAVE10 (200), còn user A áp lại bị từ chối (400)
- Assertion fail:
  - `đọc lại user A áp lại: status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại user A áp lại: discount_amount not_exists: expected -4500000 to equal undefined`
  - `đọc lại user A áp lại: final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 33}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

Đã gửi (đọc lại user A áp lại):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 32}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-STA-01

- Nguồn: FR-09, A-17, A-01, A-22, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000), 1 lượt mỗi user
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200 (discount_amount = 50000, final_amount = 450000); S-01 ⇒ S-03: áp lại cùng mã bị từ chối 400; lần áp lại có message hoặc error không rỗng
- Assertion fail:
  - `đọc lại áp mã thêm một lần: status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại áp mã thêm một lần: discount_amount not_exists: expected -4500000 to equal undefined`
  - `đọc lại áp mã thêm một lần: final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 36}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

Đã gửi (đọc lại áp mã thêm một lần):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 36}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-STA-03

- Nguồn: FR-09, A-17, A-01, A-22, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu VIP100 (giảm 100.000, ngưỡng 300.000, 2 lượt); đã dùng 1 lượt (S-02)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "VIP100", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Lần hai trả 200 (discount_amount = 100000, final_amount = 400000); S-02 ⇒ S-03: lần ba bị từ chối 400
- Assertion fail:
  - `đọc lại áp lần ba: status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại áp lần ba: discount_amount not_exists: expected 100000 to equal undefined`
  - `đọc lại áp lần ba: final_amount not_exists: expected 400000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "VIP100", "total_amount": 500000, "user_id": 38}
```

Actual:

```
200 OK

{"success":true,"coupon_id":3,"discount_amount":100000,"final_amount":400000,"message":"Áp dụng thành công! Giảm 100,000 ₫"}
```

Đã gửi (đọc lại áp lần ba):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "VIP100", "total_amount": 500000, "user_id": 38}
```

Actual:

```
200 OK

{"success":true,"coupon_id":3,"discount_amount":100000,"final_amount":400000,"message":"Áp dụng thành công! Giảm 100,000 ₫"}
```

#### CPN-STA-04

- Nguồn: FR-09, A-17, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); đã dùng hết 1 lượt (S-03), sau đó đăng nhập lại lấy token mới
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok2}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 400 dù dùng token mới; S-03 giữ nguyên; không có discount_amount và final_amount trong response; gọi lại bằng token cũ cũng trả 400
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`
  - `đọc lại áp lại bằng token cũ: status 400: expected 200 to be one of [ 400 ]`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 39}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

Đã gửi (đọc lại áp lại bằng token cũ):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 39}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-STA-09

- Nguồn: FR-09, A-17, A-01, A-22, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); user A đã dùng hết lượt (S-03), user B chưa dùng
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tokB}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}}`
- Expected (đã khoá): User B được 200 (discount_amount = 50000, final_amount = 450000); user A áp lại vẫn bị từ chối 400
- Assertion fail:
  - `đọc lại user A áp lại: status 400: expected 200 to be one of [ 400 ]`
  - `đọc lại user A áp lại: discount_amount not_exists: expected -4500000 to equal undefined`
  - `đọc lại user A áp lại: final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 45}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

Đã gửi (đọc lại user A áp lại):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 44}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-06

- Nguồn: SEC-02, FR-09, A-15, A-17, A-07, A-01, A-22, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user A đã dùng hết lượt, user B chưa dùng; gọi bằng token của A, gửi user_id của B
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}}`
- Expected (đã khoá): Trả 400; không có discount_amount và final_amount trong response; user B không mất lượt: B áp mã được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 53}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-07

- Nguồn: SEC-02, FR-09, A-15, A-16, A-17, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết lượt
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000}`
- Expected (đã khoá): Trả 400; không có discount_amount và final_amount trong response
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SEC-11

- Nguồn: SEC-05, FR-09, A-07, A-04, A-15, A-17, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết lượt
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": "0 OR 1=0"}`
- Expected (đã khoá): Trả 400 vì user đã dùng hết lượt, user_id không ảnh hưởng kết quả; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": "0 OR 1=0"}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SCH-06

- Nguồn: FR-09, A-17, A-07, A-02, A-03, A-04
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết lượt
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 64}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-SV-07

- Nguồn: FR-09, API-5.1, A-07, A-02, A-03, A-17
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết 1 lượt của SAVE10
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}, "max_uses_per_user": 99, "used_count": 0, "is_active": 1}`
- Expected (đã khoá): Trả 400 vì user đã dùng hết lượt theo dữ liệu CSDL, bỏ qua các thuộc tính cấu hình mã giả mạo trong body; không có discount_amount và final_amount trong response
- Assertion fail:
  - `status 400: expected 200 to be one of [ 400 ]`
  - `discount_amount not_exists: expected -4500000 to equal undefined`
  - `final_amount not_exists: expected 5000000 to equal undefined`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 75, "max_uses_per_user": 99, "used_count": 0, "is_active": 1}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

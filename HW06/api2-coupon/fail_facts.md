# Dữ kiện TC Failed – Apply coupon

Script trích từ `api2-coupon.json` (bắt đầu 2026-12-08 10:42:49). Chỉ có dữ kiện: không nguyên nhân, không severity, không mô tả bug. SV chạy lại để xác nhận rồi tự viết bug report.

## CPN-DOM-01 – Verify apply coupon with a percent coupon and a total above the minimum

- Nguồn: FR-09, API-5.1, A-01, A-22 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 200; discount_amount = 50000, final_amount = 450000; header Content-Type: application/json
- Assertion fail:
  - [CPN-DOM-01] discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-DOM-01] final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-DOM-01] Verify apply coupon with a percent coupon and a total above the minimum` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 3}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-DOM-04 – Verify apply percent coupon with a total equal to the minimum

- Nguồn: FR-09, A-01, A-22 · known_bug: https://github.com/tkob-team/eshop-sut/issues/323
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 200; discount_amount = 30000, final_amount = 270000
- Assertion fail:
  - [CPN-DOM-04] status 200: expected 400 to be one of [ 200 ]
  - [CPN-DOM-04] discount_amount equals 30000: expected undefined to deeply equal 30000
  - [CPN-DOM-04] final_amount equals 270000: expected undefined to deeply equal 270000

`[CPN-DOM-04] Verify apply percent coupon with a total equal to the minimum` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 300000, "user_id": 6}
```

nhận:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}
```

## CPN-DOM-06 – Verify apply fixed coupon with a total equal to the minimum

- Nguồn: FR-09, A-01, A-22 · known_bug: https://github.com/tkob-team/eshop-sut/issues/323
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu BIGBUY (giảm 50.000, ngưỡng 500.000)
- Expected (đã khoá): Trả 200; discount_amount = 50000, final_amount = 450000
- Assertion fail:
  - [CPN-DOM-06] status 200: expected 400 to be one of [ 200 ]
  - [CPN-DOM-06] discount_amount equals 50000: expected undefined to deeply equal 50000
  - [CPN-DOM-06] final_amount equals 450000: expected undefined to deeply equal 450000

`[CPN-DOM-06] Verify apply fixed coupon with a total equal to the minimum` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "BIGBUY", "total_amount": 500000, "user_id": 8}
```

nhận:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 500,000 ₫ để áp dụng mã này"}
```

## CPN-DOM-08 – Verify apply two-use coupon with a total equal to the minimum

- Nguồn: FR-09, A-01, A-22 · known_bug: https://github.com/tkob-team/eshop-sut/issues/323
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu VIP100 (giảm 100.000, ngưỡng 300.000, 2 lượt)
- Expected (đã khoá): Trả 200; discount_amount = 100000, final_amount = 200000
- Assertion fail:
  - [CPN-DOM-08] status 200: expected 400 to be one of [ 200 ]
  - [CPN-DOM-08] discount_amount equals 100000: expected undefined to deeply equal 100000
  - [CPN-DOM-08] final_amount equals 200000: expected undefined to deeply equal 200000

`[CPN-DOM-08] Verify apply two-use coupon with a total equal to the minimum` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "VIP100", "total_amount": 300000, "user_id": 10}
```

nhận:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}
```

## CPN-DOM-14 – Verify apply coupon with total_amount sent as a numeric string

- Nguồn: A-13, A-02, A-03 · known_bug: không lập bug: C10
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 400 vì total_amount là chuỗi, không phải số; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-DOM-14] status 400: expected 200 to be one of [ 400 ]
  - [CPN-DOM-14] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-DOM-14] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-DOM-14] Verify apply coupon with total_amount sent as a numeric string` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": "500000", "user_id": 16}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-DOM-15 – Verify apply coupon with total_amount sent as an array

- Nguồn: A-13, A-02, A-03 · known_bug: không lập bug: C10
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 400 vì total_amount là mảng; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-DOM-15] status 400: expected 200 to be one of [ 400 ]
  - [CPN-DOM-15] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-DOM-15] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-DOM-15] Verify apply coupon with total_amount sent as an array` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": [500000], "user_id": 17}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-DOM-16 – Verify apply percent coupon with the smallest whole percentage

- Nguồn: FR-09, A-01, A-22, A-24 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng: 1%, ngưỡng 100.000
- Expected (đã khoá): Trả 200; discount_amount = 3000, final_amount = 297000
- Assertion fail:
  - [CPN-DOM-16] discount_amount equals 3000: expected +0 to deeply equal 3000
  - [CPN-DOM-16] final_amount equals 297000: expected 300000 to deeply equal 297000

`[CPN-DOM-16] Verify apply percent coupon with the smallest whole percentage` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN1796701373347", "total_amount": 300000, "user_id": 18}
```

nhận:

```
200 OK

{"success":true,"coupon_id":7,"discount_amount":0,"final_amount":300000,"message":"Áp dụng thành công! Giảm 1%"}
```

## CPN-DOM-17 – Verify apply percent coupon of 100 percent

- Nguồn: FR-09, A-01, A-22, A-24 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng: 100%, ngưỡng 100.000
- Expected (đã khoá): Trả 200; discount_amount = 200000, final_amount = 0
- Assertion fail:
  - [CPN-DOM-17] discount_amount equals 200000: expected -19800000 to deeply equal 200000
  - [CPN-DOM-17] final_amount equals 0: expected 20000000 to deeply equal +0

`[CPN-DOM-17] Verify apply percent coupon of 100 percent` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN1796701373619", "total_amount": 200000, "user_id": 19}
```

nhận:

```
200 OK

{"success":true,"coupon_id":8,"discount_amount":-19800000,"final_amount":20000000,"message":"Áp dụng thành công! Giảm 100%"}
```

## CPN-DOM-19 – Verify apply fixed coupon with a discount 1 above the total

- Nguồn: A-18, A-01, A-22, A-24 · known_bug: https://github.com/tkob-team/eshop-sut/issues/334
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng: giảm 50.000, ngưỡng 0
- Expected (đã khoá): Trả 200; final_amount = 0, không âm; discount_amount có type number
- Assertion fail:
  - [CPN-DOM-19] final_amount equals 0: expected -1 to deeply equal +0

`[CPN-DOM-19] Verify apply fixed coupon with a discount 1 above the total` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN179670137314", "total_amount": 49999, "user_id": 21}
```

nhận:

```
200 OK

{"success":true,"coupon_id":10,"discount_amount":50000,"final_amount":-1,"message":"Áp dụng thành công! Giảm 50,000 ₫"}
```

## CPN-DOM-24 – Verify apply coupon with an existing code in lowercase

- Nguồn: FR-09, A-10, A-07, A-02, A-03 · known_bug: không lập bug: C07
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 400 vì save10 không khớp mã SAVE10; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-DOM-24] status 400: expected 404 to be one of [ 400 ]

`[CPN-DOM-24] Verify apply coupon with an existing code in lowercase` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "save10", "total_amount": 500000, "user_id": 25}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

## CPN-DOM-25 – Verify apply coupon with a trailing space in the code

- Nguồn: FR-09, A-11, A-07, A-02, A-03 · known_bug: không lập bug: C07
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 400 vì mã thừa khoảng trắng ở cuối; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-DOM-25] status 400: expected 404 to be one of [ 400 ]

`[CPN-DOM-25] Verify apply coupon with a trailing space in the code` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10 ", "total_amount": 500000, "user_id": 26}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

## CPN-DOM-29 – Verify apply coupon with code sent as a number

- Nguồn: A-12, A-02, A-03 · known_bug: không lập bug: C07
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào
- Expected (đã khoá): Trả 400 vì code là số, không phải chuỗi; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-DOM-29] status 400: expected 404 to be one of [ 400 ]

`[CPN-DOM-29] Verify apply coupon with code sent as a number` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": 12345, "total_amount": 500000, "user_id": 30}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

## CPN-DOM-30 – Verify apply coupon without user_id

- Nguồn: FR-09, A-16, A-01, A-22 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 200; discount_amount = 50000, final_amount = 450000
- Assertion fail:
  - [CPN-DOM-30] discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-DOM-30] final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-DOM-30] Verify apply coupon without user_id` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-DOM-31 – Verify apply coupon with the user_id of another user counts for the token owner

- Nguồn: FR-09, A-15, A-17, A-01, A-22, A-07, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); có thêm user B chưa dùng mã; gọi bằng token của A, gửi user_id của B
- Expected (đã khoá): Trả 200 với discount_amount = 50000, final_amount = 450000; sau đó user B vẫn áp được SAVE10 (200), còn user A áp lại bị từ chối (400)
- Assertion fail:
  - [CPN-DOM-31] discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-DOM-31] final_amount equals 450000: expected 5000000 to deeply equal 450000
  - [CPN-DOM-31] đọc lại user B áp mã: discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-DOM-31] đọc lại user B áp mã: final_amount equals 450000: expected 5000000 to deeply equal 450000
  - [CPN-DOM-31] đọc lại user A áp lại: status 400: expected 200 to be one of [ 400 ]
  - [CPN-DOM-31] đọc lại user A áp lại: discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-DOM-31] đọc lại user A áp lại: final_amount not_exists: expected 5000000 to equal undefined

`[CPN-DOM-31] Verify apply coupon with the user_id of another user counts for the token owner` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 33}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-DOM-31] đọc lại 1 – user B áp mã` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 33}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-DOM-31] đọc lại 2 – user A áp lại` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 32}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-DOM-32 – Verify apply coupon with a malformed token

- Nguồn: FR-09, SEC-02, A-06, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-DOM-32] status 401: expected 200 to be one of [ 401 ]
  - [CPN-DOM-32] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-DOM-32] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-DOM-32] Verify apply coupon with a malformed token` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer invalid-token-str…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 34}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-STA-01 – Verify single-use coupon is exhausted after one successful use

- Nguồn: FR-09, A-17, A-01, A-22, A-07, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000), 1 lượt mỗi user
- Expected (đã khoá): Trả 200 (discount_amount = 50000, final_amount = 450000); S-01 ⇒ S-03: áp lại cùng mã bị từ chối 400; lần áp lại có message hoặc error không rỗng
- Assertion fail:
  - [CPN-STA-01] discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-STA-01] final_amount equals 450000: expected 5000000 to deeply equal 450000
  - [CPN-STA-01] đọc lại áp mã thêm một lần: status 400: expected 200 to be one of [ 400 ]
  - [CPN-STA-01] đọc lại áp mã thêm một lần: discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-STA-01] đọc lại áp mã thêm một lần: final_amount not_exists: expected 5000000 to equal undefined

`[CPN-STA-01] Verify single-use coupon is exhausted after one successful use` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 36}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-STA-01] đọc lại 1 – áp mã thêm một lần` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 36}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-STA-03 – Verify two-use coupon is exhausted after the second use

- Nguồn: FR-09, A-17, A-01, A-22, A-07, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu VIP100 (giảm 100.000, ngưỡng 300.000, 2 lượt); đã dùng 1 lượt (S-02)
- Expected (đã khoá): Lần hai trả 200 (discount_amount = 100000, final_amount = 400000); S-02 ⇒ S-03: lần ba bị từ chối 400
- Assertion fail:
  - [CPN-STA-03] đọc lại áp lần ba: status 400: expected 200 to be one of [ 400 ]
  - [CPN-STA-03] đọc lại áp lần ba: discount_amount not_exists: expected 100000 to equal undefined
  - [CPN-STA-03] đọc lại áp lần ba: final_amount not_exists: expected 400000 to equal undefined

`[CPN-STA-03] Verify two-use coupon is exhausted after the second use` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "VIP100", "total_amount": 500000, "user_id": 38}
```

nhận:

```
200 OK

{"success":true,"coupon_id":3,"discount_amount":100000,"final_amount":400000,"message":"Áp dụng thành công! Giảm 100,000 ₫"}
```

`[CPN-STA-03] đọc lại 1 – áp lần ba` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "VIP100", "total_amount": 500000, "user_id": 38}
```

nhận:

```
200 OK

{"success":true,"coupon_id":3,"discount_amount":100000,"final_amount":400000,"message":"Áp dụng thành công! Giảm 100,000 ₫"}
```

## CPN-STA-04 – Verify exhausted coupon is still rejected after logging in again

- Nguồn: FR-09, A-17, A-07, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); đã dùng hết 1 lượt (S-03), sau đó đăng nhập lại lấy token mới
- Expected (đã khoá): Trả 400 dù dùng token mới; S-03 giữ nguyên; không có discount_amount và final_amount trong response; gọi lại bằng token cũ cũng trả 400
- Assertion fail:
  - [CPN-STA-04] status 400: expected 200 to be one of [ 400 ]
  - [CPN-STA-04] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-STA-04] final_amount not_exists: expected 5000000 to equal undefined
  - [CPN-STA-04] đọc lại áp lại bằng token cũ: status 400: expected 200 to be one of [ 400 ]

`[CPN-STA-04] Verify exhausted coupon is still rejected after logging in again` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 39}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-STA-04] đọc lại 1 – áp lại bằng token cũ` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 39}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-STA-05 – Verify rejection for a total below the minimum does not consume a use

- Nguồn: FR-09, A-20, A-01, A-22, A-07, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 400; S-01 giữ nguyên: ngay sau đó áp với tổng 500.000 được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - [CPN-STA-05] đọc lại áp với tổng đủ ngưỡng: discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-STA-05] đọc lại áp với tổng đủ ngưỡng: final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-STA-05] Verify rejection for a total below the minimum does not consume a use` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 299999, "user_id": 40}
```

nhận:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}
```

`[CPN-STA-05] đọc lại 1 – áp với tổng đủ ngưỡng` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 40}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-STA-06 – Verify request without a token is rejected and does not consume a use

- Nguồn: FR-09, SEC-02, A-05, A-20, A-01, A-22, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); request gửi không có header Authorization
- Expected (đã khoá): Trả 401; S-01 giữ nguyên: áp lại có token được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - [CPN-STA-06] status 401: expected 200 to be one of [ 401 ]
  - [CPN-STA-06] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-STA-06] final_amount not_exists: expected 5000000 to equal undefined
  - [CPN-STA-06] đọc lại áp lại có token: discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-STA-06] đọc lại áp lại có token: final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-STA-06] Verify request without a token is rejected and does not consume a use` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 41}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-STA-06] đọc lại 1 – áp lại có token` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 41}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-STA-08 – Verify coupon deleted by admin can no longer be applied

- Nguồn: FR-09, A-07, A-02, A-03, A-24, API-5.2 · known_bug: không lập bug: C07
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng giảm 10.000, ngưỡng 0, đã bị admin xoá trước khi áp
- Expected (đã khoá): Trả 400 vì mã không còn trong CSDL (S-05); không có discount_amount và final_amount trong response; danh sách mã của admin không còn mã này
- Assertion fail:
  - [CPN-STA-08] status 400: expected 404 to be one of [ 400 ]

`[CPN-STA-08] Verify coupon deleted by admin can no longer be applied` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN1796701379318", "total_amount": 500000, "user_id": 43}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

`[CPN-STA-08] đọc lại 1 – danh sách mã` – gửi:

```
GET http://localhost:3000/api/coupons
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

[{"id":1,"code":"SAVE10","type":"percent","discount_value":10,"min_order_amount":300000,"expired_at":"2099-12-31","is_active":1,"max_uses_per_user":1},{"id":2,"code":"BIGBUY","type":"fixed","discount_value":50000,"min_order_amount":500000,"expired_at":"2099-12-31","is_active":1,"max_uses_per_user":1},{"id":3,"code":"VIP100","type":"fixed","discount_value":100000,"min_order_amount":300000,"expired_at":"2099-12-31","is_active":1,"max_uses_per_user":2},{"id":4,"code":"EXPIRED","type":"percent","discount_value":20,"min_order_amount":100000,"expired_at":"2020-01-01","is_active":1,"max_uses_per_user":1}]
```

## CPN-STA-09 – Verify coupon exhausted by one user can still be used by another user

- Nguồn: FR-09, A-17, A-01, A-22, A-07, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000); user A đã dùng hết lượt (S-03), user B chưa dùng
- Expected (đã khoá): User B được 200 (discount_amount = 50000, final_amount = 450000); user A áp lại vẫn bị từ chối 400
- Assertion fail:
  - [CPN-STA-09] discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-STA-09] final_amount equals 450000: expected 5000000 to deeply equal 450000
  - [CPN-STA-09] đọc lại user A áp lại: status 400: expected 200 to be one of [ 400 ]
  - [CPN-STA-09] đọc lại user A áp lại: discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-STA-09] đọc lại user A áp lại: final_amount not_exists: expected 5000000 to equal undefined

`[CPN-STA-09] Verify coupon exhausted by one user can still be used by another user` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 45}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-STA-09] đọc lại 1 – user A áp lại` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 44}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-STA-10 – Verify using up one coupon does not affect another coupon of the same user

- Nguồn: FR-09, A-17, A-01, A-22 · known_bug: https://github.com/tkob-team/eshop-sut/issues/323
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu BIGBUY (giảm 50.000, ngưỡng 500.000); user đã dùng hết lượt của SAVE10 nhưng chưa dùng BIGBUY
- Expected (đã khoá): Trả 200; discount_amount = 50000, final_amount = 450000
- Assertion fail:
  - [CPN-STA-10] status 200: expected 400 to be one of [ 200 ]
  - [CPN-STA-10] discount_amount equals 50000: expected undefined to deeply equal 50000
  - [CPN-STA-10] final_amount equals 450000: expected undefined to deeply equal 450000

`[CPN-STA-10] Verify using up one coupon does not affect another coupon of the same user` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "BIGBUY", "total_amount": 500000, "user_id": 46}
```

nhận:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 500,000 ₫ để áp dụng mã này"}
```

## CPN-SEC-01 – Verify apply coupon with a real token whose signature was altered

- Nguồn: SEC-02, FR-09, A-06, A-20, A-01, A-22, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - [CPN-SEC-01] status 401: expected 200 to be one of [ 401 ]
  - [CPN-SEC-01] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SEC-01] final_amount not_exists: expected 5000000 to equal undefined
  - [CPN-SEC-01] đọc lại áp lại bằng token đúng: discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-SEC-01] đọc lại áp lại bằng token đúng: final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-SEC-01] Verify apply coupon with a real token whose signature was altered` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 47}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-SEC-01] đọc lại 1 – áp lại bằng token đúng` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 47}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SEC-02 – Verify apply coupon with an unsigned token (alg none)

- Nguồn: SEC-02, FR-09, A-06, A-20, A-01, A-22, A-02, A-03, A-04 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000); response không chứa SQLITE, node_modules, .js:
- Assertion fail:
  - [CPN-SEC-02] status 401: expected 200 to be one of [ 401 ]
  - [CPN-SEC-02] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SEC-02] final_amount not_exists: expected 5000000 to equal undefined
  - [CPN-SEC-02] đọc lại áp lại bằng token đúng: discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-SEC-02] đọc lại áp lại bằng token đúng: final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-SEC-02] Verify apply coupon with an unsigned token (alg none)` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJub25lI…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 48}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-SEC-02] đọc lại 1 – áp lại bằng token đúng` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 48}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SEC-03 – Verify apply coupon with a valid token sent without the Bearer prefix

- Nguồn: SEC-02, FR-09, A-06, A-20, A-01, A-22, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - [CPN-SEC-03] status 401: expected 200 to be one of [ 401 ]
  - [CPN-SEC-03] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SEC-03] final_amount not_exists: expected 5000000 to equal undefined
  - [CPN-SEC-03] đọc lại áp lại bằng token đúng: discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-SEC-03] đọc lại áp lại bằng token đúng: final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-SEC-03] Verify apply coupon with a valid token sent without the Bearer prefix` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: eyJhbGciOiJIUzI1NiIsInR5…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 49}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-SEC-03] đọc lại 1 – áp lại bằng token đúng` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 49}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SEC-04 – Verify apply coupon with the Bearer prefix but no token

- Nguồn: SEC-02, FR-09, A-06, A-20, A-01, A-22, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Expected (đã khoá): Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - [CPN-SEC-04] status 401: expected 200 to be one of [ 401 ]
  - [CPN-SEC-04] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SEC-04] final_amount not_exists: expected 5000000 to equal undefined
  - [CPN-SEC-04] đọc lại áp lại bằng token đúng: discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-SEC-04] đọc lại áp lại bằng token đúng: final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-SEC-04] Verify apply coupon with the Bearer prefix but no token` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 50}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-SEC-04] đọc lại 1 – áp lại bằng token đúng` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 50}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SEC-05 – Verify missing token is reported before an unknown coupon code

- Nguồn: SEC-02, FR-09, A-05, A-08, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; request không có header Authorization và mã không tồn tại
- Expected (đã khoá): Trả 401, không phải 400; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-SEC-05] status 401: expected 404 to be one of [ 401 ]

`[CPN-SEC-05] Verify missing token is reported before an unknown coupon code` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
X-Student-Id: 23120255

{"code": "NOSUCHCODE", "total_amount": 500000, "user_id": 51}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

## CPN-SEC-06 – Verify exhausted user cannot reuse a coupon by sending another user_id

- Nguồn: SEC-02, FR-09, A-15, A-17, A-07, A-01, A-22, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user A đã dùng hết lượt, user B chưa dùng; gọi bằng token của A, gửi user_id của B
- Expected (đã khoá): Trả 400; không có discount_amount và final_amount trong response; user B không mất lượt: B áp mã được 200 (discount_amount = 50000, final_amount = 450000)
- Assertion fail:
  - [CPN-SEC-06] status 400: expected 200 to be one of [ 400 ]
  - [CPN-SEC-06] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SEC-06] final_amount not_exists: expected 5000000 to equal undefined
  - [CPN-SEC-06] đọc lại user B áp mã: discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-SEC-06] đọc lại user B áp mã: final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-SEC-06] Verify exhausted user cannot reuse a coupon by sending another user_id` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 53}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

`[CPN-SEC-06] đọc lại 1 – user B áp mã` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 53}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SEC-07 – Verify exhausted user cannot reuse a coupon by leaving out user_id

- Nguồn: SEC-02, FR-09, A-15, A-16, A-17, A-07, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết lượt
- Expected (đã khoá): Trả 400; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-SEC-07] status 400: expected 200 to be one of [ 400 ]
  - [CPN-SEC-07] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SEC-07] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-SEC-07] Verify exhausted user cannot reuse a coupon by leaving out user_id` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SEC-08 – Verify apply coupon with an always-true SQL condition in the code

- Nguồn: SEC-05, FR-09, A-07, A-04, A-02, A-03 · known_bug: không lập bug: C07
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào
- Expected (đã khoá): Trả 400 vì chuỗi này không phải mã có trong CSDL; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SEC-08] status 400: expected 404 to be one of [ 400 ]

`[CPN-SEC-08] Verify apply coupon with an always-true SQL condition in the code` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "' OR '1'='1", "total_amount": 500000, "user_id": 55}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

## CPN-SEC-09 – Verify apply coupon with a SQL comment after a valid code

- Nguồn: SEC-05, FR-09, A-07, A-04, A-02, A-03 · known_bug: không lập bug: C07
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Expected (đã khoá): Trả 400 vì chuỗi này không phải mã có trong CSDL; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SEC-09] status 400: expected 404 to be one of [ 400 ]

`[CPN-SEC-09] Verify apply coupon with a SQL comment after a valid code` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10' -- ", "total_amount": 500000, "user_id": 56}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

## CPN-SEC-10 – Verify apply coupon with a single apostrophe in the code

- Nguồn: SEC-05, FR-09, A-07, A-04, A-02, A-03 · known_bug: không lập bug: C07
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào
- Expected (đã khoá): Trả 400 vì mã không có trong CSDL; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SEC-10] status 400: expected 404 to be one of [ 400 ]

`[CPN-SEC-10] Verify apply coupon with a single apostrophe in the code` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "O'BRIEN", "total_amount": 500000, "user_id": 57}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

## CPN-SEC-11 – Verify exhausted user cannot reuse a coupon through SQL injection in user_id

- Nguồn: SEC-05, FR-09, A-07, A-04, A-15, A-17, A-02, A-03 · known_bug: https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết lượt
- Expected (đã khoá): Trả 400 vì user đã dùng hết lượt, user_id không ảnh hưởng kết quả; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SEC-11] status 400: expected 200 to be one of [ 400 ]
  - [CPN-SEC-11] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SEC-11] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-SEC-11] Verify exhausted user cannot reuse a coupon through SQL injection in user_id` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": "0 OR 1=0"}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SCH-02 – Verify response schema of a successfully applied fixed coupon

- Nguồn: API-5.1, A-01, A-22 · known_bug: https://github.com/tkob-team/eshop-sut/issues/323
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu BIGBUY
- Expected (đã khoá): Trả 200, Content-Type JSON, body là object có discount_amount và final_amount kiểu number
- Assertion fail:
  - [CPN-SCH-02] status 200: expected 400 to be one of [ 200 ]
  - [CPN-SCH-02] schema: expected data to satisfy schema but found following errors: 
data should have required property 'discount_amount', data should have required property 'final_amount'

`[CPN-SCH-02] Verify response schema of a successfully applied fixed coupon` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "BIGBUY", "total_amount": 500000, "user_id": 60}
```

nhận:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 500,000 ₫ để áp dụng mã này"}
```

## CPN-SCH-03 – Verify error schema when the coupon does not exist

- Nguồn: FR-09, A-07, A-02, A-03, A-04 · known_bug: không lập bug: C07
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào
- Expected (đã khoá): Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SCH-03] status 400: expected 404 to be one of [ 400 ]

`[CPN-SCH-03] Verify error schema when the coupon does not exist` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "NOSUCHCODE", "total_amount": 500000, "user_id": 61}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

## CPN-SCH-06 – Verify error schema when the user has no uses left

- Nguồn: FR-09, A-17, A-07, A-02, A-03, A-04 · known_bug: https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết lượt
- Expected (đã khoá): Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SCH-06] status 400: expected 200 to be one of [ 400 ]
  - [CPN-SCH-06] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SCH-06] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-SCH-06] Verify error schema when the user has no uses left` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 64}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SCH-07 – Verify error schema when total_amount has the wrong type

- Nguồn: A-13, A-02, A-03, A-04 · known_bug: không lập bug: C10
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Expected (đã khoá): Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SCH-07] status 400: expected 200 to be one of [ 400 ]
  - [CPN-SCH-07] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SCH-07] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-SCH-07] Verify error schema when total_amount has the wrong type` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": [500000], "user_id": 65}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SCH-08 – Verify error schema when the JSON body is broken

- Nguồn: A-09, A-02, A-03, A-04 · known_bug: https://github.com/tkob-team/eshop-sut/issues/333
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào
- Expected (đã khoá): Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SCH-08] discount_amount not_exists: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [CPN-SCH-08] final_amount not_exists: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [CPN-SCH-08] schema: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [CPN-SCH-08] header Content-Type chứa application/json: expected 'text/html; charset=utf-8' to include 'application/json'
  - [CPN-SCH-08] body không chứa node_modules: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include 'node_modules'
  - [CPN-SCH-08] body không chứa .js:: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include '.js:'

`[CPN-SCH-08] Verify error schema when the JSON body is broken` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000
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
<pre>SyntaxError: Expected &#39;,&#39; or &#39;}&#39; after property value in JSON at position 41 (line 1 column 42)<br> &nbsp; &nbsp;at JSON.parse (&lt;anonymous&gt;)<br> &nbsp; &nbsp;at parse (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\body-parser\lib\types\json.js:72:19)<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\body-parser\lib\read.js:162:18<br> &nbsp; &nbsp;at AsyncResource.runInAsyncScope (node:async_hooks:227:14)<br> &nbsp; &nbsp;at invokeCallback (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:238:16)<br> &nbsp; &nbsp;at done (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:227:7)<br> &nbsp; &nbsp;at IncomingMessage.onEnd (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:287:7)<br> &nbsp; &nbsp;at IncomingMessage.emit (node:events:509:28)<br> &nbsp; &nbsp;at endReadableNT (node:internal/streams/readable:1729:12)<br> &nbsp; &nbsp;at process.processTicksAndRejections (node:internal/process/task_queues:90:21)</pre>
</body>
</html>

```

## CPN-SCH-09 – Verify error schema when no token is sent

- Nguồn: FR-09, SEC-02, A-05, A-02, A-03, A-04 · known_bug: https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Expected (đã khoá): Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SCH-09] status 401: expected 200 to be one of [ 401 ]
  - [CPN-SCH-09] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SCH-09] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-SCH-09] Verify error schema when no token is sent` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 67}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SCH-10 – Verify error schema when the token is malformed

- Nguồn: FR-09, SEC-02, A-06, A-02, A-03, A-04 · known_bug: https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt)
- Expected (đã khoá): Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [CPN-SCH-10] status 401: expected 200 to be one of [ 401 ]
  - [CPN-SCH-10] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SCH-10] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-SCH-10] Verify error schema when the token is malformed` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer abc.def.ghi
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 68}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SV-01 – Verify apply coupon rejects token of a deleted user account

- Nguồn: SEC-02, FR-09, FR-19, A-06, A-02, A-03, A-25 · known_bug: https://github.com/tkob-team/eshop-sut/issues/324
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập lấy token, sau đó tài khoản này bị admin xóa qua DELETE /api/admin/users/:id
- Expected (đã khoá): Trả 401 vì tài khoản gắn với JWT không còn tồn tại; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-SV-01] status 401: expected 200 to be one of [ 401 ]
  - [CPN-SV-01] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SV-01] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-SV-01] Verify apply coupon rejects token of a deleted user account` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SV-02 – Verify apply coupon ignores client-supplied discount_amount and final_amount overrides in body

- Nguồn: FR-09, API-5.1, A-01, A-22 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 200; server tự tính discount_amount = 50000 và final_amount = 450000, bỏ qua giá trị giả mạo do client gửi trong body
- Assertion fail:
  - [CPN-SV-02] discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-SV-02] final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-SV-02] Verify apply coupon ignores client-supplied discount_amount and final_amount overrides in body` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "discount_amount": 499000, "final_amount": 1000}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SV-05 – Verify apply coupon rejects text/plain Content-Type header

- Nguồn: API-5.1, A-09, A-02, A-03, A-04, A-26 · known_bug: https://github.com/tkob-team/eshop-sut/issues/322, https://github.com/tkob-team/eshop-sut/issues/332
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Expected (đã khoá): Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; không có discount_amount và final_amount trong response; dữ liệu không đổi (đọc lại)
- Assertion fail:
  - [CPN-SV-05] status 400/415: expected 500 to be one of [ 400, 415 ]
  - [CPN-SV-05] discount_amount not_exists: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [CPN-SV-05] final_amount not_exists: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [CPN-SV-05] schema: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [CPN-SV-05] body không chứa node_modules: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include 'node_modules'
  - [CPN-SV-05] body không chứa .js:: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include '.js:'
  - [CPN-SV-05] đọc lại áp lại với Content-Type JSON, chưa mất lượt: discount_amount equals 50000: expected -4500000 to deeply equal 50000
  - [CPN-SV-05] đọc lại áp lại với Content-Type JSON, chưa mất lượt: final_amount equals 450000: expected 5000000 to deeply equal 450000

`[CPN-SV-05] Verify apply coupon rejects text/plain Content-Type header` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Authorization: Bearer eyJhbGciOiJIUzI1N…
Content-Type: text/plain
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 73}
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
<pre>TypeError: Cannot destructure property &#39;code&#39; of &#39;req.body&#39; as it is undefined.<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\server.js:364:11<br> &nbsp; &nbsp;at Layer.handleRequest (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\layer.js:152:17)<br> &nbsp; &nbsp;at next (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\route.js:157:13)<br> &nbsp; &nbsp;at Route.dispatch (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\route.js:117:3)<br> &nbsp; &nbsp;at handle (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\index.js:435:11)<br> &nbsp; &nbsp;at Layer.handleRequest (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\layer.js:152:17)<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\index.js:295:15<br> &nbsp; &nbsp;at processParams (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\index.js:582:12)<br> &nbsp; &nbsp;at next (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\index.js:291:5)<br> &nbsp; &nbsp;at read (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\body-parser\lib\read.js:62:5)</pre>
</body>
</html>

```

`[CPN-SV-05] đọc lại 1 – áp lại với Content-Type JSON, chưa mất lượt` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 73}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

## CPN-SV-06 – Verify two-use coupon is rejected on second attempt if admin deletes the coupon after the first use

- Nguồn: FR-09, FR-17, API-6.4, A-07, A-02, A-03, A-24 · known_bug: không lập bug: C07
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập; mã riêng giảm 10.000, ngưỡng 0, max_uses_per_user = 2; user đã áp thành công lần 1 (còn 1 lượt), sau đó admin xóa mã qua DELETE /api/admin/coupons/:id
- Expected (đã khoá): Trả 400 vì mã không còn tồn tại trong CSDL dù user vẫn còn lượt dùng; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-SV-06] status 400: expected 404 to be one of [ 400 ]

`[CPN-SV-06] Verify two-use coupon is rejected on second attempt if admin deletes the coupon after the first use` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN1796701386789", "total_amount": 500000, "user_id": 74}
```

nhận:

```
404 Not Found

{"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"}
```

## CPN-SV-07 – Verify exhausted user cannot bypass usage limit by sending coupon internal fields in body

- Nguồn: FR-09, API-5.1, A-07, A-02, A-03, A-17 · known_bug: https://github.com/tkob-team/eshop-sut/issues/328
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết 1 lượt của SAVE10
- Expected (đã khoá): Trả 400 vì user đã dùng hết lượt theo dữ liệu CSDL, bỏ qua các thuộc tính cấu hình mã giả mạo trong body; không có discount_amount và final_amount trong response
- Assertion fail:
  - [CPN-SV-07] status 400: expected 200 to be one of [ 400 ]
  - [CPN-SV-07] discount_amount not_exists: expected -4500000 to equal undefined
  - [CPN-SV-07] final_amount not_exists: expected 5000000 to equal undefined

`[CPN-SV-07] Verify exhausted user cannot bypass usage limit by sending coupon internal fields in body` – gửi:

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 75, "max_uses_per_user": 99, "used_count": 0, "is_active": 1}
```

nhận:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

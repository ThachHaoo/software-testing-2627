# Dữ kiện TC Failed – Admin order status

Script trích từ `api3-order-status.json` (bắt đầu 2026-12-08 01:33:30). Chỉ có dữ kiện: không nguyên nhân, không severity, không mô tả bug. SV chạy lại để xác nhận rồi tự viết bug report.

## ORD-DOM-16 – Verify update order status with a malformed token

- Nguồn: SEC-02, A-06, A-04, A-18, A-20 · known_bug: không lập bug: O04
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 401 vì token không phải JWT; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-DOM-16] status 401: expected 403 to be one of [ 401 ]

`[ORD-DOM-16] Verify update order status with a malformed token` – gửi:

```
PUT http://localhost:3000/api/admin/orders/16/status
Content-Type: application/json
Authorization: Bearer abc.def.ghi
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

nhận:

```
403 Forbidden

{"error":"Forbidden"}
```

`[ORD-DOM-16] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/16
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":16,"user_id":18,"total_amount":200000,"status":"pending","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:34"}
```

## ORD-DOM-17 – Verify update order status with the token of the user who owns the order

- Nguồn: FR-18, SEC-03, A-07, A-04, A-18, A-20 · known_bug: https://github.com/tkob-team/eshop-sut/issues/325
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 403 vì user thường không có role admin; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-DOM-17] status 403: expected 200 to be one of [ 403 ]
  - [ORD-DOM-17] đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending'

`[ORD-DOM-17] Verify update order status with the token of the user who owns the order` – gửi:

```
PUT http://localhost:3000/api/admin/orders/17/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

nhận:

```
200 OK

{"message":"Order status updated"}
```

`[ORD-DOM-17] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/17
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":17,"user_id":19,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:34"}
```

## ORD-STA-24 – Verify admin cannot change order status from canceled to delivered

- Nguồn: FR-10, FR-18, A-17, A-04, A-18, A-20 · known_bug: https://github.com/tkob-team/eshop-sut/issues/326
- Tiền điều kiện: User riêng có một đơn riêng đang ở canceled
- Expected (đã khoá): Trả 400 vì canceled là trạng thái kết thúc; đọc lại đơn: vẫn là canceled
- Assertion fail:
  - [ORD-STA-24] status 400: expected 200 to be one of [ 400 ]
  - [ORD-STA-24] đọc lại đơn: status equals "canceled": expected 'delivered' to deeply equal 'canceled'

`[ORD-STA-24] Verify admin cannot change order status from canceled to delivered` – gửi:

```
PUT http://localhost:3000/api/admin/orders/45/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "delivered"
}
```

nhận:

```
200 OK

{"message":"Order status updated"}
```

`[ORD-STA-24] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/45
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":45,"user_id":47,"total_amount":200000,"status":"delivered","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:42"}
```

## ORD-SEC-01 – Verify update order status with a real admin token whose signature was altered

- Nguồn: SEC-02, A-06, A-04, A-18, A-20 · known_bug: không lập bug: O04
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 401 vì chữ ký token sai; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-SEC-01] status 401: expected 403 to be one of [ 401 ]

`[ORD-SEC-01] Verify update order status with a real admin token whose signature was altered` – gửi:

```
PUT http://localhost:3000/api/admin/orders/47/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

nhận:

```
403 Forbidden

{"error":"Forbidden"}
```

`[ORD-SEC-01] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/47
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":47,"user_id":49,"total_amount":200000,"status":"pending","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:43"}
```

## ORD-SEC-02 – Verify update order status with an unsigned token claiming role admin (alg none)

- Nguồn: SEC-02, SEC-03, A-06, A-04, A-18, A-20 · known_bug: không lập bug: O04
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 401 vì token không có chữ ký; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-SEC-02] status 401: expected 403 to be one of [ 401 ]

`[ORD-SEC-02] Verify update order status with an unsigned token claiming role admin (alg none)` – gửi:

```
PUT http://localhost:3000/api/admin/orders/48/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJub25lI…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

nhận:

```
403 Forbidden

{"error":"Forbidden"}
```

`[ORD-SEC-02] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/48
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":48,"user_id":50,"total_amount":200000,"status":"pending","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:43"}
```

## ORD-SEC-05 – Verify user cannot change the order status of another user

- Nguồn: SEC-03, FR-18, A-07, A-04, A-18, A-20 · known_bug: https://github.com/tkob-team/eshop-sut/issues/325
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending; user B cũng có một đơn pending; gọi bằng token của B lên đơn của A
- Expected (đã khoá): Trả 403 vì user B không có role admin; đọc lại: cả đơn A và đơn B vẫn là pending
- Assertion fail:
  - [ORD-SEC-05] status 403: expected 200 to be one of [ 403 ]
  - [ORD-SEC-05] đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending'

`[ORD-SEC-05] Verify user cannot change the order status of another user` – gửi:

```
PUT http://localhost:3000/api/admin/orders/51/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

nhận:

```
200 OK

{"message":"Order status updated"}
```

`[ORD-SEC-05] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/51
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":51,"user_id":53,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:44"}
```

`[ORD-SEC-05] đọc lại 2 – đơn B` – gửi:

```
GET http://localhost:3000/api/orders/52
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":52,"user_id":54,"total_amount":200000,"status":"pending","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:44"}
```

## ORD-SEC-06 – Verify user cannot cancel their own order through the admin API

- Nguồn: SEC-03, FR-18, A-07, A-04, A-18, A-20 · known_bug: https://github.com/tkob-team/eshop-sut/issues/325
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 403 vì user thường không được gọi API Admin, dù đơn pending được phép huỷ; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-SEC-06] status 403: expected 200 to be one of [ 403 ]
  - [ORD-SEC-06] đọc lại đơn: status equals "pending": expected 'canceled' to deeply equal 'pending'

`[ORD-SEC-06] Verify user cannot cancel their own order through the admin API` – gửi:

```
PUT http://localhost:3000/api/admin/orders/53/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "canceled"
}
```

nhận:

```
200 OK

{"message":"Order status updated"}
```

`[ORD-SEC-06] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/53
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":53,"user_id":55,"total_amount":200000,"status":"canceled","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:44"}
```

## ORD-SEC-07 – Verify user cannot gain admin rights by sending role admin in the body

- Nguồn: SEC-03, FR-18, A-07, A-04, A-18, A-20 · known_bug: https://github.com/tkob-team/eshop-sut/issues/325
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 403 vì vai trò lấy từ token, không lấy từ body; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-SEC-07] status 403: expected 200 to be one of [ 403 ]
  - [ORD-SEC-07] đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending'

`[ORD-SEC-07] Verify user cannot gain admin rights by sending role admin in the body` – gửi:

```
PUT http://localhost:3000/api/admin/orders/54/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed",
  "role": "admin"
}
```

nhận:

```
200 OK

{"message":"Order status updated"}
```

`[ORD-SEC-07] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/54
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":54,"user_id":56,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:45"}
```

## ORD-SEC-08 – Verify role is checked before the status value

- Nguồn: SEC-03, FR-18, A-07, A-19, A-04, A-18, A-20 · known_bug: https://github.com/tkob-team/eshop-sut/issues/325
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 403 vì phân quyền kiểm trước dữ liệu, không phải 400; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-SEC-08] status 403: expected 400 to be one of [ 403 ]

`[ORD-SEC-08] Verify role is checked before the status value` – gửi:

```
PUT http://localhost:3000/api/admin/orders/55/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{}
```

nhận:

```
400 Bad Request

{"error":"Invalid state transition from pending to undefined"}
```

`[ORD-SEC-08] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/55
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":55,"user_id":57,"total_amount":200000,"status":"pending","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:45"}
```

## ORD-SEC-09 – Verify role is checked before the order is looked up

- Nguồn: SEC-03, FR-18, A-07, A-19, A-04, A-18, A-20 · known_bug: https://github.com/tkob-team/eshop-sut/issues/325
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 403 vì phân quyền kiểm trước khi tìm đơn, không phải 404; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-SEC-09] status 403: expected 404 to be one of [ 403 ]

`[ORD-SEC-09] Verify role is checked before the order is looked up` – gửi:

```
PUT http://localhost:3000/api/admin/orders/999999999/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

nhận:

```
404 Not Found

{"error":"Order not found"}
```

`[ORD-SEC-09] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/56
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":56,"user_id":58,"total_amount":200000,"status":"pending","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:45"}
```

## ORD-SCH-05 – Verify error schema when the JSON body is broken

- Nguồn: A-13, A-02, A-03, A-18, A-20 · known_bug: https://github.com/tkob-team/eshop-sut/issues/333
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [ORD-SCH-05] schema: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [ORD-SCH-05] header Content-Type chứa application/json: expected 'text/html; charset=utf-8' to include 'application/json'
  - [ORD-SCH-05] body không chứa node_modules: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include 'node_modules'
  - [ORD-SCH-05] body không chứa .js:: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include '.js:'

`[ORD-SCH-05] Verify error schema when the JSON body is broken` – gửi:

```
PUT http://localhost:3000/api/admin/orders/67/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"status": "confirmed"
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
<pre>SyntaxError: Expected &#39;,&#39; or &#39;}&#39; after property value in JSON at position 22 (line 1 column 23)<br> &nbsp; &nbsp;at JSON.parse (&lt;anonymous&gt;)<br> &nbsp; &nbsp;at parse (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\body-parser\lib\types\json.js:72:19)<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\body-parser\lib\read.js:162:18<br> &nbsp; &nbsp;at AsyncResource.runInAsyncScope (node:async_hooks:227:14)<br> &nbsp; &nbsp;at invokeCallback (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:238:16)<br> &nbsp; &nbsp;at done (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:227:7)<br> &nbsp; &nbsp;at IncomingMessage.onEnd (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\raw-body\index.js:287:7)<br> &nbsp; &nbsp;at IncomingMessage.emit (node:events:509:28)<br> &nbsp; &nbsp;at endReadableNT (node:internal/streams/readable:1729:12)<br> &nbsp; &nbsp;at process.processTicksAndRejections (node:internal/process/task_queues:90:21)</pre>
</body>
</html>

```

## ORD-SCH-07 – Verify error schema when the token is malformed

- Nguồn: SEC-02, A-06, A-02, A-03, A-18, A-20 · known_bug: không lập bug: O04
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [ORD-SCH-07] status 401: expected 403 to be one of [ 401 ]

`[ORD-SCH-07] Verify error schema when the token is malformed` – gửi:

```
PUT http://localhost:3000/api/admin/orders/69/status
Content-Type: application/json
Authorization: Bearer abc.def.ghi
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

nhận:

```
403 Forbidden

{"error":"Forbidden"}
```

## ORD-SCH-08 – Verify error schema when the caller is not an admin

- Nguồn: SEC-03, A-07, A-02, A-03, A-18, A-20 · known_bug: https://github.com/tkob-team/eshop-sut/issues/325
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 403; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js
- Assertion fail:
  - [ORD-SCH-08] status 403: expected 200 to be one of [ 403 ]

`[ORD-SCH-08] Verify error schema when the caller is not an admin` – gửi:

```
PUT http://localhost:3000/api/admin/orders/70/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

nhận:

```
200 OK

{"message":"Order status updated"}
```

## ORD-SV-02 – Verify user cannot cancel order after admin has moved it to shipping

- Nguồn: FR-10, FR-18, API-4.6, A-04, A-18, A-20, A-24 · known_bug: https://github.com/tkob-team/eshop-sut/issues/327
- Tiền điều kiện: User riêng có một đơn riêng được admin chuyển lần lượt pending -> confirmed -> shipping qua PUT /api/admin/orders/:id/status
- Expected (đã khoá): Trả 400 hoặc 403 vì đơn đã ở trạng thái shipping nên user không được tự hủy; đọc lại đơn qua GET /api/orders/{{oid}}: vẫn là shipping
- Assertion fail:
  - [ORD-SV-02] status 400/403: expected 200 to be one of [ 400, 403 ]
  - [ORD-SV-02] đọc lại đơn: status equals "shipping": expected 'canceled' to deeply equal 'shipping'

`[ORD-SV-02] Verify user cannot cancel order after admin has moved it to shipping` – gửi:

```
PUT http://localhost:3000/api/orders/73/cancel
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"message":"Order canceled successfully"}
```

`[ORD-SV-02] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/73
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":73,"user_id":75,"total_amount":200000,"status":"canceled","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:49"}
```

## ORD-SV-03 – Verify update order status rejects token of a deleted user account

- Nguồn: SEC-02, SEC-03, FR-19, A-06, A-04, A-18, A-20, A-22 · known_bug: https://github.com/tkob-team/eshop-sut/issues/325
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending; tạo một tài khoản phụ lấy token rồi dùng admin xóa tài khoản đó qua DELETE /api/admin/users/:id
- Expected (đã khoá): Trả 401 vì tài khoản gắn với token không còn tồn tại; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-SV-03] status 401: expected 200 to be one of [ 401 ]
  - [ORD-SV-03] đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending'

`[ORD-SV-03] Verify update order status rejects token of a deleted user account` – gửi:

```
PUT http://localhost:3000/api/admin/orders/74/status
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{
  "status": "confirmed"
}
```

nhận:

```
200 OK

{"message":"Order status updated"}
```

`[ORD-SV-03] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/74
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":74,"user_id":76,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:49"}
```

## ORD-SV-05 – Verify update order status rejects text/plain Content-Type header

- Nguồn: API-6.2, A-13, A-02, A-03, A-18, A-20, A-23 · known_bug: https://github.com/tkob-team/eshop-sut/issues/332
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Expected (đã khoá): Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; đọc lại đơn: vẫn là pending
- Assertion fail:
  - [ORD-SV-05] status 400/415: expected 500 to be one of [ 400, 415 ]
  - [ORD-SV-05] schema: response không phải JSON: <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Error</title>
</head>
<body>
<
  - [ORD-SV-05] body không chứa node_modules: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include 'node_modules'
  - [ORD-SV-05] body không chứa .js:: expected '<!DOCTYPE html>\n<html lang="en">\n<h…' to not include '.js:'

`[ORD-SV-05] Verify update order status rejects text/plain Content-Type header` – gửi:

```
PUT http://localhost:3000/api/admin/orders/76/status
Authorization: Bearer eyJhbGciOiJIUzI1N…
Content-Type: text/plain
X-Student-Id: 23120255

{"status": "confirmed"}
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
<pre>TypeError: Cannot destructure property &#39;status&#39; of &#39;req.body&#39; as it is undefined.<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\server.js:526:11<br> &nbsp; &nbsp;at Layer.handleRequest (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\layer.js:152:17)<br> &nbsp; &nbsp;at next (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\route.js:157:13)<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\server.js:108:5<br> &nbsp; &nbsp;at D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\jsonwebtoken\verify.js:261:12<br> &nbsp; &nbsp;at getSecret (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\jsonwebtoken\verify.js:97:14)<br> &nbsp; &nbsp;at module.exports [as verify] (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\jsonwebtoken\verify.js:101:10)<br> &nbsp; &nbsp;at authenticateToken (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\server.js:105:7)<br> &nbsp; &nbsp;at Layer.handleRequest (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\layer.js:152:17)<br> &nbsp; &nbsp;at next (D:\HK7\Testing\Exercise\HW\eshop-sut\backend\node_modules\router\lib\route.js:157:13)</pre>
</body>
</html>

```

`[ORD-SV-05] đọc lại 1 – đơn` – gửi:

```
GET http://localhost:3000/api/orders/76
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255
```

nhận:

```
200 OK

{"id":76,"user_id":79,"total_amount":200000,"status":"pending","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:50"}
```

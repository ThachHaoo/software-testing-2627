# BUG-C03

- Tiêu đề: [API Coupon] POST /api/apply-coupon từ chối mã giảm giá khi tổng đơn hàng bằng đúng ngưỡng tối thiểu min_order_amount (lỗi biên >= thành >)
- Severity: High
- Priority: High
- Ảnh: `HW06/evidence/bug_C03.png` (SV chụp)
- Issue: [#323](https://github.com/tkob-team/eshop-sut/issues/323)

## Mô tả

Khi người dùng đã đăng nhập gọi `POST /api/apply-coupon` để áp dụng mã giảm giá hợp lệ với giá trị `total_amount` bằng đúng `min_order_amount` của mã, hệ thống từ chối yêu cầu bằng mã lỗi **HTTP 400 Bad Request** kèm thông báo `"Đơn hàng chưa đủ giá trị tối thiểu ... ₫ để áp dụng mã này"` thay vì cho phép áp dụng thành công theo **FR-09** điều kiện **C3** (`README:118` quy định rõ: *"Tổng đơn hàng **>= (lớn hơn hoặc bằng)** `min_order_amount`"*).

Hiện tượng này tái hiện nhất quán trên cả 3 test case giá trị biên thuộc nhóm C03:
- **Mã `SAVE10` (`min_order_amount = 300000`, `total_amount = 300000`, `CPN-DOM-04`):** Expected trả `200` (`discount_amount = 30000`, `final_amount = 270000`); Actual trả `400` (`"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"`).
- **Mã `BIGBUY` (`min_order_amount = 500000`, `total_amount = 500000`, `CPN-DOM-06`):** Expected trả `200` (`discount_amount = 50000`, `final_amount = 450000`); Actual trả `400` (`"Đơn hàng chưa đủ giá trị tối thiểu 500,000 ₫ để áp dụng mã này"`).
- **Mã `VIP100` (`min_order_amount = 300000`, `total_amount = 300000`, `CPN-DOM-08`):** Expected trả `200` (`discount_amount = 100000`, `final_amount = 200000`); Actual trả `400` (`"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"`).

(Ghi nhận thêm từ `fail_groups.md`: lỗi biên này cũng gây thất bại dây chuyền ở 2 test case khác dùng mã `BIGBUY` với `total_amount = 500000` thuộc nhóm `C04` là `CPN-STA-10` và `CPN-SCH-02`).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng mới (chưa sử dụng mã giảm giá nào) và lấy JWT `token` cùng `user_id`.
3. Gửi request `POST http://localhost:3000/api/apply-coupon` kèm header `Authorization: Bearer <token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON có `total_amount` bằng đúng ngưỡng tối thiểu của mã `SAVE10` (`300000`, `CPN-DOM-04`):
   ```json
   {"code": "SAVE10", "total_amount": 300000, "user_id": 6}
   ```
4. Quan sát HTTP Status Code và nội dung JSON trả về (Expected: `200 OK` với `discount_amount = 30000`, `final_amount = 270000`; Actual: `400 Bad Request` với `{"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}`).
5. Tái hiện tương tự với mã `BIGBUY` khi gửi `total_amount = 500000` (`CPN-DOM-06`) và mã `VIP100` khi gửi `total_amount = 300000` (`CPN-DOM-08`).

## Nhận định

- **Quan sát hành vi hộp đen:** Khi kiểm thử quanh điểm biên `min_order_amount` của mã `BIGBUY` (`500000`), giá trị dưới biên 1 đơn vị (`499999`, `CPN-DOM-05`) trả về `400`, giá trị trên biên 1 đơn vị (`500001`, `CPN-DOM-07`) trả về `200`, nhưng tại chính điểm biên (`500000`, `CPN-DOM-06`) lại trả về `400`. Điều này cho thấy hệ thống đang kiểm tra điều kiện ngưỡng bằng phép so sánh nghiêm ngặt (`total_amount > min_order_amount` hoặc từ chối khi `total_amount <= min_order_amount`) thay vì phép so sánh lớn hơn hoặc bằng (`total_amount >= min_order_amount`) theo **FR-09** điều kiện **C3** (`README:118`).
- **Tác động:** Người dùng có đơn hàng đạt đúng giá trị tối thiểu theo quy định khuyến mãi không thể áp dụng mã giảm giá (bị hụt mất 1 đơn vị giá trị), làm sai lệch điều kiện hưởng ưu đãi của khách hàng.

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C03.

Report:

- api2-coupon: lượt chính thức (SV chạy) 2026-12-08 10:42:49 – `HW06/newman/official/api2-coupon.html`

### C03 – `POST /api/apply-coupon`

- TC (3): CPN-DOM-04, CPN-DOM-06, CPN-DOM-08
- Nguồn của Expected: FR-09 C3 (README:118 ">= (lớn hơn hoặc bằng)")

#### CPN-DOM-04

- Nguồn: FR-09, A-01, A-22
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 300000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 30000, final_amount = 270000
- Assertion fail:
  - `status 200: expected 400 to be one of [ 200 ]`
  - `discount_amount equals 30000: expected undefined to deeply equal 30000`
  - `final_amount equals 270000: expected undefined to deeply equal 270000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 300000, "user_id": 6}
```

Actual:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}
```

#### CPN-DOM-06

- Nguồn: FR-09, A-01, A-22
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu BIGBUY (giảm 50.000, ngưỡng 500.000)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "BIGBUY", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 50000, final_amount = 450000
- Assertion fail:
  - `status 200: expected 400 to be one of [ 200 ]`
  - `discount_amount equals 50000: expected undefined to deeply equal 50000`
  - `final_amount equals 450000: expected undefined to deeply equal 450000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "BIGBUY", "total_amount": 500000, "user_id": 8}
```

Actual:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 500,000 ₫ để áp dụng mã này"}
```

#### CPN-DOM-08

- Nguồn: FR-09, A-01, A-22
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu VIP100 (giảm 100.000, ngưỡng 300.000, 2 lượt)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "VIP100", "total_amount": 300000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 100000, final_amount = 200000
- Assertion fail:
  - `status 200: expected 400 to be one of [ 200 ]`
  - `discount_amount equals 100000: expected undefined to deeply equal 100000`
  - `final_amount equals 200000: expected undefined to deeply equal 200000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "VIP100", "total_amount": 300000, "user_id": 10}
```

Actual:

```
400 Bad Request

{"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"}
```

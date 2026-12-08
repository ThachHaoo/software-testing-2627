# BUG-C01

- Tiêu đề: [API Coupon] POST /api/apply-coupon tính sai mức giảm giá và tổng thanh toán với mã giảm theo phần trăm (type = "percent")
- Severity: High
- Priority: High
- Ảnh: `HW06/evidence/bug_C01.png` (SV chụp)
- Issue: [#322](https://github.com/tkob-team/eshop-sut/issues/322)

## Mô tả

Khi người dùng đã đăng nhập gọi `POST /api/apply-coupon` để áp dụng mã giảm giá loại phần trăm (`type = "percent"`) thỏa mãn đầy đủ 5 điều kiện của **FR-09** (`README:114-121`), hệ thống trả về **HTTP 200 OK** nhưng giá trị `discount_amount` và `final_amount` tính toán sai hoàn toàn so với công thức quy định tại **FR-09** (`README:124-126`: `discount_amount = total × discount_value / 100` và `final_amount = total - discount_amount`).

Cụ thể, kết quả quan sát được trên cả 3 test case thuộc nhóm C01 đều lệch công thức:
- **Mã mẫu `SAVE10` (`discount_value = 10%`, `total_amount = 500000`, `CPN-DOM-01`):** Expected `discount_amount = 50000`, `final_amount = 450000`; Actual trả về `discount_amount = -4500000`, `final_amount = 5000000`.
- **Mã riêng `1%` (`discount_value = 1%`, `total_amount = 300000`, `CPN-DOM-16`):** Expected `discount_amount = 3000`, `final_amount = 297000`; Actual trả về `discount_amount = 0`, `final_amount = 300000`.
- **Mã riêng `100%` (`discount_value = 100%`, `total_amount = 200000`, `CPN-DOM-17`):** Expected `discount_amount = 200000`, `final_amount = 0`; Actual trả về `discount_amount = -19800000`, `final_amount = 20000000`.

(Ghi nhận thêm từ `fail_groups.md`: lỗi tính toán này cũng gây thất bại dây chuyền ở 13 test case khác có sử dụng mã `SAVE10` với `total_amount = 500000` thuộc nhóm `C02`).

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng mới (chưa từng sử dụng mã giảm giá) và lấy JWT `token` cùng `user_id`.
3. Gửi request `POST http://localhost:3000/api/apply-coupon` kèm header `Authorization: Bearer <token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON cho mã `SAVE10` (`CPN-DOM-01`):
   ```json
   {"code": "SAVE10", "total_amount": 500000, "user_id": 3}
   ```
4. Quan sát HTTP Status Code và giá trị `discount_amount`, `final_amount` trong JSON phản hồi (Expected: `200 OK`, `discount_amount = 50000`, `final_amount = 450000`; Actual: `200 OK` với `"discount_amount": -4500000`, `"final_amount": 5000000`).
5. Tái hiện tương tự với mã giảm giá loại `percent` có `discount_value = 1` và `total_amount = 300000` (`CPN-DOM-16`, Actual: `discount_amount = 0`, `final_amount = 300000`) hoặc `discount_value = 100` và `total_amount = 200000` (`CPN-DOM-17`, Actual: `discount_amount = -19800000`, `final_amount = 20000000`).

## Nhận định

- **Quan sát hành vi hộp đen:** Lỗi chỉ xảy ra với mã giảm giá loại `percent`, trong khi mã loại `fixed` có tổng đơn lớn hơn ngưỡng vẫn trả đúng số tiền giảm và số tiền cuối (`CPN-DOM-02`, `CPN-DOM-07` Passed). Đối chiếu 3 cặp số liệu đầu vào và đầu ra của loại `percent`:
  - Khi `total = 300000`, `discount_value = 1` thì hệ thống trả về `discount_amount = 0`, `final_amount = 300000`.
  - Khi `total = 500000`, `discount_value = 10` thì hệ thống trả về `discount_amount = -4500000`, `final_amount = 5000000`.
  - Khi `total = 200000`, `discount_value = 100` thì hệ thống trả về `discount_amount = -19800000`, `final_amount = 20000000`.
  Kết quả thực tế khớp với biểu thức `final_amount = total * discount_value` và `discount_amount = total - final_amount` thay vì công thức `discount_amount = total * discount_value / 100` và `final_amount = total - discount_amount` quy định ở **FR-09** (`README:124, 126`).
- **Tác động:** Làm sai lệch hoàn toàn số tiền được giảm và số tiền thanh toán của đơn hàng khi áp dụng mã phần trăm (khiến số tiền giảm bị âm và tổng thanh toán tăng gấp nhiều lần, hoặc không giảm đồng nào với mã 1%), vi phạm trực tiếp yêu cầu chức năng **FR-09** (`README:124-126`).

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C01.

Report:

- api2-coupon: lượt chính thức (SV chạy) 2026-12-08 10:42:49 – `HW06/newman/official/api2-coupon.html`

### C01 – `POST /api/apply-coupon`

- TC (3): CPN-DOM-01, CPN-DOM-16, CPN-DOM-17
- Nguồn của Expected: FR-09 (README:124, README:126)

#### CPN-DOM-01

- Nguồn: FR-09, API-5.1, A-01, A-22
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 50000, final_amount = 450000; header Content-Type: application/json
- Assertion fail:
  - `discount_amount equals 50000: expected -4500000 to deeply equal 50000`
  - `final_amount equals 450000: expected 5000000 to deeply equal 450000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "SAVE10", "total_amount": 500000, "user_id": 3}
```

Actual:

```
200 OK

{"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}
```

#### CPN-DOM-16

- Nguồn: FR-09, A-01, A-22, A-24
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng: 1%, ngưỡng 100.000
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 300000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 3000, final_amount = 297000
- Assertion fail:
  - `discount_amount equals 3000: expected +0 to deeply equal 3000`
  - `final_amount equals 297000: expected 300000 to deeply equal 297000`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN1796701373347", "total_amount": 300000, "user_id": 18}
```

Actual:

```
200 OK

{"success":true,"coupon_id":7,"discount_amount":0,"final_amount":300000,"message":"Áp dụng thành công! Giảm 1%"}
```

#### CPN-DOM-17

- Nguồn: FR-09, A-01, A-22, A-24
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng: 100%, ngưỡng 100.000
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 200000, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; discount_amount = 200000, final_amount = 0
- Assertion fail:
  - `discount_amount equals 200000: expected -19800000 to deeply equal 200000`
  - `final_amount equals 0: expected 20000000 to deeply equal +0`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN1796701373619", "total_amount": 200000, "user_id": 19}
```

Actual:

```
200 OK

{"success":true,"coupon_id":8,"discount_amount":-19800000,"final_amount":20000000,"message":"Áp dụng thành công! Giảm 100%"}
```

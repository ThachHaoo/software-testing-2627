# BUG-C11

- Tiêu đề: [API Coupon] POST /api/apply-coupon trả về giá trị thanh toán cuối cùng `final_amount` âm (-1) khi mức giảm giá vượt quá tổng đơn hàng (trả -1 thay vì 0)
- Severity: Medium
- Priority: Medium
- Ảnh: `HW06/evidence/bug_C11.png` (SV chụp)
- Issue: [#334](https://github.com/tkob-team/eshop-sut/issues/334)

## Mô tả

Khi người dùng gọi API áp dụng mã giảm giá `POST /api/apply-coupon` với mã loại giảm cố định (`fixed`) có giá trị giảm (`discount_value`) lớn hơn tổng giá trị đơn hàng (`total_amount`) mà vẫn thỏa mãn ngưỡng đơn hàng tối thiểu (`min_order_amount`), hệ thống thực hiện phép trừ thuần túy (`total_amount - discount_amount`) mà không chặn cận dưới về `0`, dẫn tới trường `final_amount` trong phản hồi **HTTP 200 OK** mang giá trị âm.

Hiện tượng này thể hiện rõ ở test case `CPN-DOM-19` thuộc nhóm C11: với mã giảm giá riêng giảm `50,000 ₫` và ngưỡng tối thiểu `0`, khi người dùng áp dụng mã cho đơn hàng có `total_amount = 49999` (thấp hơn mức giảm đúng `1 ₫`), API trả về `200 OK` với `"discount_amount": 50000` và `"final_amount": -1`.

Hành vi này trái với giả định **A-18** của bộ kiểm thử (bổ sung cho công thức tính giảm giá tại **FR-09**, `README:126`), trong đó quy định số tiền thanh toán cuối cùng `final_amount` sau khi trừ giảm giá không được phép âm mà phải được giới hạn tối thiểu bằng `0`.

## Steps

1. Khởi động backend `eshop-sut` tại `http://localhost:3000`.
2. Đăng nhập bằng tài khoản quản trị (`admin@eshop.com`) và tạo một mã giảm giá loại `fixed` có mức giảm `50,000 ₫` cùng điều kiện `min_order_amount = 0` (ví dụ mã `CPN179670137314` với `coupon_id = 10` trong `CPN-DOM-19`).
3. Gọi `POST /api/register` và `POST /api/login` để tạo một tài khoản người dùng thường mới (chưa sử dụng mã này), lưu lại JWT `token` và `user_id` (ví dụ `user_id = 21`).
4. Gửi request `POST http://localhost:3000/api/apply-coupon` kèm header `Authorization: Bearer <token>`, `Content-Type: application/json`, `X-Student-Id: 23120255` và body JSON có `total_amount` nhỏ hơn mức giảm `50,000 ₫` một đơn vị:

```json
{
  "code": "CPN179670137314",
  "total_amount": 49999,
  "user_id": 21
}
```

5. Quan sát HTTP Status Code và giá trị các trường số tiền trong Response Body (Expected: `200 OK` với `final_amount = 0`, không âm; Actual: `200 OK` với `"discount_amount": 50000` và `"final_amount": -1`).

## Nhận định

- **Quan sát hành vi hộp đen:** Endpoint `POST /api/apply-coupon` tính `final_amount` bằng phép trừ trực tiếp `total_amount - discount_amount` theo đúng công thức thô ở `README:126` mà không áp dụng ràng buộc chặn dưới `Math.max(0, total_amount - discount_amount)` khi số tiền được giảm lớn hơn giá trị đơn hàng.
- **Tác động:** Trả về tổng tiền thanh toán cuối cùng mang giá trị âm (`-1 ₫`) gây sai lệch logic thanh toán thương mại điện tử và có thể phát sinh lỗi khi truyền giá trị `final_amount` sang bước tạo đơn hàng hoặc cổng thanh toán, trái với giả định **A-18**.

## Dữ kiện (AI chép bằng script)

SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: C11.

Report:

- api2-coupon: lượt chính thức (SV chạy) 2026-12-08 10:42:49 – `HW06/newman/official/api2-coupon.html`

### C11 – `POST /api/apply-coupon`

- TC (1): CPN-DOM-19
- Nguồn của Expected: A-18; README:126 chỉ có phép trừ, không nói khi giảm nhiều hơn tổng

#### CPN-DOM-19

- Nguồn: A-18, A-01, A-22, A-24
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã riêng: giảm 50.000, ngưỡng 0
- Request (tc.json): `POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 49999, "user_id": {{uid}}}`
- Expected (đã khoá): Trả 200; final_amount = 0, không âm; discount_amount có type number
- Assertion fail:
  - `final_amount equals 0: expected -1 to deeply equal +0`

Đã gửi (request chính):

```
POST http://localhost:3000/api/apply-coupon
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1N…
X-Student-Id: 23120255

{"code": "CPN179670137314", "total_amount": 49999, "user_id": 21}
```

Actual:

```
200 OK

{"success":true,"coupon_id":10,"discount_amount":50000,"final_amount":-1,"message":"Áp dụng thành công! Giảm 50,000 ₫"}
```

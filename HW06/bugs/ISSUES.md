# Issue của 16 bug HW06

Repo: `tkob-team/eshop-sut`, tài khoản `ThachHaoo`, nhãn `bug`. Nội dung issue là bản nguyên văn của `BUG-*.md` (SV viết) kèm ảnh; AI chỉ chạy `gh issue create`.

| Bug | Issue | Tiêu đề | Severity | Priority |
|---|---|---|---|---|
| BUG-P01 | [#319](https://github.com/tkob-team/eshop-sut/issues/319) | [API Profile] PUT /api/users/me chấp nhận số điện thoại sai định dạng FR-04 (trả 200 OK và lưu vào CSDL kèm các trường hợp lệ gửi cùng) | High | High |
| BUG-P09 | [#320](https://github.com/tkob-team/eshop-sut/issues/320) | [API Profile] PUT /api/users/me cho phép người dùng tự nâng quyền role thành "admin" từ body request | Critical | High |
| BUG-P14 | [#321](https://github.com/tkob-team/eshop-sut/issues/321) | [API Admin Users] GET /api/admin/users cho phép tài khoản user thường truy cập và lấy toàn bộ danh sách người dùng (trả 200 OK thay vì 403) | Critical | High |
| BUG-C01 | [#322](https://github.com/tkob-team/eshop-sut/issues/322) | [API Coupon] POST /api/apply-coupon tính sai mức giảm giá và tổng thanh toán với mã giảm theo phần trăm (type = "percent") | High | High |
| BUG-C03 | [#323](https://github.com/tkob-team/eshop-sut/issues/323) | [API Coupon] POST /api/apply-coupon từ chối mã giảm giá khi tổng đơn hàng bằng đúng ngưỡng tối thiểu min_order_amount (lỗi biên >= thành >) | High | High |
| BUG-C05 | [#324](https://github.com/tkob-team/eshop-sut/issues/324) | [API Coupon] POST /api/apply-coupon bỏ qua xác thực JWT Token (cho phép không gửi token, sai chữ ký, alg:none hoặc sai định dạng Bearer và vẫn áp mã trả 200 OK) | Critical | High |
| BUG-O01 | [#325](https://github.com/tkob-team/eshop-sut/issues/325) | [API Admin Orders] PUT /api/admin/orders/:id/status cho phép tài khoản user thường cập nhật trạng thái đơn hàng (trả 200 OK thay vì 403) | Critical | High |
| BUG-O03 | [#326](https://github.com/tkob-team/eshop-sut/issues/326) | [API Admin Orders] PUT /api/admin/orders/:id/status cho phép Admin chuyển đơn hàng đã ở trạng thái kết thúc `canceled` sang `delivered` (trả 200 OK thay vì 400) | High | High |
| BUG-O05 | [#327](https://github.com/tkob-team/eshop-sut/issues/327) | [API Orders] PUT /api/orders/:id/cancel cho phép người dùng tự hủy đơn hàng đã ở trạng thái `shipping` (trả 200 OK thay vì 400/403) | High | High |
| BUG-C06 | [#328](https://github.com/tkob-team/eshop-sut/issues/328) | [API Coupon] POST /api/apply-coupon không ghi nhận lượt sử dụng và không giới hạn số lần áp mã tối đa mỗi người dùng (`max_uses_per_user`) (trả 200 OK thay vì 400) | High | High |
| BUG-P10 | [#329](https://github.com/tkob-team/eshop-sut/issues/329) | [API Users Profile] GET /api/users/me trả về nguyên văn trường `password` của người dùng trong response JSON | High | High |
| BUG-P05-P06 | [#330](https://github.com/tkob-team/eshop-sut/issues/330) | [API Users Profile] PUT /api/users/me ghi đè thành `null` đối với các trường không truyền lên hoặc khi gửi body dạng mảng JSON (trả 200 OK thay vì giữ nguyên giá trị cũ / từ chối 400) | High | High |
| BUG-P08 | [#331](https://github.com/tkob-team/eshop-sut/issues/331) | [API Users Profile] PUT /api/users/me và GET /api/users/me vẫn chấp nhận JWT token của tài khoản đã bị xóa (trả 200 OK thay vì 401) | High | High |
| BUG-P12-C09-O07 | [#332](https://github.com/tkob-team/eshop-sut/issues/332) | [API Users / Coupon / Admin Orders] Các API gặp lỗi hệ thống HTTP 500 kèm trang HTML lộ stack trace và vị trí file server.js khi client gửi Content-Type: text/plain (trả 500 thay vì 400/415) | High | Medium |
| BUG-P11-C08-O06 | [#333](https://github.com/tkob-team/eshop-sut/issues/333) | [API Users / Coupon / Admin Orders] Các API trả về trang lỗi HTML kèm stack trace và đường dẫn file nội bộ khi nhận JSON sai cú pháp (trả text/html thay vì JSON error) | Medium | Medium |
| BUG-C11 | [#334](https://github.com/tkob-team/eshop-sut/issues/334) | [API Coupon] POST /api/apply-coupon trả về giá trị thanh toán cuối cùng `final_amount` âm (-1) khi mức giảm giá vượt quá tổng đơn hàng (trả -1 thay vì 0) | Medium | Medium |

# Khảo sát – Apply coupon (`POST /api/apply-coupon`)

<!-- Script đọc các bảng theo mã ở cột đầu (V-, S-, T-, A-xx). Giữ nguyên số cột; dấu | trong ô viết \|.
     Ô "<SV duyệt>" do SV điền ở bước 1; AI không điền. -->

## 1. Nguồn đã đọc

Chỉ đặc tả (hộp đen), không đọc mã route. `README` = `../eshop-sut/README.md`, `API` = `../eshop-sut/api_specification.md`.

- `README:110-135` – FR-09: 5 điều kiện C1–C5, công thức, 4 mã mẫu (căn cứ chính)
- `README:213-216` – FR-17: ràng buộc các trường của mã giảm giá (tạo mã riêng cho TC)
- `README:102-108` – FR-08: backend tự tính tổng tiền khi thanh toán
- `README:174-179` – FR-12: API admin cần token có `role = 'admin'`
- `README:276-284` – SEC-01..07
- `API:151-167` – API-5.1 `POST /api/apply-coupon`, API-5.2 `GET /api/coupons`
- `API:201-214` – API-6.4 thêm, xoá mã giảm giá
- `API:11-32`, `API:129-137`, `API:175-177` – API-1.1, API-1.2, API-4.3, API-6.1 (setup, dọn; body checkout)

Đặc tả chỉ nêu hai field của response thành công (`discount_amount`, `final_amount`, API:155), **không nêu mã HTTP nào** cho API này. Mọi mã HTTP và schema lỗi bên dưới là giả định.
`HW03/bugs/issues.json` có nhắc API này; nội dung đó không được mở và không dùng làm căn cứ.

## 2. Biến đầu vào

| Mã | Biến | Vị trí | Ràng buộc đặc tả nêu | Trích từ |
|---|---|---|---|---|
| V-01 | `code` (mã giảm giá) | body | "Mã phải có trong CSDL và đang hoạt động (`is_active = 1`)"; hoa/thường, khoảng trắng, rỗng, kiểu: không nêu, xem A-10, A-11, A-12 | README:116; API:159 |
| V-02 | `total_amount` (tổng đơn hàng) | body | "Tổng đơn hàng >= (lớn hơn hoặc bằng) `min_order_amount`"; thiếu, kiểu, số âm: không nêu, xem A-13, A-14 | README:118; API:160 |
| V-03 | `user_id` | body | Chỉ có trong body mẫu; vai trò so với token: không nêu, xem A-15, A-16 | API:161 |
| V-04 | Token | header `Authorization` | "Người dùng phải có JWT Token hợp lệ" | README:119; README:279 |
| V-05 | `type` của mã | dữ liệu mã (setup) | "percent/fixed"; mỗi loại một công thức | README:124-125; README:216 |
| V-06 | `discount_value` của mã | dữ liệu mã (setup) | "dương"; giảm nhiều hơn tổng đơn: không nêu, xem A-18 | README:216; README:124-126 |
| V-07 | `min_order_amount` của mã | dữ liệu mã (setup) | ">= 0" | README:216; README:118 |
| V-08 | `expired_at` của mã | dữ liệu mã (setup) | "Ngày hiện tại phải trước `expired_at`"; múi giờ: không nêu, xem A-19 | README:117; API:210 |
| V-09 | `max_uses_per_user` của mã | dữ liệu mã (setup) | ">= 1"; "Số lần đã dùng mã này của user < `max_uses_per_user`" | README:120; README:216 |
| V-10 | Cấu trúc body | body | "Body (JSON)"; JSON hỏng, không phải object: không nêu, xem A-09 | API:156-163 |

V-05..V-09 không gửi trong request mà nằm ở mã giảm giá; TC đặt giá trị bằng cách dùng mã mẫu hoặc tạo mã riêng. API không có path param và query string.

## 3. Trạng thái

FR-09 không vẽ máy trạng thái. Trạng thái dưới đây là trạng thái của **một mã đối với một user**, suy từ C1–C5.
Đặc tả không có API đọc số lần đã dùng, nên lượt dùng chỉ quan sát được gián tiếp: gọi áp mã thêm một lần.

| Mã | Trạng thái | Cách quan sát (API đọc lại) | Trích từ |
|---|---|---|---|
| S-01 | Mã còn hiệu lực, user chưa dùng lần nào | áp mã với tổng đủ ngưỡng | README:116-120 |
| S-02 | Mã còn hiệu lực, user đã dùng nhưng còn lượt (chỉ khi `max_uses_per_user` ≥ 2) | áp mã thêm một lần | README:120; README:134 |
| S-03 | User đã dùng hết lượt | áp mã thêm một lần | README:120 |
| S-04 | Mã hết hạn | `GET /api/coupons` (admin), xem `expired_at` | README:117; README:135 |
| S-05 | Mã không có trong CSDL (chưa từng có hoặc đã bị admin xoá) | `GET /api/coupons` (admin) | README:116; README:215 |
| S-06 | Mã có trong CSDL nhưng `is_active` khác 1 | không có API nào trong đặc tả đặt được `is_active`, xem A-23 | README:116 |

## 4. Chuyển trạng thái

| Mã | Từ | Sự kiện | Đến | Hợp lệ? | Trích từ |
|---|---|---|---|---|---|
| T-01 | S-01 (tối đa 1 lượt) | Áp mã, đủ điều kiện | S-03 | có | README:120; A-17 |
| T-02 | S-01 (tối đa 2 lượt) | Áp mã, đủ điều kiện | S-02 | có | README:120; A-17 |
| T-03 | S-02 (còn 1 lượt) | Áp mã, đủ điều kiện | S-03 | có | README:120; A-17 |
| T-04 | S-03 | Áp mã thêm một lần | S-03, bị từ chối | không | README:120; A-07 |
| T-05 | S-01 | Áp mã với tổng dưới ngưỡng | S-01, không mất lượt | không | README:118; A-20 |
| T-06 | S-01 | Áp mã khi không có token hợp lệ | S-01, không mất lượt | không | README:119; A-20 |
| T-07 | S-04 | Áp mã | S-04, bị từ chối | không | README:117; A-07 |
| T-08 | S-01 | Admin xoá mã, rồi user áp mã | S-05, bị từ chối | không | README:116; README:215; A-07 |
| T-09 | S-03 của user A | User B áp cùng mã lần đầu | S-03 của user B; A vẫn ở S-03 | có | README:120 ("của user"); A-17 |

S-06 không có chuyển trạng thái vì không dựng được (A-23).

## 5. API phụ cho setup / đọc lại / dọn

- `POST /api/register`, `POST /api/login` – user riêng cho từng TC, để lượt dùng không dính giữa các TC (API:12-32)
- `POST /api/admin/coupons` – tạo mã riêng (API:202-213)
- `GET /api/coupons` – admin xem mã còn tồn tại (API:165-167)
- `DELETE /api/admin/coupons/:id` – dọn mã; đưa mã vào S-05 (API:214)
- `DELETE /api/admin/users/:id` – dọn user (API:177)

## 6. Giả định

Loại: `schema` (hình dạng response) · `status` (mã HTTP) · `miền` · `trạng thái` · `mâu thuẫn` (README thắng api_specification).
SV duyệt: `OK` (có thể thêm ghi chú sau OK) hoặc `BỎ` + lý do. Muốn đổi nội dung thì sửa thẳng cột Giả định rồi ghi `OK`.

| Mã | Loại | Đặc tả nói gì (file:dòng) | Giả định | Vì sao | SV duyệt |
|---|---|---|---|---|---|
| A-01 | schema | "Trả về cấu trúc JSON chứa `discount_amount` và `final_amount`" (API:155), không nêu mã và kiểu | Áp mã thành công trả **200**, JSON object có `discount_amount` và `final_amount` ở cấp gốc, kiểu number; được phép có thêm field | Các API có response mẫu đều trả 200 (API:21, API:32, API:42); hai field là số tiền, dùng trong công thức README:124-126 | OK |
| A-02 | schema | Im lặng về body lỗi | Response 4xx là JSON object có ít nhất một trong hai field `message` hoặc `error`, kiểu string không rỗng | Đặc tả không đặt tên field lỗi nên không ép một tên; cùng cách với A-05 của Profile | OK |
| A-03 | schema | Im lặng | Response 4xx không có `discount_amount` và `final_amount` | Mã bị từ chối thì không có kết quả giảm giá; trả kèm số tiền khiến client hiểu là đã giảm | OK |
| A-04 | schema | Im lặng | Response lỗi không lộ chi tiết nội bộ: không chứa `SQLITE`, `node_modules`, đường dẫn file hay stack trace | Thông báo lỗi chỉ cần giải thích cho client; cùng cách với A-06 của Profile | OK |
| A-05 | mâu thuẫn | README:119 (C4) bắt buộc JWT; API-5.1 không ghi header `Authorization` (API:153-163), trong khi API-5.2 có ghi (API:167) | Áp mã **phải** có token; không có header `Authorization` → **401** | README thắng; RFC 9110 §15.5.2: thiếu thông tin xác thực là 401 | OK |
| A-06 | status | "JWT Token hợp lệ" (README:119), không nêu mã | Token không hợp lệ (chuỗi rác, sai chữ ký, bị sửa payload, thiếu tiền tố `Bearer`) → **401** | Token không hợp lệ nghĩa là chưa xác thực; cùng cách với A-08 của Profile | OK |
| A-07 | status | "5 điều kiện… tất cả phải thỏa mãn" (README:112), không nêu mã khi không thoả | Có token hợp lệ nhưng không thoả C1, C2, C3 hoặc C5 → **400**, kể cả mã không tồn tại | `code` là dữ liệu trong body (RFC 9110 §15.5.1: 400 Bad Request), không phải địa chỉ tài nguyên. Phương án khác: mã không tồn tại → 404 | OK |
| A-08 | status | Im lặng về thứ tự kiểm | Vừa không có token hợp lệ vừa sai điều kiện khác → **401**. Sai nhiều điều kiện C1, C2, C3, C5 cùng lúc → 400, không kiểm nội dung thông báo | Xác thực đứng trước nghiệp vụ; đặc tả không quy định thông báo nào được ưu tiên | OK |
| A-09 | status | "Body (JSON)" (API:156) | Body không phân tích được thành JSON, hoặc JSON không phải object (vd mảng) → **400** | Sai định dạng là lỗi phía client, không phải 500 | OK |
| A-10 | miền | Các mã mẫu đều viết hoa (README:132-135); hoa/thường: im lặng | So khớp `code` phân biệt hoa thường: `save10` là mã không tồn tại → 400 (A-07) | Đọc sát "Mã phải có trong CSDL". Phương án khác: không phân biệt, trả 200 | OK |
| A-11 | miền | Im lặng | `code` có khoảng trắng ở đầu hoặc cuối là mã không tồn tại → 400 (A-07) | API nhận đúng chuỗi client gửi; cắt khoảng trắng là việc của giao diện. Phương án khác: tự cắt, trả 200 | OK |
| A-12 | miền | `code` là chuỗi trong body mẫu (API:159) | `code` thiếu, rỗng, null hoặc sai kiểu (số, mảng, object) → **400** | Không có mã để tra thì không thoả C1 | OK |
| A-13 | miền | `total_amount` là số trong body mẫu (API:160) | `total_amount` thiếu, null hoặc sai kiểu (chuỗi, kể cả chuỗi số như `"500000"`, boolean, mảng) → **400** | Không có tổng hợp lệ thì không xét được C3; ép kiểu ngầm dễ tính sai tiền | OK |
| A-14 | miền | Im lặng | `total_amount` âm → **400**, kể cả khi mã có `min_order_amount` = 0. `total_amount` = 0 với mã ngưỡng 0: không kết luận, không viết TC | Tổng đơn hàng không thể âm; `min_order_amount` >= 0 (README:216) nên số âm luôn dưới ngưỡng | OK |
| A-15 | mâu thuẫn | README:119-120: user đã đăng nhập bằng JWT, đếm lượt "của user"; API:161 cho client gửi `user_id` | Lượt dùng tính cho **chủ của token**. Gửi `user_id` của người khác không đổi kết quả: không dùng ké lượt của họ và không làm họ mất lượt | README thắng; tin `user_id` từ client thì đổi số là vượt được C5 | OK |
| A-16 | miền | Body mẫu có `user_id` (API:161); bắt buộc hay không: im lặng | Thiếu `user_id` vẫn áp mã được, trả 200 | Danh tính đã có trong token (A-15). Phương án khác: thiếu → 400 | OK |
| A-17 | trạng thái | "Số lần đã dùng mã này của user" (README:120); không nói lúc nào tính là đã dùng | Mỗi lần `POST /api/apply-coupon` **thành công** tính là một lần dùng | Body checkout không có mã giảm giá (API:131-137) nên đây là sự kiện duy nhất trong đặc tả gắn mã với user. Phương án khác: chỉ tính khi đặt hàng, khi đó T-01..T-04 và T-09 phải viết lại | OK |
| A-18 | miền | `final_amount = total - discount_amount` (README:126); không nói khi giảm nhiều hơn tổng | Mức giảm lớn hơn tổng đơn → 200 và `final_amount` = **0**, không âm; không kiểm giá trị `discount_amount` trong trường hợp này | Khách không thể trả số tiền âm. Phương án khác: giữ đúng công thức, cho phép âm | OK |
| A-19 | miền | "Ngày hiện tại phải trước `expired_at`" (README:117); `expired_at` chỉ có ngày (API:210) | So theo ngày: `expired_at` là hôm nay → hết hạn, 400; là ngày mai → còn hạn. Chỉ chạy TC sát biên khi ngày UTC và ngày Việt Nam trùng nhau (từ 07:00 đến 24:00 giờ Việt Nam) | "trước" là so sánh chặt; đặc tả không nêu múi giờ nên tránh khung giờ hai ngày lệch nhau | OK |
| A-20 | trạng thái | Im lặng | Lần áp mã bị từ chối (4xx) **không** làm mất lượt: ngay sau đó áp đúng điều kiện vẫn được 200 | "Số lần đã dùng" chỉ gồm lần dùng được | OK |
| A-21 | miền | Công thức percent (README:124); làm tròn: im lặng | Chỉ kiểm giá trị với tổng cho kết quả là số nguyên; không kết luận cách làm tròn khi ra số lẻ, không viết TC cho việc này | Không có căn cứ để nói làm tròn lên, xuống hay giữ phần lẻ | OK |
| A-22 | miền | FR-08: backend không chấp nhận `total_amount` do client gửi khi thanh toán (README:107); API-5.1 nhận `total_amount` (API:160) | Ở bước áp mã, "Tổng đơn hàng" và `total` trong công thức là `total_amount` client gửi; không cần có giỏ hàng | README:107 nói về thanh toán; API-5.1 mô tả là "Tính toán tổng tiền sau khi giảm" từ body | OK |
| A-23 | trạng thái | `is_active = 1` (README:116); body tạo mã không có `is_active` (API:204-213) và không có API sửa mã | Mã admin vừa tạo là đang hoạt động. Mã không hoạt động (S-06) không dựng được qua API nên **không viết TC**, ghi là khoảng chưa phủ của C1 | Sửa thẳng CSDL thì không còn là kiểm thử hộp đen qua API | OK |
| A-24 | schema | Im lặng về response tạo mã (API:202-213) | `POST /api/admin/coupons` trả 2xx và có `id` của mã vừa tạo ở cấp gốc. Chỉ dùng cho setup và dọn, không kết luận gì về FR-17 | Cùng kiểu với API-1.1 (API:21); cần `id` để xoá mã. Không đúng thì sửa setup ở bước 6 | OK |
| A-25 | status | Admin xoá được người dùng (README:227); im lặng về token còn lại và thứ tự kiểm | Token của tài khoản đã xoá → **401**; kiểm danh tính trước quyền và trước khi kiểm body | Nhất quán với A-11 của Profile. Dùng cho CPN-SV-01 | OK – SV quyết 07/12, sau bước 4 |
| A-26 | status | "Body (JSON)" (API:156); sai `Content-Type`: im lặng | Gửi body với `Content-Type: text/plain` → chấp nhận **400** hoặc **415**, và dữ liệu không đổi (đọc lại) | Đặc tả không phân biệt hai mã; điều bắt buộc là không ghi dữ liệu. Dùng cho CPN-SV-05 | OK – SV quyết 07/12, sau bước 4 |
| A-27 | miền | `final_amount = total - discount_amount` (README:126); giới hạn trên của tổng: im lặng | `total_amount` = 9007199254740992 với mã BIGBUY → **200**, `discount_amount` = 50000, `final_amount` = 9007199254690992 | Theo công thức FR-09. Dùng cho CPN-SV-08 | OK – SV quyết 07/12, sau bước 4 |

## 7. Duyệt phạm vi

- Biến, trạng thái, chuyển trạng thái và SEC trong `api.toml`: OK
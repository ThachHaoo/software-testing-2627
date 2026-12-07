# Khảo sát – Update profile (`PUT /api/users/me`)

<!-- Script đọc các bảng theo mã ở cột đầu (V-, S-, T-, A-xx). Giữ nguyên số cột; dấu | trong ô viết \|.
     Ô "<SV duyệt>" do SV điền ở bước 1; AI không điền. -->

## 1. Nguồn đã đọc

Chỉ đặc tả (hộp đen), không đọc mã route. `README` = `../eshop-sut/README.md`, `API` = `../eshop-sut/api_specification.md`.

- `README:62-67` – FR-04 Quản lý hồ sơ cá nhân (căn cứ chính)
- `README:276-284` – SEC-01..07
- `README:30-35` – FR-01 (Họ Tên khi đăng ký; tạo tài khoản riêng cho TC)
- `README:43` – FR-02 (header `Authorization: Bearer <token>`)
- `README:226-227` – FR-19 (không lộ mật khẩu; admin xoá người dùng)
- `API:57-74` – API-2 Người dùng: 2.1 `GET /api/users/me`, 2.2 `PUT /api/users/me`
- `API:11-32`, `API:175-177` – API-1.1, API-1.2, API-6.1 (setup, đọc lại, dọn)

Hai tài liệu **không nêu mã HTTP lỗi nào** và không mô tả response của `GET`/`PUT /api/users/me`. Vì vậy mọi mã 4xx và mọi schema bên dưới là giả định.
Điều đã biết ngoài đặc tả: smoke test ngày 03/12 cho thấy `POST /api/login` trả `message`, `token`, `user` (có `user.role`); không có giả định nào dựa vào hành vi của `PUT /api/users/me`.

## 2. Biến đầu vào

| Mã | Biến | Vị trí | Ràng buộc đặc tả nêu | Trích từ |
|---|---|---|---|---|
| V-01 | `name` (Họ Tên) | body | "có thể cập nhật: Họ Tên"; độ dài, rỗng, kiểu: không nêu, xem A-12, A-13, A-19 | README:64; API:70 |
| V-02 | `phone` (Số điện thoại) | body | "bắt đầu bằng số `0`, từ 10–11 chữ số"; rỗng, kiểu số: không nêu, xem A-14, A-15, A-16 | README:65; API:72 |
| V-03 | `shipping_address` (Địa chỉ giao hàng mặc định) | body | "có thể cập nhật"; độ dài, rỗng, kiểu: không nêu, xem A-13, A-17, A-19 | README:64; API:71 |
| V-04 | Token | header `Authorization` | "yêu cầu truyền Token ở Header: `Authorization: Bearer <token>`"; "JWT Token hợp lệ" | API:59; README:279 |
| V-05 | `role` (trường cấm) | body | "không thể tự thay đổi thuộc tính `role`"; "không được cho phép thay đổi trường `role` từ client" | README:67; README:283 |
| V-06 | `email` (trường không được sửa) | body | "Email không được phép thay đổi qua giao diện"; qua API: xem A-22 | README:66; API:66 |
| V-07 | Trường định danh hoặc trường khác (`id`, `password`) | body | "chỉ có thể cập nhật hồ sơ của chính mình"; "Chỉ cho phép cập nhật thông tin cá nhân cơ bản" | README:67; API:66 |
| V-08 | Cấu trúc body | body | "Body (JSON)"; thiếu trường, body rỗng, JSON hỏng: không nêu, xem A-10, A-18 | API:67-74 |

API không có path param và query string.

## 3. Trạng thái

FR-04 không có máy trạng thái nghiệp vụ như FR-10. Trạng thái dưới đây là trạng thái **phiên** và **dữ liệu hồ sơ**, chỉ lấy những gì đặc tả có nhắc tới.

| Mã | Trạng thái | Cách quan sát (API đọc lại) | Trích từ |
|---|---|---|---|
| S-01 | Chưa xác thực: không có token hợp lệ | `GET /api/users/me` bằng token của chủ tài khoản để xem dữ liệu có đổi không | README:279; API:59 |
| S-02 | Đã đăng nhập, hồ sơ mới: vừa đăng ký, chưa đặt số điện thoại và địa chỉ | `GET /api/users/me` | README:32; README:64 |
| S-03 | Đã đăng nhập, hồ sơ đã cập nhật đủ 3 trường | `GET /api/users/me` | README:64 |
| S-04 | Tài khoản đã bị admin xoá, client còn giữ token cũ | `GET /api/admin/users` bằng token admin | README:227 |

## 4. Chuyển trạng thái

| Mã | Từ | Sự kiện | Đến | Hợp lệ? | Trích từ |
|---|---|---|---|---|---|
| T-01 | S-02 | PUT đủ 3 trường hợp lệ | S-03 | có | README:64 |
| T-02 | S-03 | PUT giá trị hợp lệ khác | S-03 (giá trị mới) | có | README:64 |
| T-03 | S-03 | Đăng nhập lại rồi đọc hồ sơ | S-03 (giữ nguyên) | có | README:64 ("mặc định"); A-25 |
| T-04 | S-02 | PUT có trường không hợp lệ | S-02 (không đổi) | không | README:65; A-09 |
| T-05 | S-03 | PUT có trường không hợp lệ | S-03 (giữ giá trị cũ) | không | README:65; A-09 |
| T-06 | S-01 | PUT dữ liệu hợp lệ, không có token hợp lệ | S-01, hồ sơ không đổi | không | README:279; A-07 |
| T-07 | S-04 | PUT dữ liệu hợp lệ bằng token cũ | S-04, tài khoản không xuất hiện lại | không | README:227; A-11 |

## 5. API phụ cho setup / đọc lại / dọn

- `POST /api/register` – tạo tài khoản riêng cho từng TC, lấy `id` (API:12-21)
- `POST /api/login` – lấy `token` của tài khoản vừa tạo; kiểm mật khẩu cũ còn dùng được (API:24-32)
- `GET /api/users/me` – đọc lại hồ sơ sau PUT (API:62)
- `GET /api/admin/users` – xác nhận tài khoản khác không bị đổi, tài khoản đã xoá không còn (API:176)
- `DELETE /api/admin/users/:id` – dọn tài khoản; đưa tài khoản vào S-04 (API:177)

## 6. Giả định

Loại: `schema` (hình dạng response) · `status` (mã HTTP) · `miền` · `trạng thái` · `mâu thuẫn` (README thắng api_specification).
SV duyệt: `OK` (có thể thêm ghi chú sau OK) hoặc `BỎ` + lý do. Muốn đổi nội dung thì sửa thẳng cột Giả định rồi ghi `OK`.

| Mã | Loại | Đặc tả nói gì (file:dòng) | Giả định | Vì sao | SV duyệt |
|---|---|---|---|---|---|
| A-01 | schema | Im lặng về response của PUT (API:64-74) | PUT thành công trả **200**, body là JSON object có `message` kiểu string không rỗng; được phép có thêm field | Hai API ghi có response mẫu đều trả 200 + `message` (API:21, API:42) | OK |
| A-02 | schema | Im lặng về response của GET (API:61-62) | `GET /api/users/me` trả 200, JSON object có ở cấp gốc: `id`, `name`, `email`, `role`, `phone`, `shipping_address`; được phép có thêm field | Tên lấy từ API:17-21 và API:70-72; `role` từ README:67. Cần endpoint này để đọc lại | OK |
| A-03 | schema | Im lặng | Kiểu: `id` integer; `name`, `email`, `role` string; `phone`, `shipping_address` string hoặc null | `id` là số ở API:21; ba trường sửa được là chuỗi ở API:70-72; null cho trường chưa đặt | OK |
| A-04 | schema | Chỉ nêu cho danh sách admin: "không lộ mật khẩu" (README:226) | Response của GET và PUT `/api/users/me` không có field `password` hay `resetToken`, và không chứa chuỗi mật khẩu của tài khoản | Mở rộng cùng nguyên tắc sang API hồ sơ; client không cần các field này | OK |
| A-05 | schema | Im lặng về body lỗi | Response 4xx là JSON object có ít nhất một trong hai field `message` hoặc `error`, kiểu string không rỗng | Đặc tả không đặt tên field lỗi nên không ép một tên | OK |
| A-06 | schema | Im lặng | Response lỗi không lộ chi tiết nội bộ: không chứa `SQLITE`, `node_modules`, đường dẫn file hay stack trace | Thông báo lỗi chỉ giải thích cho client mà không làm lộ chi tiết hạ tầng/CSDL nội bộ (tương tự nguyên tắc không lộ thông tin nhạy cảm ở README:226) | OK |
| A-07 | status | "phải yêu cầu JWT Token hợp lệ" (README:279), không nêu mã | Không có header `Authorization` → **401**, hồ sơ không đổi | Theo chuẩn RFC 9110 §15.5.2 (401 Unauthorized) cho yêu cầu thiếu thông tin xác thực bắt buộc ở README:279 (SEC-02) | OK |
| A-08 | status | Như trên | Token không hợp lệ (chuỗi rác, sai chữ ký, bị sửa payload, hết hạn, thiếu tiền tố `Bearer`) → **401**, hồ sơ không đổi | 403 dành cho người đã xác thực nhưng không đủ quyền; token không hợp lệ nghĩa là chưa xác thực | OK |
| A-09 | status | "Số điện thoại hợp lệ: …" (README:65), không nêu cách từ chối | Dữ liệu không hợp lệ → **400**, và **không trường nào** được cập nhật, kể cả trường hợp lệ gửi cùng | Theo chuẩn RFC 9110 §15.5.1 (400 Bad Request) cho payload vi phạm ràng buộc dữ liệu ở README:65; cập nhật một nửa khiến client không biết dữ liệu nào đã lưu | OK |
| A-10 | status | "Body (JSON)" (API:67) | Body không phân tích được thành JSON, hoặc JSON không phải object (vd mảng) → **400** | Sai định dạng là lỗi phía client, không phải 500 | OK |
| A-11 | status | Admin xoá được người dùng (README:227); im lặng về token còn lại | Token của tài khoản đã bị xoá → **401** | Token không còn ứng với tài khoản nào. Phương án khác: 404 | OK |
| A-12 | miền | Đăng ký phải có Họ Tên (README:32); khi cập nhật: im lặng | `name` rỗng hoặc chỉ có khoảng trắng → không hợp lệ (A-09) | Cho xoá tên khi cập nhật sẽ phá điều kiện bắt buộc lúc đăng ký | OK |
| A-13 | miền | Im lặng về độ dài | `name` và `shipping_address` dài từ 1 đến 255 ký tự, gồm tiếng Việt có dấu, được chấp nhận và lưu đúng từng ký tự. Trên 255: không kết luận, không viết TC | Không có biên trên nên không bịa biên để báo lỗi; 255 là độ dài thông dụng | OK |
| A-14 | miền | "từ 10–11 chữ số" (README:65) | `phone` chỉ gồm chữ số `0-9`: có khoảng trắng, dấu `-`, `.`, `+84` hay chữ cái → không hợp lệ (A-09) | Đọc sát chữ "chữ số" | OK |
| A-15 | miền | Ví dụ `phone` là chuỗi (API:72) | `phone` gửi dạng số JSON → không hợp lệ (A-09) | Số JSON không giữ được số `0` đầu | OK |
| A-16 | miền | README:65 không nói có được xoá số | `phone` là chuỗi rỗng → không hợp lệ (A-09) | Chuỗi rỗng không thoả "bắt đầu bằng 0". Phương án khác: coi rỗng là xoá số, trả 200 | OK |
| A-17 | miền | Im lặng | `shipping_address` là chuỗi rỗng → hợp lệ, 200, đọc lại ra rỗng hoặc null | Không có luật định dạng và không bắt buộc khi đăng ký (README:32) | OK |
| A-18 | miền | Body mẫu có đủ 3 trường (API:68-74); thiếu trường: im lặng | Trường không gửi thì **giữ giá trị cũ**, trả 200; body `{}` → 200, không đổi gì | "có thể cập nhật" không bắt gửi đủ; xoá dữ liệu người dùng không gửi là mất dữ liệu ngoài ý muốn. Phương án khác: thiếu trường → 400 | OK |
| A-19 | miền | Cả ba trường mẫu là chuỗi (API:70-72) | `name`, `shipping_address` sai kiểu (số, boolean, mảng, object) và `null` ở cả ba trường → không hợp lệ (A-09) | Muốn giữ giá trị cũ thì không gửi trường (A-18); null là giá trị sai kiểu | OK |
| A-20 | miền | SEC-05 Parameterized Query (README:282); SEC-04 escape khi hiển thị (README:281) | Chuỗi có `'`, `"`, `;`, `--`, thẻ HTML trong `name`/`shipping_address` → 200, lưu **nguyên văn**, hồ sơ tài khoản khác không đổi | Query tham số coi payload là dữ liệu; escape là việc của UI nên API không cần biến đổi chuỗi | OK |
| A-21 | status | Cấm đổi `role` (README:67, README:283), không nêu mã trả về | Body có `role`: chấp nhận **200** (bỏ qua trường) hoặc **400** hoặc **403**; điều bắt buộc là đọc lại `role` không đổi | Yêu cầu nằm ở kết quả dữ liệu, không ở mã. Đây là chỗ duy nhất cùng A-22, A-23 cho nhiều mã | OK |
| A-22 | mâu thuẫn | README:66 chỉ cấm đổi email "qua giao diện"; API:66 "Chỉ cho phép cập nhật thông tin cá nhân cơ bản", body mẫu không có email | API cũng không được đổi `email`; mã trả về như A-21, đọc lại `email` không đổi | Email là định danh đăng nhập và không nằm trong 3 trường README:64 cho phép | OK |
| A-23 | miền | "chỉ có thể cập nhật hồ sơ của chính mình" (README:67); API:66 | Body có `id` hoặc `password`: tài khoản bị sửa luôn là chủ của token; `id` và mật khẩu không đổi; tài khoản mang `id` đó không đổi; mã trả về như A-21 | Danh tính lấy từ token vì endpoint là `/me`; chỉ 3 trường được sửa | OK |
| A-24 | trạng thái | Im lặng | Ngay sau đăng ký, `phone` và `shipping_address` là null hoặc chuỗi rỗng; `role` là `user` | Đăng ký không nhận hai trường này (API:15-19); README:24 phân biệt user với admin | OK |
| A-25 | trạng thái | "Địa chỉ giao hàng mặc định" (README:64) | Hồ sơ lưu bền: đăng nhập lại vẫn đọc ra giá trị đã cập nhật; token đang dùng vẫn hợp lệ sau khi cập nhật | "Mặc định" chỉ có nghĩa khi còn giữ ở phiên sau; FR-04 không yêu cầu đăng nhập lại | OK |
| A-26 | mâu thuẫn | FR-01 bắt buộc xác nhận mật khẩu (README:35); body API-1.1 không có trường này (API:14-20) | Setup đăng ký gửi đúng body API-1.1 (`name`, `email`, `password`). Chỉ dùng để dựng dữ liệu, không kết luận gì về FR-01 | README không cho tên trường xác nhận nên không thể gửi theo README; đăng ký bị từ chối thì TC là Blocked | OK |
| A-27 | status | Im lặng về thứ tự kiểm; "phải yêu cầu JWT Token hợp lệ" (README:279) | Kiểm danh tính trước quyền và trước khi kiểm body: thiếu token hoặc token không hợp lệ (gồm token của tài khoản đã xoá, A-11) → **401**, dù body cũng sai hoặc là JSON hỏng | Nhất quán với A-11; cùng quyết định cho cả 3 API. Dùng cho PRO-SV-06 | OK – SV quyết 07/12, sau bước 4 |
| A-28 | status | "Body (JSON)" (API:67); sai `Content-Type`: im lặng | Gửi body với `Content-Type: text/plain` → chấp nhận **400** hoặc **415**, và dữ liệu không đổi (đọc lại) | Đặc tả không phân biệt hai mã; điều bắt buộc là không ghi dữ liệu. Dùng cho PRO-SV-04 | OK – SV quyết 07/12, sau bước 4 |
| A-29 | status | `/api/admin/*` yêu cầu `role = 'admin'` trong Token (README:177-179), không nêu mã | User thường gọi `GET /api/admin/users` → **403** | FR-12; RFC 9110 §15.5.4. Dùng cho PRO-SV-01 | OK – SV quyết 07/12, sau bước 4 |

## 7. Duyệt phạm vi

- Biến, trạng thái, chuyển trạng thái và SEC trong `api.toml`: OK
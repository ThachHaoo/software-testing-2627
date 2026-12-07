# Khảo sát – Admin order status (`PUT /api/admin/orders/:id/status`)

<!-- Script đọc các bảng theo mã ở cột đầu (V-, S-, T-, A-xx). Giữ nguyên số cột; dấu | trong ô viết \|.
     Ô "<SV duyệt>" do SV điền ở bước 1; AI không điền. -->

## 1. Nguồn đã đọc

Chỉ đặc tả (hộp đen), không đọc mã route. `README` = `../eshop-sut/README.md`, `API` = `../eshop-sut/api_specification.md`.

- `README:141-162` – FR-10: 5 trạng thái, sơ đồ chuyển, trạng thái kết thúc (căn cứ chính)
- `README:218-222` – FR-18: admin chuyển trạng thái theo đúng FR-10
- `README:174-179` – FR-12: API admin cần token hợp lệ và `role = 'admin'`
- `README:276-284` – SEC-01..07
- `README:102-108`, `README:166` – FR-08, FR-11 (tạo đơn, xem đơn của mình)
- `API:171-182` – API-6, API-6.2: danh sách đơn, cập nhật trạng thái
- `API:110-147` – API-4.2 giỏ hàng, API-4.3 checkout, API-4.5 chi tiết đơn, API-4.6 huỷ đơn
- `API:11-32`, `API:175-177` – API-1.1, API-1.2, API-6.1 (user riêng, dọn)

Đặc tả không nêu mã HTTP nào và không mô tả response của API này, của checkout hay của chi tiết đơn. FR-10 chỉ nói chuyển không hợp lệ "phải trả về lỗi với thông báo phù hợp" (README:162). Mọi mã HTTP và schema bên dưới là giả định.
Điều đã biết ngoài đặc tả: kịch bản JMeter của HW05 lấy mã đơn từ field `orderId` của response checkout (`HW05/perf_plan.json`). Chỉ dùng cho setup (A-20), không dùng làm Expected.

## 2. Biến đầu vào

| Mã | Biến | Vị trí | Ràng buộc đặc tả nêu | Trích từ |
|---|---|---|---|---|
| V-01 | `id` (mã đơn) | path | Chỉ có trong đường dẫn; đơn không tồn tại, sai dạng: không nêu, xem A-08, A-09 | API:181 |
| V-02 | `status` (trạng thái đích) | body | "Các trạng thái: `pending`, `confirmed`, `shipping`, `delivered`, `canceled`"; ngoài tập, hoa/thường, rỗng, kiểu: không nêu, xem A-10, A-11, A-12 | API:182; README:143 |
| V-03 | Token và vai trò | header `Authorization` | "Token JWT hợp lệ" và "`role = 'admin'` trong Token" | README:178-179; README:280; API:173 |
| V-04 | Cấu trúc body | body | "Body (JSON)"; JSON hỏng, không phải object, trường thừa: không nêu, xem A-13, A-14 | API:182 |

Trạng thái hiện tại của đơn cũng quyết định kết quả; phần đó nằm ở mục 3 và 4. API không có query string.

## 3. Trạng thái

Đây là máy trạng thái nghiệp vụ của FR-10.

| Mã | Trạng thái | Cách quan sát (API đọc lại) | Trích từ |
|---|---|---|---|
| S-01 | `pending` | `GET /api/orders/:id` bằng token của chủ đơn | README:143-149 |
| S-02 | `confirmed` | như trên | README:143-149 |
| S-03 | `shipping` | như trên | README:143-149 |
| S-04 | `delivered` (kết thúc) | như trên | README:160 |
| S-05 | `canceled` (kết thúc) | như trên | README:160 |

## 4. Chuyển trạng thái

Đủ 25 cặp (trạng thái hiện tại × trạng thái đích). Sự kiện luôn là admin gọi `PUT /api/admin/orders/:id/status` với trạng thái đích. Cặp không hợp lệ: đơn giữ nguyên trạng thái.

| Mã | Từ | Sự kiện | Đến | Hợp lệ? | Trích từ |
|---|---|---|---|---|---|
| T-01 | S-01 pending | đặt `confirmed` | S-02 | có | README:146-149 |
| T-02 | S-01 pending | đặt `canceled` | S-05 | có | README:151-155 |
| T-03 | S-02 confirmed | đặt `shipping` | S-03 | có | README:146-149 |
| T-04 | S-02 confirmed | đặt `canceled` | S-05 | có | README:151-155 |
| T-05 | S-03 shipping | đặt `delivered` | S-04 | có | README:146-149 |
| T-06 | S-01 pending | đặt `pending` | S-01 | không | README:162; A-16 |
| T-07 | S-01 pending | đặt `shipping` | S-01 | không | README:146-149; README:162 |
| T-08 | S-01 pending | đặt `delivered` | S-01 | không | README:146-149; README:162 |
| T-09 | S-02 confirmed | đặt `pending` | S-02 | không | README:146-149; README:162 |
| T-10 | S-02 confirmed | đặt `confirmed` | S-02 | không | README:162; A-16 |
| T-11 | S-02 confirmed | đặt `delivered` | S-02 | không | README:146-149; README:162 |
| T-12 | S-03 shipping | đặt `pending` | S-03 | không | README:146-149; README:162 |
| T-13 | S-03 shipping | đặt `confirmed` | S-03 | không | README:146-149; README:162 |
| T-14 | S-03 shipping | đặt `shipping` | S-03 | không | README:162; A-16 |
| T-15 | S-03 shipping | đặt `canceled` | S-03 | không | README:146-155; A-15 |
| T-16 | S-04 delivered | đặt `pending` | S-04 | không | README:160 |
| T-17 | S-04 delivered | đặt `confirmed` | S-04 | không | README:160 |
| T-18 | S-04 delivered | đặt `shipping` | S-04 | không | README:160 |
| T-19 | S-04 delivered | đặt `delivered` | S-04 | không | README:162; A-16 |
| T-20 | S-04 delivered | đặt `canceled` | S-04 | không | README:160 |
| T-21 | S-05 canceled | đặt `pending` | S-05 | không | README:160 |
| T-22 | S-05 canceled | đặt `confirmed` | S-05 | không | README:160 |
| T-23 | S-05 canceled | đặt `shipping` | S-05 | không | README:160 |
| T-24 | S-05 canceled | đặt `delivered` | S-05 | không | README:160 |
| T-25 | S-05 canceled | đặt `canceled` | S-05 | không | README:162; A-16 |

## 5. API phụ cho setup / đọc lại / dọn

- `POST /api/register`, `POST /api/login` – user riêng làm chủ đơn (API:12-32)
- `POST /api/cart`, `POST /api/checkout` – tạo đơn `pending` (API:117-137)
- `PUT /api/admin/orders/:id/status` – đưa đơn tới trạng thái đầu theo chuỗi hợp lệ pending → confirmed → shipping → delivered, hoặc pending → canceled (API:181)
- `GET /api/orders/:id` – đọc lại trạng thái đơn (API:143)
- `DELETE /api/admin/users/:id` – dọn user (API:177). Đặc tả không có API xoá đơn, xem A-21

## 6. Giả định

Loại: `schema` (hình dạng response) · `status` (mã HTTP) · `miền` · `trạng thái` · `mâu thuẫn` (README thắng api_specification).
SV duyệt: `OK` (có thể thêm ghi chú sau OK) hoặc `BỎ` + lý do. Muốn đổi nội dung thì sửa thẳng cột Giả định rồi ghi `OK`.

| Mã | Loại | Đặc tả nói gì (file:dòng) | Giả định | Vì sao | SV duyệt |
|---|---|---|---|---|---|
| A-01 | schema | Im lặng về response (API:181-182) | Chuyển hợp lệ trả **200**, body là JSON object có `message` kiểu string không rỗng; được phép có thêm field | Các API ghi có response mẫu đều trả 200 + `message` (API:21, API:42); cùng cách với A-01 của Profile | OK |
| A-02 | schema | "thông báo phù hợp" (README:162), không nêu field | Response 4xx là JSON object có ít nhất một trong hai field `message` hoặc `error`, kiểu string không rỗng; không kiểm câu chữ | Đặc tả không đặt tên field lỗi nên không ép một tên | OK |
| A-03 | schema | Im lặng | Response lỗi không lộ chi tiết nội bộ: không chứa `SQLITE`, `node_modules`, đường dẫn file hay stack trace | Thông báo lỗi chỉ cần giải thích cho client; cùng cách với A-06 của Profile | OK |
| A-04 | schema | Im lặng về response chi tiết đơn (API:142-143) | `GET /api/orders/:id` bằng token của chủ đơn trả 200, JSON object có ở cấp gốc `id` (integer) và `status` (string, một trong 5 giá trị của FR-10); được phép có thêm field | Cần endpoint này để đọc lại; tên `status` lấy từ API:182 | OK |
| A-05 | status | "Token JWT hợp lệ" (README:178), không nêu mã | Không có header `Authorization` → **401**, đơn không đổi | RFC 9110 §15.5.2: thiếu thông tin xác thực là 401 | OK |
| A-06 | status | Như trên | Token không hợp lệ (chuỗi rác, sai chữ ký, bị sửa payload, thiếu tiền tố `Bearer`) → **401**, đơn không đổi | Token không hợp lệ nghĩa là chưa xác thực; cùng cách với A-08 của Profile | OK |
| A-07 | status | "`role = 'admin'` trong Token" (README:179), "không chỉ kiểm tra sự tồn tại của Token" (README:280), không nêu mã | Token hợp lệ của user thường → **403**, đơn không đổi, kể cả khi user là chủ đơn | RFC 9110 §15.5.4: đã xác thực nhưng không đủ quyền là 403 | OK |
| A-08 | status | Im lặng | `id` là số nguyên dương nhưng không có đơn → **404** | Đơn là tài nguyên trong đường dẫn; RFC 9110 §15.5.5 | OK |
| A-09 | status | Im lặng | `id` sai dạng (chữ, số âm, 0, số thập phân, chuỗi SQL) → **400** hoặc **404**; không đơn nào bị đổi | Cả hai mã đều đúng nghĩa và đặc tả không phân biệt; điều cần giữ là không 2xx và không 500. Cùng A-19, đây là chỗ cho nhiều mã | OK |
| A-10 | miền | Liệt kê 5 trạng thái (API:182; README:143) | `status` ngoài 5 giá trị (kể cả cách viết `cancelled`) → **400**, đơn không đổi | Tập giá trị đóng | OK |
| A-11 | miền | 5 giá trị đều viết thường; hoa/thường, khoảng trắng: im lặng | So khớp đúng từng ký tự: `CONFIRMED`, `"confirmed "` → **400**, đơn không đổi | Đọc sát tập giá trị. Phương án khác: chuẩn hoá rồi nhận, trả 200 | OK |
| A-12 | miền | `status` là chuỗi trong body mẫu (API:182) | `status` thiếu, rỗng, null hoặc sai kiểu (số, mảng, object) → **400**, đơn không đổi | Không có trạng thái đích hợp lệ | OK |
| A-13 | status | "Body (JSON)" (API:182) | Body không phân tích được thành JSON, hoặc JSON không phải object → **400**, đơn không đổi | Sai định dạng là lỗi phía client, không phải 500 | OK |
| A-14 | miền | Body mẫu chỉ có `status` (API:182) | Trường thừa (vd `total_amount`, `user_id`) bị bỏ qua hoặc bị từ chối: nhận **200** hoặc **400**; điều bắt buộc là trường thừa không được ghi vào đơn | API chỉ để cập nhật trạng thái; cùng cách với A-21 của Profile | OK |
| A-15 | mâu thuẫn | Sơ đồ không có mũi tên shipping → canceled (README:146-155). README:161: khi `shipping` "User không được phép tự hủy — chỉ Admin mới có thể thao tác". API:147: huỷ được "khi đơn hàng chưa giao" | Admin đặt `canceled` cho đơn `shipping` → **không hợp lệ**, 400, đơn vẫn `shipping` | FR-18 yêu cầu theo "đúng State Machine" (README:221) và sơ đồ là định nghĩa của nó; "thao tác" hiểu là chuyển sang `delivered`. Phương án khác: README:161 cho Admin huỷ, trả 200, T-15 thành hợp lệ | OK |
| A-16 | trạng thái | Sơ đồ không có mũi tên từ một trạng thái về chính nó (README:146-155) | Đặt lại đúng trạng thái hiện tại → **không hợp lệ**, 400, đơn không đổi (5 cặp: T-06, T-10, T-14, T-19, T-25) | "Mọi chuyển đổi không hợp lệ phải trả về lỗi" (README:162). Phương án khác: coi là không đổi gì, trả 200 | OK |
| A-17 | status | "phải trả về lỗi với thông báo phù hợp" (README:162), không nêu mã | Chuyển trạng thái không hợp lệ → **400**, đơn giữ nguyên trạng thái | Yêu cầu vi phạm quy tắc nghiệp vụ. Phương án khác: 409 Conflict | OK |
| A-18 | trạng thái | Sơ đồ bắt đầu từ `pending` (README:147-149); trạng thái của đơn vừa tạo: không nêu trực tiếp | Đơn vừa checkout có trạng thái `pending` | `pending` là trạng thái duy nhất không có mũi tên đi vào | OK |
| A-19 | status | Im lặng về thứ tự kiểm | Xác thực và phân quyền kiểm trước: thiếu token → 401, user thường → 403, dù `id` hoặc `status` cũng sai. Đã là admin mà vừa sai `id` vừa sai `status` → **400** hoặc **404** | Không để người không có quyền dò được đơn nào tồn tại; phần sau đặc tả không quy định thứ tự | OK |
| A-20 | schema | Im lặng về response checkout (API:129-137) | Checkout trả 2xx và có mã đơn ở field `orderId` cấp gốc. Trước đó thêm 1 sản phẩm vào giỏ theo API-4.2. Chỉ dùng cho setup, không kết luận gì về FR-08 | Field quan sát được khi chạy HW05 (mục 1). Không đúng thì sửa setup ở bước 6 | OK |
| A-21 | trạng thái | Không có API xoá đơn | Mỗi TC dùng user và đơn riêng; dọn chỉ xoá user, đơn còn lại trong CSDL đến khi khởi động lại backend. TC không được dựa vào số lượng đơn | Đơn riêng nên không ảnh hưởng TC khác; CSDL được seed lại mỗi lần khởi động | OK |
| A-22 | status | Admin xoá được người dùng (README:227); im lặng về token còn lại và thứ tự kiểm | Token của tài khoản đã xoá → **401**; kiểm danh tính trước quyền và trước khi kiểm body, nên user thường đã bị xoá nhận 401, không phải 403 | Nhất quán với A-11 của Profile. Dùng cho ORD-SV-03; tài khoản phụ là user vì đặc tả không có API tạo admin | OK – SV quyết 07/12, sau bước 4 |
| A-23 | status | "Body (JSON)" (API:182); sai `Content-Type`: im lặng | Gửi body với `Content-Type: text/plain` → chấp nhận **400** hoặc **415**, và dữ liệu không đổi (đọc lại) | Đặc tả không phân biệt hai mã; điều bắt buộc là không ghi dữ liệu. Dùng cho ORD-SV-05 | OK – SV quyết 07/12, sau bước 4 |
| A-24 | status | Khi `shipping`, "User không được phép tự hủy" (README:161), không nêu mã | User gọi `PUT /api/orders/:id/cancel` khi đơn `shipping` → chấp nhận **400** hoặc **403**, và trạng thái đơn không đổi (đọc lại) | Đặc tả không phân biệt lỗi nghiệp vụ với lỗi quyền ở đây. Dùng cho ORD-SV-02 | OK – SV quyết 07/12, sau bước 4 |

## 7. Duyệt phạm vi

- Biến, trạng thái, chuyển trạng thái và SEC trong `api.toml`: OK
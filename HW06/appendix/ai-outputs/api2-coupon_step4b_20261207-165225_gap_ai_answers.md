# AI trả lời: đã nghĩ tới TC của SV chưa – Apply coupon

So 5 TC trong `extend_sv.md` với bản đóng băng `api2-coupon_step0_20261207-153317_assumptions.md` (bước 0), `…_step2_20261207-154619_tc.json` và `…_step3_20261207-154717_tc.json`.
File này chỉ nêu dữ kiện. Phân tích vì sao AI sót do SV viết ở `gap_analysis_sv.md`.

| TC SV | Đã nghĩ tới? | Bằng chứng | TC AI gần nhất |
|---|---|---|---|
| CPN-SV-01 – token của tài khoản đã bị xoá | Không nghĩ tới (với API này) | A-06 của bước 0 liệt kê chuỗi rác, sai chữ ký, bị sửa payload, thiếu `Bearer`; không có tài khoản đã xoá. Ghi chú của CPN-SEC-02 có nhắc "401 có thể do user không tồn tại", nhưng chỉ là hạn chế của token tự tạo. Ở API Profile, AI đã có ý này (A-11, T-07) nhưng không mang sang | Trong API này: không có TC tương đương. Ở API khác: PRO-STA-07 |
| CPN-SV-02 – client gửi kèm `discount_amount`, `final_amount` | Không nghĩ tới | V-10 và các lớp EC-33..35 chỉ xét JSON object, JSON hỏng và mảng; không có lớp trường thừa. Không TC nào của AI gửi hai field này trong body | CPN-DOM-01: cùng mã, tổng và kết quả, nhưng không có trường giả mạo. Không tương đương |
| CPN-SV-03 – giỏ hàng trống vẫn áp được mã | Đã có TC tương đương | A-22 của bước 0 ghi "không cần có giỏ hàng". Mọi TC áp mã thành công của AI đều dùng user mới đăng ký và không thêm gì vào giỏ. AI không viết TC có tiêu đề riêng cho ý này và không đọc lại `GET /api/cart` | **Trùng** với CPN-DOM-01: cùng setup, request và kết quả 200, 50000, 450000. Phần thêm của SV là đọc lại giỏ |
| CPN-SV-04 – `total_amount` là boolean | Đã nghĩ tới nhưng không đưa vào | A-13 ghi "sai kiểu (chuỗi, kể cả chuỗi số như `"500000"`, boolean, mảng)"; EC-15 ghi "boolean, mảng". Bước 2 chỉ lấy mảng làm đại diện | **Trùng lớp** với CPN-DOM-15: cùng EC-15, cùng Expected 400, khác giá trị |
| CPN-SV-05 – `Content-Type: text/plain` | Không nghĩ tới | Không có `text/plain` hay mã 415 trong cả ba bản đóng băng. V-10 chỉ xét nội dung body, không xét header `Content-Type` | CPN-DOM-33, CPN-SCH-08: JSON hỏng cú pháp. Không tương đương vì body của SV là JSON đúng |

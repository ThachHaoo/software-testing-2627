# AI trả lời: đã nghĩ tới TC của SV chưa – Apply coupon

So 6 TC trong `extend_sv.md` với bản đóng băng `api2-coupon_step0_20261207-153317_assumptions.md` (bước 0), `…_step2_20261207-154619_tc.json` và `…_step3_20261207-154717_tc.json`.
Lần 2, sau khi SV thay TC trùng (`5f12875`). Câu trả lời lần 1 giữ nguyên ở `api2-coupon_step4b_20261207-165225_gap_ai_answers.md`; TC SV không đổi thì câu trả lời không đổi.
File này chỉ nêu dữ kiện. Phân tích vì sao AI sót do SV viết ở `gap_analysis_sv.md`.

| TC SV | Đã nghĩ tới? | Bằng chứng | TC AI gần nhất |
|---|---|---|---|
| CPN-SV-01 – token của tài khoản đã bị xoá | Không nghĩ tới (với API này) | A-06 của bước 0 liệt kê chuỗi rác, sai chữ ký, bị sửa payload, thiếu `Bearer`; không có tài khoản đã xoá. Ghi chú của CPN-SEC-02 có nhắc "401 có thể do user không tồn tại", nhưng chỉ là hạn chế của token tự tạo. Ở API Profile, AI đã có ý này (A-11, T-07) nhưng không mang sang | Trong API này: không có TC tương đương. Ở API khác: PRO-STA-07 |
| CPN-SV-02 – client gửi kèm `discount_amount`, `final_amount` | Không nghĩ tới | V-10 và các lớp EC-33..35 chỉ xét JSON object, JSON hỏng và mảng; không có lớp trường thừa. Không TC nào của AI gửi hai field này trong body | CPN-DOM-01: cùng mã, tổng và kết quả, nhưng không có trường giả mạo. Không tương đương |
| CPN-SV-03 – `total_amount` là `1e-324` | Không nghĩ tới giá trị này, nhưng đã có TC tương đương | Không có số dạng mũ trong cả ba bản đóng băng. Chuẩn số của JavaScript đọc `1e-324` thành đúng 0 (kiểm bằng Node: `JSON.parse('1e-324') === 0`), nên sau khi parse request này giống hệt tổng bằng 0 | **Trùng** với CPN-DOM-10: `total_amount` = 0, cùng EC-10, cùng Expected 400; chỉ khác cách viết số trong JSON |
| CPN-SV-04 – `total_amount` là boolean | Đã nghĩ tới nhưng không đưa vào | A-13 ghi "sai kiểu (chuỗi, kể cả chuỗi số như `"500000"`, boolean, mảng)"; EC-15 ghi "boolean, mảng". Bước 2 chỉ lấy mảng làm đại diện | **Trùng lớp** với CPN-DOM-15: cùng EC-15, cùng Expected 400, khác giá trị |
| CPN-SV-05 – `Content-Type: text/plain` | Không nghĩ tới | Không có `text/plain` hay mã 415 trong cả ba bản đóng băng. V-10 chỉ xét nội dung body, không xét header `Content-Type` | CPN-DOM-33, CPN-SCH-08: JSON hỏng cú pháp. Không tương đương vì body của SV là JSON đúng |
| CPN-SV-06 – mã bị xoá khi user còn 1 lượt | Không nghĩ tới | T-08 của bước 0 chỉ xét xoá mã từ S-01 (chưa dùng lần nào). Không có chuyển nào từ S-02 (đã dùng, còn lượt) khi mã bị xoá | CPN-STA-08: cùng sự kiện xoá mã và cùng Expected 400, nhưng từ S-01. Khác trạng thái đầu nên không tính là trùng |

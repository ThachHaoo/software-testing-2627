# AI trả lời: đã nghĩ tới TC của SV chưa – Admin order status

So 5 TC trong `extend_sv.md` với bản đóng băng `api3-order-status_step0_20261207-154718_assumptions.md` (bước 0), `…_step2_20261207-155531_tc.json` và `…_step3_20261207-155531_tc.json`.
File này chỉ nêu dữ kiện. Phân tích vì sao AI sót do SV viết ở `gap_analysis_sv.md`.

| TC SV | Đã nghĩ tới? | Bằng chứng | TC AI gần nhất |
|---|---|---|---|
| ORD-SV-01 – user huỷ đơn, sau đó admin đặt `confirmed` | Đã nghĩ tới nhưng không đưa vào | Bước 0 §1 có ghi đã đọc "API-4.6 huỷ đơn", nhưng §5 chỉ chọn đường pending → canceled bằng API admin. Khi sinh bước 2, AI có cân nhắc đường user tự huỷ rồi bỏ qua vì đã có 25 TC trạng thái. Việc cân nhắc này không được ghi trong file đóng băng nào, nên SV chỉ kiểm chứng được phần bước 0 | ORD-STA-22: cùng cặp canceled → confirmed và cùng Expected; khác ở chỗ đơn do admin huỷ |
| ORD-SV-02 – user tự huỷ đơn đang `shipping` | Không nghĩ tới | Bước 0 có trích README:161 "User không được phép tự hủy" ở A-15, nhưng chỉ dùng để xét việc **admin** huỷ. Không có TC nào gọi `PUT /api/orders/:id/cancel` | ORD-STA-15: admin huỷ đơn `shipping`; ORD-SEC-06: user huỷ đơn `pending` qua API admin. Không TC nào tương đương |
| ORD-SV-03 – token của tài khoản đã bị xoá | Không nghĩ tới (với API này) | A-06 của bước 0 liệt kê token rác, sai chữ ký, bị sửa payload, thiếu `Bearer`; không có tài khoản đã xoá. Ở API Profile, AI đã có ý này (A-11, T-07) nhưng không mang sang | Trong API này: không có. Ở API khác: PRO-STA-07 |
| ORD-SV-04 – `status` là boolean | Không nghĩ tới giá trị boolean, nhưng đã có lớp tương đương | A-12 và EC-17 ghi "sai kiểu: số, mảng, object", không ghi boolean. Boolean có được nêu ở Profile (A-19) và Coupon (A-13) | **Trùng lớp** với ORD-DOM-12 (số) và ORD-DOM-13 (mảng): cùng EC-17, cùng Expected 400, khác giá trị |
| ORD-SV-05 – `Content-Type: text/plain` | Không nghĩ tới | Không có `text/plain` hay mã 415 trong cả ba bản đóng băng. V-04 chỉ xét nội dung body, không xét header `Content-Type` | ORD-DOM-20, ORD-SCH-06: JSON hỏng cú pháp. Không tương đương vì body của SV là JSON đúng |

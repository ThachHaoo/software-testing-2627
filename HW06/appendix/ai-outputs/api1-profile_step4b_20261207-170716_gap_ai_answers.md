# AI trả lời: đã nghĩ tới TC của SV chưa – Update profile

So 6 TC trong `extend_sv.md` với bản đóng băng `api1-profile_step0_20261207-151435_assumptions.md` (bước 0), `…_step2_20261207-152903_tc.json` và `…_step3_20261207-153147_tc.json`.
Lần 2, sau khi SV thay TC trùng (`5f12875`). Câu trả lời lần 1 giữ nguyên ở `api1-profile_step4b_20261207-164233_gap_ai_answers.md`; TC SV không đổi thì câu trả lời không đổi.
File này chỉ nêu dữ kiện. Phân tích vì sao AI sót do SV viết ở `gap_analysis_sv.md`.

| TC SV | Đã nghĩ tới? | Bằng chứng | TC AI gần nhất |
|---|---|---|---|
| PRO-SV-01 – gửi `is_admin`, `permissions` | Không nghĩ tới | Không có `is_admin` hay `permissions` trong cả ba bản đóng băng. V-05 chỉ xét `role`, V-07 chỉ xét `id` và `password`. Không TC nào của AI gọi API admin bằng token của user để kiểm quyền thực tế | PRO-DOM-24, PRO-SEC-10, PRO-SEC-11: cùng ý leo quyền nhưng chỉ qua `role`/`ROLE`. Không tương đương |
| PRO-SV-02 – ký tự CRLF trong `name`, `shipping_address` | Không nghĩ tới | Không có CRLF hay ký tự điều khiển trong cả ba bản đóng băng. A-20 chỉ nêu `'`, `"`, `;`, `--` và thẻ HTML | PRO-SEC-05, PRO-SEC-09: chuỗi đặc biệt khác (nháy đơn, HTML), Expected là 200 và lưu nguyên văn. Không tương đương |
| PRO-SV-03 – `name` và `shipping_address` là boolean | Đã nghĩ tới nhưng không đưa vào | A-19 của bước 0 ghi "sai kiểu (số, boolean, mảng, object)". Bước 2 chỉ lấy số cho `name` và object cho `shipping_address` | **Trùng lớp** với PRO-DOM-16 (EC-04) và PRO-DOM-21 (EC-18), khác giá trị. TC của SV sai cả hai trường cùng lúc, TC của AI sai từng trường |
| PRO-SV-04 – `Content-Type: text/plain` | Không nghĩ tới | Không có `text/plain` hay mã 415 trong cả ba bản đóng băng. V-08 chỉ xét nội dung body, không xét header `Content-Type` | PRO-DOM-30, PRO-SCH-06: JSON hỏng cú pháp. Không tương đương vì body của SV là JSON đúng |
| PRO-SV-05 – `phone` là chữ số full-width | Không nghĩ tới | Không có chữ số Unicode trong cả ba bản đóng băng. A-14 ghi "chỉ gồm chữ số `0-9`" nên quy tắc đã bao trùm, nhưng các ví dụ và lớp EC-10..12 chỉ có chữ cái, dấu phân cách, `+84` | PRO-DOM-06 (chữ cái trong số): cùng quy tắc A-14 và cùng Expected 400, khác loại ký tự. Không có lớp EC nào cho chữ số không phải ASCII nên không tính là trùng |
| PRO-SV-06 – thiếu token và JSON hỏng cùng lúc | Không nghĩ tới (với API này) | Bước 0 của Profile không có giả định nào về thứ tự kiểm; mỗi TC của AI chỉ sai một thứ. Thứ tự xác thực trước nghiệp vụ có ở API sau (A-08 của Coupon, A-19 của Admin status), nhưng không xét JSON hỏng | PRO-SCH-07 (thiếu token, body đúng) và PRO-DOM-30 (token đúng, JSON hỏng): mỗi TC một nửa. Không tương đương |

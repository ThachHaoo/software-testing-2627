# AI trả lời: đã nghĩ tới TC của SV chưa – Update profile

So 5 TC trong `extend_sv.md` với bản đóng băng `api1-profile_step0_20261207-151435_assumptions.md` (bước 0), `…_step2_20261207-152903_tc.json` và `…_step3_20261207-153147_tc.json`.
File này chỉ nêu dữ kiện. Phân tích vì sao AI sót do SV viết ở `gap_analysis_sv.md`.

| TC SV | Đã nghĩ tới? | Bằng chứng | TC AI gần nhất |
|---|---|---|---|
| PRO-SV-01 – gửi `is_admin`, `permissions` | Không nghĩ tới | Không có `is_admin` hay `permissions` trong cả ba bản đóng băng. V-05 chỉ xét `role`, V-07 chỉ xét `id` và `password`. Không TC nào của AI gọi API admin bằng token của user để kiểm quyền thực tế | PRO-DOM-24, PRO-SEC-10, PRO-SEC-11: cùng ý leo quyền nhưng chỉ qua `role`/`ROLE`. Không tương đương |
| PRO-SV-02 – chỉ gửi `phone` khi hồ sơ đã đủ | Đã có TC tương đương | A-18 ghi "Trường không gửi thì giữ giá trị cũ"; EC-31 là lớp "chỉ có một phần trường". AI chọn một đại diện là chỉ gửi `name`, không có TC chỉ gửi `phone` | **Trùng lớp** với PRO-DOM-28: cùng EC-31, cùng trạng thái S-03, khác trường được gửi |
| PRO-SV-03 – `name` và `shipping_address` là boolean | Đã nghĩ tới nhưng không đưa vào | A-19 của bước 0 ghi "sai kiểu (số, boolean, mảng, object)". Bước 2 chỉ lấy số cho `name` và object cho `shipping_address` | **Trùng lớp** với PRO-DOM-16 (EC-04) và PRO-DOM-21 (EC-18), khác giá trị. TC của SV sai cả hai trường cùng lúc, TC của AI sai từng trường |
| PRO-SV-04 – `Content-Type: text/plain` | Không nghĩ tới | Không có `text/plain` hay mã 415 trong cả ba bản đóng băng. V-08 chỉ xét nội dung body, không xét header `Content-Type` | PRO-DOM-30, PRO-SCH-06: JSON hỏng cú pháp. Không tương đương vì body của SV là JSON đúng |
| PRO-SV-05 – một trường sai, hai trường đúng, hồ sơ S-03 không bị ghi một nửa | Đã có TC tương đương | A-09 ghi "không trường nào được cập nhật, kể cả trường hợp lệ gửi cùng"; T-05 là S-03 + trường không hợp lệ | **Trùng ý** với PRO-STA-05: cùng S-03, cùng Expected, khác trường sai (`phone`). Giá trị `name` chỉ có khoảng trắng đã có ở PRO-DOM-15, nhưng từ S-02 |

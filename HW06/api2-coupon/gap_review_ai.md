# AI review dữ kiện `gap_analysis_sv.md` – Apply coupon

Bản SV ở commit `e16f28c`. Chỉ đối chiếu dữ kiện, không đề xuất câu chữ. Nguyên nhân và cách sửa do SV quyết định.

## Đã kiểm, khớp

- 20 mã TC đều tồn tại. 19 mã tiền tố CPN; PRO-STA-07 là dẫn chiếu có chủ đích sang Profile. Mọi mã A, V, S, T, EC được nhắc đều có trong `assumptions.md` hoặc `tc.json`.
- `#13` (bước 0), `#14` (bước 2 và 3), `#18` (4b lần 1), `#11`–`#12` (Profile) đúng với prompt log. File đóng băng và commit `4bc0934` có thật.
- Cột "AI trả lời" khớp 8/8 dòng với `gap_ai_answers.md` mới nhất (`api2-coupon_step4b_20261207-171828_gap_ai_answers.md`). Phần SV thêm ở CPN-SV-08 (ý "tổng tiền rất lớn" không kiểm chứng được) cũng đúng với câu trả lời của AI.

## Điểm cần xem lại (11)

| # | Vị trí | SV viết | Dữ kiện |
|---|---|---|---|
| 1 | Dòng Căn cứ | Hai bản 4b `…_165225_…` và `…_170717_…` | Thiếu bản mới nhất `…_171828_…`, là bản duy nhất có câu trả lời cho CPN-SV-07 và CPN-SV-08. Hai lượt chạy lại là `#19` và `#20`, chưa ghi số |
| 2 | CPN-SV-01, nguyên nhân | "không kế thừa ngữ cảnh giữa các phiên/API độc lập" | Profile và Coupon làm trong cùng một phiên Claude Code. AI có mang giả định từ Profile sang: A-02, A-04, A-06 của Coupon đều ghi "cùng cách với A-… của Profile". Bằng chứng chỉ cho thấy riêng A-11 không được mang sang |
| 3 | CPN-SV-03, giải thích | "chỉ mô hình hoá giá trị `0` và số nguyên âm (`EC-10`, `EC-11`)" | EC-10 là cả khoảng 0 <= tổng < ngưỡng, có CPN-DOM-03 (299999), CPN-DOM-05 (499999) và CPN-DOM-10 (0). EC-11 là "tổng âm", không giới hạn số nguyên |
| 4 | CPN-SV-04, trích dẫn | *"chuỗi, boolean, mảng"* | Không phải nguyên văn. A-13 ghi: sai kiểu (chuỗi, kể cả chuỗi số như `"500000"`, boolean, mảng) |
| 5 | CPN-SV-04, nguyên nhân | "quy tắc minimum set: mỗi lớp tương đương chỉ chọn 1 đại diện" | `SKILL.md` bước 2 không có quy tắc này. Có lớp AI viết nhiều TC: EC-10 có 3 TC, EC-24 có 4 TC (một phần do BVA) |
| 6 | CPN-SV-05 và Nhận xét chung | "bỏ qua HTTP header", "không mô hình hoá … HTTP header" | AI có xét header `Authorization` (V-04, A-05, A-06, CPN-SEC-03, CPN-SEC-04). Bằng chứng chỉ cho thấy thiếu `Content-Type` |
| 7 | CPN-SV-06, nguyên nhân | "máy trạng thái chỉ xét chuyển đổi từ trạng thái đầu tiêu chuẩn" | Bảng chuyển có T-03 từ S-02, T-04 từ S-03, T-07 từ S-04. Chỉ riêng sự kiện xoá mã (T-08) là chỉ xét từ S-01 |
| 8 | CPN-SV-07, giải thích | Xếp `is_active` vào V-05..V-09 | V-05..V-09 là `type`, `discount_value`, `min_order_amount`, `expired_at`, `max_uses_per_user`. `is_active` nằm ở ràng buộc của V-01, ở S-06 và A-23 |
| 9 | CPN-SV-07, giải thích | CPN-SEC-06 và CPN-SEC-07 "chỉ thử giả mạo `user_id`" | CPN-SEC-07 **bỏ** `user_id`, không giả mạo. TC vượt lượt còn có CPN-SEC-11 (SQL injection trong `user_id`) |
| 10 | CPN-SV-08, giải thích | `Number.MAX_SAFE_INTEGER` (`9007199254740992`) | `Number.MAX_SAFE_INTEGER` = 9007199254740991 (kiểm bằng Node). Giá trị trong TC là số này cộng 1 |
| 11 | Nhận xét chung | "bao phủ đầy đủ 5 điều kiện nghiệp vụ (`C1`–`C5`)" | C1 gồm cả `is_active = 1`. A-23 (SV đã duyệt) ghi trường hợp mã không hoạt động (S-06) không có TC, là "khoảng chưa phủ của C1" |

## Sai sót trong câu trả lời của AI

- `gap_ai_answers.md`, dòng CPN-SV-07 ghi "`is_active` chỉ xuất hiện ở C1 và A-23": thiếu S-06.

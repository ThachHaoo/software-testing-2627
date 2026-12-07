# AI review dữ kiện `gap_analysis_sv.md` – Admin order status

Bản SV ở commit `e16f28c`. Chỉ đối chiếu dữ kiện, không đề xuất câu chữ. Nguyên nhân và cách sửa do SV quyết định.

## Đã kiểm, khớp

- 14 mã TC đều tồn tại. 13 mã tiền tố ORD; PRO-STA-07 là dẫn chiếu có chủ đích sang Profile. Mọi mã A, V, T, EC được nhắc đều có trong `assumptions.md` hoặc `tc.json`.
- `#14` (bước 0), `#15` (bước 2 và 3), `#16` (4b lần 1), `#11`–`#12` (Profile) đúng với prompt log. File đóng băng và commit `5f12875` có thật.
- Cột "AI trả lời" khớp 6/6 dòng với `gap_ai_answers.md` mới nhất (`api3-order-status_step4b_20261207-170737_gap_ai_answers.md`). Phần SV thêm ở ORD-SV-01 (việc cân nhắc ở bước 2 không có bằng chứng) cũng đúng với câu trả lời của AI.

## Điểm cần xem lại (4)

| # | Vị trí | SV viết | Dữ kiện |
|---|---|---|---|
| 1 | Dòng Căn cứ | Bản 4b là `…_162540_…` | Đây là bản lần 1. Câu trả lời cho ORD-SV-04 (bản đã thay) và ORD-SV-06 chỉ có ở lần 2; bản dùng được là `…_170737_…` (bản `…_170717_…` vỡ bảng). Lượt chạy lại là `#19`, chưa ghi số |
| 2 | ORD-SV-01, nguyên nhân | "quy tắc tách phạm vi từng API & minimum set" | `SKILL.md` không có hai quy tắc này. Bước 0 còn yêu cầu đọc "cả endpoint cần để dựng và đọc lại trạng thái", và setup của AI có gọi API khác (`/api/cart`, `/api/checkout`). Có lớp AI viết nhiều TC: EC-17 có ORD-DOM-12 và 13 |
| 3 | ORD-SV-03, nguyên nhân; Nhận xét chung | "không kế thừa ngữ cảnh giữa các phiên/API độc lập"; "không tự mang lại ý tưởng từ các API khác" | Ba API làm trong cùng một phiên Claude Code. AI có mang giả định từ Profile sang: A-01, A-03, A-06, A-14 đều ghi "cùng cách với A-… của Profile". Bằng chứng chỉ cho thấy riêng A-11 không được mang sang |
| 4 | ORD-SV-05 và Nhận xét chung | "bỏ qua HTTP header", "không xét ngoại lệ tầng HTTP header" | AI có xét header `Authorization` (V-03, A-05, A-06, ORD-SEC-03, ORD-SEC-04). Bằng chứng chỉ cho thấy thiếu `Content-Type` |

## Sai sót trong câu trả lời của AI

- `gap_ai_answers.md`, dòng ORD-SV-04 còn nói tiêu đề của SV nhắc null byte. SV đã sửa tiêu đề ở `2bf9209`, nên câu này chỉ đúng với bản cũ. SV viết "tiêu đề ban đầu" là đúng.

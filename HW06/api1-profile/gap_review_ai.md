# AI review dữ kiện `gap_analysis_sv.md` – Update profile

Bản SV ở commit `e16f28c`. Chỉ đối chiếu dữ kiện, không đề xuất câu chữ. Nguyên nhân và cách sửa do SV quyết định.

## Đã kiểm, khớp

- 17 mã TC đều tồn tại, đúng tiền tố PRO. Mọi mã A, V, T, EC được nhắc đều có trong `assumptions.md` hoặc `tc.json`.
- `#11` (bước 0), `#12` (bước 2), `#13` (bước 3), `#17` (4b lần 1) đúng với prompt log. File đóng băng và commit `5f12875` có thật.
- Cột "AI trả lời" khớp 6/6 dòng với `gap_ai_answers.md` mới nhất (`api1-profile_step4b_20261207-170716_gap_ai_answers.md`).

## Điểm cần xem lại (8)

| # | Vị trí | SV viết | Dữ kiện |
|---|---|---|---|
| 1 | Dòng Căn cứ | Bản 4b là `…_164233_…` | Đây là bản lần 1. Câu trả lời cho PRO-SV-02, 05, 06 chỉ có ở bản lần 2 `…_170716_…`. Lượt chạy lại là `#19`, chưa ghi số |
| 2 | PRO-SV-01, nguyên nhân | "không mở rộng biến thể leo quyền" | AI có một biến thể: PRO-SEC-11 gửi `ROLE` viết hoa. Phần đúng là không có tên trường khác như `is_admin` |
| 3 | PRO-SV-03, nguyên nhân | "quy tắc minimum set" | `SKILL.md` bước 2 không có quy tắc này. Chỉ có "TC không hợp lệ phủ đúng một lớp không hợp lệ". Có lớp AI viết nhiều TC: EC-01 có PRO-DOM-01, 12, 13 |
| 4 | PRO-SV-04, nguyên nhân | "bỏ qua HTTP header" | AI có xét header `Authorization` (V-04, A-07, A-08, PRO-SEC-03, PRO-SEC-04). Bằng chứng chỉ cho thấy thiếu `Content-Type` |
| 5 | PRO-SV-06, nguyên nhân | "không kế thừa quy tắc thứ tự kiểm giữa các API" | Profile làm trước (`#11`). Quy tắc thứ tự xuất hiện sau, ở Coupon A-08 (`#13`) và Admin status A-19 (`#14`), nên lúc đó chưa có gì để kế thừa |
| 6 | PRO-SV-06, giải thích | "quy tắc thiết kế chỉ cho mỗi test case vi phạm một điều kiện" | Quy tắc trong `SKILL.md` chỉ áp dụng cho TC miền. PRO-STA-04 sai cùng lúc `name` và `phone` |
| 7 | Nhận xét chung | "chỉ chọn ví dụ trong phạm vi ASCII" | Đúng với `phone`. Không đúng với `name` và `shipping_address`: PRO-DOM-01 dùng "Nguyễn Thị Ánh Tuyết" |
| 8 | Nhận xét chung | "bao quát đầy đủ các miền giá trị chuẩn" | Bằng chứng chỉ cho thấy mọi lớp do chính AI phân (34 EC) đều có TC. PRO-SV-05 là một giá trị `phone` nằm ngoài các lớp đó |

## Sai sót trong câu trả lời của AI

- `gap_ai_answers.md`, dòng PRO-SV-06 ghi "mỗi TC của AI chỉ sai một thứ": **sai**, PRO-STA-04 sai hai trường. Điểm 6 có thể bắt nguồn từ câu này.

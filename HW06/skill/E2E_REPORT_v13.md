# E2E skill api-spec-testgen v1.3 – chế độ demo, `HW06/_demo/profile-mini` (08/12/2026)

Chạy bước 0 → 6 bằng script gốc, không wrapper, không sửa skill. Không gặp lỗi chặn.

## Kết quả từng bước

| Bước | Kết quả |
|---|---|
| 0 | check PASS; 1 biến, 2 trạng thái, 4 chuyển trạng thái, 12 giả định; sec = SEC-02, 05, 06; đã đóng băng |
| 1 🔒 | `--skip-sv 1`: 13 ô ghi "bỏ qua (demo)" |
| 2 | check PASS; 15 TC (11 DOM, 4 STA); đã đóng băng |
| 3 | check PASS; 24 TC (thêm 5 SEC, 4 SCH), TC bước 2 giữ nguyên; đã đóng băng; `--init-sv` chạy được |
| 4 🔒 | `--skip-sv 4`: audit.md 72 ô, extend_sv.md 6 ô ghi "bỏ qua (demo)" |
| 4b | bỏ qua, không có TC của SV (SKILL.md:75) |
| 5 | check PASS (4 cảnh báo); khoá Expected; render 24 TC, 45 request |
| 6 | restart backend xong; Newman 139 assertion, 30 fail (exit 1); triage: 6 Passed, 18 Failed, 0 ScriptError, 0 Blocked; 0 vòng sửa |

18 Failed là lệch so với Expected, trong đó nhiều Expected dựa trên giả định **SV chưa duyệt**. Không đổi Expected, không kết luận bug, không đưa vào số liệu.

## Lỗi của skill

Đường dẫn tính từ `.claude/skills/api-spec-testgen/`.

| Mã | Bước | Mức | Lỗi | File:dòng |
|---|---|---|---|---|
| F1 | 1, 4 | mơ hồ | Skill cấm AI tự gõ "tiếp", không nói làm gì khi người dùng cho sẵn "tiếp" ngay trong lệnh gọi | `SKILL.md:74` |
| F2 | 0 | mơ hồ | "Mỗi lần gọi làm một bước rồi dừng" trái với "Chạy liền các bước AI" của demo; dòng 9 không nhắc ngoại lệ | `SKILL.md:9`, `:68` |
| F3 | 0 | mơ hồ | Khảo sát "mọi trường … và token", còn demo `vars` giới hạn biến; không nói token có là V-xx không (E9 cũ). Lượt này chỉ kiểm token ở nhóm SEC | `SKILL.md:85`, `:91` |
| F4 | 0, 2, 3 | nhỏ | `--note "#<lượt>"` không nói lấy số lượt ở đâu (E10 cũ); lượt này ghi `#demo` | `SKILL.md:95`, `:111`, `:120` |
| F5 | 5 | nhỏ | Demo được bỏ qua 4b nhưng check vẫn cảnh báo thiếu `gap_analysis_sv.md` | `SKILL.md:75`; `scripts/check_api_tc.py:285` |

Các lỗi chặn E1, E2 của `E2E_REPORT.md` không còn xảy ra.

## Cách hiểu lệnh và hạn chế

- Lệnh ghi: tại điểm dừng SV tự trả lời "tiếp". AI hiểu là người dùng cho sẵn "tiếp", nên in dòng điểm dừng rồi chạy luôn, không kết thúc lượt (khác SKILL.md:74). Vì vậy **chưa thử** việc dừng thật và chờ người gõ "tiếp".
- AI đã đọc `E2E_REPORT.md` của lượt trước (có số TC, số Failed) trước khi viết khảo sát, nên lượt này không hoàn toàn độc lập. Không đọc `assumptions.md`, `tc.json`, `audit.md` của `api1-profile`, không đọc mã route.
- Chưa thử: đường SV điền thật, bước 4b có nội dung, vòng sửa ScriptError/Blocked và `rounds.log`, bước 7.
- sha256 của skill, `HW06/postman`, `HW06/api1-profile`, `HW06/excel`, `HW06/newman`: không đổi từ sau bước 0 đến hết bước 6; `git status` sạch. Mọi request trong JSON Newman (108/108) có X-Student-Id.

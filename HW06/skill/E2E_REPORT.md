# E2E skill api-spec-testgen – chế độ demo, `HW06/_demo/profile-mini` (08/12/2026)

Không sửa skill. Phần SV ghi "bỏ qua (demo)", AI không điền thay. Script gốc chặn từ bước 2 (lỗi E1, E2), nên bước 2, 3, 5
chạy tiếp qua `HW06/_demo/skip_sv_gate.py`: gọi script gốc, chỉ bỏ các lỗi "SV chưa duyệt / chưa chấm / chưa viết TC".

## Kết quả từng bước

| Bước | Script gốc | Kết quả |
|---|---|---|
| 0 | chạy được | check PASS; 1 biến, 2 trạng thái, 4 chuyển, 10 giả định; đã đóng băng |
| 1 🔒 | – | bỏ qua (demo) |
| 2 | **bị chặn** (10 lỗi) | qua wrapper: PASS, 13 TC (9 DOM, 4 STA), đã đóng băng |
| 3 | **bị chặn** (10 lỗi) | qua wrapper: PASS, 19 TC (thêm 3 SEC, 3 SCH), đã đóng băng; `--init-sv` gốc chạy được |
| 4 🔒 | – | bỏ qua (demo): `audit.md` ghi "bỏ qua (demo)", `extend_sv.md` để nguyên khung |
| 4b | chạy được (chỉ freeze) | không có TC SV để so; đóng băng bảng trống. Phần nội dung chưa được thử. Phần SV bỏ qua (demo) |
| 5 | **bị chặn** (30 lỗi: 10 A-xx, 19 audit, 1 extend) | qua wrapper: khoá Expected, render 19 TC / 35 request |
| 6 | chạy được | restart backend; Newman: 5 Passed, 14 Failed, 0 ScriptError, 0 Blocked; dùng 0 vòng sửa; mọi request trong report có X-Student-Id |

14 Failed là lệch so với Expected dựa trên giả định **SV chưa duyệt**, không phải lỗi script; không đổi Expected, không kết luận bug.

## Lỗi của skill / script / hướng dẫn

Đường dẫn tính từ `.claude/skills/api-spec-testgen/`.

| Mã | Bước | Mức | Lỗi | File:dòng |
|---|---|---|---|---|
| E1 | 2, 3, 5 | chặn | Demo không có cách bỏ qua bước 1: ô duyệt bắt buộc bắt đầu bằng `OK` hoặc `BỎ`. Ghi `BỎ` thì A-xx lại không dùng làm căn cứ được | `scripts/check_api_tc.py:107-109`, `:165-166`; `scripts/freeze.py:30-33` |
| E2 | 5 | chặn | Demo không có cách bỏ qua bước 4: verdict phải thuộc 3 giá trị, `extend_sv.md` phải đủ `min_sv`; render cũng bị chặn theo | `scripts/check_api_tc.py:231-236`, `:252-253`; `scripts/render_postman.py:186-187` |
| E3 | 0–6 | mơ hồ | Demo ghi "dùng để chạy thử" nhưng giữ nguyên điểm dừng và phần 🔒; không nói chạy liền nhiều bước khi không có SV thì làm gì | `SKILL.md:58` |
| E4 | 6 | mơ hồ | `<api-dir>` mang nhiều nghĩa: script cần `HW06/_demo/profile-mini`, Newman chạy trong `HW06/` cần `_demo/profile-mini`, còn `--folder` chỉ nhận tên `profile-mini` | `SKILL.md:62`, khối lệnh sau `:136` |
| E5 | 6 | mơ hồ | Một khối lệnh trộn hai thư mục làm việc: Newman chạy trong thư mục bài, còn `$S` tính từ gốc repo, nên chép nguyên khối thì lệnh triage sai đường dẫn | `SKILL.md:54`, `:136-142` |
| E6 | 6 | nhỏ | "Khởi động lại backend" không kèm lệnh; phải tự tìm ra `tools/restart_backend.ps1` | `SKILL.md:136` |
| E7 | 6 | mơ hồ | Đếm vòng sửa bằng commit và `git log`, nhưng demo cấm commit nên không đếm được (lượt này dùng 0 vòng) | `SKILL.md:60`, `:153` |
| E8 | 4b | nhỏ | `freeze.py --step 4b` không kiểm gì: bảng trống vẫn đóng băng, dù SKILL ghi chỉ làm khi `extend_sv.md` đủ TC | `scripts/freeze.py:30`; `SKILL.md:111` |
| E9 | 0 | mơ hồ | Bước 0 bảo khảo sát mọi trường và token, demo `vars` lại giới hạn biến; không nói token có còn là một V-xx không. Lượt này không đưa token vào, chỉ kiểm ở nhóm SEC | `SKILL.md:64`, `:70` |
| E10 | 0, 2, 3 | nhỏ | `--note "#<lượt>"` không nói lấy số lượt ở đâu; lượt này ghi `#demo` | `SKILL.md:74`, `:90`, `:99` |

## Hạn chế của lượt thử

- Phiên này nạp sẵn `CLAUDE.md` của bài nên không hoàn toàn "sạch"; không đọc `assumptions.md`, `tc.json`, `audit.md` của `api1-profile`, không đọc mã route.
- Bước 2, 3, 5 chỉ chứng minh được phần máy kiểm; chưa thử đường SV điền thật, chưa thử đường sửa ScriptError/Blocked ở bước 6.
- Wrapper không vá được `check_api_tc.py` khi gọi trực tiếp; check stage 5 chạy bên trong `freeze.py` và `render_postman.py`.
- Phép so sha256 trước/sau: skill, `HW06/postman`, `HW06/api1-profile`, `HW06/excel` không đổi.

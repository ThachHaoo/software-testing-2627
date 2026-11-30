# E2E skill jmeter-perf-testing – vướng mắc (DEMO=a → hiểu là nhóm **auth**)

Nhánh `demo-e2e`, thư mục `HW05_demo/` (exclude, không commit), ngày 2026-11-30. Skill tại `.claude/skills/jmeter-perf-testing/`.

| # | Bước | Triệu chứng | Chỗ skill | Cách vượt qua | Trạng thái |
|---|---|---|---|---|---|
| E1 | – | Lệnh ghi `DEMO=a` nhưng skill/HW05 không định nghĩa mã "a"; nhóm endpoint đề yêu cầu là auth/read/transactional (HW05/CLAUDE.md:15) | SKILL.md (không có khái niệm nhóm theo mã) | Tự đoán a = auth (chữ cái đầu, nhóm đầu danh sách) | Đã vá – mục demo: lệnh ghi nhóm endpoint bằng tên, mã không định nghĩa thì dừng hỏi (0936dc9) |
| E2 | mọi bước | Skill bắt "mỗi bước một commit" nhưng mục Chế độ demo không nói bỏ commit; demo lại yêu cầu không track | SKILL.md:42, 193-196 | Không commit (theo lệnh) | Đã vá – mục demo: không commit (0936dc9) |
| E3 | demo | Chế độ demo chỉ có bước 3→4→7 với `example_plan.json`, đường dẫn `HW05/_demo` – không có hướng dẫn chạy đủ 0→9 trên plan tự viết | SKILL.md:192-205 | Tự viết plan auth, chạy đủ 0→9 | Đã vá – thêm kiểu B E2E 0→9, đường dẫn theo $D (0936dc9) |
| E4 | 1 | `check_plan.py` ở bước 1 báo thêm cảnh báo "chưa có scenario load/stress/spike" (skill chỉ nói bỏ qua lỗi "không có .jmx") và trả rc=1 | SKILL.md:89 | Bỏ qua cảnh báo + rc=1 | Đã vá – check_plan --no-jmx cho bước 1 (3e8f01a) |
| E5 | 1, 2 | Không nói rõ đóng băng file nào (plan thôi hay cả CSV) | SKILL.md:89, 98 | Bước 1: plan + 2 CSV; bước 2: plan | Đã vá – bước 1 freeze plan + CSV, bước 2 chỉ plan (d00ede6) |
| E6 | 2–3 | Phạm vi chỉ smoke+load → check_plan luôn cảnh báo thiếu stress/spike; không có cờ cho phạm vi rút gọn | scripts/check_plan.py | Chấp nhận 2 cảnh báo, 0 lỗi | Đã vá – check_plan --scenarios (3e8f01a) |
| E7 | 2 | Bước 2 cần RT nền "nếu đã có smoke", nhưng smoke chạy ở bước 4 → rationale phải giả định (10 ms; thực đo 3–4 ms) | SKILL.md:94, 120 | Ghi giả định trong rationale | Đã vá – RT giả định ghi trong rationale/assumptions, SV quyết cập nhật sau smoke (d00ede6) |
| E8 | 4 | Skill bảo ghi kết quả thử âm "vào nhật ký smoke" nhưng không quy định đường dẫn (bảng đường dẫn không có) | SKILL.md:24-31, 125 | Tạo `notes/smoke_log.md` | Đã vá – notes/smoke_log.md trong bảng đường dẫn (d00ede6) |
| E9 | 4 | Bản sao thử âm: `.jmx` tham chiếu CSV tương đối `../data/…` → chép riêng `.jmx` vào thư mục tạm thì thiếu CSV | SKILL.md:123; gen_jmx.py (filename tương đối) | Chép thêm `data/` vào thư mục tạm | Đã vá – thử âm chép cả data/ giữ cấu trúc (d00ede6) |
| E10 | 4 | Sau `run_scenario.ps1` (không `-StopBackend`) backend vẫn chạy và giữ `backend.*.log` trong thư mục run → `rm -rf` thư mục thử âm báo "Device or resource busy" | scripts/run_scenario.ps1 (log backend ghi vào OutDir) ; SKILL.md:125 "rồi xoá thư mục tạm" | Chạy lượt sau với `-StopBackend`, rồi xoá | Đã vá (tài liệu) – thử âm chạy -StopBackend; không đổi run_scenario.ps1 để giữ hành vi lượt chính thức (d00ede6) |
| E11 | 5, 7, 8 | Bước SV: in "bỏ qua (demo)" – không vướng | – | – | Không vá – bước SV, không có vướng |
| E12 | 6 | Không nói tên file phân tích theo scenario cho tài nguyên: `monitor.csv` trộn role backend/jmeter, `jtl_stats.py` không tóm tắt monitor | SKILL.md:150-152; scripts/jtl_stats.py | Tự viết đoạn Python tách theo `role` | Đã vá – jtl_stats --monitor (21bbc65) |
| E13 | 9 | Skill không nói tạo report/marker ở đâu, tên key nào | SKILL.md:183-186 | Tạo `23120255_HW05_demo_Report.md` với key `load_run/load_stats/load_timeline` | Đã vá – quy ước key + ví dụ marker bước 9 (d00ede6) |
| E14 | 9 | `stats_truth.md` không có tiêu đề riêng cho bảng số liệu → `--section` không tách được bảng; chèn cả file kéo theo "## Timeline" và "## Đối chiếu" (heading lồng sai cấp vào report) | scripts/render_md.py:23-31; scripts/jtl_stats.py (định dạng md) | Chấp nhận chèn cả file (demo) | Đã vá – render_md --table; không đổi định dạng stats_truth.md (21bbc65) |
| E15 | kiểm | `git status HW05/` không sạch: `HW05/appendix/A_prompt_log.md` đã M từ trước khi bắt đầu (hook Stop sinh lại) – không do demo | CLAUDE.md §4 | Ghi nhận, không đụng | Đã vá – mục demo: so git status trước/sau; bản thân hook không đổi (0936dc9) |

Hồi quy (30/11): .jmx chính thức sinh bằng gen_jmx trước 91a8b44; bản hiện tại khác thứ tự Duration/JSON Assertion, không sinh lại (luật skill).

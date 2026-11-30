> Lượt quay video Agent Skill – nhánh `demo-e2e` (từ main @ 96fdf57), `<hw-dir>` = `HW05_demo`, 30/11/2026 17:35–17:42. Chép nguyên văn `HW05_demo/E2E_ISSUES.md`.

# E2E_ISSUES – chạy thử skill jmeter-perf-testing lần 2 (demo READ-HEAVY, 2026-11-30)

| # | Bước | Triệu chứng | Chỗ trong skill | Cách vượt qua |
|---|---|---|---|---|
| F1 | 1 | `check_plan.py --no-jmx` báo 3 LỖI "plan thiếu khoá 'scenarios'/'listeners'/'thresholds'" dù SKILL.md nói các khoá này điền ở bước 2 và bước 1 chỉ viết `meta, workflow[], data[], setup[], assertions, lockout_flow, assumptions`. | `SKILL.md` mục 1 (dòng liệt kê khoá); `scripts/check_plan.py:68-70` | Thêm `"scenarios": {}, "listeners": {}, "thresholds": {}` (như bản đóng băng step1 của HW05 thật) → 0 lỗi. Nên: SKILL.md ghi rõ để `{}` ở bước 1, hoặc `--no-jmx` bỏ qua 3 khoá. |
| F2 | 8 | AI ghi `server.js:146` cho `SELECT *` của nhánh tìm kiếm (đúng là `server.js:144`; dòng 146 là `if (err)`), phát hiện sau khi đã freeze → không sửa được bản đóng băng. | `SKILL.md` mục 8 (không có bước tự kiểm file:dòng trước `freeze.py`) | Giữ nguyên bản đóng băng (để SV phân loại). Nên: thêm vào mục 8 "kiểm từng file:dòng bằng `sed -n` trước khi freeze". |
| F3 | 6 | `monitor.csv` Load có 108 mẫu cho lượt ~136 s (khai "mỗi 1 s") – chu kỳ thực ~1,26 s do thời gian đọc counter. Không chặn. | `SKILL.md` mục 6 ("lấy mẫu mỗi 1 s"); `scripts/run_scenario.ps1` | Không cần vượt. Nên ghi "≈ 1 s" hoặc bù thời gian vòng lặp. |
| F4 | 4, 6 | Gọi `run_scenario.ps1` từ Git Bash: dòng cuối in "1103 d�ng jtl" (lỗi mã hoá console). RUN.md/jtl không ảnh hưởng. Chỉ thẩm mỹ; quay video từ PowerShell thì không gặp. | `scripts/run_scenario.ps1` (dòng `Xong:`) | Bỏ qua. |

## Bản vá lần trước – kiểm lại
- E16 (sha256 bằng .NET): RUN.md có sha256 cho Smoke và Load khi gọi từ Git Bash – OK.
- E17 (render_md bỏ BOM, hạ cấp tiêu đề): `# RUN – …` chèn dưới `###` thành `#### RUN – …`, report không có BOM – OK.
- N1/N2 (`--out` cho freeze, tên report demo): làm đúng theo SKILL.md không phải đoán – OK.

## Bước sạch
0, 2, 3, 4 (kể cả thử âm), 5 (bỏ qua – demo), 6, 7, 9. Vướng: 1 (F1, chặn tới khi thêm khoá rỗng), 8 (F2, lỗi nội dung AI). Thời gian: 17:35 → 17:42 (~7 phút, gồm 2 phút 20 giây chạy Load).

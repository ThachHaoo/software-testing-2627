# E2E lần 2 – skill jmeter-perf-testing (sau vá) – 30/11/2026 17:02–17:10

Nhánh `demo-e2e` (từ main @ 0f36af1), `<hw-dir>` = `HW05_demo`, nhóm READ-HEAVY (GET /api/products, ?search=, /:id), Smoke 2 VU 30 s + Load 10 VU 120 s. Skill không sửa.

## Kết quả từng bước
| Bước | Trạng thái | Ghi chú |
|---|---|---|
| 0 Khảo sát | sạch | `notes/sut_recon.md` |
| 1 Workflow | sạch | 3 request, 2 CSV; check_plan `--no-jmx` 0 lỗi; freeze plan + CSV. Duyệt SV: bỏ qua (demo) |
| 2 Scenario | sạch | smoke/load + rationale RT giả định; freeze |
| 3 Sinh + kiểm | sạch | `--scenarios smoke,load` 0 lỗi; XML delay/duration đúng |
| 4 Smoke + thử âm | vướng nhỏ (E16) → đã vá f946e1b | 57 mẫu 0 lỗi; thử âm 2 JSON assertion Fail 100 % |
| 5 SV review | bỏ qua (demo) | check_plan lại 0 lỗi |
| 6 Load | sạch (sau vượt E16) | 1146 mẫu, 0 lỗi, 9.65 req/s, p95 4 ms |
| 7 Phân tích | sạch | `--monitor` ra bảng theo role; freeze. Phân loại SV: bỏ qua (demo) |
| 8 Tối ưu | sạch | freeze. Phân loại SV: bỏ qua (demo) |
| 9 Render | vướng (E17) → đã vá aa0cb02 | 5 key render OK |

## Vướng
- **E16 – `Get-FileHash` không nhận khi gọi `run_scenario.ps1` từ Git Bash/pwsh 7.** `run_scenario.ps1:162` lỗi "The term 'Get-FileHash' is not recognized" → ô sha256 trong `RUN.md` rỗng (lượt smoke). Nguyên nhân (suy luận): `PSModulePath` kế thừa từ PowerShell 7 đứng trước đường dẫn module của 5.1. Vượt: `env -u PSModulePath powershell -ExecutionPolicy Bypass -File …` → sha256 có. Hướng vá: script tự đặt lại `$env:PSModulePath` hoặc tính sha bằng `[Security.Cryptography.SHA256]`; ghi chú ở SKILL.md:193, 212.
- **E17 – Render `RUN.md` cả file kéo theo BOM + H1.** `render_md.py:55` đọc `encoding="utf-8"` (không phải `utf-8-sig`) nên BOM `EF BB BF` của `RUN.md` (PS 5.1 ghi) nằm giữa report, ngay trước `# RUN – …` → H1 lọt dưới H2 và có thể không render thành tiêu đề. SKILL.md bước 9 (dòng ~165-175) quy ước key `<scenario>_run` nhưng không nói dùng `--section`/bỏ dòng tiêu đề. Vượt: không vượt (demo chấp nhận). Hướng vá: đọc `utf-8-sig`, và bỏ dòng `# …` đầu hoặc hạ cấp khi chèn cả file.

## Không chặn (ghi nhận)
- N1: SKILL.md:67, 76, 157, 162 ghi `freeze.py --step k …` thiếu `--out` (bắt buộc); bảng đầu (dòng ~25) + Lệnh (214) có đủ → suy ra được `--out <hw-dir>/appendix/ai-outputs`.
- N2: Tên report demo: SKILL.md:24 `<MSSV>_<HW>_Report.md` với `meta.hw` = `HW05_demo` → đã dùng `23120255_HW05_demo_Report.md` (phải đoán).
- N3: SKILL.md:181 "Xong thì xoá thư mục và gỡ dòng exclude" – lệnh giao lần này yêu cầu giữ → giữ `HW05_demo/` và dòng exclude.
- N4: check_plan cảnh báo "không có luồng lockout" (`check_plan.py:132`) dù `lockout_required=false` và workflow không login – đúng thiết kế, chỉ gây nhiễu khi quay.
- N5: RAM trống lúc chạy ~3.3–3.5 GB (< 4000 MB) – không áp dụng cho Smoke/Load.

## Kiểm cuối
- `git status --short HW05/` trước = sau (` M HW05/appendix/A_prompt_log.md`, do hook Stop). `.claude/` không đổi. Cổng 3000 đã giải phóng. Không commit.

## Trạng thái vá (main, 30/11/2026)
| Mã | Trạng thái | Commit / lý do |
|---|---|---|
| E16 | đã vá | f946e1b – sha256 tính bằng `[Security.Cryptography.SHA256]`, bỏ `Get-FileHash`. Hồi quy: gọi từ Git Bash (không `env -u`) → sha256 khớp `sha256sum` |
| E17 | đã vá | aa0cb02 – source đọc `utf-8-sig`; tiêu đề phần chèn hạ cấp dưới tiêu đề trước marker; `--keep-headings` giữ cấp cũ. Hồi quy trên bản sao report demo + HW05: khác bản cũ đúng 1 dòng (`﻿# RUN` → `### RUN`), `--table`/`--section` không đổi |
| N1 | đã vá | 4472f98 – SKILL.md ghi đủ `--out <hw-dir>/appendix/ai-outputs` ở bước 1, 2, 7, 8 |
| N2 | đã vá | 4472f98 – quy ước `meta.hw` + tên report demo `<MSSV>_<meta.hw>_Report.md` |
| N3 | đã vá | 4472f98 – "xoá thư mục demo, trừ khi lệnh giao yêu cầu giữ" |
| N4 | không vá | Cảnh báo lockout là lưới an toàn cố ý (check_plan.py:132); tắt/giảm sẽ đổi hành vi mặc định của check_plan |
| N5 | không vá | Điều kiện môi trường (RAM trống), không phải lỗi skill; script đã kiểm cho Stress/Spike |

Hồi quy chung: `jtl_stats.py` trên lượt Load chính thức `runs/23120255_Load_20261129_20261129T234328` → `stats_truth.md`/`.json` giống hệt bản đã commit (cmp); `check_plan.py HW05/perf_plan.json` 0 lỗi (2 cảnh báo có từ trước).

# HW05 – Performance Testing on EShop

Lê Tấn Hiệp – 23120255 – Software Testing 23_3. Repo: https://github.com/ThachHaoo/software-testing-2627 (thư mục `HW05/`).

Báo cáo chính: `23120255_HW05_Report.md` (+ `.pdf`). Biểu mẫu AI: `ai-forms/`. Agent Skill nộp bài: `skills/jmeter-perf-testing/` (bản chép `.claude/skills/jmeter-perf-testing/` tại commit `1252fa9`).

## Bảng tự chấm

| No. | Tiêu chí (đề §15) | Điểm | Tự đánh giá |
|---|---|---|---|
| 1 | Task 1 – Load testing | 30 | 28 |
| 2 | Task 1 – Stress testing | 20 | 19 |
| 3 | Task 1 – Spike testing | 20 | 20 |
| 4 | Task 2 – AI analysis + misinterpretation hunt | 10 | 10 |
| 5 | Task 3 – Continuous Performance Testing proposal | 10 | 10 |
| 6 | Agent Skills | 10 | 10 |
| | Tổng | 100 | **97** |

Lý do từng dòng: report §12.

## Test summary

| Chỉ số | Giá trị |
|---|---|
| Workflow | C: `POST /api/login` → `GET /api/products` → `POST /api/checkout` → `GET /api/orders/my-orders` (+ luồng lockout L1–L4) |
| Nhóm endpoint | 3: Auth-heavy (login), Read-heavy (products, my-orders), Transactional (checkout) |
| Công cụ / máy | JMeter 5.6.3 non-GUI · `LAPTOP-NFIGFMR1` (i5-13500H, 16 luồng, 15,6 GB) · JMeter chạy chung máy với SUT |
| Kịch bản đã chạy (chính thức) | 5: Load, Stress, Stress mở rộng (bổ sung), Soak, Spike (+ smoke, không nộp) |
| Endurance threshold | 200 VU trong 15 phút: `≥ 260 req/s`, `p95 ≤ 400 ms`, 0% lỗi, với điều kiện bảng `orders ≤ 70.000` dòng (chưa có index `orders(user_id)`); hiệu năng ổn định khoảng 7–8 phút đầu (report §3.9, §5.2 T6) |
| Bug chức năng mới | 0 |
| Vấn đề hiệu năng (GitHub Issues, `tkob-team/eshop-sut`) | 2: [#317](https://github.com/tkob-team/eshop-sut/issues/317) (BUG-104, suy giảm ở Soak), [#318](https://github.com/tkob-team/eshop-sut/issues/318) (BUG-105, vượt SLA ở Stress mở rộng) |

| Kịch bản | Test plan | Tải | Mẫu | Lỗi | Kết quả chính | Lượt (`runs/`) |
|---|---|---|---|---|---|---|
| Load | `testplans/23120255_Load_20261129.jmx` | 50 VU, 11 phút | 14487 | 0,00% | p95 Total 10 ms, đạt SLA | `23120255_Load_20261129_20261129T234328/` |
| Stress | `testplans/23120255_Stress_20261129.jmx` | 50 → 300 VU, +50 / 120 s | 200930 | 0,00% | chưa chạm điểm gãy SLA; bậc 6 bão hoà (p95 84 → 391 ms) | `23120255_Stress_20261129_20261130T000147/` |
| Stress mở rộng | `testplans/23120255_Stress_20261130.jmx` | 250 → 500 VU, +50 / 120 s | 273456 | 2,67% | p95 label > 500 ms từ 350 VU, lỗi > 1% từ 450 VU | `23120255_Stress_20261130_20261130T015156/` |
| Soak | `testplans/23120255_Soak_20261130.jmx` | 200 VU, 15 phút | 280432 | 0,00% | thông lượng 342,9 → 263,7 req/s, p95 theo phút 58 → 370 ms | `23120255_Soak_20261130_20261130T005330/` |
| Spike | `testplans/23120255_Spike_20261130.jmx` | 50 → 300 VU (+250 VU trong 5 s tại giây 180, giữ 120 s) | 50609 | 0,00% | p95 đỉnh 557 ms, về 9 ms ngay cửa sổ 300–330 s | `23120255_Spike_20261130_20261130T012210/` |

Số liệu lấy từ `runs/<lượt>/stats_truth.md` (tính trên toàn bộ jtl), chi tiết ở report §3.7–§3.10.

### Video (YouTube unlisted)

| Video | Link |
|---|---|
| Load | https://youtu.be/bjMKXWdj9WM |
| Stress | https://youtu.be/LoQeWcbWPes |
| Stress mở rộng | https://youtu.be/aBHl67_bLiU |
| Soak | https://youtu.be/k72KIdv32XU |
| Spike | https://youtu.be/ERqVo_X8IXM |
| Agent Skill `jmeter-perf-testing` | https://youtu.be/MAJnMcJ7zG0 |

## Bài nộp

Bài nộp gồm 2 file (mỗi file < 20 MB):

- part1 = HW05 trừ `runs/`: `23120255_HW05_AI_Performance_097_part1.zip`;
- part2 = `HW05/runs/` (jtl gốc + HTML report): `23120255_HW05_AI_Performance_097_part2.zip`.

## Cấu trúc thư mục

```
HW05/
├── 23120255_HW05_Report.md / .pdf   báo cáo chính
├── README.md                        file này
├── commit_log.txt                   git commit log
├── perf_plan.json                   nguồn sinh .jmx (workflow, scenario, ngưỡng)
├── testplans/                       23120255_{Load,Stress,Spike,Soak,Smoke}_YYYYMMDD.jmx
├── data/                            users.csv, lockout_users.csv, orders.csv
├── runs/<plan>_<ts>/                mỗi lượt chính thức: <plan>.jtl, html/ (+ html_full/), monitor.csv, RUN.md, stats_truth.md
├── evidence/                        ảnh JMeter + Task Manager từng kịch bản, ảnh report view
├── env/                             dxdiag.png, hardware.md
├── design/                          thiết kế workflow, tham số kịch bản, nhật ký smoke, review test plan
├── analysis/                        Task 2 (07, 08, task2_review_sv.md), Task 3 (task3_cpt_sv.md)
├── bugs/                            BUG-104.md, BUG-105.md, ảnh trang Issues
├── notes/                           sut_recon.md, skill_e2e_issues*.md
├── skills/                          jmeter-perf-testing/ (snapshot skill @ 1252fa9), README.md, VideoLinks.md
├── ai-forms/                        AI-02, AI-03, AI-05 (.md + .pdf)
└── appendix/                        A_prompt_log.md, prompt_log_notes.toml, ai-outputs/ (bản AI đóng băng)
```

## Cách chạy lại

Yêu cầu: Windows PowerShell, Java 25, JMeter 5.6.3 (`D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3`), Python 3, SUT `tkob-team/eshop-sut` @ `de0f48f` clone ở `../eshop-sut`. Lệnh chạy từ gốc repo; `$S = ".claude/skills/jmeter-perf-testing/scripts"`.

1. Sinh lại `.jmx` từ `perf_plan.json` và kiểm (chỉ khi đổi plan; `--date` = ngày chạy chính thức):

   ```powershell
   python $S/gen_jmx.py HW05/perf_plan.json --date <YYYYMMDD>
   python $S/check_plan.py HW05/perf_plan.json
   ```

2. Chạy một kịch bản non-GUI. Script tự restart backend (CSDL seed lại, xoá trạng thái khoá), lấy mẫu CPU/RAM theo PID ra `monitor.csv`, ghi `RUN.md` và sinh HTML report với `statistic_window=-1`:

   ```powershell
   powershell -ExecutionPolicy Bypass -File $S/run_scenario.ps1 -Jmx HW05/testplans/23120255_Load_20261129.jmx -OutDir HW05/runs
   ```

   Stress/Spike cần RAM trống ≥ 4000 MB (`-MinFreeMB`). Lượt chính thức thêm `-Official`.

3. Tính số liệu chuẩn từ jtl và so với HTML report:

   ```powershell
   python $S/jtl_stats.py HW05/runs/<lượt>/<plan>.jtl --json HW05/runs/<lượt>/stats_truth.json --md HW05/runs/<lượt>/stats_truth.md --compare HW05/runs/<lượt>/html/statistics.json
   ```

   Stress bậc thang: thêm `--window-s 120`.

Chạy lại sẽ cho số khác: số đo phụ thuộc máy và tiến trình nền (JMeter chạy chung máy với SUT).

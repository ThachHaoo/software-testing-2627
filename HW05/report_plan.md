# HW05 – Performance Testing · Kế hoạch nộp bài (report_plan)

Lê Tấn Hiệp – 23120255 · Deadline **10:00 02/12/2026** (Moodle) · Cấp độ AI: **4** · Bloom-AI: **G9.2 + G9.3 + G9.4 + G9.6** (đề §3, §8)

- File này không nộp: `HW05/.gitattributes` có dòng `report_plan.md export-ignore`.
- Trạng thái kiểm bằng `ls` lúc 30/11/2026 (bảng a, c).
- Đề: `context/HW05_assignment.md`, trích bằng pdftotext từ `context/HW05_assignment.pdf`.
- Khảo sát SUT: `HW05/notes/sut_recon.md`.

## a. Biểu mẫu AI

| Form | Bắt buộc | File dự kiến | Ai làm | Trạng thái |
|---|---|---|---|---|
| AI-02 Audit Report | Có (đề §9, Mandatory Appendix) | `HW05/ai-forms/AI-02_Audit_Report_23120255.md` + `.pdf`; bảng tóm tắt ở report §10 | AI điền dữ kiện (công cụ, ngày giờ, prompt, output, artifact lấy từ git); SV viết verdict + lý do, ký | ĐÃ CÓ: `.md` + `.pdf` (`ai-forms/AI-02_Audit_Report_23120255.*`) |
| AI-03 Disclosure | Có | `HW05/ai-forms/AI-03_Disclosure_23120255.md` + `.pdf` | AI điền công cụ, số lượt, dải #; SV xác nhận, ký | ĐÃ CÓ: `.md` + `.pdf` (`ai-forms/AI-03_Disclosure_Form_23120255.*`) |
| AI-04 Reflective | Không | — | HW thường, đề không yêu cầu | — |
| AI-05 Privacy | Có (làm cuối) | `HW05/ai-forms/AI-05_Privacy_Checklist_23120255.md` + `.pdf` | AI tick mục có bằng chứng; SV tick các cam kết, ký | ĐÃ CÓ: `.md` + `.pdf` |
| AI-06 | Đã nộp tuần 1 | — | — | — |

- Câu tuyên bố nguyên văn (đề §9): *"I use AI tools for the following tasks,"*.
- Mẫu định dạng: `HW04/ai-forms/*.md`. Chỉ lấy định dạng, không chép số liệu.

## b. Rubric (đề §15)

| # | Mục | Max | Tự chấm |
|---|---|---|---|
| 1 | Task 1 – Load testing | 30 | 28 |
| 2 | Task 1 – Stress testing | 20 | 19 |
| 3 | Task 1 – Spike testing | 20 | 20 |
| 4 | Task 2 – AI analysis + misinterpretation hunt (giá trị đúng lấy từ raw log) | 10 | 10 |
| 5 | Task 3 – Continuous Performance Testing proposal (G9.6) | 10 | 10 |
| 6 | Agent Skills | 10 | 10 |
| | Tổng = 3 chữ số trong tên zip | 100 | **97** (report §12, README; zip `…_097.zip`) |

Video, soak, hardware report và bug không có dòng điểm riêng. Theo §6 Task 1, các mục này đi kèm Task 1, nên phân bổ vào 3 dòng Load/Stress/Spike (xem mục d).

## c. Danh sách nộp (đề §14) – trạng thái

| # | Mục (đề §14) | Đường dẫn dự kiến | Trạng thái (`ls` 30/11) | Ghi chú |
|---|---|---|---|---|
| 1 | Main report (.md + PDF): performance-testing report + AI-analysis critique | `HW05/23120255_HW05_Report.md` / `.pdf` | ĐÃ CÓ: `.md` + `.pdf` | 🔒 Critique, "vì sao AI sai", tự đánh giá |
| 2 | Link repo GitHub public (test plan + data) | README + report §1 | ĐÃ CÓ: https://github.com/ThachHaoo/software-testing-2627 (README dòng 3, report dòng 4) | repo `ThachHaoo/software-testing-2627`, SV điền link |
| 3 | 3 test plan Load / Stress / Spike, tên `23120255_<Scenario>_<YYYYMMDD>.jmx` | `HW05/testplans/` | ĐÃ CÓ: `Load_20261129`, `Stress_20261129`, `Spike_20261130` (+ `Smoke_20261129`, `Soak_20261130`, `Stress_20261130` mở rộng) | YYYYMMDD = ngày chạy chính thức (D4); lệch ngày Stress (DT = a) |
| 4 | 3 file `.jtl` thô + 3 thư mục HTML report | `HW05/runs/<plan>_<ts>/<plan>.jtl`, `HW05/runs/<plan>_<ts>/html/` (lượt có `RUN.md` ghi "Lượt chính thức: CÓ") | ĐÃ CÓ: 5 lượt chính thức (Load, Stress, Soak, Spike, Stress mở rộng), mỗi lượt có jtl + `html/`; Load/Stress có thêm `html_full/` | Nộp đủ file, không chỉ summary (§11). jtl Stress 28,5 MB, Soak 40,4 MB, Stress mở rộng 39,9 MB > 20 MB → zip (SZ = a) |
| 5 | Ảnh resource monitor + hardware spec | `HW05/evidence/<scenario>/`, `HW05/env/` | ĐÃ CÓ: `env/dxdiag.png`, `env/hardware.md`; ảnh JMeter + Task Manager `evidence/{load,stress,soak,spike}/`; 5 ảnh `evidence/report_view/`; `monitor.csv` mỗi lượt | Mỗi lượt chạy: ảnh công cụ + mức dùng tài nguyên của tiến trình backend; dxdiag/screenfetch + bảng spec |
| 6 | Link video YouTube unlisted (≥ 6 phút, công cụ + resource monitor cùng khung hình, giọng SV) | README, report §3.11 | ĐÃ CÓ: 5 link README mục Video, report §3.12 | 🔒 thuyết minh do SV |
| 7 | AI Critique + AI Audit Report (.md + PDF) | report §9, §10; `HW05/ai-forms/AI-02…` | ĐÃ CÓ: report §9, §10; AI-02 `.md` + `.pdf` | Critique 🔒 200–300 từ |
| 8 | Git commit log (text) | `HW05/commit_log.txt` (`tools/export_commit_log.ps1`) | ĐÃ CÓ: `HW05/commit_log.txt` | Chạy sau commit cuối |
| 9 | Bug report + ảnh trang GitHub Issues (nếu có) | `HW05/bugs/` | ĐÃ CÓ: `BUG-104.md`, `BUG-105.md` (issue #317, #318), `github_issues_page.png` | Bug do SV viết; trùng issue cũ (#275, #279–#281, #283) xem mục e |
| 10 | README.md: bảng tự chấm + test summary (scenario đã chạy, nhóm endpoint, endurance threshold có số, số bug/perf issue, link video) | `HW05/README.md` | ĐÃ CÓ | |
| 11a | Supporting – Agent Skill + video dùng skill | `HW05/skills/<tên-skill>/`, `HW05/skills/VideoLinks.md` | ĐÃ CÓ: `skills/jmeter-perf-testing/` (snapshot `1252fa9`), `skills/VideoLinks.md` | Video riêng chạy skill trên trọn một nhóm endpoint (§7) |
| 11b | Supporting – dữ liệu CSV | `HW05/data/` | ĐÃ CÓ: `users.csv` (400), `lockout_users.csv` (20), `orders.csv` (8) | |
| 11c | Supporting – soak (jtl, monitor.csv, ảnh) | `HW05/runs/23120255_Soak_<YYYYMMDD>_<ts>/`, `HW05/evidence/soak/` | ĐÃ CÓ: `runs/23120255_Soak_20261130_20261130T005330/`; ảnh `evidence/soak/evidence_Soak.png` | Không nằm trong danh sách 3 jtl, xem mục d |
| 11d | Supporting – smoke | `HW05/runs/23120255_Smoke_*` (export-ignore, không nộp), `HW05/evidence/smoke/` | ĐÃ CÓ: 4 lượt `_20261125` (lượt 4 dùng trích số liệu); ảnh `evidence/smoke/evidence_Smoke.png` | Chỉ trích số liệu vào report |
| 11e | Supporting – Task 2 (prompt, output AI, bảng đối chiếu) | `HW05/analysis/` | ĐÃ CÓ: `07_ai_analysis.md`, `08_ai_optimizations.md`, `task2_review_sv.md` (+ `task3_cpt_sv.md`) | |
| 11f | Supporting – prompt log | `HW05/appendix/A_prompt_log.md` | ĐÃ CÓ (tự trích; trích lại cuối session 30/11) | Còn thiếu transcript claude.ai của phiên thảo luận |
| 11g | Supporting – khảo sát SUT | `HW05/notes/sut_recon.md` | ĐÃ CÓ | |
| — | Kế hoạch nộp bài (file này) | `HW05/report_plan.md` | — | Không nộp (export-ignore) |

Zip: `23120255_HW05_AI_Performance_<ggg>.zip`, tạo bằng `git archive` (CLAUDE.md gốc, mục 2).

## d. Mâu thuẫn / dễ sót trong đề

| Mã | Nội dung | Cách xử lý đề xuất |
|---|---|---|
| SK | **Soak** (§6, "Determine the endurance threshold") bắt buộc chạy và báo số liệu, nhưng không có dòng điểm (§15) và không có trong danh sách "3 jtl + 3 HTML" (§14) | Vẫn chạy và nộp jtl soak như supporting material; README phải có endurance threshold kèm số (§14 bắt buộc) |
| AS | **Agent Skill** "encouraged" (§2, §7) nhưng chiếm 10 điểm (§15), kèm video YouTube riêng (§7) | Coi là bắt buộc nếu muốn đủ 100 điểm; video skill tách khỏi video demo |
| G9 | Bảng đầu ghi "G9.1 → G9.6, depending on the homework" ↔ Learning Outcomes §3 và §8 ghi G9.2, G9.3, G9.4, G9.6 | Ghi G9.2 + G9.3 + G9.4 + G9.6 (quy định riêng của HW05) |
| K6 | §8 ghi "k6 (bonus)" nhưng §15 không có dòng bonus | Dùng JMeter (đã chốt); không tính bonus |
| VD | Video ≥ 6 phút là yêu cầu của Task 1 (§6, §11) nhưng không có dòng điểm riêng | Thiếu video coi như thiếu tài liệu bắt buộc, theo §17 có thể bị 0 điểm |
| DL | Bảng đầu đề ghi "Deadline: 10 hours" (cột lệch) ↔ "refer to the submission link" | Theo Moodle: 10:00 02/12/2026 |
| HN | §11: hostname trong hardware report phải khớp với các bài trước | Máy hiện tại là `LAPTOP-NFIGFMR1`; SV đối chiếu với video HW04 (`whoami`/`hostname`) |
| GR | §5: không hai thành viên trong nhóm test cùng một workflow | SV xác nhận với nhóm rằng workflow C chưa ai chọn |
| CA | §5 lấy ví dụ "add-to-cart and checkout" cho nhóm transactional; workflow C không có bước add-to-cart | Backend checkout không đọc giỏ (`sut_recon.md` §4); transactional = checkout/tạo đơn, đúng ví dụ "order creation" |

## e. Quyết định đã chốt

Chi tiết ở `HW05/CLAUDE.md` §5.

| Mã | Quyết định | Nguồn |
|---|---|---|
| W = C | Workflow: login → GET /api/products → POST /api/checkout → GET /api/orders/my-orders | phiên thảo luận 23/11 |
| T | JMeter 5.6.3 tại `D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3\` | phiên thảo luận 23/11 |
| L | Mốc prompt log 2026-11-23 12:39 | phiên thảo luận 23/11 |
| D1 | setUp Thread Group đăng ký user từ CSV ở mỗi lần chạy (restart backend làm mất user) | phiên thảo luận 23/11 |
| D2 | CSV chính chỉ chứa credential đúng; một luồng nhỏ riêng cố ý nhập sai với tập user riêng, assert thông báo khoá | phiên thảo luận 23/11 |
| D3 | Load: Aggregate Report · Stress: Summary Report · Spike: View Results Tree (chỉ lỗi) / Response Time Graph | phiên thảo luận 23/11 |
| D4 | YYYYMMDD trong tên file = ngày chạy chính thức | phiên thảo luận 23/11 |

- Issue đã có trên `tkob-team/eshop-sut`, liên quan các hành vi gặp trong workflow C:
  - #279: login trả mật khẩu plaintext.
  - #281: backend lưu `total_amount` client gửi.
  - #283: giỏ không xoá sau checkout.
  - Lockout: #280 (đếm +2), #275 (khoá 180 giây), #278 (phản hồi khoá khác sai mật khẩu).
- Chưa quyết: HW05 tạo issue mới hay comment vào các issue này.

## f. Thứ tự chạy và rủi ro dung lượng

Thứ tự: **smoke → load → stress → soak → spike**.

- **Trước mỗi lượt:**
  - Restart backend (reseed DB, xoá trạng thái khoá).
  - setUp Thread Group đăng ký lại user (D1).
  - Ghi thời điểm và cách reset vào `RUN.md` của lượt đó.
- **Smoke:** 1–2 VU, vài vòng. Kiểm assertion, CSV, token, tạo đơn trước khi chạy tải.
- **Soak:**
  - Mức tải = 70–80% mức ổn định tìm được ở stress, chạy 10–15 phút.
  - Tên `23120255_Soak_YYYYMMDD`, không gắn listener, chỉ ghi `.jtl`.
  - `run_scenario.ps1` lấy mẫu 1 s CPU/RAM theo PID backend + PID JMeter ra `runs/<plan>_<ts>/monitor.csv`.
  - Kết quả báo endurance threshold (RPS tối đa ổn định, trần bộ nhớ) bằng số.

**Rủi ro dung lượng** (Moodle ≤ 20 file, mỗi file ≤ 20 MB; zip tạo bằng `git archive`):

- Ước lượng sơ bộ: một dòng jtl CSV khoảng 200–250 byte. 100 req/s trong 10 phút ≈ 60.000 dòng ≈ 12–15 MB mỗi file.
  - Stress và soak có thể lớn gấp nhiều lần; soak 15 phút ở vài trăm req/s có thể vượt 100 MB chưa nén.
  - Số thật đo sau smoke và load.
- Biện pháp:
  1. jtl ở dạng CSV, không lưu response data. Có thể bớt cột qua `jmeter.save.saveservice.*`, nhưng phải giữ đủ cột HTML dashboard cần (kiểm khi chạy smoke).
  2. CSV jtl nén zip rất tốt; đo kích thước sau `git archive`.
  3. Vẫn vượt → split-and-zip (CLAUDE.md gốc, mục 2), hoặc tách jtl soak (không thuộc 3 jtl bắt buộc) thành phần riêng.
  4. Bố cục mỗi lượt: `runs/<plan>_<yyyyMMddTHHmmss>/` (jtl, `html/`, monitor, `RUN.md`). Lượt chính thức chạy với `-Official` → `RUN.md` ghi "Lượt chính thức: CÓ". Smoke luôn export-ignore (`runs/*_Smoke_*`); lượt thử khác thêm từng dòng `runs/<thư mục> export-ignore` vào `HW05/.gitattributes`.
  5. Không commit jtl > 100 MB lên GitHub (giới hạn file của GitHub); nén trước hoặc tách.

## g. Khai cho Audit (ghi dần)

- Harness HW05 (AI hỗ trợ tạo hoặc sửa):
  - `tools/hw.toml`: cấu hình HW05.
  - `tools/hooks/on_stop.py`: `--manual` chỉ chép transcript có hoạt động từ mốc `since`.
  - Chuyển 48 transcript cũ vào `.transcripts/HW02|HW03|HW04/`.
  - `HW05/CLAUDE.md`; khung thư mục `HW05/*/.gitkeep`.
  - `context/HW05_assignment.md`: pdftotext từ PDF đề. Lệnh không yêu cầu; AI tự làm để đọc §14.
- Việc AI làm ngoài lệnh hoặc sự cố:
  - **Claude Code tự thêm 4 luật deny HW05** (`Edit`/`Write` cho `HW05/appendix/A_prompt_log.md` và `HW05/appendix/ai-outputs/**`) vào `.claude/settings.json` (`2dbc8d3`). Lệnh không yêu cầu; AI làm theo bước 3 trong hướng dẫn ở đầu `tools/hw.toml`.
  - **Lệnh của phiên thảo luận đặt sai chỗ notes/extra**: ghi `HW05/prompt_log_*.toml` thay vì `HW05/appendix/` như quy ước. Claude Code làm theo lệnh (`2dbc8d3`) và hỏi lại (N1); đã chuyển về `HW05/appendix/` ở `b67caae`.
  - Lệnh kiểm phiên bản JMeter (`java -jar ApacheJMeter.jar --version`) sinh `jmeter.log` ở gốc repo. Đã xoá ngay; file chưa từng được commit.
  - `git restore HW04/appendix/A_prompt_log.md`: bỏ output #126 và các lượt #127–#128 sinh sau khi nộp HW04 (theo lệnh).
- **Agent Skill `jmeter-perf-testing` v1** (AI tạo theo lệnh H1 = a, H2 = a, H3 = b, H4): `.claude/skills/jmeter-perf-testing/`, commit `e07df0b`.
  - Gồm `SKILL.md` (bước 0–9), `references/schema.md`, `references/jmeter-practices.md`.
  - 7 script: `gen_csv.py`, `gen_jmx.py`, `check_plan.py`, `run_scenario.ps1`, `jtl_stats.py`, `freeze.py`, `render_md.py`.
  - Asset: `assets/example_plan.json`.
- **Tự kiểm E2E** (23/11, thư mục tạm `HW05/_e2e/`, đưa vào `.git/info/exclude`, đã xoá):
  - Các bước chạy: bước 3 sinh 5 `.jmx` từ example, check 0 lỗi → bước 4/6 smoke 1 VU × 30 s non-GUI → bước 7 `jtl_stats` so với `statistics.json`, lệch 0,00%.
  - Kiểm âm `check_plan`: thiếu `source`, thiếu assertion, listener trùng, thiếu lockout, sai tên, CSV không tồn tại, sampler mất assertion – đều báo LỖI.
- Lỗi lộ ra khi chạy E2E và đã vá (`76abedc`):
  - `run_scenario.ps1` khởi động node bằng `Start-Process -Redirect*`, nên node kế thừa handle pipe của tiến trình gọi. Lệnh gọi treo tới khi backend tắt; Claude Code phải dừng tác vụ nền.
  - `Tee-Object` của PS 5.1 ghi console bằng UTF-16.
- Backend SUT được khởi động 2 lần khi E2E (reseed CSDL) rồi dừng lại; trạng thái trước đó là không chạy.
- Vá harness theo review của **phiên thảo luận** (23/11):
  - A1: giữ bố cục `runs/<plan>_<ts>/`; sửa report_plan và dàn ý cho khớp; thêm `-Official` (RUN.md ghi lượt chính thức); smoke export-ignore.
  - A2: listener trong `.jmx` không ghi file (trước ghi CSV trùng jtl); bằng chứng report view = GUI → listener → Browse jtl chính thức → chụp.
  - A3: bỏ typeperf theo tên instance (dễ lệch khi nhiều node); lấy mẫu 1 s theo PID backend + PID JMeter → `monitor.csv`; RUN.md ghi heap JMeter + RAM trống lúc bắt đầu.
  - T1-2 (AI tự thêm khi làm bước 2, 25/11): `gen_jmx.py` hỗ trợ `scenarios.<s>.think_scale` – think time chung của workflow không cho stress/soak đạt req/s cao với số thread máy chịu được.
- **T1-6 – chạy chính thức (29–30/11):**
  - Plan chính thức sinh ngày 29/11, tên `_20261129` (`53a55c5`). Load chạy 23:43 ngày 29/11, trùng ngày trong tên.
  - **Lệch ngày ở Stress:** JMeter bắt đầu **00:01:50 ngày 30/11** (RUN.md `runs/23120255_Stress_20261129_20261130T000147/`), tên plan vẫn `_20261129`. SV chốt DT = a: giữ tên (không đổi tên sau khi chạy). Soak/Spike sinh lại thành `_20261130`.
  - `env/hardware.md`: AI viết bảng spec (`969e982`). SV chọn tự viết, nên AI gỡ (`93d2135`), tạo khung ô trống (`8ce23f8`), SV điền (`ca7ae63`).
  - **HTML report sai percentile khi jtl > 20000 mẫu:** JMeter mặc định `jmeter.reportgenerator.statistic_window = 20000`, chỉ tính trên 20000 mẫu cuối. Với Stress, `html/` lệch tới 94,6% so với stats_truth. Đã vá `run_scenario.ps1` thêm `-Jjmeter.reportgenerator.statistic_window=-1` (`048b596`).
  - Với Load/Stress đã chạy, AI sinh thêm `html_full/` từ jtl gốc theo lệnh, giữ nguyên `html/` gốc. Lệch 0,00% so với stats_truth (`beb1e70`).
  - `jtl_stats.py` có thêm tuỳ chọn cửa sổ thời gian `--window-s` cho stress bậc thang (`e5b0362`). AI tự thêm khi lệnh yêu cầu "6 cửa sổ 120 s".
  - jtl Stress 28,5 MB > 20 MB: commit bản gốc, khi nộp nén zip (≈ 2 MB) – SZ = a.
- **Bổ sung khi kết thúc session chạy chính thức (30/11):**
  - **Lệch ngày Stress:** đã ghi ở mục T1-6; report §1.2 và §3.8 cũng ghi rõ.
  - **`env/hardware.md`:** Claude Code (CC) tạo khung bảng ô trống (`8ce23f8`) sau khi gỡ bảng AI viết (`93d2135`). Số liệu do SV điền (`ca7ae63`).
  - **Thử `failureMessage`:** CC chạy JMeter (bản sao smoke, Duration = 1 ms, trong thư mục tạm `HW05/_fmtest`) thẳng vào backend đang chạy (PID 8120, còn lại từ lượt Stress mở rộng). Lượt thử không restart backend nên L1/L2 fail vì user lockout vẫn đang bị khoá. Không ảnh hưởng lượt chính thức; thư mục tạm đã xoá.
  - **Phiên thảo luận đoán sai nguyên nhân `failureMessage` rỗng** là do saveservice. CC kiểm bằng `javap` trên jar 5.6.3: `assertion_results_failure_message` mặc định đã bật. Nguyên nhân thật là `JSONPathAssertion` đặt `""` khi Pass, kèm `getFirstAssertionFailureMessage()` dừng ở chuỗi khác null đầu tiên. CC sửa thứ tự assertion trong gen_jmx (`91a8b44`) thay vì sửa saveservice.
  - **Tham số Stress mở rộng** (250 → 500 VU, +50 VU/120 s, think ×0,25) do phiên thảo luận gợi ý, SV chốt. Riêng ramp 60 s cho bậc 1 do CC tự chọn (lệnh không nêu), đã báo SV.
  - **Điều kiện RAM ≥ 4000 MB trước Stress/Spike** trong `run_scenario.ps1`: CC tự thêm theo ghi chú review SV (bước 5, commit `209702c`); lệnh không yêu cầu cụ thể cơ chế dừng `-MinFreeMB` / `-IgnoreRam`.
  - **Harness CC sửa trong session** (mỗi bản vá một commit riêng `vá harness – …`):
    - `jtl_stats.py --window-s` (`e5b0362`);
    - `run_scenario.ps1`: `statistic_window=-1` (`048b596`), console trực tiếp (`c660723`);
    - gen_jmx/check_plan: scenario bổ sung (`7493c15`), thứ tự assertion (`91a8b44`).
  - **CC tự dừng backend** do lượt thử console khởi động (lúc dọn thư mục thử), trước lượt Soak. Lượt Soak tự restart backend.
- Lỗi do AI, phát hiện sau: AI-02 mục Khai cho Audit nhóm d (phiên thảo luận claude.ai 30/11, 10 dữ kiện) và nhóm e (script biểu mẫu `tools/forms_hw05.py`, `d80369d`); lỗi từng commit: AI-02 mục 3.1 cột Lý do và Bản sửa sau đó.

## g2. Nguồn tham khảo bên ngoài

| Nguồn | Commit | Đã mượn | Ở đâu |
|---|---|---|---|
| QAInsights/perf-skills – https://github.com/QAInsights/perf-skills (MIT, © 2026 NaveenKumar Namachivayam) | `950702c53ba69c7684e315ad9e9881f05e4e0a93` (29/08/2026) | Ý thực hành, diễn đạt lại (không chép `SKILL.md`, không chạy script) từ 3 file: `skills/perf/references/tools/jmeter.md` (HTTP Defaults, JSON Extractor + default, CSV Data Set, non-GUI, không dùng View Results Tree khi tải, heap); `topics/workload-design.md` (Little's Law, think time, ramp-up/bậc); `topics/results-analysis.md` (percentile thay vì trung bình, khung cô lập nút thắt, đọc jtl bằng script) | `.claude/skills/jmeter-perf-testing/references/jmeter-practices.md` (kèm thông báo MIT) |

Bản clone nằm ở `_refs/perf-skills` (đưa vào `.git/info/exclude`, không commit), được coi là dữ liệu không tin cậy, chỉ đọc.

## h. Danh sách cho Mandatory Disclosure (ghi dần)

- AI tạo bản đầu:
  - `HW05/notes/sut_recon.md`;
  - `HW05/report_plan.md`;
  - dàn ý `HW05/23120255_HW05_Report.md`;
  - `HW05/CLAUDE.md`;
  - `context/HW05_assignment.md`;
  - thay đổi cấu hình prompt log.
- AI tạo bản đầu: Agent Skill `jmeter-perf-testing` v1 (SKILL.md, schema, practices, 7 script, example) + bản vá `76abedc`.
- AI tạo bản đầu (skill bước 1–3, 7–8; bản đóng băng ở `HW05/appendix/ai-outputs/`, commit `88c7cf9`, `fa7cee5`, `25c7029`, `5c55523`, `d365afb`):
  - `HW05/perf_plan.json` và 3 CSV `HW05/data/{users,lockout_users,orders}.csv`;
  - 6 test plan sinh từ `perf_plan.json` (`gen_jmx.py`): `23120255_{Smoke,Load,Stress}_20261129.jmx`, `23120255_{Soak,Spike}_20261130.jmx`, `23120255_Stress_20261130.jmx` (Stress mở rộng);
  - phân tích jtl `HW05/analysis/07_ai_analysis.md`, đề xuất tối ưu `HW05/analysis/08_ai_optimizations.md` (Task 2).
- AI nháp (📝 AI nháp – SV duyệt, 30/11): report §1.1 cột "Lý do" (4 dòng) và §2.1 câu "Giới hạn"; chỉ dùng dữ kiện từ đề §5, `notes/sut_recon.md`, `analysis/07_ai_analysis.md` §6.
- AI nháp (📝 AI nháp – SV duyệt, 30/11): report §7 "Quy trình skill thực hiện" và "Giới hạn"; chỉ dùng dữ kiện từ `.claude/skills/jmeter-perf-testing/SKILL.md` và `notes/skill_e2e_issues*.md`.
- AI nháp (📝 AI nháp – SV duyệt, 30/11): report §8 Kết luận (7 gạch đầu dòng, trừ dòng 🔒 nhận định dùng AI); chỉ dùng dữ kiện từ report §1–§7 và `runs/*/stats_truth.md`, không thêm số mới.
- SV xem xét và sửa:
  - **Bước 0 & 4 (khảo sát SUT & smoke/thử âm):** đối chiếu `notes/sut_recon.md` với mã nguồn SUT (xác nhận cơ chế lockout thực tế sai 2 lần khóa 3 phút khác SRS); kiểm tra nhật ký smoke lượt 2 (`e23abba`), lượt 4 (`18d92ef`, `L1 ≈ 30,7 s`) và kết quả thử âm assertion `my-orders` (`7cd6b72`, Fail 12/12).
  - **Bước 1–3 & 5 (thiết kế workflow, tham số, test plan):** phản biện chi tiết tại `design/review_sv.md` (`91051ae` → `e297c55`), phát hiện và yêu cầu sửa: nâng cấp assertion `/api/orders/my-orders` từ substring sang `JSONPathAssertion`, bổ sung kiểm tra RAM trống tối thiểu trước khi chạy tải cao, xử lý mã lockout 4xx bằng `ignore_status` và khắc phục lỗi `delay_s` / `Invalid duration 0` ở Lockout Thread Group (`70619a1`, `209702c`, `96eed11`).
  - **Bước 6 & phần cứng (môi trường & chạy chính thức):** loại bỏ bảng cấu hình phần cứng `HW05/env/hardware.md` do AI tự sinh (`969e982` → `93d2135`), tự đo đạc thực tế trên máy cục bộ và điền vào khung trống (`ca7ae63`); trực tiếp thực thi 5 lượt chạy chính thức `-Official` (`1c2ead2`, `b287ae3`, `c32a12e`, `39ba054`, `68ed481`) và đối chiếu kết quả với `stats_truth.md`.
  - **Bước 7–8 (Task 2 – phân tích & đề xuất tối ưu):** phản biện tại `analysis/task2_review_sv.md` (`8709b47` → `22a5a7b`), chỉ ra 3 sai lệch số liệu/diễn giải (`E1–E3`) trong `07_ai_analysis.md` (`5c55523`) và thẩm định, phân loại lại 9 đề xuất tối ưu trong `08_ai_optimizations.md` (`d365afb`).
  - **Task 3, báo cáo lỗi & báo cáo chính:** tự thiết kế đề xuất CPT (`analysis/task3_cpt_sv.md`: `61bc777` → `04d42c3`), tự viết nội dung phiếu lỗi `BUG-104`, `BUG-105` (`8d37707` → `60ea56a`), tự viết toàn bộ các mục nhận định trong báo cáo chính (`c5c2d00`, `f1dfb80`, `5d5c988`), sửa lỗi nhận định *"trần 1 nhân"* viết ngược với `E3` trong bản nháp §8 (`b2fe569`), tự viết AI Critique (`5d45bd9`, `5610942`) và trực tiếp thẩm định, chấm verdict toàn bộ các biểu mẫu `AI-02`, `AI-03`, `AI-05`.

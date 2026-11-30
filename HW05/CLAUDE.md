# HW05/CLAUDE.md — Performance Testing on EShop (đang làm)

Phần chung (vai trò, khối báo cáo, giới hạn AI, prompt log, git, zip, SUT) ở `CLAUDE.md` gốc. File này chỉ giữ phần riêng HW05.

## 1. Đề và rubric

- Đề: `context/HW05_assignment.md`, trích bằng pdftotext từ `context/HW05_assignment.pdf`.
- Bloom-AI: **G9.2 + G9.3 + G9.4 + G9.6**. Deadline **10:00 02/12/2026** (Moodle).
- Rubric (§15): Load 30 · Stress 20 · Spike 20 · Task 2 = 10 · Task 3 = 10 · Agent Skills 10.
- Tên zip: `23120255_HW05_AI_Performance_<ggg>.zip`.
- Kế hoạch nộp bài, danh sách file theo §14, mâu thuẫn trong đề, các mục cần khai cho Audit: `HW05/report_plan.md` (không nộp).

## 2. Yêu cầu chính (đối chiếu đề khi viết report)

- **3 test plan** Load / Stress / Spike cùng một workflow end-to-end, phủ cả 3 nhóm endpoint (auth / read / transactional).
  - AI dẫn từng bước, không dùng một prompt chung chung.
  - Dữ liệu từ CSV.
  - 3 loại listener khác nhau, không lặp lại.
- Tên test plan: `23120255_<ScenarioType>_<YYYYMMDD>`. 🔒 Tên file, jtl, video và hardware report không được để AI sinh hoặc bịa (§11).
- Mỗi lượt chạy cần:
  - ảnh JMeter kèm resource monitor của tiến trình backend;
  - file `.jtl` thô đầy đủ và thư mục HTML report;
  - hardware report (dxdiag/screenfetch + bảng spec), hostname phải khớp các bài trước.
- Soak 10–15 phút để tìm endurance threshold, báo bằng số.
- Video YouTube unlisted ≥ 6 phút: công cụ và resource monitor cùng khung hình, thuyết minh tiếng Việt bằng giọng SV.
- Task 2: AI phân tích jtl và đề xuất ngưỡng.
  - SV tìm chỗ AI đọc sai, kèm giá trị đúng lấy từ jtl.
  - SV phân loại đề xuất tối ưu của AI là khả thi hay bịa.
- Task 3: mô hình continuous perf testing (theo dõi commit, quyết định có chạy không, gắn cờ khi p95 hồi quy), kèm lưu đồ và phân tích đánh đổi.
- Agent Skill kèm video riêng; AI Critique 200–300 từ 🔒; Audit; commit log; README có tự chấm và test summary.

## 3. Môi trường

- SUT: `../eshop-sut` main @ `de0f48f`. Backend `http://localhost:3000`, khởi động bằng `node server.js`.
  - Mỗi lần khởi động: DROP + seed lại CSDL (`database.js:14-21`, `database.js:115`).
- JMeter **5.6.3**: `D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3\bin\jmeter.bat`. Không có trong PATH, chưa đặt `JMETER_HOME`, chưa có Plugins Manager.
- Java: Temurin 25.0.3 (đã đặt `JAVA_HOME`).
- Máy: `LAPTOP-NFIGFMR1`, i5-13500H, 12 nhân/16 luồng, RAM 15,6 GB, Windows 11. JMeter chạy chung máy với SUT.
- Khảo sát chi tiết: `HW05/notes/sut_recon.md`.

## 4. Mâu thuẫn trong đề

Xem `HW05/report_plan.md` mục d (SK, AS, G9, K6, VD, DL, HN, GR, CA).

## 5. Quyết định đã chốt

| Mã | Quyết định | Ngày |
|---|---|---|
| W = C | Workflow: `POST /api/login` → `GET /api/products` → `POST /api/checkout` → `GET /api/orders/my-orders`. Checkout không cần giỏ; body `total_amount` (+ `items` tuỳ chọn, backend bỏ qua) | 23/11 |
| T | JMeter 5.6.3 tại `D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3\` | 23/11 |
| L | Prompt log HW05 lấy lượt từ **2026-11-23 12:39**; notes/extra ở `HW05/appendix/` | 23/11 |
| LK | Lockout và reset theo `sut_recon.md` §5 (xem chi tiết dưới bảng) | 23/11 |
| D1 | setUp Thread Group đăng ký user từ CSV ở mỗi lần chạy, vì restart backend làm mất user đã đăng ký | 23/11 |
| D2 | CSV chính chỉ chứa credential đúng; thêm một luồng nhỏ cố ý nhập sai với tập user riêng, assert thông báo khoá | 23/11 |
| D3 | Load: Aggregate Report · Stress: Summary Report · Spike: View Results Tree (chỉ lỗi) / Response Time Graph | 23/11 |
| D4 | `YYYYMMDD` trong tên file = ngày chạy chính thức | 23/11 |
| DT = a | Load và Stress giữ tên `_20261129`; Stress thực tế bắt đầu 00:01:50 ngày 30/11, khai lệch trong report và Audit. Soak, Spike, Stress mở rộng mang tên `_20261130` | 30/11 |
| SZ = a | Commit jtl gốc (Stress 28,5 MB, Soak 40,4 MB, Stress mở rộng 39,9 MB > 20 MB); nén zip khi nộp | 30/11 |
| SV = a | Soak 200 VU = 80% của bậc 5 (250 VU), vì bậc 6 (300 VU) của Stress đã bão hoà | 30/11 |
| SE | Thêm lượt Stress mở rộng 250 → 500 VU (scenario `stress_ext`, +50 VU mỗi 120 s, 720 s, think ×0,25). Vượt trần A12 có chủ đích (A15); lượt bổ sung, không thay Stress chính | 30/11 |
| HF | Thêm `html_full/` cho Load/Stress, sinh lại từ jtl gốc với `statistic_window=-1` (ngoại lệ của §6, theo lệnh). Từ nay `run_scenario.ps1` tự truyền cờ này | 30/11 |
| GR | Không trùng workflow (đề §5): bạn Nguyễn Phúc Hoàng 23120264 chọn workflow A; em chọn workflow C. Nguồn: SV xác nhận 30/11 | 30/11 |

Chi tiết LK (lockout và reset):

- Mỗi lần sai mật khẩu bộ đếm tăng 2, nên lần sai thứ 2 đã bị khoá 180 giây.
- Khi đang khoá, mật khẩu đúng cũng nhận 403.
- Reset bằng cách:
  - chờ hết 3 phút rồi login đúng; hoặc
  - restart backend, sau đó phải đăng ký lại user (D1).

**Thứ tự chạy:** smoke → load → stress → soak → spike.

- **Soak:**
  - Mức tải = 70–80% mức ổn định tìm được ở stress, chạy 10–15 phút.
  - Tên `23120255_Soak_YYYYMMDD`, không gắn listener.
  - `run_scenario.ps1` lấy mẫu 1 s theo PID backend + JMeter ra `monitor.csv` (thay typeperf).
- **Trước mỗi lượt:** restart backend và ghi lại các bước reset.

## 5b. Trạng thái (30/11, sau session chạy chính thức)

5 lượt chính thức, SV chạy bằng `run_scenario.ps1 -Official`:

| Lượt | Thư mục `runs/` | Commit |
|---|---|---|
| Load | `23120255_Load_20261129_20261129T234328/` (+ `html_full/`) | `1c2ead2`, `beb1e70` |
| Stress | `23120255_Stress_20261129_20261130T000147/` (+ `html_full/`) | `b287ae3`, `beb1e70` |
| Soak (200 VU) | `23120255_Soak_20261130_20261130T005330/` | `c32a12e` |
| Spike | `23120255_Spike_20261130_20261130T012210/` | `39ba054` |
| Stress mở rộng | `23120255_Stress_20261130_20261130T015156/` | `68ed481` |

- **Bài học harness** (đã ghi vào SKILL.md):
  - `statistic_window` 20000 làm sai percentile HTML khi jtl > 20000 mẫu (`048b596`);
  - console JMeter in trực tiếp lúc chạy (`c660723`);
  - scenario bổ sung có `type` (`7493c15`);
  - `failureMessage` rỗng do JSONPathAssertion đặt `""` khi Pass. Đã sửa thứ tự assertion (`91a8b44`); jmx đã chạy không sinh lại, lỗi Stress mở rộng ghi là suy luận (elapsed ≥ 2001 ms).
- **Task 1:** phần AI xong (report §1.2, §2, §3.2–3.10 điền dữ kiện ở `90272c9`). Phần SV còn lại:
  - các chỗ `<SV viết>` / `<SV chụp>` / `<SV điền>` trong report;
  - ảnh JMeter + Task Manager lấy từ video;
  - thuyết minh video;
  - §3.1, §3.11, §3.12.
- **Việc tiếp:** Task 2 (skill bước 7 → 8: AI phân tích, đóng băng, SV tìm chỗ đọc sai; AI đề xuất tối ưu, SV phân loại), rồi Task 3.

## 5c. Trạng thái (30/11 18:15)

- **Xong:**
  - Task 1: 5 lượt chính thức + 5 clip, link trong report §3.12.
  - Task 2: report §5.
  - Task 3: report §6 (Mermaid `5b3fd36`).
  - Bug BUG-104/105 → issue #317/#318.
  - Report §1–§4; §7 + video skill `MAJnMcJ7zG0`.
- **Skill:** 3 lượt E2E (`notes/skill_e2e_issues*.md`), 26 điểm: 21 vá, 2 ghi chú, 3 không vá.
  - Quyết định R1 = a: `.jmx` chính thức sinh trước `91a8b44`, không sinh lại.
  - Quyết định F1 = b.
  - Quyết định F2 = a: 2 mức, `--refs-reviewed`.
- **Ngoài lệnh, cần khai Audit:**
  - `1252fa9` (chia 2 mức `check_refs`);
  - dòng "CẦN XEM" thêm vào §7 Giới hạn.
- **Prompt log:** 70 lượt tại thời điểm này.
  - Demo skill: #60–#67.
  - #68–#70 cùng 1 lệnh dán 3 lần; #70 "không rõ model" (hết limit). SV ghi lý do vào notes.
  - Toàn log có 11 lượt "không rõ model".
- **Còn:**
  - Phần SV: §8, §9 🔒, §12 🔒.
  - §3.1/§5.1: số #n chờ chốt log.
  - AI-02/03/05; Mandatory Disclosure §10–§11; README; commit log; zip.
  - Xuất transcript claude.ai p1 + p2 (tối 01/12).

## 5d. Đã nộp 30/11/2026

- Bài nộp Moodle gồm 2 zip (Z2 = b), tạo bằng `git archive` từ `64aa000`; bản lưu trong repo ở `submission/` (`71bb6dc`):

  | File | Byte | sha256 |
  |---|---|---|
  | `23120255_HW05_AI_Performance_097_part1.zip` (HW05 trừ `runs/`) | 7.468.279 | `B7F031E2A42B27576FDE9EA9C055539C741D7BD5D15E8D506AAF26F20A0F3BE9` |
  | `23120255_HW05_AI_Performance_097_part2.zip` (`HW05/runs/`) | 15.969.096 | `7E9E9AF0092D05BF86E96235DF73821CD293A8DB09532A6B5D2C5BB39F1FCD6B` |

- Tag `hw05-submitted` = `64aa000`. SV xác nhận sha256 trên Moodle khớp 2 file trên.
- Sau nộp: không sửa file trong `HW05/` (trừ file này); không đụng tag. Prompt log có thể còn đổi do hook (lượt sau nộp), không commit vào bài.

## 6. Giới hạn riêng HW05 (bổ sung mục 3 của `CLAUDE.md` gốc)

- AI không chạy lượt chính thức thay SV, không sinh hay sửa jtl/HTML report, không tự đặt tên file theo ngày chưa chạy.
- Task 2: AI chỉ sinh bản phân tích (đóng băng vào `HW05/appendix/ai-outputs/` trước khi SV review). Phần "đọc sai ở đâu" và "khả thi hay bịa" do SV viết.
- Bug và nội dung Issue do SV viết. Issue liên quan đã có: #275, #278, #279, #280, #281, #283.

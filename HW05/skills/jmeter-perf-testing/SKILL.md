---
name: jmeter-perf-testing
description: Kiểm thử hiệu năng backend REST bằng JMeter theo 10 bước có điểm dừng cho người review — khảo sát SUT → workflow → tham số scenario (smoke/load/stress/soak/spike) → sinh .jmx từ perf_plan.json + kiểm tra → smoke → SV review → chạy non-GUI kèm giám sát CPU/RAM theo PID → AI phân tích jtl (đối chiếu stats_truth) → AI đề xuất tối ưu (SV phân loại) → render bảng vào report. Output AI đóng băng trước khi sửa; tên plan {MSSV}_{Type}_{YYYYMMDD}. Dùng khi người dùng nói "performance test", "load/stress/spike/soak test", "JMeter", "jtl", "endurance threshold", "HW05", hoặc gọi /jmeter-perf-testing kèm thư mục bài và số bước.
---

# Kiểm thử hiệu năng bằng JMeter, từng bước

Mỗi lần gọi skill **chỉ làm một bước rồi dừng** để người dùng review và commit. Đề chấm việc dẫn AI qua từng bước, và phần review cần diff giữa bản AI sinh và bản SV sửa.

- Cú pháp gọi: `/jmeter-perf-testing <hw-dir> <bước 0–9>`, ví dụ `HW05 3`.
- Thiếu số bước thì xem commit `<HW> perf k/9` gần nhất rồi hỏi lại.

Đường dẫn trong `<hw-dir>`:

| Thành phần | Đường dẫn |
|---|---|
| Kế hoạch | `perf_plan.json` |
| CSV | `data/` |
| Test plan | `testplans/<MSSV>_<Type>_<YYYYMMDD>.jmx` |
| Lượt chạy | `runs/<plan>_<ts>/` (jtl, `html/`, `monitor.csv`, `RUN.md`) |
| Khảo sát (bước 0) | `notes/sut_recon.md` |
| Nhật ký smoke + thử âm (bước 4) | `notes/smoke_log.md` |
| Phân tích | `analysis/` |
| Report (bước 9) | `<MSSV>_<HW>_Report.md`, có cặp marker cho từng key |
| Đóng băng | `appendix/ai-outputs/step<k>/` |

## Luật (vi phạm thì dừng, báo người dùng)

1. **Đọc mã SUT thật trước khi viết request.**
   - Mỗi request có `source` dạng file:dòng; check_plan từ chối request thiếu trường này.
   - Không bịa endpoint, trường, mã lỗi hay nhãn.
   - Expected suy ra từ SRS. Chỗ SRS im lặng thì ghi vào `assumptions`.
   - Hành vi lệch SRS (vd khoá sau 2 lần sai) ghi là quan sát, không tự kết luận là bug.
2. **Đóng băng output AI** bằng `freeze.py` sau các bước 1, 2, 7, 8, trước khi SV sửa. Không bao giờ sửa file đã đóng băng.
3. **Bước của SV thì dừng hẳn** (5 review; phần phân loại ở 7 và 8).
   - Không gợi ý lỗi, edge case, assertion hay tham số còn thiếu trong lúc SV tự tìm.
   - Khi SV hỏi "vì sao AI bỏ sót": trung thực, tách *đã nghĩ tới nhưng không đưa vào* với *không nghĩ tới*.
4. **Tên plan** `{MSSV}_{Type}_{YYYYMMDD}`, Type ∈ Smoke/Load/Stress/Soak/Spike. `YYYYMMDD` là **ngày chạy chính thức**: `gen_jmx.py --date` bắt buộc, không tự lấy ngày hôm nay.
   - Chạy lại vào ngày khác thì sinh lại plan với ngày mới.
   - Không đổi tên file sau khi đã chạy.
5. **Không sửa jtl, HTML report hay `RUN.md`.** Lượt chính thức do SV chạy và SV quyết định.
   - Lượt hỏng do hạ tầng (máy treo, backend không lên) thì ghi lại và chạy lại; không dùng làm số liệu.
6. **Bug, AI Critique và đề xuất Continuous Performance Testing do SV viết.** AI chỉ gom dữ kiện (mã lỗi, số lượng, mốc thời gian, dòng jtl).
7. Quy định của khoá học và repo (CLAUDE.md, skill khoá học) thắng skill này.

## Các bước – mỗi bước một commit `<HW> perf k/9: …`

### 0 – Khảo sát (AI)

- Đọc README/SRS (oracle) và mã backend. Ghi lại:
  - cách chạy, port, base URL;
  - loại CSDL (WAL? index?), kết nối, middleware, rate limit;
  - endpoint ứng viên: method, path, auth, body và response mẫu;
  - cơ chế khoá tài khoản (ngưỡng, thời gian, nơi lưu, cách reset);
  - dữ liệu seed và cách reset;
  - môi trường máy: hostname, CPU/RAM, Java, JMeter.
- Ghi vào `<hw-dir>/notes/sut_recon.md` kèm file:dòng → commit → dừng.

### 1 – Workflow (AI đề xuất → đóng băng → SV duyệt)

- Viết `perf_plan.json`: `meta`, `workflow[]`, `data[]`, `setup[]`, `assertions`, `lockout_flow`, `assumptions`. Schema: `references/schema.md`.
- Workflow phủ đủ các nhóm endpoint mà đề yêu cầu. Mỗi request phải có `source`, assertion, và extractor nếu cần token.
- Login có lockout:
  - CSV chính chỉ chứa credential đúng;
  - một luồng nhỏ riêng cố ý nhập sai, dùng tập user riêng (`scope: "lockout"`), assert thông báo khoá;
  - user đăng ký lại ở setUp vì restart backend làm mất dữ liệu.
- `gen_csv.py` → `check_plan.py --no-jmx` (chưa có .jmx/scenario nên không báo lỗi/cảnh báo về chúng, kể cả thiếu khoá `scenarios`/`listeners`/`thresholds`) → `freeze.py --step 1 --out <hw-dir>/appendix/ai-outputs <hw-dir>/perf_plan.json <hw-dir>/data/*.csv` (đóng băng plan **và** mọi CSV vừa sinh) → commit → **dừng cho SV duyệt**.

### 2 – Tham số scenario (AI đề xuất → đóng băng)

- Điền `scenarios.{smoke,load,stress,soak,spike}`, `listeners`, `thresholds`. Mỗi scenario có `rationale`: λ, W = RT + think, N theo Little's Law, dựa trên số đo smoke nếu đã có.
  - Lần đầu (smoke chạy ở bước 4, sau bước 2): RT trong W là **giả định**, ghi rõ trong `rationale` và `assumptions`. Sau smoke, nếu RT thật lệch nhiều thì SV quyết định có cập nhật (ghi `review_log`); AI không tự sửa bản đóng băng.
- Báo cụ thể think time, ramp-up và số thread của từng scenario.
- Listener của 3 plan chính không trùng loại. Soak không gắn listener.
- Stress dạng bậc thang và spike dựng bằng nhiều Thread Group lõi (`delay_s`, `duration_s`), không cần plugin. Xem `references/jmeter-practices.md`.
- `freeze.py --step 2 --out <hw-dir>/appendix/ai-outputs <hw-dir>/perf_plan.json` (chỉ plan) → commit → dừng.

### 3 – Sinh + kiểm (AI)

- `gen_jmx.py --date <YYYYMMDD>` sinh `.jmx`.
- `check_plan.py` phải 0 lỗi (phạm vi rút gọn, vd chỉ smoke + load: thêm `--scenarios smoke,load` để không cảnh báo thiếu stress/spike). Các mục được kiểm:
  - sampler nào cũng có assertion;
  - CSV tồn tại;
  - tên đúng mẫu;
  - listener 3 plan chính khác nhau;
  - có luồng lockout với user tách riêng;
  - Thread Group có `scheduler=true` thì `duration` > 0 (JMeter 5.6.3 báo "Invalid duration 0" và bỏ qua TG đó).
- **Bài học (HW05, review SV):**
  - `delay_s` của Thread Group chạy theo `loops` (không có `duration_s`) chỉ có hiệu lực khi bật scheduler. `gen_jmx.py` tự bật scheduler và ghi duration trần 3600 s.
  - Sau khi sinh, kiểm XML: `ThreadGroup.delay` đúng giá trị, và jtl smoke cho thấy TG bắt đầu đúng lúc.
- Không sửa `.jmx` bằng tay. Muốn đổi gì thì sửa `perf_plan.json` rồi sinh lại. Commit → dừng.

### 4 – Smoke (AI chạy được)

- `run_scenario.ps1 -Jmx …Smoke….jmx -OutDir <hw-dir>/runs`, với 1–2 VU, khoảng 30 giây.
- Kiểm assertion, token, dữ liệu CSV và đơn được tạo. `jtl_stats.py` lấy RT nền cho bước 2.
- Kiểm **thời điểm** từng Thread Group trong jtl (vd luồng lockout bắt đầu sau `delay_s`). Thiếu hẳn mẫu của một TG thì đọc `jmeter.log`, tìm `ERROR`.
- **Thử âm** cho assertion tìm trong mảng JSON (JSONPath lọc như `$[?(@.id == ${orderId})]`, hoặc chuỗi con):
  - chép `.jmx` smoke vào thư mục chưa track, đổi biến thành giá trị cố ý sai (vd `${orderId}999`), chạy smoke;
    - giữ cấu trúc `<tmp>/testplans/<plan>.jmx` + `<tmp>/data/`: CSV Data Set trỏ đường dẫn tương đối `../data/…`, chép riêng `.jmx` sẽ thiếu CSV;
    - chạy `run_scenario.ps1 … -OutDir <tmp>/runs -StopBackend`: backend ghi `backend.*.log` vào thư mục run và giữ handle, không dừng thì không xoá được `<tmp>`;
  - assertion **phải Fail** ở mọi mẫu, ghi kết quả và trích jtl vào `notes/smoke_log.md`, rồi xoá thư mục tạm (kiểm `git ls-files <tmp>` rỗng trước);
  - nếu vẫn Pass thì dừng, báo lại; không tự đổi cách assert.
  - Ở JMeter 5.6.3, path lọc trả mảng rỗng tính là Fail.
- **Bài học (HW05, Stress mở rộng): `failureMessage` trong jtl rỗng dù mẫu Fail.**
  - Nguyên nhân không phải saveservice: `assertion_results_failure_message` mặc định đã bật.
  - Cột này lấy từ `SampleResult.getFirstAssertionFailureMessage()`, là thông báo **khác null** đầu tiên theo thứ tự assertion, kể cả chuỗi `""`.
  - `JSONPathAssertion` đặt `""` ngay cả khi Pass, nên Duration Assertion đứng sau nó Fail thì jtl vẫn ghi rỗng.
  - `gen_jmx.py` nay xếp assertion theo thứ tự: Ignore Status → Response/Duration → JSON. Còn hạn chế: nếu có ≥ 2 JSON assertion, cái sau Fail vẫn bị che.
  - Thử âm khi đổi harness: đặt Duration = 1 ms trong bản sao smoke → mọi mẫu Fail phải có `failureMessage` "The operation lasted too long…".
  - Lượt cũ (jmx sinh trước bản vá): mẫu Fail có mã 2xx, `failureMessage` rỗng và `elapsed` > `fail_duration_ms` thì suy ra là Duration Assertion Fail. Ghi rõ đây là suy luận từ jtl.
  - **Không sinh lại `.jmx` đã chạy chính thức** chỉ vì sửa thứ tự assertion: sha256 trong `RUN.md` sẽ không còn khớp.
- Lỗi do plan (không phải do SUT) thì sửa `perf_plan.json`, sinh lại, ghi `review_log`.
- Báo kết quả → dừng.

### 5 – SV review và sửa (SV)

- SV đọc `perf_plan.json` và `.jmx` (mở bằng GUI JMeter), so với bản đóng băng step1/step2 rồi sửa.
- Mỗi lần sửa một commit `<HW> perf 5/9x – sửa: …` và một dòng `review_log`.
- AI không gợi ý gì (luật 3). Sau khi SV commit xong phần của mình, AI chỉ sinh lại `.jmx` và chạy `check_plan.py`.

### 6 – Chạy (SV chạy lượt chính thức)

- Thứ tự: smoke → load → stress → soak → spike.
- Lượt chính thức chạy `run_scenario.ps1 -Official` (RUN.md ghi "Lượt chính thức: CÓ"); smoke/lượt thử không có `-Official` và được export-ignore (`runs/*_Smoke_*`, lượt thử thêm từng dòng vào `.gitattributes`).
- Mỗi lượt nằm trong `runs/<plan>_<yyyyMMddTHHmmss>/`; script tự làm:
  - restart backend;
  - lấy mẫu mỗi 1 s theo PID backend + PID JMeter (CPU% cả máy, WorkingSet, PrivateBytes, RAM trống) → `monitor.csv`;
    - chu kỳ thực tế ≈ 1,26 s/mẫu vì thời gian đọc counter cộng thêm vào 1 s chờ (E2E lần 3, F3: Load 136 s → 108 mẫu). Khi đọc hay ghi report, tính theo cột thời gian của từng mẫu, không lấy số mẫu × 1 s;
  - `java -jar ApacheJMeter.jar -n -t -l -e -o`;
  - ghi `RUN.md`.
- **Điều kiện RAM trước Stress/Spike:** RAM trống ≥ 4000 MB (đóng trình duyệt và ứng dụng nền). `run_scenario.ps1` tự dừng nếu thiếu (`-MinFreeMB`, bỏ qua bằng `-IgnoreRam`), ghi kết quả vào dòng "Điều kiện RAM" của `RUN.md`. Sau lượt: xem cột `avail_mb` trong `monitor.csv`.
- **Console khi quay (bài học HW05):**
  - `run_scenario.ps1` in output JMeter ngay trong lúc chạy, có dòng `summary` mỗi 30 s. Xem cột `Active:` để biết đủ thread chưa.
  - Cách làm: java ghi ra `jmeter.console.txt` (UTF-8 qua `-Dstdout.encoding`), script đọc phần mới của file mỗi 1 s.
  - **Không** dùng pipe/Tee-Object: gây treo handle và ghi UTF-16 (`76abedc`).
  - Các dòng `WARN StatusConsoleListener` và `sun.misc.Unsafe` là cảnh báo bình thường của JMeter 5.6.3 trên Java 25.
  - Soak không được script kiểm RAM; kiểm tay trước khi chạy.
  - Gọi `run_scenario.ps1` từ Git Bash: dòng tiếng Việt của script (vd `Xong: … dòng jtl`) có thể in lỗi mã hoá (E2E lần 3, F4); RUN.md, jtl không bị ảnh hưởng. Muốn console đúng thì chạy trong PowerShell hoặc đặt UTF-8 trước khi gọi (`chcp.com 65001`, hoặc `[Console]::OutputEncoding = [Text.Encoding]::UTF8`). Quay video dùng PowerShell.
- **Scenario bổ sung (bài học HW05, Stress mở rộng):**
  - Lượt mở rộng không thay lượt chính thì thêm khoá riêng (vd `stress_ext`) có `"type": "Stress"` và `listeners.stress_ext`, rồi ghi `review_log` và assumption.
  - Sinh riêng bằng `gen_jmx.py --scenario stress_ext --date <ngày chạy>`.
  - gen_jmx chặn nếu hai scenario cùng Type và ngày (file sẽ ghi đè nhau). check_plan chỉ cảnh báo khi trùng listener với scenario chuẩn.
  - Chi tiết: `references/schema.md`.
- **Lượt chạy qua nửa đêm:** ngày trong tên plan khác ngày bắt đầu JMeter thì giữ nguyên tên (không đổi tên sau khi chạy), ghi lệch ngày vào report và Audit. Plan chưa chạy thì sinh lại với ngày mới.
- GUI chỉ dùng để chụp hoặc quay ở tải nhỏ (H2 = a), mở cùng khung hình với Task Manager.
- **Bằng chứng report view** (3 loại listener khác nhau): listener trong `.jmx` không ghi file. Sau lượt chính thức, mở `.jmx` bằng GUI JMeter → chọn listener của scenario (Aggregate / Summary / View Results Tree chỉ lỗi / Response Time Graph) → ô *Write results to file / Read from file* bấm **Browse…** chọn `runs/<plan>_<ts>/<plan>.jtl` → chờ nạp xong → chụp, lưu `evidence/<scenario>/`. Không sửa jtl khi mở.
- Khi stress hoặc spike làm khoá tài khoản: reset (restart backend) giữa các lượt và ghi các bước vào `RUN.md`.
- Nộp jtl đầy đủ. Kiểm dung lượng (Moodle ≤ 20 MB mỗi file) trước khi commit.

### 7 – AI phân tích (AI → đóng băng → SV tìm chỗ đọc sai)

- AI đọc jtl, `html/statistics.json` và `monitor.csv`, rồi viết phân tích và đề xuất ngưỡng vào `analysis/ai_analysis_<scenario>.md` (H3 = b: được xem cả jtl lẫn stats_truth).
- `jtl_stats.py <jtl> --json stats_truth.json --md stats_truth.md --compare html/statistics.json` cho ra số liệu chuẩn, kèm phần trăm lệch với HTML report.
- Tài nguyên: thêm `--monitor monitor.csv` để có mục "Tài nguyên theo role" (backend / jmeter tách riêng: CPU% máy TB/max, WorkingSet, PrivateBytes, RAM trống min). `monitor.csv` trộn hai role nên không đọc số gộp. Không truyền cờ này thì output như cũ.
- **Stress bậc thang:** phân tích theo cửa sổ thời gian của từng bậc (vd 6 cửa sổ 120 s: 0–120, 120–240, …, 600–720 s tính từ lúc Thread Group chính bắt đầu), không đọc số gộp cả lượt và không tách theo từng Thread Group. Lệnh: thêm `--window-s 120 --windows 6` vào `jtl_stats.py`.
- **Bài học (HW05, Stress chính thức):** jtl > 20000 mẫu thì p50–p99 của HTML report lệch (JMeter chỉ tính percentile trên 20000 mẫu cuối, `jmeter.reportgenerator.statistic_window`). Số đúng lấy từ `stats_truth`; `jtl_stats.py` tự ghi chú khi gặp trường hợp này. Từ nay `run_scenario.ps1` truyền `-Jjmeter.reportgenerator.statistic_window=-1` (dùng mọi mẫu). Lượt cũ thì sinh thêm `html_full/` từ jtl gốc (`java -jar ApacheJMeter.jar -g <jtl> -o html_full -Jjmeter.reportgenerator.statistic_window=-1`), giữ report gốc, rồi `--compare html_full/statistics.json` phải lệch 0%.
- **Lượt chạy qua nửa đêm:** ngày trong tên plan phải trùng ngày bắt đầu JMeter ghi trong `RUN.md`. Lượt chính thức nên bắt đầu trước 23:45.
- **Kiểm file:dòng trước khi đóng băng (bài học E2E lần 3, F2):** `check_refs.py <file.md> --sut-dir ../eshop-sut` kiểm mọi tham chiếu `file:dòng` trong output, hai mức:
  - **LỆCH**: file không có trong SUT, dòng ngoài file hoặc trống, hoặc đoạn `code` đứng ngay sau tham chiếu (`server.js:313`: `SELECT …`) có trong file nhưng không nằm trong khoảng dòng được trỏ;
  - **CẦN XEM**: đoạn `code` khác cùng dòng có trong file nhưng không đoạn nào nằm trong khoảng dòng (có thể báo nhầm khi đoạn đó nói về thứ khác; hồi quy HW05 07/08: 3/36 mục, đều báo nhầm).
  - `freeze.py --step 7|8` tự chạy kiểm này. LỆCH → dừng, **không đóng băng**, báo người dùng, sửa output rồi chạy lại. CẦN XEM → cũng dừng, báo từng mục; người dùng xác nhận đúng hết thì chạy lại kèm `--refs-reviewed` (ghi vào `INDEX.md`), không thì sửa output.
- `freeze.py --step 7 --out <hw-dir>/appendix/ai-outputs <hw-dir>/analysis/ai_analysis_<scenario>.md` → commit → **dừng**. SV tự đối chiếu và viết chỗ AI đọc sai kèm giá trị đúng từ jtl. AI không chỉ ra chỗ sai của chính mình.

### 8 – AI đề xuất tối ưu (AI → đóng băng → SV phân loại)

- AI đề xuất tối ưu (index, WAL, pool, cache…), mỗi đề xuất trỏ tới file:dòng trong SUT, vào `analysis/ai_optimizations.md`.
- Trước khi đóng băng, kiểm file:dòng như bước 7 (`freeze.py --step 8` tự chạy `check_refs.py`; LỆCH → dừng, không đóng băng). Ghi đoạn mã được trích trong backtick **ngay sau** `file:dòng` (vd `server.js:144`: `SELECT * FROM products WHERE name LIKE …`) để kiểm được nội dung.
- `freeze.py --step 8 --out <hw-dir>/appendix/ai-outputs <hw-dir>/analysis/ai_optimizations.md` → commit → **dừng**. SV phân loại khả thi hay bịa, kèm lý do.

### 9 – Render (AI)

- `render_md.py <report.md> <key> <file> [--section …] [--table]`: chèn bảng stats_truth, `RUN.md` và timeline vào report, chỉ thay phần giữa `<!-- BEGIN:key -->` và `<!-- END:key -->`.
  - Bảng số liệu theo label: `--table` (lấy bảng đầu tiên của `stats_truth.md`). Chèn cả file sẽ kéo theo các mục `## Timeline`/`## Đối chiếu` và lệch cấp tiêu đề của report.
  - Chèn cả `RUN.md`: render_md bỏ BOM và hạ cấp tiêu đề của phần chèn xuống dưới tiêu đề đứng trước marker (`# RUN – …` dưới `## …` → `### RUN – …`). Giữ nguyên cấp: `--keep-headings`.
  - Timeline: `--section "## Timeline theo phút"`; tài nguyên: ``--section "## Tài nguyên theo role (`monitor.csv`)"`` (cần `--monitor` ở bước 7).
- render_md **không tự thêm marker**: trước khi render, thêm vào report một cặp marker cho mỗi key. Quy ước key `<scenario>_run` (RUN.md), `<scenario>_stats` (`--table`), `<scenario>_timeline`, `<scenario>_monitor`; stress bậc thang thêm `<scenario>_windows` (`--section "## Theo cửa sổ …"`). Ví dụ:

  ```markdown
  ### Load – số liệu
  <!-- BEGIN:load_stats -->
  <!-- END:load_stats -->
  ```

- Không viết phần nhận xét, Critique hay bug. Commit → dừng.

## Chế độ demo – quay video skill hoặc chạy thử

Hai kiểu. Cả hai làm trong thư mục chưa track (`D=<hw-dir>_demo` hoặc `<hw-dir>/_demo`, thêm vào `.git/info/exclude`, không sửa `.gitignore`), **không commit** (luật "mỗi bước một commit" không áp dụng), không chạm `perf_plan.json`, `testplans/`, `runs/` chính thức. Xong thì xoá thư mục đó và gỡ dòng exclude, trừ khi lệnh giao yêu cầu giữ lại (vd để đối chiếu).

**Lệnh giao demo phải ghi rõ nhóm endpoint bằng tên** (vd "auth: register/login/users-me", "read: products/categories", "transactional: cart/checkout/orders"), kèm scenario và tham số tải. Lệnh chỉ ghi mã (vd `DEMO=a`) mà skill/bài không định nghĩa thì **dừng, hỏi lại**, không tự đoán.

### Kiểu A – nhanh (bước 3 → 4 → 7, plan ví dụ)

- Copy `assets/example_plan.json` (chỉ `GET /api/products?search=`) vào `$D/perf_plan.json`, chạy bước 3 → 4 → 7 với `--date` bất kỳ.

```bash
S=.claude/skills/jmeter-perf-testing/scripts; D=HW05_demo
mkdir -p $D && cp .claude/skills/jmeter-perf-testing/assets/example_plan.json $D/perf_plan.json
python $S/gen_csv.py $D/perf_plan.json && python $S/gen_jmx.py $D/perf_plan.json --date 20261123 && python $S/check_plan.py $D/perf_plan.json
powershell -ExecutionPolicy Bypass -File $S/run_scenario.ps1 -Jmx $D/testplans/23120255_Smoke_20261123.jmx -OutDir $D/runs -StopBackend
python $S/jtl_stats.py $D/runs/<run>/23120255_Smoke_20261123.jtl --md $D/runs/<run>/stats_truth.md --compare $D/runs/<run>/html/statistics.json --monitor $D/runs/<run>/monitor.csv
```

### Kiểu B – E2E đủ bước 0 → 9 (plan tự viết theo nhóm endpoint của lệnh)

- `<hw-dir>` = `$D`; mọi đường dẫn trong bảng đầu skill tính từ `$D` (vd `$D/notes/sut_recon.md`, `$D/appendix/ai-outputs/step1/`).
- `meta.hw` = tên thư mục demo (vd `HW05_demo`); report bước 9 là `$D/<MSSV>_<meta.hw>_Report.md` (vd `23120255_HW05_demo_Report.md`), AI tạo khung có marker.
- Bước của SV (5, phân loại ở 7–8): in "bỏ qua (demo)", không điền thay.
- Phạm vi rút gọn (vd chỉ smoke + load): `check_plan.py --scenarios smoke,load`; bước 6 AI chạy lượt nhỏ **không** `-Official`.
- Ghi mọi chỗ thiếu chỉ dẫn / lỗi script / phải đoán vào `$D/E2E_ISSUES.md` (bước, triệu chứng, file:dòng skill, cách vượt qua).
- Kiểm cuối: `git status --short <hw-dir>/` **chụp trước khi bắt đầu** rồi so lại sau khi xong, không đòi "sạch tuyệt đối": hook Stop tự sinh lại `appendix/A_prompt_log.md` sau mỗi lượt nên file này có thể đã ở trạng thái M từ trước.

## Lệnh

```bash
S=.claude/skills/jmeter-perf-testing/scripts
python $S/gen_csv.py HW05/perf_plan.json [--force]
python $S/gen_jmx.py HW05/perf_plan.json --date 20261125 [--scenario load]
python $S/check_plan.py HW05/perf_plan.json
powershell -ExecutionPolicy Bypass -File $S/run_scenario.ps1 -Jmx HW05/testplans/23120255_Load_20261125.jmx -OutDir HW05/runs [-NoRestart] [-Heap "-Xms2g -Xmx2g"]
python $S/jtl_stats.py HW05/runs/<run>/<plan>.jtl --json HW05/runs/<run>/stats_truth.json --md HW05/runs/<run>/stats_truth.md --compare HW05/runs/<run>/html/statistics.json
python $S/freeze.py --step 1 --out HW05/appendix/ai-outputs HW05/perf_plan.json --note "#n"
python $S/check_refs.py HW05/analysis/08_ai_optimizations.md --sut-dir ../eshop-sut
python $S/render_md.py HW05/23120255_HW05_Report.md load_stats HW05/runs/<run>/stats_truth.md
```

- Môi trường: JMeter 5.6.3 (`-JmeterHome`, mặc định `D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3`), Java 17 trở lên, Windows PowerShell 5.1.
- Backend được chạy từ `../eshop-sut/backend` (`-BackendDir`).

## Tài nguyên

- `scripts/gen_csv.py`: sinh CSV từ `data[].generator`, không ghi đè nếu không có `--force`.
- `scripts/gen_jmx.py`: sinh `.jmx` từ các phần tử lõi JMeter, gồm:
  - HTTP Defaults, Header Manager;
  - setUp Thread Group, CSV Data Set;
  - Once Only Controller, JSON Extractor;
  - Response/JSON/Duration Assertion;
  - timer;
  - Thread Group theo stage, Thread Group lockout;
  - listener (không ghi file; xem bằng chứng report view ở bước 6).
- `scripts/check_plan.py`: kiểm plan và `.jmx` (xem bước 3).
- `scripts/run_scenario.ps1`: restart backend, JMeter non-GUI, `monitor.csv` theo PID, `RUN.md` (heap, RAM trống lúc bắt đầu, `-Official`).
- `scripts/jtl_stats.py`: số liệu theo label (percentile tính như JMeter), timeline theo phút, lỗi hay gặp, đối chiếu `statistics.json`, tài nguyên theo role (`--monitor`).
- `scripts/freeze.py`: đóng băng output AI theo `step<k>/`, không ghi đè; file `.jmx` đổi đuôi thành `.jmx.txt`; bước 7, 8 tự kiểm file:dòng (`--sut-dir`, mặc định `../eshop-sut`).
- `scripts/check_refs.py`: kiểm tham chiếu `file:dòng` trong file .md với mã SUT (file tồn tại, dòng hợp lệ, nội dung trích nằm đúng khoảng dòng); thoát 1 nếu LỆCH, 2 nếu chỉ CẦN XEM.
- `scripts/render_md.py`: chèn nội dung giữa marker (`--section` lấy một mục, `--table` lấy bảng đầu tiên).
- `references/schema.md`: schema của `perf_plan.json`.
- `references/jmeter-practices.md`: thực hành JMeter mượn từ QAInsights/perf-skills (MIT, có nguồn và commit).
- `assets/example_plan.json`: ví dụ nhỏ chỉ có `GET /api/products?search=`.

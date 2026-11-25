# Đối chiếu dữ kiện cho `review_sv.md` (AI, Claude Code, 25/11/2026)

AI chỉ đối chiếu dữ kiện từng ý của SV. File này không sửa `review_sv.md` và không thêm ý hay câu chữ mới.

- Phiên bản đối chiếu: repo `91051ae`, các `.jmx` ngày tạm `20261125`, smoke lượt 2 `runs/23120255_Smoke_20261125_20261125T002744/`, SUT `de0f48f`.
- Verdict: **Đúng**, **Sai** hoặc **Chưa đủ dữ kiện**.

## Ý 1 – Luồng Lockout: `delay_s` 30 s trong tài liệu khác với `.jmx`

**Verdict: Đúng.**

- Tài liệu ghi 30 s:
  - `design/02_scenarios.md:30`: "bắt đầu sau 30 s (`delay_s`)";
  - `design/02_scenarios.md:39` (mục 3, Smoke): "xong khoảng 45 s sau `delay_s` 30 s";
  - `perf_plan.json:395`: `"delay_s": 30` trong `lockout_flow`; `perf_plan.json:620` (A6): "bắt đầu sau 30 s (delay_s)".
- Thread Group `Lockout – user riêng, cố ý sai` trong 4 `.jmx` (Smoke, Load, Stress, Spike) giống hệt nhau:

  ```xml
  <stringProp name="ThreadGroup.num_threads">1</stringProp><stringProp name="ThreadGroup.ramp_time">1</stringProp><boolProp name="ThreadGroup.scheduler">false</boolProp><stringProp name="ThreadGroup.duration"></stringProp><stringProp name="ThreadGroup.delay"></stringProp>
  ```

  - Soak không có Thread Group này (`"lockout": false`). Hai dòng `scheduler=false` trong Soak là hai setUp Thread Group.
- Không có phần tử nào tạo trễ 30 s:
  - Timer trong `.jmx` chỉ có 4 `UniformRandomTimer` của luồng chính và 4 `ConstantTimer` "Think 500 ms".
  - Không có Flow Control Action (`TestAction`), If/While Controller hay Runtime Controller.
- Nguyên nhân trong harness:
  - `gen_jmx.py:200`: `scheduler = dur is not None`.
  - `gen_jmx.py:207`: `ThreadGroup.delay` chỉ được ghi khi `scheduler` bật.
  - `gen_jmx.py:246-247` bỏ `duration_s` khi plan không khai báo. `lockout_flow` chỉ có `loops: 20`, nên `delay_s` bị bỏ qua.
- Bằng chứng chạy thật trong jtl smoke lượt 2:
  - Mẫu setUp cuối cùng ở ts `1795541284269` (dòng 421).
  - `L1_POST_login_sai_1` đầu tiên ở ts `1795541284860` (dòng 422), tức khoảng 0,6 s sau setUp, bằng timer 500 ms.
  - `01_POST_login` đầu tiên ở ts `1795541286955` (dòng 427).
  - `L4` cuối cùng ở ts `1795541325392` (dòng 533). Toàn luồng lockout dài khoảng 40,5 s, bắt đầu ngay khi Thread Group chính bắt đầu.

## Ý 2 – Số dòng `users.csv`: thiết kế ghi 200, thực tế 400

**Verdict: Đúng.**

| Nguồn | Số dòng | Bằng chứng |
|---|---|---|
| `design/01_workflow_design.md:36` | 200 | "200 (tạm, ≥ VU đỉnh – bước 2 chốt)" |
| Bản đóng băng step1 `appendix/ai-outputs/step1/perf_plan.json:21` | 200 | `"count": 200` |
| Bản đóng băng step1 `appendix/ai-outputs/step1/users.csv` | 200 | 200 email `@eshop.test` |
| `perf_plan.json:33` | 400 | `"count": 400`; A6 `perf_plan.json:620`: "users.csv = 400 dòng ≥ VU đỉnh 300" |
| Bản đóng băng step2, step3 `users.csv` | 400 | 400 email |
| `.jmx` (cả 5 plan) | 400 | `testname="setUp 1 – đăng ký user chính (400 dòng)"` |
| `data/users.csv` | 400 | 400 email `@eshop.test`, cộng dòng header |
| `design/04_smoke_log.md:10` | 400 + 20 | "setUp: đăng ký 400 + 20 user, 0 lỗi" |

- Số dòng được nâng lên 400 ở bước 2. `01_workflow_design.md` vẫn ghi 200 và tự đánh dấu là "tạm".

## Ý 3 – RAM trống cho 300 VU

**Verdict:**

- Các số SV trích: **Đúng**.
- Kết luận "nguy cơ cao swap hoặc tràn RAM, làm sai RT": **Chưa đủ dữ kiện**. Chưa có lượt nào chạy với 300 thread, nên chưa có số đo RAM ở mức tải đó.

Bằng chứng:

- `design/02_scenarios.md:9`: "Lúc chạy thử E2E chỉ còn khoảng 4,8 GB trống."
- `design/02_scenarios.md:11`: "Trần đề xuất là **300 thread** (A12)."
- `perf_plan.json:626` (A12): "Trần 300 thread vì JMeter và backend chung máy (RAM trống ~4,8 GB lúc thử E2E, heap JMeter 1 GB)".
- `RUN.md:17`: heap `-Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m`.
- `RUN.md:18`: `| RAM trống lúc bắt đầu / tổng | 2729 MB / 16017 MB |`.
  - 2729 MB ≈ 2,67 GiB, khớp mức "~2,66 GB" SV ghi.
- `monitor.csv`, trích nguyên:

  ```
  time_iso,elapsed_s,role,pid,cpu_pct_machine,working_set_mb,private_mb,avail_mb
  2026-11-25T00:27:48.0177596+07:00,0,backend,12496,,54.1,67.1,2653
  2026-11-25T00:27:48.0177596+07:00,0,jmeter,9932,,76.4,1154,2653
  ...
  2026-11-25T00:29:05.0226366+07:00,77,jmeter,9932,15.94,234.7,1223.9,2583
  ```

  - JMeter: private memory 1154 → 1223,9 MB; working set 76 → 235 MB.
  - Node: private memory 67 MB.
  - RAM trống (`avail_mb`): 2653 → 2583 MB.
- Ghi chú về số liệu:
  - `RUN.md` đo RAM trống trước khi khởi động JMeter, được 2729 MB.
  - Mẫu `monitor.csv` đầu tiên đo sau khi JMeter đã chạy, được 2653 MB.

## Ý 4 – Assertion `"id":${orderId},` ở `04_GET_my_orders`

**Verdict:**

- Mô tả assertion: **Đúng**.
- Cơ chế "khớp chuỗi thô phụ thuộc vị trí trường và định dạng": **Đúng**.
- Hai tình huống Fail giả SV nêu (`id` ở cuối object, serializer thêm khoảng trắng): **không xảy ra với SUT `de0f48f`**, vì các lý do dưới đây.

Bằng chứng:

- Assertion trong `.jmx` (Smoke, các plan khác giống hệt), trích nguyên:

  ```xml
  testname="Đơn vừa tạo có trong lịch sử" enabled="true"><collectionProp name="Asserion.test_strings"><stringProp name="1868867853">"id":${orderId},</stringProp></collectionProp><stringProp name="Assertion.custom_message"></stringProp><stringProp name="Assertion.test_field">Assertion.response_data</stringProp><boolProp name="Assertion.assume_success">false</boolProp><intProp name="Assertion.test_type">16</intProp></ResponseAssertion>
  ```

  - `test_type` 16 là Substring.
- Jtl smoke lưu ở dạng CSV nên không có response body. Không có response thật để trích; dữ kiện dưới đây lấy từ mã SUT.
  - `../eshop-sut/backend/server.js:311-319`: `SELECT * FROM orders WHERE user_id = ? ORDER BY id DESC`, rồi `res.json(orders)`.
  - Thứ tự trường theo thứ tự cột: `../eshop-sut/backend/database.js:74-81` là `id, user_id, total_amount, status, shipping_address, created_at`.
  - Như vậy `id` luôn là trường đầu tiên, theo sau là `,"user_id"`.
  - `../eshop-sut/backend/*.js` không có `json spaces`. `res.json` của Express dùng `JSON.stringify` mặc định nên không có khoảng trắng.
- Smoke lượt 2: `04_GET_my_orders` 11 mẫu, 0 lỗi (`design/04_smoke_log.md:37`).

## Ý 5 – Các điểm còn mở

**Verdict: Đúng.** Các mục SV nêu đều đã có trong plan.

- Soak tạm, 150 VU × 900 s, `think_scale` 0,25:
  - `.jmx` Soak: `num_threads 150`, `ramp_time 60`, `scheduler true`, `duration 900`, `delay 0`.
  - `perf_plan.json:627` (**A13**): "Tham số soak là tạm; chỉnh theo kết quả stress chính thức (70–80% mức ổn định) – thay đổi đó ghi review_log."
  - `design/02_scenarios.md:26,61`.
- Ngưỡng:
  - `perf_plan.json:625` (**A11**): "Ngưỡng p95 ≤ 500 ms, lỗi ≤ 1%, hỏng > 2000 ms: giả định thông dụng cho API web nội bộ, không có trong SRS (A9)."
  - `perf_plan.json:623` (**A9**): "SRS không có yêu cầu phi chức năng (hiệu năng); mọi ngưỡng sẽ là giả định SV chốt."
- Bậc thang Stress:
  - `perf_plan.json:480-523`: 6 group, mỗi group 50 thread, ramp 30 s, delay `0/120/240/360/480/600`, duration `720/600/480/360/240/120`.
  - `.jmx` Stress khớp: 6 Thread Group `scheduler true`, duration/delay theo đúng các cặp `720/0`, `600/120`, `480/240`, `360/360`, `240/480`, `120/600`.
  - Tổng delay + duration của mỗi group đều bằng 720 s.
- Ghi chú về phần "gom theo time-bucket" khi phân tích:
  - Nội dung này **không có** trong `assumptions` hay `design/*.md`. Từ khoá `bucket` và `cửa sổ thời gian` không có. `timeline` chỉ xuất hiện ở phần Load (`design/02_scenarios.md:46`, `perf_plan.json:478`), không nói về Stress.
  - Đây là ý mới của SV, không phải mục đã có trong A11 hay A13.

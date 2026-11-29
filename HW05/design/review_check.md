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

---

# Lần 2 – đối chiếu `review_sv.md` bản mới (AI, Claude Code, 29/11/2026)

- Phiên bản đối chiếu: repo `9feaab7`, `.jmx` ngày tạm `20261125` (chưa sinh lại sau review).
- Smoke lượt 1 và lượt 2 như ở Lần 1. Chưa có lượt Spike nào (không có `runs/*Spike*`).
- Verdict: **Đúng**, **Sai** (kèm giá trị đúng và file:dòng) hoặc **Chưa đủ dữ kiện**.

## 1. Bảng giả định của SV so với `perf_plan.json` → `assumptions`

- Tiêu đề bảng của SV ghi `A1 – A14` và bảng có 14 dòng. `perf_plan.json:615-628` cũng có đúng 14 mã A1–A14.

### Đánh số lại so với bản đóng băng step1

`appendix/ai-outputs/step1/perf_plan.json:235-243` chỉ có A1–A9.

- A1–A5 và A9: giữ nguyên văn.
- A6, A7, A8: **cùng số nhưng nội dung đổi** ở bước 2. Bản step1, trích nguyên văn:
  - A6: "A6 – Số user chính (200) và số vòng lockout (20) là giá trị tạm; bước 2 chốt theo số VU đỉnh (users.csv ≥ VU đỉnh)."
  - A7: "A7 – Think time trong workflow là giá trị tạm (uniform 1–3 s, checkout 2–5 s); bước 2 chốt cùng tham số scenario."
  - A8: "A8 – Chưa có Duration Assertion: ngưỡng thời gian phản hồi thuộc thresholds của bước 2."
  - Bản bước 2 (`perf_plan.json:620-622`) ghi tiền tố "(bước 2)" và thay toàn bộ nội dung.
- A10–A14: thêm mới ở bước 2.

### Từng mã (cột "Nội dung giả định" của SV so với `perf_plan.json`)

| Mã | `perf_plan.json` (trích nguyên văn) | Verdict |
|---|---|---|
| A1 | `:615` "A1 – Login chạy MỖI vòng lặp (once_per_vu = false) để nhóm auth-heavy chịu tải đúng nghĩa; JWT không hết hạn (server.js:51) nên login một lần/VU cũng chạy được nhưng sẽ gần như bỏ trống nhóm auth." | Đúng. `server.js:51` là dòng `jwt.sign(...)`, không có `expiresIn` |
| A2 | `:616` "A2 – Body checkout mô phỏng web: {items, total_amount, coupon_id: null} (Checkout.jsx:45-48); web không gửi shipping_address nên plan cũng không gửi. Backend bỏ qua items/coupon_id và lưu total_amount do client gửi (server.js:299-303)." | Đúng (xem mục 6) |
| A3 | `:617` "A3 – Assertion my-orders dùng chuỗi \"id\":<orderId>, thay vì $[0].id = orderId, vì nhiều VU có thể dùng chung user (CSV share all + recycle) và chèn đơn xen giữa checkout và my-orders." | Đúng |
| A4 | `:618` "A4 – Luồng lockout theo SRS FR-02 (README.md:40-42): 3 lần sai liên tiếp → khoá. Lần sai 1–2 kỳ vọng 401 như code (server.js:63); SRS không nói mã/thông báo khi khoá – chuỗi 'khóa' lấy từ thông báo trong code (server.js:43) là giả định; lần sai thứ 3 chỉ assert không có token vì SRS không nói phản hồi của chính lần đó." | Đúng (xem mục 6). Cột lý do của SV ghi "đã bật `ignore_status: true` cho `L3`, `L4` ở commit `b8c96ad`": đúng, xem `perf_plan.json:372,380` |
| A5 | `:619` "A5 – Mật khẩu user test thoả quy tắc mật khẩu mạnh SRS FR-01 (README.md:33) dù backend không kiểm (server.js:20-30); email dạng perf{i}@eshop.test / lock{i}@eshop.test, duy nhất (users.email không UNIQUE – database.js:52-63)." | Nội dung SV chép đúng plan, nhưng **2 số dòng trong chính plan sai** (lỗi gốc từ AI ở bước 1). Xem bảng ngay dưới |
| A6 | `:620` "A6 – (bước 2) users.csv = 400 dòng ≥ VU đỉnh 300; lockout 20 user / 20 vòng / 1 thread, bắt đầu sau 30 s (delay_s) để luồng chính đã chạy." | Đúng; SV bỏ tiền tố "(bước 2)" |
| A7 | `:621` "A7 – (bước 2) Think time cơ sở giữ như bước 1 (uniform 1–3 s; checkout 2–5 s; my-orders 1–2 s ≈ 9 s/vòng); stress/soak nhân 0,25, spike 0,5 (think_scale)." | Đúng. A7 không nhắc số issue nào (xem mục 6) |
| A8 | `:622` "A8 – (bước 2) Duration Assertion 2000 ms cho 4 request workflow = ngưỡng 'hỏng' (sample bị tính lỗi); SLA đánh giá riêng bằng p95 ≤ 500 ms trong thresholds, không gắn assertion để error% không trộn chậm với sai." | Đúng |
| A9 | `:623` "A9 – SRS không có yêu cầu phi chức năng (hiệu năng); mọi ngưỡng sẽ là giả định SV chốt." | Đúng. SRS `README.md` không có mục yêu cầu phi chức năng về hiệu năng |
| A10 | `:624` "A10 – 50 VU đồng thời là 'tải bình thường' giả định cho demo cục bộ; SRS và đề không cho số người dùng mục tiêu." | Đúng. Cột lý do của SV ghi "ramp 60 s, giữ 10 phút / duration_s = 660": khớp `perf_plan.json:470-473` |
| A11 | `:625` "A11 – Ngưỡng p95 ≤ 500 ms, lỗi ≤ 1%, hỏng > 2000 ms: giả định thông dụng cho API web nội bộ, không có trong SRS (A9)." | Đúng |
| A12 | `:626` "A12 – Trần 300 thread vì JMeter và backend chung máy (RAM trống ~4,8 GB lúc thử E2E, heap JMeter 1 GB); req/s tăng bằng think_scale thay vì thêm thread." | Đúng |
| A13 | `:627` "A13 – Tham số soak là tạm; chỉnh theo kết quả stress chính thức (70–80% mức ổn định) – thay đổi đó ghi review_log." | Đúng. Lưu ý: `duration_s` 900 (`perf_plan.json:536`) **đã gồm** ramp 60 s |
| A14 | `:628` "A14 – Bảng orders lớn dần trong lượt (stress ước ≈ 50 nghìn đơn) làm my-orders trả mảng dài dần (~100+ đơn/user) – RT tăng theo thời gian là đặc điểm dữ liệu, cần tách khi đọc kết quả." | Nội dung đúng. Cột lý do của SV có 1 số dòng **Sai**, xem bảng ngay dưới |

Các số dòng Sai:

| Chỗ | Ghi | Giá trị đúng |
|---|---|---|
| A5, mật khẩu mạnh FR-01 (plan và bảng SV) | `README.md:33` | `README.md:34`. Dòng 33 là "Email phải có định dạng hợp lệ … và là duy nhất" |
| A5, bảng `users` (plan và bảng SV) | `database.js:52-63` | `database.js:50-61`; cột `email TEXT` ở `:53`, không có UNIQUE |
| A14, cột lý do của SV | `database.js:76-83` | Bảng `orders` ở `database.js:74-81`; `user_id INTEGER` ở `:76`. `backend/*.js` không có `CREATE INDEX` nào (0 kết quả) |
| A5, cột lý do của SV | "`db.get` lấy dòng đầu tiên ở `server.js:35`" | Đúng: `server.js:35` `db.get("SELECT * FROM users WHERE email = ?", ...)` |

## 2. `think_scale` và tham số các kịch bản

**Verdict: Đúng.** Thông tin ở mục "Đánh giá bổ sung 1" và A7/A10 của SV khớp plan và `.jmx`.

### `think_scale` từ `perf_plan.json` và timer thật trong `.jmx`

| Kịch bản | `think_scale` | Timer của 4 sampler workflow trong `.jmx` |
|---|---|---|
| Smoke | 1.0 (`:463`) | 1000–3000 / 1000–3000 / 2000–5000 / 1000–2000 ms |
| Load | 1.0 (`:477`) | 1000–3000 / 1000–3000 / 2000–5000 / 1000–2000 ms |
| Stress | 0.25 (`:526`) | 250–750 / 250–750 / 500–1250 / 250–500 ms, lặp lại ở 6 Thread Group |
| Soak | 0.25 (`:540`) | 250–750 / 250–750 / 500–1250 / 250–500 ms |
| Spike | 0.5 (`:561`) | 500–1500 / 500–1500 / 1000–2500 / 500–1000 ms, ở cả 2 Thread Group |

- Cả 4 timer workflow đều là `UniformRandomTimer` (`ConstantTimer.delay` là mức min, `RandomTimer.range` là max − min).
- Timer của luồng lockout là `ConstantTimer` "Think 500 ms" ở mọi plan, **không** nhân `think_scale` (theo `references/schema.md`).

### Tham số Thread Group (`perf_plan.json` = `.jmx`)

| Kịch bản | Group | VU | Ramp (s) | Delay (s) | Duration (s) | `perf_plan.json` |
|---|---|---|---|---|---|---|
| Smoke | smoke | 2 | 2 | 0 | 60 | `:452-463` |
| Load | tải bình thường | 50 | 60 | 0 | 660 (giữ 600 s sau ramp) | `:466-477` |
| Spike | nền | 50 | 30 | 0 | 600 | `:545-551` |
| Spike | đột biến | 250 | 5 | 180 | 120 (đỉnh 300 VU từ khoảng t = 185 s đến 300 s) | `:552-558` |

Trích `.jmx`, mọi group đều có `scheduler` = `true`:

- Smoke: `num_threads 2 · ramp_time 2 · duration 60 · delay 0`.
- Load: `50 · 60 · 660 · 0`.
- Spike: `50 · 30 · 600 · 0` và `250 · 5 · 120 · 180`.

## 3. Ý 5 – assertion thật của 01–04 và giá trị mặc định của extractor

- Bảng của SV, dòng #5, nói về luồng Lockout và không nhắc assertion 01–04 hay extractor. Cột "Sửa theo review" có câu "bổ sung sửa JSONPostProcessor/assertion mục 5 nếu chốt". Trong `review_sv.md` bản này **không có mục 5 nào về extractor**, nên không có ý của SV để đối chiếu → **Chưa đủ dữ kiện**.
- Dữ kiện thật trong `.jmx` Smoke (các plan khác sinh từ cùng plan), theo thứ tự xuất hiện:

| Sampler | Phần tử con (thứ tự) |
|---|---|
| `01_POST_login` | JSONPostProcessor "Lấy token ← $.token" (`referenceNames` token, `jsonPathExprs` $.token, **`defaultValues` NOT_FOUND**) → Response Assertion "Code = 200" (`test_type` 8, `assume_success` false) → JSONPathAssertion "Có token JWT" (`JSON_PATH` $.token, `JSONVALIDATION` false, nghĩa là chỉ kiểm path tồn tại) → Duration Assertion 2000 |
| `02_GET_products` | "Code = 200" → JSONPathAssertion "Danh sách sản phẩm không rỗng" (`$[0].id`, `JSONVALIDATION` false) → Duration 2000 |
| `03_POST_checkout` | JSONPostProcessor "Lấy orderId ← $.orderId" (**`defaultValues` NOT_FOUND**) → "Code = 200" → JSONPathAssertion `$.message` = `Checkout successful` (`JSONVALIDATION` true) → JSONPathAssertion "Có orderId" (`$.orderId`, `JSONVALIDATION` false) → Duration 2000 |
| `04_GET_my_orders` | "Code = 200" → Response Assertion "Đơn vừa tạo có trong lịch sử" (Substring, `test_type` 16, `"id":${orderId},`, `assume_success` false) → Duration 2000 |

- Nguồn trong plan: `perf_plan.json:187-193` (token, `"default": "NOT_FOUND"`), `:226-232` (orderId, `"default": "NOT_FOUND"`), `:276-344` (assertion).

## 4. Ý 6 – thời lượng Smoke và Spike thật

### Smoke

**Verdict: Sai.** Bảng của SV, dòng #5, ghi "thời lượng kịch bản Smoke (`30 s` / chạy thực tế `31,5 s`)".

- Cấu hình: Thread Group Smoke `duration` **60 s** (`perf_plan.json:459`; `.jmx` `ThreadGroup.duration` 60).
- Thực tế ở smoke lượt 2:
  - jtl từ ts `1795541279906` (setUp đầu, dòng 2) đến `1795541343136 + 9` (dòng 550), dài **khoảng 63,2 s**.
  - Phần Thread Group chính chạy từ sau setUp (khoảng ts `1795541284.3`) đến hết, dài **khoảng 58,9 s**.
  - `jmeter.console.txt:15`: "summary =    549 in 00:01:04".
- Mốc "00:00:31" chỉ là dòng tổng kết giữa chừng (`jmeter.console.txt:11`: "summary =    490 in 00:00:31"), không phải thời lượng lượt chạy.
- Luồng lockout riêng dài khoảng 40,5 s (Lần 1, ý 1).

### Spike

**Verdict: Chưa đủ dữ kiện.** Chưa chạy lượt nào.

- Cấu hình: nền 600 s; đột biến bắt đầu ở 180 s, ramp 5 s, giữ đến 300 s (`perf_plan.json:545-558`, `.jmx` khớp).
- Bảng của SV không ghi thời lượng Spike. SV chỉ ghi "Spike 300 VU" ở ý 3: khớp 50 + 250.

## 5. `ignore_status`: thứ tự assertion sau `b8c96ad` và % lỗi smoke lượt 1

**Verdict:**

- Số liệu lượt 1: **Đúng**.
- Câu "cần kiểm tra thứ tự" của SV: đã có dữ kiện, xem dưới.

Bằng chứng:

- `design/04_smoke_log.md:9`: "Kết quả: 549 mẫu, lỗi 14,57% (80 mẫu)". 80 / 549 = 14,57%, khớp SV.
- Thứ tự trong `.jmx` (Smoke, sinh sau `b8c96ad`):

| Sampler | Assertion 1 | Assertion 2 |
|---|---|---|
| L1, L2 | "Code = 401" (`assume_success` **true**, `test_type` 8) | "Không cấp token khi sai mật khẩu" (`test_type` 20 = Substring + NOT, `assume_success` false) |
| L3 | "Không cấp token khi sai mật khẩu" (`assume_success` **true**, `test_type` 20) | – |
| L4 | "Đang khoá: mật khẩu đúng cũng không được cấp token" (`assume_success` **true**, `test_type` 20) | "Có thông báo khoá" (`khóa`, `test_type` 16, `assume_success` false) |

- Assertion có `assume_success` = true luôn đứng **đầu** danh sách con của sampler, theo cơ chế sắp thứ tự của `gen_jmx.py` (`design/04_smoke_log.md:30`).
- L1/L2 bật cờ này vì là assertion `code` với mã 401 (tự bật, `references/schema.md:78`); L3/L4 bật vì plan khai `ignore_status: true` (`perf_plan.json:372,380`).
- Mọi assertion của 4 sampler workflow (01–04) đều có `assume_success` = false.

## 6. A7 và số issue; số dòng SUT trong A2/A4

### A7 và số issue

**Verdict: Chưa đủ dữ kiện để đối chiếu.**

- A7, cả trong plan lẫn bảng của SV, chỉ nói về think time và **không nhắc số issue nào**. `review_sv.md` bản này không có `#275` hay `#280`.
- Nội dung hai issue (`gh issue view`, repo `tkob-team/eshop-sut`, chỉ đọc):
  - **#275** [OPEN]: "[HW04][FR-02] Thời gian khóa tài khoản là 180 giây thay vì 30 giây".
  - **#280** [OPEN]: "[HW04][FR-02] Bộ đếm đăng nhập sai tăng 2/lần (khóa ngay ở lần sai thứ 2)".
- Trong thư mục HW05, #280 được nhắc ở `design/04_smoke_log.md:42` ("trùng nội dung issue #280").

### Số dòng SUT trong A2 và A4

**Verdict: Đúng.**

| Tham chiếu | Nội dung thật |
|---|---|
| A2 `Checkout.jsx:45-48` | `:45` `axios.post('http://localhost:3000/api/checkout', {` · `:46` `items: cart,` · `:47` `total_amount: finalAmount,` · `:48` `coupon_id: couponResult?.coupon_id \|\| null`. Không có `shipping_address` |
| A2 `server.js:299-303` | `:299` `const { total_amount, shipping_address } = req.body;` · `:302-303` `INSERT INTO orders (user_id, total_amount, status, shipping_address)`. `items`/`coupon_id` không được đọc |
| A4 `README.md:40-42` | FR-02: `:41` "tăng bộ đếm lên **đúng 1 đơn vị**", `:42` "sai từ **3 lần trở lên** … khóa **30 giây**" |
| A4 `server.js:63` | `res.status(401).json({ error: "Invalid email or password" });` |
| A4 `server.js:43` | `.json({ error: "Tài khoản đã bị khóa. Vui lòng thử lại sau." });` (status 403 ở `:42`) |

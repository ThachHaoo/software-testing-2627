# 04 – Nhật ký smoke (bước 4 skill `jmeter-perf-testing`)

Smoke: `testplans/23120255_Smoke_20261125.jmx` (ngày tạm), 2 VU × 60 s và luồng lockout 1 thread × 20 vòng. Chạy bằng `run_scenario.ps1`, không có `-Official`.

Mỗi lỗi được ghi ở đây **trước** khi sửa. Mỗi lần sửa là một commit `HW05 T1-4: sửa smoke – …`. File trong `appendix/ai-outputs/` không bị sửa.

## Lượt 1 – `runs/23120255_Smoke_20261125_20261125T002509/`

- Kết quả: 549 mẫu, lỗi 14,57% (80 mẫu). `jtl_stats` lệch `statistics.json` 0,00%.
- setUp: đăng ký 400 + 20 user, 0 lỗi.
- Luồng chính (login → products → checkout → my-orders): 12–13 mẫu mỗi label, 0 lỗi. Token, orderId và assertion "đơn có trong my-orders" đều qua.
- Luồng lockout: L1–L4 đều 20/20 bị tính lỗi.

### S1 – Mẫu lockout bị tính lỗi dù phản hồi đúng kỳ vọng

- **Triệu chứng:**
  - L1 và L2 trả 401, khớp assertion `code = 401`.
  - L3 và L4 trả 403.
  - Cả 80 mẫu có `success=false` nhưng `failureMessage` rỗng, nghĩa là không assertion nào fail.
- **Nguyên nhân:**
  - JMeter mặc định coi mọi phản hồi 4xx/5xx là sample lỗi, trước khi chạy assertion.
  - Muốn assertion quyết định kết quả cho phản hồi 4xx mong đợi, Response Assertion phải bật *Ignore Status* (`Assertion.assume_success`).
  - `gen_jmx.py` luôn ghi `Assertion.assume_success = false` (`.claude/skills/jmeter-perf-testing/scripts/gen_jmx.py:124`).
  - Schema không có cách khai báo "phản hồi 4xx là đúng" (`references/schema.md`, mục assertions).
  - Plan khai L3/L4 chỉ bằng `not_contains`, không có assertion nào cho phép 403 (`perf_plan.json`, `assertions.lock_wrong_3` và `lock_correct_after`).
- **Loại lỗi:** harness (gen_jmx/schema) cộng plan. Không phải lỗi SUT.
- **Ghi nhận thêm (chưa kết luận):** L3, tức lần sai thứ 3, đã nhận 403 "khoá", nghĩa là tài khoản bị khoá từ lần sai thứ 2 (`server.js:54-57`). Chỉ là dữ kiện; assertion L3 theo SRS chỉ yêu cầu "không cấp token".
- **Cách sửa:**
  1. Thêm trường `ignore_status` cho assertion `code`/`contains`/`not_contains`/`equals_body`. `code` với mã không phải 2xx/3xx tự bật trường này.
  2. `gen_jmx.py` đưa assertion có `ignore_status` lên đầu danh sách, vì JMeter đặt lại `success = true` khi chạy assertion đó; nếu nó chạy sau thì sẽ che lỗi của assertion đứng trước.
  3. Trong plan, L3/L4 đặt `ignore_status: true` ở `not_contains`.
  4. Ghi một dòng `review_log` (by AI, step 4).

## Lượt 2 – `runs/23120255_Smoke_20261125_20261125T002744/` (sau S1, commit `b8c96ad`)

- Kết quả: 549 mẫu, **0 lỗi (0,00%)**, 8,68 req/s. `jtl_stats` lệch `statistics.json` 0,00%.
- Luồng chính: login 13, products 13, checkout 12, my-orders 11 mẫu, 0 lỗi.
  - p95 theo ms: login 11, products 5, checkout 20, my-orders 5.
  - Đơn tạo được, và `orderId` có trong `my-orders`.
- Lockout: L1 401 ×20, L2 401 ×20, L3 403 ×20, L4 403 ×20, mọi assertion qua.
  - Mã phản hồi giống lượt 1, nên `ignore_status` không đổi phản hồi; chỉ để assertion quyết định kết quả.
  - L3 nhận 403 ở lần sai thứ 3, nghĩa là bị khoá từ lần sai thứ 2. Dữ kiện, chưa kết luận; trùng nội dung issue #280.
- Tài nguyên: RAM trống lúc bắt đầu chỉ còn 2.729 / 16.017 MB (`RUN.md`). JMeter dùng khoảng 1,2 GB private (heap 1 GB). Đây là rủi ro cho stress 300 thread.
- **Smoke sạch, dừng trước bước 5 (SV review).**

## Lượt 3 – `runs/23120255_Smoke_20261125_20261129T165726/` (sau review SV, commit `4bca95c`)

- Kết quả: 471 mẫu, 0 lỗi. Không có mẫu L1–L4 nào: luồng lockout **không chạy**.
- Luồng chính chạy đủ, assertion JSONPath mới của `04_GET_my_orders` qua hết.

### S2 – Lockout Thread Group không khởi động: "Invalid duration 0"

- **Triệu chứng:** `jmeter.log:109-111`, trích nguyên:

  ```
  ERROR o.a.j.u.JMeterUtils: Error occurred starting thread group :Lockout – user riêng, cố ý sai, error message:Invalid duration 0 set in Thread Group:Lockout – user riêng, cố ý sai,
  org.apache.jorphan.util.JMeterStopTestException: Invalid duration 0 set in Thread Group:Lockout – user riêng, cố ý sai
  ```

- **Nguyên nhân:**
  - Commit `968200b` (việc 1 theo lệnh) bật `scheduler=true` và để `ThreadGroup.duration` rỗng cho Thread Group chạy theo loops.
  - JMeter 5.6.3 không chấp nhận cấu hình này: khi bật scheduler, duration phải > 0.
  - Giả định của AI trong comment `gen_jmx.py` ("duration rỗng → JMeter coi 0 = không giới hạn") **sai**.
- **Loại lỗi:** harness (`gen_jmx.py`). Không phải lỗi SUT.
- **Cách sửa:**
  - Khi có `delay_s > 0` mà không có `duration_s`, `gen_jmx.py` ghi `ThreadGroup.duration` = 3600 s, đóng vai trần an toàn.
  - Loops vẫn quyết định lúc dừng: lockout có 20 vòng, xong trong khoảng 45 s.
  - `check_plan.py` bổ sung kiểm "scheduler=true thì duration > 0".
  - Kiểm chứng: chạy trên các `.jmx` cũ thì báo 4 lỗi; sau khi sinh lại thì 0 lỗi.

## Lượt 4 – `runs/23120255_Smoke_20261125_20261129T170033/` (sau S2, commit `96eed11`)

- Kết quả: 551 mẫu, **0 lỗi (0,00%)**, 7,33 req/s. `jtl_stats` lệch `statistics.json` 0,00%.
- Luồng chính: login 14, products 13, checkout 12, my-orders 12 mẫu, 0 lỗi. Assertion JSONPath `$[?(@.id == ${orderId})]` qua hết.
- Lockout: L1 401 ×20, L2 401 ×20, L3 403 ×20, L4 403 ×20, mọi assertion qua.
- **Thời điểm L1 (`delay_s` 30 nay có hiệu lực):**
  - Mẫu setUp cuối cùng kết thúc ở ts `1795946457172`. Đây là lúc các Thread Group chính bắt đầu.
  - Mẫu luồng chính đầu tiên (`01_POST_login`) ở ts `1795946458869`, tức t ≈ 1,7 s (timer think 1–3 s).
  - **L1 đầu tiên ở ts `1795946487834`, tức t ≈ 30,7 s** (delay 30 s cộng timer 500 ms), khoảng 29,0 s sau mẫu luồng chính đầu tiên.
  - L4 cuối cùng ở ts `1795946528374`.
  - Lượt 2 (trước sửa) để so sánh: L1 bắt đầu khoảng 0,6 s sau setUp.
  - Trích jtl, dòng L1 đầu tiên:

    ```
    1795946487834,10,L1_POST_login_sai_1,401,Unauthorized,"Lockout – user riêng, cố ý sai 2-1",text,true,,314,231,1,3,http://localhost:3000/api/login,10,0,5
    ```

- Smoke sạch.

## Thử âm – assertion `04_GET_my_orders` (JSONPath) phải Fail khi `orderId` sai

- **Cách làm:**
  - Bản sao `testplans/23120255_Smoke_20261125.jmx` được đặt trong thư mục tạm `HW05/_neg/` (có trong `.git/info/exclude`, không commit, đã xoá sau khi chạy).
  - Trong bản sao, thay đúng 1 chỗ: `$[?(@.id == ${orderId})]` → `$[?(@.id == ${orderId}999)]`.
  - Chạy bằng `run_scenario.ps1` (restart backend, không có `-Official`). Plan chính thức không bị sửa.
- **Kết quả: assertion FAIL đúng kỳ vọng.**
  - 549 mẫu, lỗi 2,19% (12 mẫu).
  - Cả 12 mẫu lỗi đều là `04_GET_my_orders`; 12/12 mẫu my-orders Fail, 0 Pass.
  - Mọi label khác 0 lỗi.
- Trích jtl (2 mẫu my-orders đầu tiên):

  ```
  1795946583369,14,04_GET_my_orders,200,OK,Smoke – smoke (2 VU) 1-1,text,false,"JSONPath '$[?(@.id == 1999)]' is indefinite and the extracted Value is an empty Array. Please use an assertion value, to be sure to get a correct result. Expected value was ''",392,325,2,2,http://localhost:3000/api/orders/my-orders,14,0,0
  1795946586673,12,04_GET_my_orders,200,OK,Smoke – smoke (2 VU) 1-2,text,false,"JSONPath '$[?(@.id == 2999)]' is indefinite and the extracted Value is an empty Array. Please use an assertion value, to be sure to get a correct result. Expected value was ''",392,325,2,2,http://localhost:3000/api/orders/my-orders,12,0,0
  ```

- **Ghi nhận:**
  - JMeter 5.6.3 coi path lọc (indefinite) trả về mảng rỗng là Fail, kể cả khi không khai `EXPECTED_VALUE`. Vì vậy assertion không Pass giả khi đơn không có trong lịch sử.
  - Ở lượt 4, khi `orderId` đúng, assertion Pass 12/12.

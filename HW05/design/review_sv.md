# C – review thiết kế, tham số, JMX và log smoke của SV (bước 5)

## Danh sách của SV (nguyên văn)

Soi thiết kế, tham số, `.jmx` và log smoke:

1. Lệch cấu hình `delay_s` của luồng Lockout giữa tài liệu thiết kế tham số và cả 4 file `.jmx` có bật Lockout:
   - Trong `02_scenarios.md` (mục 2 và mục 3 Smoke), tài liệu ghi rõ luồng Lockout bắt đầu sau 30 s (`delay_s = 30`).
   - Thực tế trong XML của cả 4 file `.jmx` (`Smoke`, `Load`, `Stress`, `Spike`), Thread Group `Lockout – user riêng, cố ý sai` đang để `<boolProp name="ThreadGroup.scheduler">false</boolProp>` và `<stringProp name="ThreadGroup.delay"></stringProp>` (chạy ngay lập tức tại t = 0 song song với luồng chính, thay vì trễ 30 s như mô tả).

2. Lệch số dòng `users.csv` giữa thiết kế (`design/01_workflow_design.md`) và thực tế trong `.jmx` / smoke log:
   - `design/01_workflow_design.md` (mục 3) ghi `users.csv` có `200 (tạm, ≥ VU đỉnh – bước 2 chốt)`.
   - Trong các file `.jmx` (`setUp 1 – đăng ký user chính (400 dòng)`) và nhật ký smoke (`04_smoke_log.md`: `setUp: đăng ký 400 + 20 user`), thực tế đã nâng lên 400 dòng nhưng tài liệu thiết kế làm việc chưa cập nhật đồng bộ.

3. Rủi ro thiếu RAM trống thực tế cho kịch bản Stress 300 VU và Spike 300 VU:
   - `02_scenarios.md` tính trần 300 thread dựa trên trạng thái máy còn khoảng 4,8 GB RAM trống.
   - Tuy nhiên, log chạy Smoke thực tế (`04_smoke_log.md`, lượt 2) ghi nhận RAM trống lúc bắt đầu chỉ còn 2.729 / 16.017 MB (~2,66 GB), trong đó riêng JMeter (heap 1 GB) đã chiếm ~1,2 GB private memory. Nếu chạy đồng thời JMeter + Node backend ở mức 300 thread trên cùng máy khi RAM trống thấp như vậy sẽ có rủi ro thiếu hụt bộ nhớ, cần kiểm chứng bằng `monitor.csv` khi chạy Stress.

4. Khớp chuỗi `"id":${orderId},` ở `04_GET_my_orders` phụ thuộc chặt vào định dạng JSON không khoảng trắng và vị trí trường:
   - Assertion `Đơn vừa tạo có trong lịch sử` kiểm tra chuỗi con `"id":${orderId},` (có dấu phẩy ngay sau `orderId`, không có khoảng trắng sau dấu hai chấm).
   - Dù smoke hiện tại đang Pass, cách kiểm tra chuỗi thô này dễ vỡ (brittle) nếu sau này SUT thay đổi cấu trúc truy vấn khiến `id` không nằm đầu object hoặc serializer thêm khoảng trắng (`"id": 123`).

5. Ghi chú phân tích bậc thang Stress trong XML:
   - Các bậc 1–6 được cấu hình bằng 6 Thread Group độc lập, mỗi nhóm 50 VU với `delay` cộng dồn `0 / 120 / 240 / 360 / 480 / 600` s và `duration` giảm dần `720 / 600 / 480 / 360 / 240 / 120` s để cộng gộp thành 50 → 300 VU kết thúc cùng lúc ở giây 720. Cần lưu ý khi phân tích log phải gom theo cửa sổ thời gian (time-bucket 120 s) chứ không đọc tách rời từng Thread Group.

---

## Bảng tổng hợp các điểm phát hiện, nguyên nhân AI sai và phương án sửa

| # | Điểm phát hiện & Bằng chứng thực tế | Nguồn phát hiện | Vì sao AI sai / bỏ sót *(Prompt / Model / Endpoint)* | Sửa thế nào *(giá trị cụ thể)* |
|---|---|---|---|---|
| **1** | **Lệch `delay_s = 30` của luồng Lockout trong 4 file `.jmx`**<br>Tài liệu (`02_scenarios.md`, `perf_plan.json:395`) ghi trễ `30 s`, nhưng 4 `.jmx` đều để `scheduler = false`, `delay = ""`, không có Timer/TestAction trễ; trong `.jtl` smoke lượt 2, `L1` chạy sau `setUp` ~0,6 s. | **SV phát hiện** hiện tượng lệch giữa tài liệu và `.jmx`; **Claude Code** tìm ra nguyên nhân gốc trong `gen_jmx.py` khi đối chiếu (`review_check.md`). | **Giới hạn của model (logic sinh code harness):** Trong `gen_jmx.py` (dòng 200, 207, 246–247), AI viết điều kiện `scheduler = dur is not None` và chỉ ghi `ThreadGroup.delay` khi `scheduler = true`. Vì `lockout_flow` chạy theo `loops = 20` và không khai báo `duration_s`, `delay_s = 30` bị bỏ qua âm thầm. | **Giữ giá trị `30 s`** và sửa trực tiếp tại **`gen_jmx.py`** (không đổi `perf_plan.json`): cho phép bật `ThreadGroup.scheduler = true` khi `delay_s > 0` (đặt `ThreadGroup.delay = 30`, để trống `ThreadGroup.duration`), sau đó sinh lại 4 file `.jmx` (`Smoke`, `Load`, `Stress`, `Spike`). |
| **2** | **Lệch số dòng `users.csv` (200 vs 400 dòng)**<br>`design/01_workflow_design.md:36` và bản đóng băng `step1` ghi `200`, trong khi từ bước 2 trở đi (`perf_plan.json:33`, `data/users.csv`, 5 `.jmx`) đều dùng `400` dòng. | **SV tự phát hiện** khi đối chiếu `design/01_workflow_design.md` với `.jmx` và smoke log. | **Chất lượng prompt / quy trình cập nhật tài liệu:** Ở bước 2, AI chủ động tăng số dòng lên `400` (`≥ 300` VU đỉnh) và ghi nhận trong báo cáo bước 2, nhưng không cập nhật đồng bộ lại tài liệu làm việc `design/01_workflow_design.md`. | Giữ nguyên bản đóng băng ở `appendix/ai-outputs/step1/`; sửa dòng `users.csv` trong tài liệu làm việc **`design/01_workflow_design.md` (mục 3)** từ `200 (tạm, ≥ VU đỉnh – bước 2 chốt)` thành **`400 dòng (đã chốt ở bước 2, ≥ 300 VU đỉnh)`**. |
| **3** | **Rủi ro thiếu RAM trống khi chạy tải đỉnh 300 VU trên cùng máy**<br>`02_scenarios.md:9` ước tính trần 300 thread dựa trên mốc 4,8 GB RAM trống lúc thử E2E, nhưng thực tế trước smoke lượt 2 chỉ còn `2.729 / 16.017 MB` (`RUN.md:18`) và `avail_mb` giảm từ `2653 → 2583 MB` (`monitor.csv`). | **Claude Code** nêu trong báo cáo smoke (`04_smoke_log.md`) + phiên thảo luận; **SV** tổng hợp thành rủi ro cần kiểm chứng. | **Giới hạn của model (thiếu kiểm tra ngữ cảnh môi trường động):** AI chốt trần `300 thread` (A12) theo số đo RAM tĩnh lúc khảo sát ban đầu mà không ràng buộc kiểm tra ngưỡng RAM khả dụng thực tế trước khi chạy kịch bản tải cao. | **Giữ nguyên trần `300 thread`** ở `Stress` và `Spike` (chưa hạ vì chưa có dữ liệu đo ở 300 VU); bổ sung điều kiện bắt buộc vào **`RUN.md`**: đóng trình duyệt và ứng dụng nền để đảm bảo **`avail_mb ≥ 4.000 MB`** trước khi chạy `Stress`/`Spike`, và kiểm tra cột `avail_mb` trong `monitor.csv` sau khi chạy. |
| **4** | **Assertion chuỗi con `"id":${orderId},` ở `04_GET_my_orders` phụ thuộc định dạng JSON thô**<br>Dùng `ResponseAssertion` kiểu Substring (`test_type = 16`) khớp chuỗi `"id":${orderId},`. Trên SUT `de0f48f` hiện không Fail giả do `SELECT *` trả `id` ở cột đầu (`database.js:74-81`) và Express không đặt `json spaces`, nhưng cấu trúc này dễ vỡ nếu SUT thay đổi. | **SV tự phát hiện** khi rà soát XML của `ResponseAssertion` trong `.jmx`. | **Giới hạn của model (chọn giải pháp chuỗi thô thay vì JSONPath filter):** Các request `01–03` đã dùng `JSONPathAssertion` (`$.token`, `$[0].id`, `$.message`, `$.orderId`), riêng `04_GET_my_orders` AI chủ đích chuyển sang `ResponseAssertion` Substring `"id":${orderId},` để tránh ép phần tử đầu `$[0].id` khi nhiều VU dùng chung user (A3), nhưng chưa dùng biểu thức lọc JSONPath nên vô tình phụ thuộc định dạng chuỗi JSON thô. | **Đổi assertion** ở bước `04_GET_my_orders` trong `perf_plan.json` và `gen_jmx.py` từ `ResponseAssertion` (`"id":${orderId},`) sang **`JSONPathAssertion`** với biểu thức **`$[?(@.id == ${orderId})]`**. Kiểm chứng cách JMeter `JSONPathAssertion` xử lý mảng rỗng khi filter không khớp; bắt buộc chạy 1 test âm với sai `orderId` ở Smoke để xác nhận assertion Fail, tránh Pass giả. |
| **5** | **Luồng Lockout (`lockout_flow`) chỉ dùng 1 thread tuần tự cho 20 user và không kiểm tra mở khóa sau 180 s**<br>20 user trong `lockout_users.csv` chạy tuần tự trên `num_threads = 1` (`loops = 20`) mất ~40,5 s (`review_check.md`) và chỉ kiểm tra pha bị khóa (`401`/`403`), chưa có mẫu kiểm chứng mở khóa sau `180 s` (hành vi thực tế của SUT theo issue `#275`, trong khi SRS FR-02 ghi `30 s`). | **SV tự phát hiện** khi đối chiếu XML `Lockout` (`num_threads = 1`) với hành vi khóa `180 s` của SUT (`#275`). | **Đặc điểm endpoint & giới hạn thời gian kịch bản:** Thời gian khóa thực tế của SUT là `180 s` (`#275`) — dài gấp 3 lần thời lượng kịch bản Smoke (`duration = 60 s`; lượt 2 chạy thực tế `~58,9 s` luồng chính, `~63,2 s` tổng jtl, console ghi `549 in 00:01:04`) — nên AI chỉ thiết kế kiểm tra pha bị khóa mà chưa giải thích rõ phạm vi này trong tài liệu. | **Giữ nguyên cấu hình 4 request `L1–L4`** (`1` thread, `20` vòng) để không làm kéo dài các kịch bản; bổ sung 1 câu ghi chú vào **`design/02_scenarios.md` (mục 2)** giải thích rõ: *chỉ kiểm chứng hành vi chặn `403` khi đang bị khóa, không chờ `180 s` mở khóa (`#275`) vì vượt quá thời lượng kịch bản Smoke (`60 s`)*. |

---

## Ghi chú phân tích của SV (không phải lỗi của AI)

- **Gom dữ liệu theo cửa sổ thời gian (time-bucket 120 s) cho kịch bản Stress:** Trong `23120255_Stress_20261125.jmx`, AI chia tải bậc thang thành 6 Thread Group độc lập (mỗi nhóm `50 VU`, `delay` `0/120/240/360/480/600` s, `duration` `720/600/480/360/240/120` s) để khắc phục việc JMeter chuẩn chưa cài Plugins Manager. Cách dựng XML này khớp thiết kế, nhưng báo cáo tổng hợp mặc định của JMeter gộp chung cả 720 s nên sẽ làm phẳng số liệu. Khi chạy và phân tích Task 2, cần tách `.jtl` theo 6 cửa sổ `120 s` (`0–120 s`, `120–240 s`, ..., `600–720 s`) để xác định đúng bậc tải gây gãy ngưỡng SLA.

---

## Đánh giá bổ sung về các cơ chế AI đã thêm/sửa trước đó

1. **Tham số `think_scale` (Claude Code tự thêm ngoài lệnh):**
   - **Đánh giá: Ổn và hợp lý.** Dùng hệ số nhân `think_scale` theo đúng cấu hình báo cáo bước 2 (**Stress `×0,25` · Soak `×0,25` · Spike `×0,5`**; Smoke/Load `×1,0`) giúp co giãn đồng bộ toàn bộ 4 `UniformRandomTimer` giữa các bước trong workflow mà vẫn giữ nguyên phân phối ngẫu nhiên của thời gian suy nghĩ người dùng, tránh phải sửa tay rời rạc từng timer ở 5 file `.jmx`.
2. **Sửa lỗi S1 bằng `ignore_status` (`Assertion.assume_success = true`, commit `b8c96ad`):**
   - **Đánh giá: Ổn và đúng thứ tự thực thi.** Trong lượt Smoke 1 (`80/549` mẫu lỗi = `14,57%`), JMeter mặc định đánh lỗi mọi phản hồi HTTP `401`/`403` trước khi chạy assertion, khiến các mẫu của luồng Lockout bị tính lỗi oan. Đối chiếu trực tiếp trong `.jmx` sau commit `b8c96ad` cho thấy `gen_jmx.py` đã xếp các assertion bật `Assertion.assume_success = true` đứng **đầu** danh sách con của từng sampler (`L1–L4`), nhờ đó JMeter xóa cờ lỗi HTTP 4xx trước khi đánh giá các assertion kiểm tra body phản hồi phía sau.

---

## Chốt danh sách giả định (`A1 – A14`) trước khi chạy chính thức

| Mã | Nội dung giả định (theo `perf_plan.json`) | Quyết định | Lý do / Giá trị chốt cụ thể |
|---|---|---|---|
| **A1** | Login chạy MỖI vòng lặp (`once_per_vu = false`) để nhóm auth-heavy chịu tải đúng nghĩa; JWT không hết hạn (`server.js:51`) nên login một lần/VU cũng chạy được nhưng sẽ gần như bỏ trống nhóm auth. | **Chấp nhận** | Giữ `once_per_vu = false` cho `01_POST_login` để endpoint xác thực (`POST /api/login`) chịu tải thực tế tương đương các bước còn lại trong Workflow C. |
| **A2** | Body checkout mô phỏng web: `{items, total_amount, coupon_id: null}` (`Checkout.jsx:45-48`); web không gửi `shipping_address` nên plan cũng không gửi. Backend bỏ qua `items`/`coupon_id` và lưu `total_amount` do client gửi (`server.js:299-303`). | **Chấp nhận** | Khớp hành vi giao diện web (`Checkout.jsx:45-48`) và logic xử lý thực tế của endpoint `POST /api/checkout` (`server.js:299-303`). |
| **A3** | Assertion `my-orders` dùng chuỗi `"id":<orderId>,` thay vì `$[0].id = orderId`, vì nhiều VU có thể dùng chung user (`CSV share all + recycle`) và chèn đơn xen giữa `checkout` và `my-orders`. | **Chấp nhận kèm sửa** | Giữ nguyên logic tìm kiếm theo `orderId` trên toàn mảng đơn hàng (không ép phần tử đầu `$[0]`), nhưng đổi từ khớp chuỗi thô sang `JSONPathAssertion` `$[?(@.id == ${orderId})]` để tránh phụ thuộc định dạng JSON. |
| **A4** | Luồng lockout theo SRS FR-02 (`README.md:40-42`): 3 lần sai liên tiếp → khoá. Lần sai 1–2 kỳ vọng `401` như code (`server.js:63`); SRS không nói mã/thông báo khi khoá – chuỗi `'khóa'` lấy từ thông báo trong code (`server.js:43`) là giả định; lần sai thứ 3 chỉ assert không có `token` vì SRS không nói phản hồi của chính lần đó. | **Chấp nhận** | Giữ nguyên bộ 4 request `L1–L4` và các assertion tương ứng (đã bật `ignore_status: true` cho `L3`, `L4` ở commit `b8c96ad`), bổ sung ghi chú không chờ `180 s` mở khóa (`#275`) vào `design/02_scenarios.md`. |
| **A5** | Mật khẩu user test thoả quy tắc mật khẩu mạnh SRS FR-01 (`README.md:34`) dù backend không kiểm (`server.js:20-30`); email dạng `perf{i}@eshop.test` / `lock{i}@eshop.test`, duy nhất (`users.email` không UNIQUE – `database.js:50-61`, cột `email` ở `:53`). *(Lưu ý: `perf_plan.json:619` bản gốc ghi nhầm số dòng thành `README.md:33` và `database.js:52-63`)*. | **Chấp nhận** | Giữ mẫu `Perf@1234` / `Lock@1234` và đánh số chỉ mục `{i}` duy nhất để tránh trùng bản ghi khi login (`db.get` lấy dòng đầu tiên ở `server.js:35`). |
| **A6** | `users.csv = 400` dòng (`≥ VU đỉnh 300`); lockout `20` user / `20` vòng / `1` thread, bắt đầu sau `30 s` (`delay_s`) để luồng chính đã chạy. | **Chấp nhận kèm sửa** | Giữ `400` + `20` dòng và trễ `30 s`; sửa `gen_jmx.py` để xuất `ThreadGroup.scheduler = true` và `ThreadGroup.delay = 30` vào 4 file `.jmx`, đồng thời cập nhật `design/01_workflow_design.md`. |
| **A7** | Think time cơ sở giữ như bước 1 (`uniform 1–3 s`; `checkout 2–5 s`; `my-orders 1–2 s` ≈ `9 s/vòng`); `stress`/`soak` nhân `0,25`, `spike` nhân `0,5` (`think_scale`). | **Chấp nhận** | Giữ nguyên thời gian nghỉ cơ sở và bộ hệ số `think_scale` (`1,0` cho Smoke/Load; `0,25` cho Stress/Soak; `0,5` cho Spike). |
| **A8** | Duration Assertion `2000 ms` cho 4 request workflow = ngưỡng `'hỏng'` (sample bị tính lỗi); SLA đánh giá riêng bằng `p95 ≤ 500 ms` trong `thresholds`, không gắn assertion để `error%` không trộn chậm với sai. | **Chấp nhận** | Tách bạch hợp lý giữa lỗi timeout/hỏng (`> 2000 ms` tính vào `Error %`) và chỉ tiêu hiệu năng mục tiêu (`p95 ≤ 500 ms` đo qua báo cáo tổng hợp). |
| **A9** | SRS không có yêu cầu phi chức năng (hiệu năng); mọi ngưỡng sẽ là giả định SV chốt. | **Chấp nhận** | Xác nhận thực tế từ SRS (`README.md`), làm căn cứ cho bộ ngưỡng SLA tại A11. |
| **A10** | `50 VU` đồng thời là `'tải bình thường'` giả định cho demo cục bộ; SRS và đề không cho số người dùng mục tiêu. | **Chấp nhận** | Chốt `50 VU` (ramp `60 s`, giữ `10 phút` / `duration_s = 660`) làm mức tải chuẩn cho kịch bản `Load`. |
| **A11** | Ngưỡng `p95 ≤ 500 ms`, `lỗi ≤ 1%`, `hỏng > 2000 ms`: giả định thông dụng cho API web nội bộ, không có trong SRS (A9). | **Chấp nhận** | Chốt bộ ngưỡng `p95 ≤ 500 ms`, `Error % ≤ 1%`, `Duration Assertion = 2000 ms` làm tiêu chuẩn đánh giá đạt/hỏng cho cả 4 sampler chính. |
| **A12** | Trần `300 thread` vì JMeter và backend chung máy (RAM trống `~4,8 GB` lúc thử E2E, heap JMeter `1 GB`); `req/s` tăng bằng `think_scale` thay vì thêm thread. | **Chấp nhận có điều kiện** | Giữ trần `300 thread` ở `Stress` và `Spike`, kèm điều kiện đóng ứng dụng nền để đảm bảo `avail_mb ≥ 4.000 MB` trước khi chạy và kiểm chứng qua `monitor.csv`. |
| **A13** | Tham số `soak` là tạm; chỉnh theo kết quả `stress` chính thức (`70–80%` mức ổn định) – thay đổi đó ghi `review_log`. | **Đổi sau khi chạy Stress** | Giữ tổng thời lượng `duration_s = 900 s` (15 phút, gồm `ramp 60 s`, đáp ứng yêu cầu `10–15 phút` của đề); sau khi có kết quả `Stress` chính thức, cập nhật `threads` của `Soak` từ `150` về đúng **`70% – 80%` bậc tải ổn định cao nhất** (`p95 ≤ 500 ms` và `Error % ≤ 1%`) và ghi vào `review_log`. |
| **A14** | Bảng `orders` lớn dần trong lượt (`stress` ước `≈ 50 nghìn` đơn) làm `my-orders` trả mảng dài dần (`~100+` đơn/user) – RT tăng theo thời gian là đặc điểm dữ liệu, cần tách khi đọc kết quả. | **Chấp nhận** | Ghi nhận đặc điểm bảng `orders` không phân trang và `orders.user_id` không có index (`database.js:74-81`, cột `user_id` ở `:76`); khi phân tích Task 2 sẽ tách riêng yếu tố phình dữ liệu của `04_GET_my_orders` với nghẽn đồng thời. |

---

## Sửa theo review

| Commit | Mục |
|---|---|
| `b8c96ad` | (Bước 4 – S1) Thêm `ignore_status: true` (`Assertion.assume_success = true`) trong `gen_jmx.py` và `perf_plan.json` để các mẫu 401/403 của luồng Lockout được đánh giá đúng |
| `968200b` | Sửa `gen_jmx.py`: bật `ThreadGroup.scheduler = true` và đặt `ThreadGroup.delay = 30` cho luồng Lockout (ý 1) |
| `96eed11` | **(S2 – Nguồn phát hiện: Claude Code)** Để `ThreadGroup.duration` rỗng như đề xuất ở ý 1 khiến JMeter 5.6.3 báo `"Invalid duration 0"` và luồng Lockout không chạy ở smoke lượt 3. Claude Code đổi sang đặt `duration` trần `3600 s` (giữ `loops = 20` quyết định thời điểm dừng) và bổ sung kiểm tra vào `check_plan` |
| `70619a1` | Đổi assertion ở `04_GET_my_orders` từ Substring `"id":${orderId},` sang `JSONPathAssertion` `$[?(@.id == ${orderId})]` (ý 4) |
| `7cd6b72` | Chạy thử âm với sai `orderId` ở Smoke để xác nhận assertion Fail (`12/12` mẫu lỗi, tránh Pass giả) (ý 4) |
| `209702c` | Cập nhật số dòng `users.csv` thành `400 dòng` trong `design/01_workflow_design.md` (ý 2); bổ sung ghi chú phạm vi Lockout trong `design/02_scenarios.md` (ý 5); thêm điều kiện dọn RAM `≥ 4.000 MB` (ý 3) và quy tắc tách 6 cửa sổ `120 s` cho `Stress` trong `RUN.md` |
| `4bca95c`, `18d92ef` | Sinh lại toàn bộ 5 file `.jmx` và chạy smoke sạch lượt 4 (`L1` bắt đầu sau ~`30,7 s`, luồng Lockout hoạt động đúng trễ `30 s`) |
| `76aeb15` | Cập nhật Agent Skill với 2 bài học rút ra từ quá trình review và sửa lỗi (`S1`, `S2`) |
| `<sau Stress>` | Cập nhật `num_threads` của kịch bản `Soak` từ `150 VU (tạm)` sang `70–80%` mức tải ổn định cao nhất đo được từ lượt chạy `Stress` chính thức (theo A13) |
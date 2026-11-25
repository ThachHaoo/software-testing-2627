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
| **1** | **Lệch `delay_s = 30` của luồng Lockout trong 4 file `.jmx`**<br>Tài liệu (`02_scenarios.md`, `perf_plan.json:395`) ghi trễ `30 s`, nhưng 4 `.jmx` đều để `scheduler = false`, `delay = ""`, không có Timer/TestAction trễ; trong `.jtl` smoke lượt 2, `L1` chạy sau `setUp` ~0,6 s. | **SV phát hiện** hiện tượng lệch giữa tài liệu và `.jmx`; **Claude Code** tìm ra nguyên nhân gốc trong `gen_jmx.py` khi đối chiếu (`review_check.md`). | **Giới hạn của model (logic sinh code harness):** Trong `gen_jmx.py` (dòng 200, 207, 246–247), AI viết điều kiện `scheduler = dur is not None` và chỉ ghi `ThreadGroup.delay` khi `scheduler = true`. Vì `lockout_flow` chạy theo `loops = 20` và không khai báo `duration_s`, `delay_s = 30` bị bỏ qua âm thầm. | **Giữ giá trị `30 s`** và sửa trực tiếp tại **`gen_jmx.py`** (không cần đổi `perf_plan.json`): cho phép bật `ThreadGroup.scheduler = true` khi `delay_s > 0` (đặt `ThreadGroup.delay = 30`, để trống `ThreadGroup.duration`), sau đó sinh lại 4 file `.jmx` (`Smoke`, `Load`, `Stress`, `Spike`). |
| **2** | **Lệch số dòng `users.csv` (200 vs 400 dòng)**<br>`design/01_workflow_design.md:36` và bản đóng băng `step1` ghi `200`, trong khi từ bước 2 trở đi (`perf_plan.json:33`, `data/users.csv`, 5 `.jmx`) đều dùng `400` dòng. | **SV tự phát hiện** khi đối chiếu `design/01_workflow_design.md` với `.jmx` và smoke log. | **Chất lượng prompt / quy trình cập nhật tài liệu:** Ở bước 2, AI chủ động tăng số dòng lên `400` (`≥ 300` VU đỉnh) và ghi nhận trong báo cáo bước 2, nhưng không cập nhật đồng bộ lại tài liệu làm việc `design/01_workflow_design.md`. | Giữ nguyên bản đóng băng ở `appendix/ai-outputs/step1/`; sửa dòng `users.csv` trong tài liệu làm việc **`design/01_workflow_design.md` (mục 3)** từ `200 (tạm, ≥ VU đỉnh – bước 2 chốt)` thành **`400 dòng (đã chốt ở bước 2, ≥ 300 VU đỉnh)`**. |
| **3** | **Rủi ro thiếu RAM trống khi chạy tải đỉnh 300 VU trên cùng máy**<br>`02_scenarios.md:9` ước tính trần 300 thread dựa trên mốc 4,8 GB RAM trống lúc thử E2E, nhưng thực tế trước smoke lượt 2 chỉ còn `2.729 / 16.017 MB` (`RUN.md:18`) và `avail_mb` giảm từ `2653 → 2583 MB` (`monitor.csv`). | **Claude Code** nêu trong báo cáo smoke (`04_smoke_log.md`) + phiên thảo luận; **SV** tổng hợp thành rủi ro cần kiểm chứng. | **Giới hạn của model (thiếu kiểm tra ngữ cảnh môi trường động):** AI chốt trần `300 thread` (A12) theo số đo RAM tĩnh lúc khảo sát ban đầu mà không ràng buộc kiểm tra ngưỡng RAM khả dụng thực tế trước khi chạy kịch bản tải cao. | **Giữ nguyên trần `300 thread`** ở `Stress` và `Spike` (chưa hạ vì chưa có dữ liệu đo ở 300 VU); bổ sung điều kiện bắt buộc vào **`RUN.md`**: đóng trình duyệt và ứng dụng nền để đảm bảo **`avail_mb ≥ 4.000 MB`** trước khi chạy `Stress`/`Spike`, và kiểm tra cột `avail_mb` trong `monitor.csv` sau khi chạy. |
| **4** | **Assertion chuỗi con `"id":${orderId},` ở `04_GET_my_orders` phụ thuộc định dạng JSON thô**<br>Dùng `ResponseAssertion` kiểu Substring (`test_type = 16`) khớp chuỗi `"id":${orderId},`. Trên SUT `de0f48f` hiện không Fail giả do `SELECT *` trả `id` ở cột đầu (`database.js:74-81`) và Express không đặt `json spaces`, nhưng cấu trúc này dễ vỡ nếu SUT thay đổi. | **SV tự phát hiện** khi rà soát XML của `ResponseAssertion` trong `.jmx`. | **Giới hạn của model (chọn assertion đơn giản):** AI dùng chung mẫu `ResponseAssertion` khớp chuỗi ký tự thô cho toàn bộ API thay vì dùng assertion phân tích cấu trúc JSON cho endpoint trả về mảng JSON. | **Đổi assertion** ở bước `04_GET_my_orders` trong `perf_plan.json` và `gen_jmx.py` từ `ResponseAssertion` (`"id":${orderId},`) sang **`JSONPathAssertion`** với biểu thức **`$[?(@.id == ${orderId})]`** (chế độ kiểm tra tồn tại phần tử khớp, không phụ thuộc thứ tự trường hay khoảng trắng). |
| **5** | **Assertion yếu ở `02_GET_products` và `03_POST_checkout` khi chỉ kiểm tra từ khóa ngắn hoặc HTTP 200**<br>Kiểm tra nội dung response chỉ dựa vào chuỗi ngắn (như `"token"`, `"id"`) mà chưa kiểm tra kiểu/giá trị hợp lệ của biến trích xuất `${token}` và `${orderId}` trước khi truyền sang bước sau. | **SV tự phát hiện** khi soi chuỗi truyền biến giữa các sampler trong `.jmx`. | **Đặc điểm endpoint & chất lượng prompt:** SRS không quy định schema chi tiết của response JSON và prompt bước 2–3 chưa yêu cầu validate biến trích xuất (`JSONPostProcessor` đặt `defaultValues` rỗng hoặc chuỗi lỗi nhưng không assert khác rỗng). | Giữ các assertion hiện tại để tránh tăng chi phí CPU của JMeter ở tải 300 VU, nhưng đặt giá trị mặc định **`NOT_FOUND`** cho `JSONPostProcessor` (`token`, `orderId`) và thêm điều kiện kiểm tra biến trích xuất khác `NOT_FOUND` tại bước `01_POST_login` và `03_POST_checkout`. |
| **6** | **Luồng Lockout (`lockout_flow`) chỉ dùng 1 thread tuần tự cho 20 user và không kiểm tra reset sau 180 s**<br>20 user trong `lockout_users.csv` chạy tuần tự trên `num_threads = 1` (`loops = 20`) mất ~40,5 s và chỉ kiểm tra khóa (401/403), chưa có mẫu kiểm chứng mở khóa sau 180 s (hoặc ghi nhận rõ phạm vi chỉ kiểm tra khóa tức thời). | **SV tự phát hiện** khi đối chiếu XML `Lockout` (`num_threads = 1`) với quy tắc LK trong `CLAUDE.md` (khóa 180 s). | **Đặc điểm endpoint & giới hạn thời gian kịch bản:** Do thời gian khóa của SUT là `180 s` (3 phút) — dài hơn cả thời lượng kịch bản Smoke (`30 s`) và ngang bằng Spike (`180 s`) — nên AI chỉ thiết kế kiểm tra pha bị khóa mà không nêu rõ lý do bỏ qua pha mở khóa trong tài liệu. | **Giữ nguyên cấu hình 4 request `L1–L4`** (1 thread, 20 vòng) để không làm kéo dài Smoke/Spike; bổ sung 1 câu ghi chú vào **`design/02_scenarios.md` (mục 2)** giải thích rõ: *chỉ kiểm chứng hành vi chặn `403` khi đang bị khóa, không chờ `180 s` mở khóa vì vượt quá thời lượng kịch bản Smoke (`30 s`)*. |

---

## Ghi chú phân tích của SV (không phải lỗi của AI)

- **Gom dữ liệu theo cửa sổ thời gian (time-bucket 120 s) cho kịch bản Stress:** Trong `23120255_Stress_20261125.jmx`, AI chia tải bậc thang thành 6 Thread Group độc lập (mỗi nhóm `50 VU`, `delay` `0/120/240/360/480/600` s, `duration` `720/600/480/360/240/120` s) để khắc phục việc JMeter chuẩn chưa cài Plugins Manager. Cách dựng XML này khớp thiết kế, nhưng báo cáo tổng hợp mặc định của JMeter gộp chung cả 720 s nên sẽ làm phẳng số liệu. Khi chạy và phân tích Task 2, cần tách `.jtl` theo 6 cửa sổ `120 s` (`0–120 s`, `120–240 s`, ..., `600–720 s`) để xác định đúng bậc tải gây gãy ngưỡng SLA.

---

## Đánh giá bổ sung về các cơ chế AI đã thêm/sửa trước đó

1. **Tham số `think_scale` (Claude Code tự thêm ngoài lệnh):**
   - **Đánh giá: Ổn và hợp lý.** Dùng hệ số nhân `think_scale` (`1,0` cho Smoke/Load; `0,5` cho Stress; `0,25` cho Soak/Spike) giúp co giãn đồng bộ toàn bộ 4 `UniformRandomTimer` giữa các bước trong workflow mà vẫn giữ nguyên phân phối ngẫu nhiên của thời gian suy nghĩ người dùng, tránh phải sửa tay rời rạc từng timer ở 5 file `.jmx`.
2. **Sửa lỗi S1 bằng `ignore_status` (`Assertion.assume_success = true`, commit `b8c96ad`):**
   - **Đánh giá: Ổn và đúng kỹ thuật JMeter.** JMeter mặc định đánh lỗi mọi phản hồi HTTP `401`/`403` trước khi chạy assertion, khiến 80 mẫu của luồng Lockout bị tính lỗi oan ở lượt Smoke 1 (`14,57%` error). Việc thêm cờ `ignore_status: true` và đặt assertion bật cờ này lên đầu danh sách (để tránh JMeter reset `success = true` che mất lỗi assertion body phía sau) xử lý đúng bản chất kiểm thử tiêu cực của luồng Lockout.

---

## Chốt danh sách giả định (`A1 – A13`) trước khi chạy chính thức

| Mã | Nội dung giả định | Quyết định | Lý do / Giá trị chốt cụ thể |
|---|---|---|---|
| **A1** | SUT cố định tại `eshop-sut` main @ `de0f48f`, backend `http://localhost:3000` | **Chấp nhận** | Khớp yêu cầu môi trường cố định của đề và `CLAUDE.md`. |
| **A2** | Restart `node server.js` trước mỗi lượt chạy làm DROP + seed lại SQLite (`database.js:14-21`) | **Chấp nhận** | Bắt buộc restart backend trước mọi lượt (`smoke`, `load`, `stress`, `soak`, `spike`) để đảm bảo CSDL sạch đồng nhất. |
| **A3** | Dùng `setUp Thread Group` đăng ký user mới từ CSV ở mỗi lượt chạy (quyết định D1) | **Chấp nhận** | Bắt buộc vì restart backend xóa toàn bộ user đã đăng ký trước đó. |
| **A4** | `POST /api/checkout` dùng `total_amount` cố định từ CSV và bỏ qua chi tiết `items` (`server.js:273`) | **Chấp nhận** | Backend không tính lại tổng từ giỏ nên truyền `total_amount` trực tiếp phản ánh đúng tải ghi đơn hàng vào DB. |
| **A5** | Trích xuất `token` (`01_POST_login`) và `orderId` (`03_POST_checkout`) theo từng thread/iteration | **Chấp nhận** | Đảm bảo tính độc lập phiên làm việc giữa các VU đồng thời; bổ sung `defaultValues = NOT_FOUND` để tránh truyền biến rỗng. |
| **A6** | `users.csv` có `400` dòng (≥ đỉnh `300` VU), `lockout_users.csv` có `20` dòng, Lockout trễ `30 s` | **Chấp nhận kèm sửa** | Giữ `400` + `20` dòng và trễ `30 s`; sửa `gen_jmx.py` để đồng bộ `delay = 30` vào 4 file `.jmx` và cập nhật `design/01_workflow_design.md`. |
| **A7** | Cơ chế lockout của SUT: sai mật khẩu tăng bộ đếm `+2`, khóa `180 s` từ lần sai thứ 2 (HTTP `403`, issue #280) | **Chấp nhận** | Giữ 4 bước `L1–L4` phản ánh đúng hành vi SUT; bổ sung ghi chú không chờ `180 s` mở khóa trong `02_scenarios.md`. |
| **A8** | Think time dùng `UniformRandomTimer` nhân hệ số `think_scale` | **Chấp nhận** | Giữ `think_scale = 1,0` (Smoke/Load), `0,5` (Stress), `0,25` (Soak/Spike) vì mô phỏng sát nhịp thao tác người dùng. |
| **A9** | SRS (`README.md`) không quy định yêu cầu phi chức năng (NFR) về hiệu năng | **Chấp nhận** | Xác nhận thực tế từ SRS, làm căn cứ đặt bộ ngưỡng SLA giả định ở A11. |
| **A10** | Phân bổ tải 5 kịch bản: Smoke (`5 VU / 30 s`), Load (`50 VU / 300 s`), Stress (`50 → 300 VU / 720 s`), Soak (`tạm 150 VU / 900 s`), Spike (`50 → 300 → 50 VU / 180 s`) | **Chấp nhận** | Phủ đủ các loại kiểm thử đề yêu cầu (Load, Stress, Spike, Soak) theo đúng thứ tự `smoke → load → stress → soak → spike`. |
| **A11** | Ngưỡng SLA giả định: `p95 ≤ 500 ms`, `Error % ≤ 1%`, `Duration Assertion = 2000 ms` | **Chấp nhận** | Mức chuẩn hợp lý cho API web nội bộ chạy localhost; mọi mẫu vượt `2000 ms` bị đánh lỗi ngay trong `.jtl`. |
| **A12** | Trần tối đa `300 thread` do JMeter (heap `1 GB`) và Node backend chạy chung máy 16 GB RAM | **Chấp nhận có điều kiện** | Giữ trần `300 thread`, kèm điều kiện đóng ứng dụng nền để `avail_mb ≥ 4.000 MB` trước khi chạy `Stress`/`Spike`. |
| **A13** | Tham số `Soak` (`150 VU`, `900 s`, `think_scale = 0,25`) là mức tạm thời trước khi chạy Stress | **Đổi sau khi chạy Stress** | Giữ thời lượng `900 s` (15 phút, đạt yêu cầu `10–15 phút` của đề); sau khi có kết quả `Stress` chính thức, cập nhật `num_threads` của `Soak` về đúng **`70% – 80%` bậc tải ổn định cao nhất** (`p95 ≤ 500 ms` và `Error % ≤ 1%`). |

---

## Sửa theo review

| Commit | Mục |
|---|---|
| `b8c96ad` | (Bước 4 – S1) Thêm `ignore_status: true` (`Assertion.assume_success = true`) trong `gen_jmx.py` và `perf_plan.json`, đưa assertion bật `ignore_status` lên đầu danh sách để các mẫu 401/403 của luồng Lockout được tính đúng |
| `<chờ thực hiện>` | Sửa `gen_jmx.py` để xuất `ThreadGroup.scheduler = true` và `ThreadGroup.delay = 30` cho luồng Lockout (kể cả khi không có `duration_s`), đổi assertion ở `04_GET_my_orders` sang `JSONPathAssertion` `$[?(@.id == ${orderId})]`, đặt `defaultValues = NOT_FOUND` cho `token`/`orderId`, và sinh lại các file `.jmx` |
| `<chờ thực hiện>` | Cập nhật số dòng `users.csv` thành `400 dòng` trong `design/01_workflow_design.md` (giữ nguyên bản đóng băng ở `step1`), bổ sung ghi chú phạm vi Lockout trong `design/02_scenarios.md`, thêm điều kiện dọn RAM `≥ 4.000 MB` và quy tắc tách 6 cửa sổ `120 s` cho `Stress` trong `RUN.md` |
| `<sau Stress>` | Cập nhật `num_threads` của kịch bản `Soak` từ `150 VU (tạm)` sang `70–80%` mức tải ổn định cao nhất đo được từ lượt chạy `Stress` chính thức (theo A13) |
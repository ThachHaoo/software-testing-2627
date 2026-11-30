# Task 3 – Đề xuất mô hình Continuous Performance Testing (G9.6)

> 🔒 Toàn bộ nội dung do em (Lê Tấn Hiệp – 23120255) tự viết. AI chỉ dựng khung trống này.
> Lưu đồ Mermaid ở mục 2 do Claude Code vẽ **đúng theo bảng bước em viết ở mục 2.1**, không thêm bước.
> Yêu cầu của đề (Task 3): mô hình theo dõi commit của SUT, quyết định có chạy perf test không, gắn cờ hồi quy p95; có lưu đồ và thảo luận đánh đổi (chi phí, báo động giả).

## 0. Bối cảnh áp dụng

| Mục | Nội dung |
|---|---|
| SUT / repo được theo dõi | Repo `eshop-sut` (`tkob-team/eshop-sut`, nhánh `main`, hiện tại tại commit `de0f48f`), dịch vụ backend Node.js + Express (`backend/package.json` khai báo `"express": "^5.2.1"`) + SQLite (`backend/server.js`, `backend/database.js`, cổng `3000`). |
| Nơi chạy pipeline | GitHub Actions workflow đặt trong repo SUT (`.github/workflows/perf-regression.yml`) kích hoạt theo sự kiện Git trên nhánh `main` và lịch định kỳ. |
| Môi trường chạy perf test | **Self-hosted runner** cố định cấu hình phần cứng (tương đương môi trường đo chuẩn: máy `LAPTOP-NFIGFMR1`, 12 nhân / 16 luồng, RAM 15,6 GB, JDK 25.0.3, Apache JMeter 5.6.3), khởi động mới backend (`node backend/server.js`) trên runner để tránh sai lệch so với GitHub-hosted runner dùng chung. |
| Bộ test dùng lại từ bài này | Bộ test plan JMeter tại `HW05/testplans/` cùng 3 file dữ liệu `HW05/data/{users,orders,lockout_users}.csv`, phủ workflow C (`01_POST_login` → `02_GET_products` → `03_POST_checkout` → `04_GET_my_orders`) kèm `setUp Thread Group` đăng ký user (`00_setup_*`) và luồng kiểm thử lockout (`L1–L4`):<br>- Mức rút gọn (PR / commit): `23120255_Load_20261129.jmx` (50 VU chính + 1 VU lockout, ramp-up 60 s, tổng thời lượng 660 s).<br>- Mức đầy đủ (định kỳ / trước release): `23120255_Load_20261129.jmx` (660 s) + `23120255_Stress_20261129.jmx` (50 → 300 VU, +50 VU mỗi 120 s, 720 s) + `23120255_Spike_20261130.jmx` (nền 50 VU, tại `t = 180 s` tăng thêm 250 VU lên 300 VU trong 5 s, giữ 120 s rồi hạ về 50 VU, tổng 600 s). |
| Baseline lấy từ đâu | Số đo chuẩn từ commit `de0f48f` lưu trong `HW05/runs/23120255_Load_20261129_20261129T234328/stats_truth.json` (và `stats_truth.md`: `Total p95 = 10,00 ms`, `req/s = 21,854`; từng label `p95 = 5–12 ms`) làm baseline ban đầu cho mức rút gọn, và các file `stats_truth.json` tương ứng của Stress/Spike cho mức đầy đủ; sau đó cập nhật theo từng commit đạt chuẩn trên nhánh `main`. |

## 1. Mô hình tổng quan

Mô hình Continuous Performance Testing (CPT) cho `eshop-sut` hoạt động theo cơ chế **chọn lọc theo vùng thay đổi (change-impact gating)** kết hợp **kiểm thử phân tầng (tiered execution)** để vừa bắt sớm hồi quy hiệu năng ngay khi ghép mã vào `main`, vừa không làm nghẽn quy trình phát triển bằng các bài tải nặng kéo dài hơn nửa giờ.

Cụ thể, hệ thống gồm 4 khối nối tiếp nhau:
1. **Bộ theo dõi & phân loại thay đổi (Change Watcher & Gate):** Lắng nghe sự kiện trên nhánh `main` (`push`, `pull_request` nhắm vào `main`), nhãn kích hoạt thủ công (`run-full-perf`), tag phát hành (`v*`) và lịch chạy đêm (`nightly`). Pipeline lấy danh sách file thay đổi (`git diff`), đối chiếu với cấu trúc thư mục thực tế của `eshop-sut` (`backend/`, `frontend-web/`, `frontend-admin/`, `frontend-mobile/`, tài liệu gốc) để quyết định **Bỏ qua**, **Chạy rút gọn (Load 660 s)** hay **Chạy đầy đủ (Load + Stress + Spike)**.
2. **Bộ dựng môi trường sạch & thực thi JMeter (Isolated Runner & Executor):** Trước mỗi lượt chạy, runner dừng tiến trình cũ, khởi động lại `node backend/server.js` để kích hoạt `initDatabase()` (`database.js:117`) đưa SQLite về trạng thái seed sạch, chạy JMeter chế độ CLI (`-n -t ... -l result.jtl`), đồng thời thu thập log tài nguyên tiến trình (`monitor.csv` theo PID backend và JMeter) và tính chỉ số trực tiếp từ `.jtl` gốc (tránh lỗi cắt cửa sổ `statistic_window = 20000` của HTML report mặc định).
3. **Bộ phân tích hồi quy & đối chiếu ngưỡng (Regression Analyzer):** Đọc file `stats_truth.json` và `monitor.csv` mới sinh ra, đối chiếu với bộ ngưỡng đã chốt ở Task 2 (kiểm tra cả ngưỡng cứng lẫn ngưỡng hồi quy tương đối `p95` / `req/s` so với baseline của commit liền trước trên `main`), tự động chạy lại 1 lần nếu nghi ngờ nhiễu trước khi gắn cờ.
4. **Bộ phản hồi & cập nhật baseline (Reporter & Baseline Store):** Xuất tóm tắt kết quả lên PR / Commit Check và tạo GitHub Issue khi phát hiện hồi quy; nếu lượt chạy đạt chuẩn trên `main`, hệ thống lưu trữ artifact nặng (`.jtl`, `html_full/`, `monitor.csv`) lên GitHub Actions Artifacts và cập nhật file baseline nhẹ (`stats_truth.json`) cho các lần kiểm tra tiếp theo.

## 2. Lưu đồ

### 2.1 Bảng bước (nguồn để vẽ lưu đồ)

| Mã | Loại (bắt đầu / hành động / quyết định / kết thúc) | Nội dung bước | Nếu Có → | Nếu Không → |
|---|---|---|---|---|
| S1 | bắt đầu | Nhận sự kiện kích hoạt (`push`/`pull_request` vào `main`, tag release, nhãn `run-full-perf` hoặc lịch `nightly`) | S2 | – |
| S2 | quyết định | Kích hoạt từ lịch `nightly`? | S3 | S4 |
| S3 | quyết định | Trong 24 giờ qua nhánh `main` có commit chạm tới `backend/**` hoặc file ngoài danh sách bỏ qua? | S7 | S18 |
| S4 | quyết định | Có nhãn `run-full-perf` hoặc sự kiện gắn tag release (`v*`)? | S7 | S5 |
| S5 | hành động | Lấy danh sách file thay đổi của commit/PR bằng `git diff` | S6 | – |
| S6 | quyết định | Tất cả file thay đổi đều nằm trong danh sách bỏ qua (`*.md`, `frontend-web/**`, `frontend-admin/**`, `frontend-mobile/**`, `run_servers.sh`)? | S18 | S8 |
| S7 | hành động | Chọn bộ chạy đầy đủ: `Load` (660 s) + `Stress` (720 s) + `Spike` (600 s) | S9 | – |
| S8 | hành động | Chọn bộ chạy rút gọn: kịch bản `Load` (`23120255_Load_20261129.jmx`, 50 VU, 660 s) | S9 | – |
| S9 | hành động | Khởi động lại `node backend/server.js` trên self-hosted runner để reset SQLite về seed sạch (`database.js:117`) | S10 | – |
| S10 | hành động | Chạy JMeter CLI sinh `.jtl`, ghi `monitor.csv` và tính `stats_truth.json` từ toàn bộ `.jtl` | S11 | – |
| S11 | quyết định | Vi phạm ngưỡng cứng (tỉ lệ lỗi vượt ngưỡng, `p95` vượt trần SLA, thông lượng Stress dưới ngưỡng hoặc CPU/RAM vượt trần)? | S13 | S12 |
| S12 | quyết định | `p95` tăng > 20% (khi `p95 > 15 ms`) hoặc `req/s` giảm > 10% so với baseline? | S13 | S16 |
| S13 | hành động | Chạy lại 1 lần (retry) trên môi trường sạch để loại nhiễu | S14 | – |
| S14 | quyết định | Lần chạy lại vẫn vi phạm ngưỡng cứng hoặc ngưỡng hồi quy? | S15 | S16 |
| S15 | hành động | Gắn cờ hồi quy (`PERF_REGRESSION`), gửi cảnh báo kèm bảng so sánh lên PR/commit, mở Issue và giữ nguyên baseline cũ | S18 | – |
| S16 | hành động | Đánh dấu đạt (`PASS`), lưu artifact lên GitHub Actions | S17 | – |
| S17 | quyết định | Sự kiện thuộc nhánh `main` (không phải PR chưa merge)? | S19 | S18 |
| S18 | kết thúc | Kết thúc pipeline | – | – |
| S19 | hành động | Cập nhật `baseline/latest.json` bằng `stats_truth.json` mới | S18 | – |

<!-- Thêm/bớt dòng tuỳ ý. Bước hành động chỉ điền cột "Nếu Có" làm bước kế tiếp. -->

### 2.2 Lưu đồ Mermaid

<!-- Claude Code vẽ từ bảng 2.1 sau khi em commit bảng. -->

```mermaid
flowchart TD
    S1(["S1: Nhận sự kiện kích hoạt<br/>push/PR vào main, tag release,<br/>nhãn run-full-perf hoặc lịch nightly"])
    S2{"S2: Kích hoạt từ lịch nightly?"}
    S3{"S3: 24 giờ qua main có commit chạm<br/>backend/** hoặc file ngoài danh sách bỏ qua?"}
    S4{"S4: Có nhãn run-full-perf<br/>hoặc tag release v*?"}
    S5["S5: Lấy danh sách file thay đổi<br/>của commit/PR bằng git diff"]
    S6{"S6: Tất cả file thay đổi đều<br/>nằm trong danh sách bỏ qua?"}
    S7["S7: Chọn bộ chạy đầy đủ<br/>Load 660 s + Stress 720 s + Spike 600 s"]
    S8["S8: Chọn bộ chạy rút gọn<br/>Load 50 VU, 660 s"]
    S9["S9: Khởi động lại node backend/server.js<br/>trên self-hosted runner, reset SQLite về seed"]
    S10["S10: Chạy JMeter CLI sinh .jtl,<br/>ghi monitor.csv, tính stats_truth.json"]
    S11{"S11: Vi phạm ngưỡng cứng?<br/>lỗi, p95 trần SLA, thông lượng Stress, CPU/RAM"}
    S12{"S12: p95 tăng #gt; 20% khi p95 #gt; 15 ms<br/>hoặc req/s giảm #gt; 10% so với baseline?"}
    S13["S13: Chạy lại 1 lần<br/>trên môi trường sạch"]
    S14{"S14: Lần chạy lại vẫn vi phạm<br/>ngưỡng cứng hoặc ngưỡng hồi quy?"}
    S15["S15: Gắn cờ PERF_REGRESSION, cảnh báo kèm<br/>bảng so sánh lên PR/commit, mở Issue,<br/>giữ baseline cũ"]
    S16["S16: Đánh dấu PASS,<br/>lưu artifact lên GitHub Actions"]
    S17{"S17: Sự kiện thuộc nhánh main<br/>không phải PR chưa merge?"}
    S18(["S18: Kết thúc pipeline"])
    S19["S19: Cập nhật baseline/latest.json<br/>bằng stats_truth.json mới"]

    S1 --> S2
    S2 -- Có --> S3
    S2 -- Không --> S4
    S3 -- Có --> S7
    S3 -- Không --> S18
    S4 -- Có --> S7
    S4 -- Không --> S5
    S5 --> S6
    S6 -- Có --> S18
    S6 -- Không --> S8
    S7 --> S9
    S8 --> S9
    S9 --> S10
    S10 --> S11
    S11 -- Có --> S13
    S11 -- Không --> S12
    S12 -- Có --> S13
    S12 -- Không --> S16
    S13 --> S14
    S14 -- Có --> S15
    S14 -- Không --> S16
    S15 --> S18
    S16 --> S17
    S17 -- Có --> S19
    S17 -- Không --> S18
    S19 --> S18
```

## 3. Kích hoạt (watch commit)

| Câu hỏi | Em chọn | Lý do |
|---|---|---|
| Sự kiện nào kích hoạt pipeline? | - `pull_request` (mở/cập nhật PR nhắm vào `main`) và `push` trực tiếp vào `main`: chạy mức rút gọn (`Load`) nếu chạm vùng nhạy cảm hiệu năng.<br>- Gắn nhãn `run-full-perf` trên PR hoặc tạo tag release (`v*`): chạy mức đầy đủ.<br>- `schedule` (cron định kỳ): chạy mức đầy đủ vào ban đêm. | Bắt hồi quy ngay trước và sau khi mã nguồn hợp nhất vào nhánh chính, đồng thời cho phép chủ động chạy tải nặng trước khi phát hành mà không làm chậm mọi commit ban ngày. |
| Nhánh nào được theo dõi? | Duy nhất nhánh **`main`** (và các PR mở nhắm vào `main`). Bỏ qua các nhánh lưu trữ bằng chứng bài cũ như `hw02-evidence-23120264`, `hw03-evidence-23120264` trên `origin` hoặc các nhánh thử nghiệm cá nhân. | Nhánh `main` là nguồn sự thật duy nhất của SUT; theo dõi mọi nhánh phụ sẽ làm quá tải self-hosted runner. |
| Có lịch chạy định kỳ không? | **Có** – chạy định kỳ hằng đêm (`02:00` sáng) cho commit mới nhất trên `main`, **chỉ thực thi khi trong 24 giờ qua nhánh `main` có commit không thuộc danh sách bỏ qua**. | Các bài Stress (720 s) và Spike (600 s) tốn nhiều thời gian; chạy đêm giúp kiểm tra điểm gãy tải đỉnh và khả năng hồi phục sau spike khi có thay đổi mới mà không chạy lặp vô ích những ngày repo đứng yên. |

## 4. Quyết định có chạy perf test cho một commit

| Điều kiện | Kết quả quyết định | Căn cứ (file/đường dẫn trong SUT, dữ kiện bài này) |
|---|---|---|
| Tất cả file thay đổi đều nằm trong danh sách bỏ qua: `*.md` (`README.md`, `api_specification.md`, `setup_guide.md`), `frontend-web/**`, `frontend-admin/**`, `frontend-mobile/**`, `run_servers.sh` | **Bỏ qua (`SKIP`)** | Bộ test JMeter ở HW05 gọi trực tiếp REST API của backend (`http://localhost:3000/api/*`); thay đổi ở giao diện React/Expo hoặc tài liệu Markdown không tác động tới tiến trình `node backend/server.js`. |
| Commit sửa mã nguồn backend, schema/truy vấn CSDL hoặc dependency: `backend/server.js`, `backend/database.js`, `backend/package.json`, `backend/package-lock.json` | **Chạy rút gọn (`Load`)** | `backend/server.js` chứa toàn bộ logic 4 endpoint workflow C (`/api/login`, `/api/products`, `/api/checkout`, `/api/orders/my-orders`) và `backend/database.js` quản lý kết nối SQLite, index và seed dữ liệu (`initDatabase()`). Mọi thay đổi ở đây đều có nguy cơ tạo nút thắt CPU/SQLite như đã phân tích ở `07_ai_analysis.md` §6 (`B1–B5`). |
| Commit thêm/sửa file mới ngoài danh sách bỏ qua ở thư mục gốc của `eshop-sut` (không rõ mức độ ảnh hưởng) | **Chạy rút gọn (`Load`)** | Áp dụng nguyên tắc mặc định an toàn: nếu file thay đổi không nằm trong danh sách loại trừ rõ ràng, pipeline chạy bài `Load` 660 s thay vì bỏ qua để tránh bỏ sót thay đổi cấu hình runtime. |
| Kích hoạt theo lịch `nightly` (khi 24 giờ qua có commit chạm backend/file ngoài danh sách bỏ qua), hoặc PR có nhãn `run-full-perf`, hoặc đẩy tag release (`v*`) | **Chạy đầy đủ (`Load + Stress + Spike`)** | Bài `Load` (50 VU, ~21,9 req/s) chỉ kiểm tra vùng tải bình thường, không bộc lộ điểm gãy tải cao ở 300–350 VU (`Stress`) hay độ trễ tăng vọt khi tải đột biến 50 → 300 VU (`Spike`). |

**Cách áp dụng & xử lý trường hợp không chắc:** Pipeline dùng bộ lọc đường dẫn phủ định (`paths-filter` kiểm tra xem có file nào nằm ngoài danh sách bỏ qua hay không). Nếu một commit sửa đồng thời cả `frontend-web/**` và `backend/server.js`, điều kiện "tất cả file nằm trong danh sách bỏ qua" là **Sai**, nên pipeline tự động chuyển sang **Chạy rút gọn (`Load`)**.

## 5. Chạy gì

| Mức chạy | Kịch bản / cấu hình | Thời lượng | Khi nào dùng |
|---|---|---|---|
| **Mức 1 – Rút gọn (Commit / PR Gate)** | `HW05/testplans/23120255_Load_20261129.jmx`: 50 VU chính (ramp-up 60 s, duration 660 s đã gồm ramp) + 1 VU kiểm thử lockout (`L1–L4`), kèm `setUp Thread Group` đăng ký 400 + 20 user từ `HW05/data/{users,lockout_users}.csv`, chạy non-GUI (`-n`) + `monitor.csv` (1 s/mẫu). | **~11,5 phút** (660 s chạy tải + ~20–30 s khởi động backend, setup user và tổng hợp `.jtl`) | Mọi PR vào `main` hoặc push lên `main` có chạm tới `backend/**` hoặc file ngoài danh sách bỏ qua. |
| **Mức 2 – Đầy đủ (Nightly / Pre-release)** | Chạy tuần tự 3 kịch bản (restart backend để reset DB trước mỗi kịch bản):<br>1. `23120255_Load_20261129.jmx` (50 VU, ramp 60 s, tổng 660 s)<br>2. `23120255_Stress_20261129.jmx` (50 → 300 VU, +50 VU mỗi 120 s, tổng 720 s)<br>3. `23120255_Spike_20261130.jmx` (nền 50 VU; tại `t = 180 s` thêm 250 VU lên 300 VU trong 5 s, giữ 120 s rồi hạ về 50 VU, tổng 600 s) | **~34–35 phút** tổng cộng (660 s + 720 s + 600 s = 1980 s chạy tải + thời gian restart/tính toán giữa các lượt) | Chạy định kỳ ban đêm khi có thay đổi backend trong ngày, hoặc khi gắn nhãn `run-full-perf` / tạo tag release. |

*(Ghi chú: Kịch bản `23120255_Soak_20261130.jmx` 900 s ở 200 VU không nằm trong 2 mức tự động trên mà chạy riêng theo yêu cầu trước release lớn để đánh giá độ bền dài hạn.)*

## 6. Phát hiện hồi quy p95

| Mục | Nội dung |
|---|---|
| Chỉ số so sánh | So sánh **cả hai**: `p95` của **từng label workflow chính** (`01_POST_login`, `02_GET_products`, `03_POST_checkout`, `04_GET_my_orders`) và `p95` của **`Total`** (loại trừ `00_setup_*` và `L1–L4` khỏi đánh giá thông lượng chính), tính từ toàn bộ `.jtl` gốc (không dùng `html/statistics.json` mặc định khi mẫu > 20.000). |
| Baseline | Kết quả `stats_truth.json` của commit gần nhất đã `PASS` trên `main` chạy cùng kịch bản và cùng quy mô dữ liệu khởi tạo (422 dòng `users`, 5 dòng `products`, 0 dòng `orders` ban đầu sau `initDatabase()`). |
| Quy tắc gắn cờ | Gắn cờ hồi quy (`PERF_REGRESSION`) khi xảy ra **bất kỳ** điều kiện nào sau đây:<br>1. **Vi phạm ngưỡng cứng (SLA & tài nguyên):**<br>   - Ở `Load`: `p95 > 50 ms` hoặc `p99 > 100 ms` (bất kỳ label hoặc `Total`), `error % > 0%`, hoặc `CPU backend TB > 2%` / `CPU max > 4%`.<br>   - Ở `Stress` / `Spike`: `p95 > 500 ms` mỗi label (với Stress đến 300 VU), `error % > 1%`, hoặc thông lượng đỉnh Stress `< 400 req/s` khi `p95 ≤ 500 ms`.<br>   - Trần bộ nhớ backend mọi kịch bản: `Working Set > 230 MB` hoặc `Private Bytes > 250 MB`.<br>2. **Hồi quy tương đối so với baseline:** `p95` (của `Total` hoặc bất kỳ label workflow nào) tăng **`> 20%`** so với baseline **VÀ** giá trị `p95` hiện tại **`> 15 ms`**, **HOẶC** thông lượng `req/s` giảm **`> 10%`** so với baseline. |
| Liên hệ ngưỡng đã chốt ở Task 2 | Kế thừa trực tiếp toàn bộ ngưỡng đã chốt tại **Mục 3 của `HW05/analysis/task2_review_sv.md`** (`T1–T2`, `T3`, `T4`, `T5`, `T6`, `T7` và trần RAM `Working Set ≤ 230 MB`, `Private Bytes ≤ 250 MB`), và **bổ sung thêm điều kiện sàn `p95 > 15 ms`** cho cờ hồi quy tương đối `T7` (`+20%`) để tránh nhiễu ở vùng độ trễ rất thấp của kịch bản Load (`5–12 ms`). |
| Cách giảm nhiễu trước khi kết luận | 1. **Cố định môi trường & dữ liệu:** Restart backend (`initDatabase()`, `database.js:117`) trước mỗi lượt chạy trên cùng một self-hosted runner, chạy tuần tự từng job.<br>2. **Sàn trễ tối thiểu `p95 > 15 ms`:** Vì ở Load baseline `p95` các label chỉ từ `5,00–12,00 ms` (`stats_truth.md`), mức dao động 1–2 ms đã vượt `+20%` (ví dụ `10 ms → 12,5 ms` là `+25%`); do đó quy tắc `+20%` chỉ kích hoạt khi `p95 > 15 ms` (với `Total` baseline `10 ms`, tức phải tăng hơn 50% mới xét hồi quy tương đối).<br>3. **Xác nhận lại 1 lần (Retry 1x):** Khi lần chạy đầu vi phạm ngưỡng cứng hoặc ngưỡng hồi quy tương đối, pipeline tự restart backend và chạy lại 1 lần (`S13`); chỉ gắn cờ `PERF_REGRESSION` khi cả 2 lần đều vi phạm (`S14`). |
| Khi gắn cờ thì làm gì | Đánh dấu check run trên commit/PR là thất bại (`PERF_REGRESSION`), đăng bình luận bảng đối chiếu `Baseline vs Current` theo từng label, **không cập nhật** `baseline/latest.json`, và mở/cập nhật GitHub Issue gắn nhãn `performance-regression` kèm commit SHA thủ phạm. |

**Ví dụ áp quy tắc lên số đo thật của bài này:**

- **Trường hợp 1 – Nhiễu tự nhiên trong phiên Load ổn định (Không gắn cờ):** Trong lượt chạy Load chuẩn (`HW05/runs/23120255_Load_20261129_20261129T234328/stats_truth.md`, bảng *Timeline theo phút*), `p95` toàn phiên đạt **`10,00 ms`**, và qua 10 phút đầu (`0–600 s`) chỉ dao động trong khoảng **`9,0–10,5 ms`** (chênh lệch lớn nhất `1,5 ms` ≈ `16,7%`, dưới ngưỡng cờ `20%` và dưới sàn `15 ms`; phút 11 chỉ có 72 mẫu lẻ cuối phiên với `p95 = 11,0 ms`). Nếu một commit mới cho kết quả Load `Total p95 = 11,0 ms` và `03_POST_checkout p95 = 13,0 ms` (so với baseline `12,0 ms` trong `stats_truth.md`), quy tắc không gắn cờ báo động giả.
- **Trường hợp 2 – Tính ngưỡng gắn cờ hồi quy trên số đo thật của bài Stress (Gắn cờ hồi quy):** Lấy số đo tham khảo từ dòng `Total` của lượt chạy Stress chuẩn (`HW05/runs/23120255_Stress_20261129_20261130T000147/stats_truth.md`, bảng tổng hợp toàn phiên; lưu ý như `07_ai_analysis.md` §2.1 đã chỉ rõ, bảng gộp toàn phiên của Stress có nhiều bậc tải 50→300 VU chỉ dùng tham khảo, khi áp vào pipeline CPT thì so sánh **cùng kịch bản Stress và cùng dữ liệu khởi tạo sau `initDatabase()`**):<br>- Với baseline giả định bằng số đo hiện tại (`Total p95 = 222,00 ms`, `req/s = 278,089 req/s`), ngưỡng kích hoạt cờ hồi quy `+20%` là `p95 > 266,40 ms` (đã vượt sàn `15 ms`) và ngưỡng giảm thông lượng `-10%` là `req/s < 250,28 req/s`.<br>- Nếu một commit mới làm suy giảm hiệu năng khiến cùng kịch bản Stress cho `Total p95 = 280,00 ms` (+26,1%) hoặc `req/s = 245,00 req/s` (-11,9%), pipeline sẽ chạy lại 1 lần (`S13`) và gắn cờ `PERF_REGRESSION` (`S15`). *(Minh họa thêm cho độ nhạy khi tải vượt ngưỡng chịu đựng: trong chính lượt Stress trên, ở bậc 250 VU cửa sổ `480–600 s`, `Total p95 = 84,0 ms` và `04_GET_my_orders p95 = 82,0 ms`; sang bậc 300 VU cửa sổ `600–720 s`, `Total p95` nhảy lên `391,0 ms` (+365,5%) và `04_GET_my_orders p95` lên `421,0 ms` (+413,4%).)*

## 7. Báo kết quả

| Mục | Nội dung |
|---|---|
| Kênh báo | - **GitHub Pull Request / Commit Check (`Checks` tab & PR comment):** Tóm tắt trạng thái (`PASS` / `PERF_REGRESSION` / `SKIPPED`) ngay tại commit/PR.<br>- **GitHub Issues:** Tự động tạo hoặc cập nhật issue cảnh báo khi `PERF_REGRESSION` xảy ra trên `main` (tương tự cách quản lý bug ở các issue `#275`, `#278–#283`). |
| Nội dung báo cáo gồm | 1. Commit SHA hiện tại vs Commit SHA baseline và mức chạy (`Load` / `Full`).<br>2. Bảng so sánh theo từng label (`01_POST_login`, `02_GET_products`, `03_POST_checkout`, `04_GET_my_orders`, `Total`): `count`, `error %`, `p50`, `p95` (baseline, hiện tại, `% thay đổi`), `p99`, `req/s`.<br>3. Chỉ số tài nguyên tiến trình `node backend/server.js` từ `monitor.csv` (`CPU TB %`, `CPU max %`, `Working Set max MB`, `Private Bytes max MB`).<br>4. Đường dẫn tải artifact thô (`.jtl`, `stats_truth.json`, `monitor.csv`, `html_full/`). |
| Lưu kết quả/baseline ở đâu | - **GitHub Actions Artifacts (lưu 30–90 ngày):** Lưu toàn bộ thư mục chạy gồm `.jtl` gốc, `html_full/`, `monitor.csv`, `backend.out.log`.<br>- **Kho lưu trữ nhẹ trong repo hoặc branch riêng (`perf-baselines/main.json`):** Chỉ commit các file tóm tắt nhỏ (`stats_truth.json`, < 20 KB) để tránh làm phình lịch sử Git như khi commit file `.jtl` lớn. |
| Có chặn merge/deploy không | - **Trên PR vào `main`:** Không chặn cứng merge nếu chỉ chạm cảnh báo mềm (hồi quy tương đối nhẹ), nhưng **chặn merge** nếu lần chạy lại (`S14`) vẫn vi phạm **ngưỡng cứng** (`error % > 0%` ở Load, `p95 > 50 ms`, `p99 > 100 ms`, `CPU TB > 2%` / `max > 4%`, hoặc `Working Set > 230 MB` / `Private Bytes > 250 MB`).<br>- **Sau khi merge vào `main` (CD):** **Chặn deploy tự động** lên môi trường staging/production nếu pipeline gắn cờ `PERF_REGRESSION` (sau retry 1 lần), yêu cầu dev xác nhận hoặc rollback commit. |

## 8. Đánh đổi

### 8.1 Chi phí

| Yếu tố chi phí | Ước lượng / căn cứ | Cách em giảm |
|---|---|---|
| **Thời gian chạy CI/CD trên mỗi commit** | Chạy đủ 3 kịch bản (`Load` 660 s + `Stress` 720 s + `Spike` 600 s = 1980 s chạy tải) mất **~34–35 phút/lần**. Nếu chạy cho mọi commit sẽ làm nghẽn hàng đợi CI. | Phân tầng theo đường dẫn file (`Mục 4`): bỏ qua hoàn toàn commit chỉ sửa frontend/docs; commit sửa `backend/**` ban ngày chỉ chạy `Load` (~11,5 phút); dồn `Stress + Spike` sang lịch `nightly` ban đêm (và chỉ chạy khi ngày đó có commit backend). |
| **Hạ tầng máy chạy (Self-hosted runner)** | Dùng GitHub-hosted runner chuẩn (4 vCPU / 16 GB RAM cho repo public, dùng chung hạ tầng ảo hóa) có nguy cơ dao động tài nguyên giữa các lần chạy, không tái lập được số đo trên máy 12 nhân / 16 luồng. Duy trì 1 máy self-hosted riêng tốn chi phí phần cứng và điện vận hành. | Tận dụng máy lab/server nội bộ cố định cấu hình làm self-hosted runner, chỉ bật job perf test tuần tự (concurrency = 1) và giải phóng tài nguyên ngoài giờ chạy. |
| **Dung lượng lưu trữ `.jtl` và HTML report** | Theo kích thước file `.jtl` thực tế trên đĩa trong `HW05/runs/`: file `Load` nặng **2,19 MB**, nhưng `Stress` nặng **28,3 MB**, `Stress mở rộng` nặng **39,6 MB**, `Soak` nặng **40,1 MB**; kèm thư mục `html_full/` sẽ tốn hàng trăm MB nếu lưu trực tiếp vào Git. | Không commit `.jtl` vào nhánh code chính; nén `.zip` đẩy lên GitHub Actions Artifact có thời hạn lưu trữ (30 ngày) và chỉ lưu `stats_truth.json` (~10 KB) làm lịch sử baseline. |

### 8.2 Báo động giả và bỏ sót

| Tình huống | Nguyên nhân | Cách em xử lý |
|---|---|---|
| **Báo động giả (False Alarm):** Pipeline gắn cờ `PERF_REGRESSION` dù code backend không chậm đi | 1. **Nhạy quá mức ở độ trễ thấp:** Ở bài Load (`stats_truth.md`), `02_GET_products` có `p95 = 5,00 ms`, `Total p95 = 10,00 ms`; ngay trong cùng một phiên Load ổn định, `p95` theo phút đã dao động tự nhiên trong biên độ `1,5 ms` (`9,0–10,5 ms`, tức `16,7%`), nên nếu không có sàn tối thiểu thì một dao động nhỏ vượt `2,0 ms` sẽ chạm ngưỡng `+20%`.<br>2. **Nhiễu tài nguyên máy chạy:** JMeter và SUT chạy chung một máy (`07_ai_analysis.md` §6, dòng 237) hoặc có tiến trình nền chiếm CPU nhất thời.<br>3. **Lệch số mẫu cửa sổ:** So sánh nhầm `html/statistics.json` (chỉ lấy 20.000 mẫu cuối do `statistic_window = 20000`) với toàn bộ `.jtl`. | 1. Đặt sàn độ trễ tối thiểu `p95 > 15 ms` mới áp quy tắc `+20%`.<br>2. Chạy trên self-hosted runner cô lập và áp dụng cơ chế **retry 1 lần** trước khi kết luận hồi quy.<br>3. Luôn tính chỉ số từ toàn bộ `.jtl` (`stats_truth.json`) hoặc truyền `statistic_window = -1`. |
| **Bỏ sót hồi quy (False Negative):** Code chậm đi nhưng pipeline vẫn báo `PASS` | 1. **Sàn `15 ms` bỏ qua mức tăng nhỏ dưới 15 ms:** Nếu `Total p95` ở Load tăng từ `10 ms` lên `14,5 ms` (+45%), quy tắc `+20%` chưa kích hoạt vì chưa vượt sàn `15 ms`.<br>2. **Chỉ chạy Load 50 VU ban ngày:** Các nút thắt tải cao nhận diện ở `07_ai_analysis.md` §6 như bão hòa 1 luồng CPU Node.js (`B1`, với CPU backend TB đạt `5,90–6,24%` và đỉnh `8,55%` ở Stress mở rộng) hay tranh chấp ghi SQLite (`B3`) chưa bộc lộ rõ ở 50 VU (`CPU TB = 0,46%`, `p95 = 10 ms`).<br>3. **Reset DB về 0 đơn hàng mỗi lần chạy:** `initDatabase()` (`database.js:117`) xóa sạch bảng `orders` khi khởi động, nên bài Load 660 s không phát hiện được suy giảm khi bảng `orders` phình lớn (chỉ lộ rõ ở Soak khi `orders` đạt ~70.000 dòng). | 1. Chấp nhận đánh đổi vùng dưới `15 ms` (vẫn nằm xa trần SLA `50 ms` của `T1–T2`) để đổi lấy sự ổn định CI, đồng thời vẫn bắt mọi lỗi chức năng/timeout qua ngưỡng cứng `error % > 0%`.<br>2. Bổ sung lượt chạy `Stress` (lên tới 300 VU) và `Spike` vào lịch `nightly` hằng đêm để bắt lỗi bão hòa tải cao.<br>3. Bổ sung kịch bản seed sẵn dữ liệu mẫu (ví dụ 20.000–50.000 dòng `orders`) trong đợt kiểm tra định kỳ hoặc chạy Soak trước release lớn. |

**Nhận xét chung về cân bằng đánh đổi:** Với một ứng dụng quy mô vừa như `eshop-sut` (Node.js đơn tiến trình + SQLite), chạy đủ Stress/Spike/Soak trên từng commit là lãng phí vì phần lớn commit không chạm tới điểm nghẽn tải cao, nhưng nếu chỉ chạy bài ngắn vài chục giây thì sẽ bỏ sót các lỗi tranh chấp khóa SQLite và bão hòa CPU. Mô hình **2 tầng (Load 660 s chọn lọc theo `git diff` cho commit + Stress/Spike ban đêm + Retry 1 lần với sàn 15 ms)** giúp giữ chi phí CI ở mức chấp nhận được, hạn chế báo động giả ở vùng millisecond thấp, đồng thời vẫn khóa chặt các nút thắt đã phân tích ở Task 2.

## 9. Giới hạn của đề xuất

- **JMeter và SUT chạy chung trên một máy runner (`07_ai_analysis.md` §6, dòng 237):** Khi tải tăng cao (300 VU ở Stress/Spike), tiến trình JVM của JMeter tranh chấp CPU và bộ nhớ với tiến trình `node backend/server.js`, khiến con số `p95` tuyệt đối phụ thuộc vào phần cứng của runner và không phản ánh độ trễ mạng thực tế (WAN/LAN).
- **Cơ chế `initDatabase()` xóa sạch dữ liệu mỗi lần khởi động (`database.js:117`):** Giúp mỗi lần chạy tái lập cùng điểm xuất phát, nhưng vô tình che giấu suy giảm hiệu năng theo dung lượng dữ liệu tích lũy (như lỗi quét toàn bảng `orders` ở `04_GET_my_orders`) nếu kịch bản Load chỉ chạy trong 660 s với lượng đơn hàng nhỏ.
- **Chưa tách bạch độ trễ từng tầng bên trong SUT:** Bộ đo hiện tại chỉ lấy `elapsed` từ JMeter (hộp đen từ phía client) và CPU/RAM tổng tiến trình từ `monitor.csv`, chưa gắn instrumentation đo riêng thời gian truy vấn SQLite hay độ trễ event-loop của Node.js để tự động chỉ ra hàm gây chậm khi gắn cờ hồi quy.
- **Phụ thuộc một nút self-hosted runner:** Nếu nhiều PR merge liên tiếp vào `main`, hàng đợi chạy Load ~11,5 phút/lần có thể bị trễ (cần gộp nhóm commit khi hàng đợi đầy).

## 10. Ghi chú nguồn

<!-- Ghi rõ ý nào lấy từ đâu: SV tự nghĩ / phiên thảo luận / Claude Code / tài liệu (kèm link). Số liệu dẫn từ file nào. -->

- **Dữ kiện kiến trúc SUT, môi trường chạy và thông số kịch bản:** Lấy từ `HW05/notes/sut_recon.md` (commit SUT `de0f48f`, cổng `3000`, `backend/package.json` khai báo `"express": "^5.2.1"`, SQLite rollback journal mặc định, thiếu index `orders(user_id)` và `users(email)`, thông số máy `LAPTOP-NFIGFMR1` 12 nhân / 16 luồng, JMeter 5.6.3, JDK 25.0.3), `HW05/appendix/ai-outputs/step8/08_ai_optimizations.md` (`initDatabase()` tại `database.js:117`), `HW05/appendix/ai-outputs/step7/07_ai_analysis.md` (§2.1 lưu ý bảng gộp Stress chỉ dùng tham khảo, §6 dòng 237 về JMeter chạy chung máy với SUT và định nghĩa nút thắt `B1–B5`), `HW05/perf_plan.json` (cấu hình thực tế Load ramp 60 s / duration 660 s; Spike nền 50 VU, tăng 250 VU trong 5 s tại `t = 180 s`, giữ 120 s, tổng 600 s) và `HW05/CLAUDE.md` (§3, §5, §5b: quy ước tên file test plan, lỗi `statistic_window = 20000`).
- **Bộ ngưỡng hiệu năng:** Kế thừa từ `HW05/analysis/task2_review_sv.md` (Mục 3: các ngưỡng `T1–T7` và trần RAM `Working Set ≤ 230 MB`, `Private Bytes ≤ 250 MB`).
- **Số liệu thực đo làm baseline, ví dụ kiểm chứng và dung lượng `.jtl`:** Lấy từ `HW05/runs/23120255_Load_20261129_20261129T234328/stats_truth.md` (`Total p95 = 10,00 ms`, `req/s = 21,854`, `03_POST_checkout p95 = 12,00 ms`, dao động theo phút `9,0–10,5 ms`), `HW05/runs/23120255_Stress_20261129_20261130T000147/stats_truth.md` (`Total p95 = 222,00 ms`, `req/s = 278,089`, `Total p95` tăng từ `84,0 ms` lên `391,0 ms` và `04_GET_my_orders p95` tăng từ `82,0 ms` lên `421,0 ms` ở cửa sổ 300 VU) và kích thước file `.jtl` thực tế trong `HW05/runs/` (Load `2,19 MB`, Stress `28,3 MB`, Stress mở rộng `39,6 MB`, Soak `40,1 MB`).
- **Các ý thiết kế mô hình CPT (phân tầng theo đường dẫn `paths-filter`, dùng self-hosted runner cố định, sàn chống nhiễu `15 ms`, cơ chế retry 1 lần, bảng bước lưu đồ và phân tích đánh đổi):** SV tự đề xuất dựa trên đặc thù kiến trúc repo `eshop-sut` và dữ liệu thực nghiệm đo được ở bài làm.
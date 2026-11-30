# Task 3 – Đề xuất mô hình Continuous Performance Testing (G9.6)

> 🔒 Toàn bộ nội dung do em (Lê Tấn Hiệp – 23120255) tự viết. AI chỉ dựng khung trống này.
> Lưu đồ Mermaid ở mục 2 do Claude Code vẽ **đúng theo bảng bước em viết ở mục 2.1**, không thêm bước.
> Yêu cầu của đề (Task 3): mô hình theo dõi commit của SUT, quyết định có chạy perf test không, gắn cờ hồi quy p95; có lưu đồ và thảo luận đánh đổi (chi phí, báo động giả).

## 0. Bối cảnh áp dụng

| Mục | Nội dung |
|---|---|
| SUT / repo được theo dõi | Repo `eshop-sut` (`tkob-team/eshop-sut`, nhánh `main`, hiện tại tại commit `de0f48f`), dịch vụ backend Node.js + Express 5.2.1 + SQLite (`backend/server.js`, `backend/database.js`, cổng `3000`). |
| Nơi chạy pipeline | GitHub Actions workflow đặt trong repo SUT (`.github/workflows/perf-regression.yml`) kích hoạt theo sự kiện Git trên nhánh `main` và lịch định kỳ. |
| Môi trường chạy perf test | **Self-hosted runner** cố định cấu hình phần cứng (tương đương môi trường đo chuẩn: Windows/Linux 12 nhân / 16 luồng, 16 GB RAM, JDK 25, Apache JMeter 5.6.3), khởi động mới backend (`node backend/server.js`) trên runner để tránh sai lệch CPU/RAM so với GitHub-hosted runner dùng chung. |
| Bộ test dùng lại từ bài này | Bộ test plan JMeter tại `HW05/testplans/` cùng 3 file dữ liệu `HW05/data/{users,orders,lockout_users}.csv`, phủ workflow C (`01_POST_login` → `02_GET_products` → `03_POST_checkout` → `04_GET_my_orders`) kèm `setUp Thread Group` đăng ký user (`00_setup_*`) và luồng kiểm thử lockout (`L1–L4`):<br>- Mức nhanh (PR / commit): `23120255_Load_20261129.jmx` (50 VU, 10 phút).<br>- Mức đầy đủ (định kỳ / trước release): `23120255_Load_20261129.jmx` + `23120255_Stress_20261129.jmx` (50 → 300 VU, 12 phút) + `23120255_Spike_20261130.jmx` (50 → 300 → 50 VU, 10 phút). |
| Baseline lấy từ đâu | Số đo chuẩn từ commit `de0f48f` lưu trong `HW05/runs/23120255_Load_20261129_20261129T234328/stats_truth.json` (và `stats_truth.md`: `Total p95 = 10,00 ms`, `req/s = 21,854`; từng label `p95 = 5–12 ms`) làm baseline ban đầu, sau đó cập nhật theo từng commit đạt chuẩn trên nhánh `main`. |

## 1. Mô hình tổng quan

Mô hình Continuous Performance Testing (CPT) cho `eshop-sut` hoạt động theo cơ chế **chọn lọc theo vùng thay đổi (change-impact gating)** kết hợp **kiểm thử phân tầng (tiered execution)** để vừa bắt sớm hồi quy hiệu năng ngay khi ghép mã vào `main`, vừa không làm nghẽn quy trình phát triển bằng các bài tải nặng kéo dài hàng chục phút.

Cụ thể, hệ thống gồm 4 khối nối tiếp nhau:
1. **Bộ theo dõi & phân loại thay đổi (Change Watcher & Gate):** Lắng nghe sự kiện trên nhánh `main` (merge Pull Request hoặc push trực tiếp) và lịch chạy đêm (`nightly`). Pipeline lấy danh sách file thay đổi (`git diff`), đối chiếu với bản đồ thành phần của `eshop-sut` (`backend/`, `frontend-web/`, `frontend-admin/`, `frontend-mobile/`, tài liệu) để quyết định **Bỏ qua**, **Chạy rút gọn (Load 10 phút)** hay **Chạy đầy đủ (Load + Stress + Spike)**.
2. **Bộ dựng môi trường sạch & thực thi JMeter (Isolated Runner & Executor):** Trước mỗi lượt chạy, runner dừng tiến trình cũ, khởi động lại `node backend/server.js` để kích hoạt `initDatabase()` (`database.js:115`) đưa SQLite về trạng thái seed sạch, chạy JMeter chế độ CLI (`-n -t ... -l result.jtl`), đồng thời thu thập log tài nguyên tiến trình (`monitor.csv` theo PID backend và JMeter) và tính chỉ số trực tiếp từ `.jtl` gốc (tránh lỗi cắt cửa sổ `statistic_window = 20000` của HTML report mặc định).
3. **Bộ phân tích hồi quy & đối chiếu ngưỡng (Regression Analyzer):** Đọc file `stats_truth.json` mới sinh ra, kiểm tra điều kiện hợp lệ của lượt chạy (số lượng mẫu, quy mô bảng `orders`, mức tải đạt được), rồi so sánh `p95` (từng label và `Total`), thông lượng `req/s`, tỉ lệ lỗi và CPU/RAM tiến trình với bản baseline của commit liền trước trên `main` theo bộ ngưỡng đã chốt ở Task 2.
4. **Bộ phản hồi & cập nhật baseline (Reporter & Baseline Store):** Xuất tóm tắt kết quả lên PR / Commit Status và thông báo cảnh báo khi phát hiện hồi quy; nếu lượt chạy đạt chuẩn trên `main`, hệ thống lưu trữ `.jtl`, `stats_truth.json`, `monitor.csv` và cập nhật con trỏ `baseline/latest.json` cho các lần kiểm tra tiếp theo.

## 2. Lưu đồ

### 2.1 Bảng bước (nguồn để vẽ lưu đồ)

| Mã | Loại (bắt đầu / hành động / quyết định / kết thúc) | Nội dung bước | Nếu Có → | Nếu Không → |
|---|---|---|---|---|
| S1 | bắt đầu | Nhận sự kiện kích hoạt pipeline (push/merge vào `main` hoặc lịch nightly) | S2 | – |
| S2 | quyết định | Kích hoạt từ lịch chạy định kỳ nightly? | S6 | S3 |
| S3 | hành động | Lấy danh sách file thay đổi của commit bằng `git diff` | S4 | – |
| S4 | quyết định | Commit có sửa file trong `backend/**` hoặc cấu hình runtime gốc (`package*.json`)? | S5 | S15 |
| S5 | hành động | Chọn bộ chạy rút gọn: kịch bản Load (`23120255_Load_20261129.jmx`, 50 VU, 10 phút) | S7 | – |
| S6 | hành động | Chọn bộ chạy đầy đủ: Load (`23120255_Load_20261129.jmx`) + Stress (`23120255_Stress_20261129.jmx`) + Spike (`23120255_Spike_20261130.jmx`) | S7 | – |
| S7 | hành động | Khởi động lại `node backend/server.js` trên self-hosted runner để reset SQLite về seed sạch | S8 | – |
| S8 | hành động | Chạy JMeter CLI sinh `.jtl`, ghi `monitor.csv` và tính `stats_truth.json` từ toàn bộ `.jtl` | S9 | – |
| S9 | quyết định | Vi phạm ngưỡng cứng (tỉ lệ lỗi vượt ngưỡng, `p95` vượt trần SLA hoặc CPU/RAM vượt trần)? | S12 | S10 |
| S10 | quyết định | `p95` tăng > 20% (với `p95 > 15 ms`) hoặc `req/s` giảm > 10% so với baseline? | S11 | S14 |
| S11 | hành động | Chạy lại 1 lần (retry) trên môi trường sạch để loại nhiễu dao động nhất thời | S12 | – |
| S12 | quyết định | Lần chạy lại vẫn vi phạm ngưỡng hồi quy hoặc ngưỡng cứng? | S13 | S14 |
| S13 | hành động | Gắn cờ hồi quy (`PERF_REGRESSION`), gửi cảnh báo kèm bảng so sánh label lên PR/commit và giữ nguyên baseline cũ | S16 | – |
| S14 | hành động | Đánh dấu đạt (`PASS`), lưu artifact và cập nhật `baseline/latest.json` nếu chạy trên `main` | S16 | – |
| S15 | hành động | Ghi nhận bỏ qua perf test (`SKIPPED – no backend change`) | S16 | – |
| S16 | kết thúc | Kết thúc pipeline | – | – |

<!-- Thêm/bớt dòng tuỳ ý. Bước hành động chỉ điền cột "Nếu Có" làm bước kế tiếp. -->

### 2.2 Lưu đồ Mermaid

<!-- Claude Code vẽ từ bảng 2.1 sau khi em commit bảng. -->

```mermaid
%% <CC vẽ theo bảng 2.1>
```

## 3. Kích hoạt (watch commit)

| Câu hỏi | Em chọn | Lý do |
|---|---|---|
| Sự kiện nào kích hoạt pipeline? | `push` (sau khi merge PR hoặc push trực tiếp) và `pull_request` nhắm vào `main` (chạy mức rút gọn cho PR đụng `backend/**`), kết hợp `schedule` (cron định kỳ). | Bắt hồi quy ngay trước hoặc vừa khi mã nguồn hợp nhất vào nhánh chính, tránh để nhiều commit chồng chất mới đo khiến khó khoanh vùng commit gây chậm. |
| Nhánh nào được theo dõi? | Duy nhất nhánh **`main`** (và các PR mở nhắm vào `main`). Bỏ qua các nhánh thử nghiệm cá nhân hoặc nhánh cũ như `usability-tunnel` (HW03). | Nhánh `main` là nguồn sự thật duy nhất phát hành SUT; theo dõi mọi nhánh nháp sẽ gây quá tải self-hosted runner trong khi commit nháp chưa ổn định. |
| Có lịch chạy định kỳ không? | **Có** – chạy định kỳ hằng đêm (`02:00` sáng) cho commit mới nhất trên `main` (chỉ chạy nếu trong 24 giờ qua có commit mới vào `backend/**`). | Các bài Stress (12 phút) và Spike (10 phút) quá nặng để chạy trên từng commit ban ngày; chạy đêm giúp kiểm tra điểm gãy tải đỉnh và khả năng hồi phục sau spike mà không chặn tiến độ dev. |

## 4. Quyết định có chạy perf test cho một commit

| Điều kiện | Kết quả quyết định | Căn cứ (file/đường dẫn trong SUT, dữ kiện bài này) |
|---|---|---|
| Commit chỉ sửa tài liệu, ghi chú, script bài tập hoặc giao diện tĩnh không gọi/đổi backend: `*.md`, `frontend-web/**`, `frontend-admin/**`, `frontend-mobile/**`, `run_servers.sh`, `reset_db.ps1`, `run_sv_cases.ps1` | **Bỏ qua (`SKIP`)** | Bộ test JMeter ở HW05 gọi trực tiếp REST API của backend (`http://localhost:3000/api/*`); thay đổi ở React/Expo frontend hoặc file `.md` không tác động tới thời gian xử lý của tiến trình `node backend/server.js`. |
| Commit sửa mã nguồn backend, schema/truy vấn CSDL hoặc dependency của backend: `backend/server.js`, `backend/database.js`, `backend/package.json`, `backend/package-lock.json`, `package-lock.json` | **Chạy rút gọn (`Load`)** | `backend/server.js` chứa toàn bộ logic 4 endpoint workflow C (`/api/login`, `/api/products`, `/api/checkout`, `/api/orders/my-orders`) và `backend/database.js` quản lý kết nối SQLite, index và seed dữ liệu. Mọi thay đổi ở đây đều có nguy cơ tạo nút thắt CPU/SQLite như đã phân tích ở Task 2 (`O1–O9`). |
| Kích hoạt theo lịch định kỳ `nightly` (khi `main` có commit mới ở `backend/**`) hoặc gắn nhãn thủ công `run-full-perf` / chuẩn bị gắn tag release | **Chạy đầy đủ (`Load + Stress + Spike`)** | Bài `Load` (50 VU, ~22 req/s) chỉ kiểm tra vùng tải bình thường, không phát hiện được lỗi bão hòa 1 luồng V8 hay phình bảng `orders` khi tải cao (300 VU ở `Stress` và cú sốc 50 → 300 VU ở `Spike`). |

**Cách áp dụng & xử lý trường hợp không chắc:** Pipeline dùng bộ lọc đường dẫn (`paths-filter`) trên danh sách file trả về từ `git diff`. Nếu commit sửa đồng thời cả frontend và `backend/**`, quy tắc ưu tiên mức cao hơn (**Chạy rút gọn**). Nếu có file mới thêm vào thư mục gốc của `eshop-sut` chưa nằm trong danh sách loại trừ rõ ràng, pipeline mặc định **chọn chạy rút gọn (`Load`)** theo nguyên tắc an toàn (thà tốn 10 phút chạy Load còn hơn bỏ lọt hồi quy).

## 5. Chạy gì

| Mức chạy | Kịch bản / cấu hình | Thời lượng | Khi nào dùng |
|---|---|---|---|
| **Mức 1 – Rút gọn (Commit / PR Gate)** | `HW05/testplans/23120255_Load_20261129.jmx` (50 VU chính + 1 VU lockout `L1–L4`, ramp-up 30 s, think time chuẩn, kèm `setUp Thread Group` đăng ký 400 + 20 user từ `HW05/data/*.csv`), chạy ở chế độ non-GUI (`-n`) + `monitor.csv` 1 s/mẫu. | **~10 phút** (600 s steady + ~30 s khởi động/setup) | Mọi PR hoặc commit trên `main` có chạm tới `backend/**` hoặc `package*.json`. |
| **Mức 2 – Đầy đủ (Nightly / Pre-release)** | Chạy tuần tự 3 kịch bản (restart backend trước mỗi kịch bản):<br>1. `23120255_Load_20261129.jmx` (50 VU)<br>2. `23120255_Stress_20261129.jmx` (50 → 300 VU, +50 VU mỗi 120 s)<br>3. `23120255_Spike_20261130.jmx` (50 VU → tăng vọt 300 VU trong 120 s → hạ về 50 VU) | **~33 phút** tổng cộng (~10 phút Load + ~12 phút Stress + ~10 phút Spike + thời gian reset/tính toán) | Chạy định kỳ ban đêm khi có thay đổi backend trong ngày, hoặc chạy thủ công trước khi chốt phiên bản phát hành. |

*(Ghi chú: Kịch bản `23120255_Soak_20261130.jmx` 15 phút ở 200 VU chỉ chạy theo yêu cầu riêng trước release lớn vì cần theo dõi suy giảm dài hạn theo quy mô bảng `orders`.)*

## 6. Phát hiện hồi quy p95

| Mục | Nội dung |
|---|---|
| Chỉ số so sánh | So sánh **cả hai**: `p95` của **từng label workflow chính** (`01_POST_login`, `02_GET_products`, `03_POST_checkout`, `04_GET_my_orders`) và `p95` của **`Total`** (loại trừ `00_setup_*` và `L1–L4` khỏi đánh giá thông lượng chính), tính từ toàn bộ `.jtl` gốc (không dùng `html/statistics.json` mặc định khi mẫu > 20.000). |
| Baseline | Kết quả `stats_truth.json` của commit gần nhất đã `PASS` trên `main` chạy cùng kịch bản và cùng quy mô dữ liệu khởi tạo (422 dòng `users`, 5 dòng `products`, 0 dòng `orders` ban đầu). |
| Quy tắc gắn cờ | Gắn cờ hồi quy (`PERF_REGRESSION`) khi xảy ra **bất kỳ** điều kiện nào sau đây:<br>1. **Hồi quy tương đối:** `p95` của `Total` hoặc bất kỳ label workflow nào tăng **`> 20%`** so với baseline **VÀ** mức `p95` mới **`> 15 ms`** (sàn chống nhiễu cho các endpoint vốn chỉ 5–6 ms), **HOẶC** thông lượng `req/s` giảm **`> 10%`** so với baseline.<br>2. **Vi phạm ngưỡng cứng (SLA):** `p95 > 50 ms` (ở Load) hoặc `p95 > 500 ms` (ở Stress/Spike), tỉ lệ lỗi vượt ngưỡng (`> 0%` ở Load, `> 1%` ở Stress), hoặc CPU backend trung bình `> 2%` / đỉnh `> 4%` ở Load, RAM `Working Set > 230 MB` hoặc `Private Bytes > 250 MB`. |
| Liên hệ ngưỡng đã chốt ở Task 2 | Áp dụng trực tiếp bộ ngưỡng đã chốt tại **Mục 3 của `HW05/analysis/task2_review_sv.md`**:<br>- **`T1–T2` (Load):** `p95 ≤ 50 ms`, `p99 ≤ 100 ms`, `CPU backend TB ≤ 2%` (đỉnh `≤ 4%`).<br>- **`T3` & `T4` (Stress & lỗi):** `p95 ≤ 500 ms` mỗi label; lỗi `0%` ở tải bình thường, `≤ 1%` ở tải đỉnh.<br>- **`T5` (Thông lượng):** `≥ 400 req/s` với `p95 ≤ 500 ms` ở Stress.<br>- **`T6` (Điều kiện quy mô dữ liệu):** So sánh chỉ hợp lệ khi cố định quy mô dữ liệu khởi tạo (tránh hiệu ứng phình bảng `orders` tới ~70.000 dòng như ở Soak).<br>- **`T7` (Cờ hồi quy):** `p95` tăng `> 20%` hoặc `req/s` giảm `> 10%` so với baseline cùng cấu hình.<br>- **`Endurance (RAM)`:** `Working Set ≤ 230 MB`, `Private Bytes ≤ 250 MB`. |
| Cách giảm nhiễu trước khi kết luận | 1. **Cố định môi trường & dữ liệu:** Restart backend (`initDatabase()`) trước mỗi lượt chạy trên cùng một self-hosted runner, không chạy tác vụ nền nặng song song.<br>2. **Sàn trễ tối thiểu (`15 ms`) + loại phút đuôi lẻ:** Do `p95` ở Load rất thấp (`5–12 ms`), mức tăng 2 ms (ví dụ `5 ms → 7 ms`, tức +40%) chỉ là nhiễu lịch trình OS/V8 nên chỉ xét cờ `+20%` khi `p95 > 15 ms` (hoặc tổng `p95` vượt `12 ms`).<br>3. **Xác nhận lại 1 lần (Retry 1x):** Khi lần chạy đầu chạm cờ hồi quy tương đối, pipeline tự restart backend và chạy lại 1 lần; chỉ gắn cờ khi cả 2 lần đều vượt ngưỡng. |
| Khi gắn cờ thì làm gì | Đánh dấu check run trên commit/PR là thất bại (`PERF_REGRESSION`), đăng bình luận bảng đối chiếu `Baseline vs Current` theo từng label, **không cập nhật** `baseline/latest.json`, và mở/cập nhật GitHub Issue gắn nhãn `performance-regression` kèm commit SHA thủ phạm. |

**Ví dụ áp quy tắc lên số đo thật của bài này:**

- **Trường hợp 1 – Nhiễu tự nhiên trong phiên ổn định (Không gắn cờ):** Trong lượt chạy Load chuẩn (`HW05/runs/23120255_Load_20261129_20261129T234328/stats_truth.md`, bảng *Timeline theo phút*), `p95` toàn phiên đạt **`10,00 ms`**, và qua 10 phút đầu (`0–600 s`) chỉ dao động trong khoảng **`9,0–10,5 ms`** (chênh lệch lớn nhất `1,5 ms` ≈ `16,7%`, dưới ngưỡng cờ `20%` và dưới sàn `15 ms`; phút 11 chỉ có 72 mẫu lẻ cuối phiên với `p95 = 11,0 ms`). Nếu một commit mới cho kết quả Load `Total p95 = 11,0 ms` và `03_POST_checkout p95 = 13,0 ms` (so với baseline `12,0 ms` trong `stats_truth.md`), quy tắc không gắn cờ báo động giả.
- **Trường hợp 2 – Mô phỏng suy giảm do truy vấn không có index khi dữ liệu tích lũy (Gắn cờ hồi quy):** Nếu một commit làm giảm hiệu năng truy vấn hoặc không reset dữ liệu khiến trạng thái giống nửa sau của lượt Soak (`HW05/runs/23120255_Soak_20261130_20261130T005330/stats_truth.md`, bảng *Theo cửa sổ 60 s*), tại cửa sổ `480–540 s`, `p95` của `04_GET_my_orders` tăng lên **`126,0 ms`** (so với `12,0 ms` ở cửa sổ `0–60 s` — tăng **+950%**, vượt xa ngưỡng `+20%` và sàn `15 ms`), đồng thời thông lượng giảm từ `349,82 req/s` (`60–120 s`) xuống `333,40 req/s` và tiếp tục tụt xuống **`263,67 req/s`** ở `840–900 s` (giảm **24,6%**, vượt ngưỡng giảm `> 10%`). Quy tắc sẽ gắn cờ `PERF_REGRESSION` ngay lập tức.

## 7. Báo kết quả

| Mục | Nội dung |
|---|---|
| Kênh báo | - **GitHub Pull Request / Commit Check (`Checks` tab & PR comment):** Tóm tắt trạng thái (`PASS` / `PERF_REGRESSION` / `SKIPPED`) ngay tại commit/PR.<br>- **GitHub Issues:** Tự động tạo hoặc cập nhật issue cảnh báo khi `PERF_REGRESSION` xảy ra trên `main` (tương tự cách quản lý bug ở các issue `#275`, `#278–#283`). |
| Nội dung báo cáo gồm | 1. Commit SHA hiện tại vs Commit SHA baseline và loại bài chạy (`Load` / `Full`).<br>2. Bảng so sánh theo từng label (`01_POST_login`, `02_GET_products`, `03_POST_checkout`, `04_GET_my_orders`, `Total`): `count`, `error %`, `p50`, `p95` (baseline, hiện tại, `% thay đổi`), `p99`, `req/s`.<br>3. Chỉ số tài nguyên tiến trình `node backend/server.js` từ `monitor.csv` (`CPU TB %`, `CPU max %`, `Working Set max MB`, `Private Bytes max MB`).<br>4. Đường dẫn tải artifact thô (`.jtl`, `stats_truth.json`, `monitor.csv`, `html_full/`). |
| Lưu kết quả/baseline ở đâu | - **GitHub Actions Artifacts (lưu 30–90 ngày):** Lưu toàn bộ thư mục chạy gồm `.jtl` gốc (28–40 MB cho Stress/Soak), `html_full/`, `monitor.csv`, `backend.out.log`.<br>- **Kho lưu trữ nhẹ trong repo hoặc branch riêng (`perf-baselines/main.json`):** Chỉ commit các file tóm tắt nhỏ (`stats_truth.json`, < 20 KB) để tránh làm phình lịch sử Git như khi commit file `.jtl` lớn. |
| Có chặn merge/deploy không | - **Trên PR vào `main`:** Không chặn cứng merge nếu chỉ chạm cảnh báo mềm, nhưng **chặn merge** nếu vi phạm ngưỡng cứng (`error % > 0%` ở Load hoặc `p95 > 50 ms`).<br>- **Sau khi merge vào `main` (CD):** **Chặn deploy tự động** lên môi trường staging/production nếu pipeline gắn cờ `PERF_REGRESSION` (sau khi đã retry 1 lần), yêu cầu dev xác nhận hoặc rollback commit. |

## 8. Đánh đổi

### 8.1 Chi phí

| Yếu tố chi phí | Ước lượng / căn cứ | Cách em giảm |
|---|---|---|
| **Thời gian chạy CI/CD trên mỗi commit** | Chạy đủ 3 kịch bản (Load 10 phút + Stress 12 phút + Spike 10 phút) mất **~33 phút/lần**. Nếu chạy cho mọi commit sẽ làm nghẽn hàng đợi CI. | Phân tầng theo đường dẫn file (`Mục 4`): bỏ qua hoàn toàn commit chỉ sửa frontend/docs; commit sửa `backend/**` ban ngày chỉ chạy `Load` (~10 phút); dồn `Stress + Spike` sang lịch `nightly` ban đêm. |
| **Hạ tầng máy chạy (Self-hosted runner)** | Dùng GitHub-hosted runner (2 vCPU chia sẻ) rẻ nhưng nhiễu CPU lớn, không tái lập được số liệu đo trên máy 12 nhân / 16 luồng. Duy trì 1 máy self-hosted riêng tốn chi phí phần cứng/điện vận hành. | Tận dụng máy lab/server nội bộ cố định cấu hình làm self-hosted runner, chỉ bật job perf test tuần tự (concurrency = 1) và ngủ/giải phóng tài nguyên ngoài giờ chạy. |
| **Dung lượng lưu trữ `.jtl` và HTML report** | Theo số đo thực tế trong `HW05/runs/`: file `.jtl` của Load nhỏ (~1,5 MB), nhưng Stress là **28,5 MB**, Stress mở rộng **39,9 MB**, Soak **40,4 MB** (`HW05/CLAUDE.md` §5, mục `SZ`); kèm thư mục `html_full/` sẽ tốn hàng trăm MB nếu lưu trực tiếp vào Git. | Không commit `.jtl` vào nhánh code chính; nén `.zip` đẩy lên GitHub Actions Artifact có thời hạn lưu trữ (30 ngày) và chỉ lưu `stats_truth.json` (~10 KB) làm lịch sử baseline. |

### 8.2 Báo động giả và bỏ sót

| Tình huống | Nguyên nhân | Cách em xử lý |
|---|---|---|
| **Báo động giả (False Alarm):** Pipeline gắn cờ `PERF_REGRESSION` dù code backend không chậm đi | 1. **Nhạy quá mức ở độ trễ thấp:** Ở bài Load (`stats_truth.md`), `02_GET_products` có `p95 = 5 ms`; chỉ cần tăng 1,5 ms do GC của V8 hoặc OS scheduler là đã vượt `+20%`.<br>2. **Nhiễu tài nguyên máy chạy:** JMeter và SUT chạy chung một máy (như đã ghi nhận ở `sut_recon.md` §8) hoặc có tiến trình nền chiếm CPU nhất thời.<br>3. **Lệch số mẫu cửa sổ:** So sánh nhầm `html/statistics.json` (chỉ lấy 20.000 mẫu cuối do `statistic_window = 20000`) với toàn bộ `.jtl`. | 1. Đặt sàn độ trễ tối thiểu `p95 > 15 ms` mới áp quy tắc `+20%`.<br>2. Chạy trên self-hosted runner cô lập và áp dụng cơ chế **retry 1 lần** trước khi kết luận hồi quy.<br>3. Luôn tính chỉ số từ toàn bộ `.jtl` (`stats_truth.json`) hoặc truyền `statistic_window = -1`. |
| **Bỏ sót hồi quy (False Negative):** Code chậm đi nhưng pipeline vẫn báo `PASS` | 1. **Chỉ chạy Load 50 VU ban ngày:** Các lỗi tranh chấp khóa ghi SQLite (`B3` ở Task 2) hoặc bão hòa 1 luồng CPU V8 (`B1`, trần `6,25%` trên máy 16 luồng) chưa bộc lộ ở 50 VU (`CPU TB = 0,46%`, `p95 = 10 ms`), chỉ nổ ra từ 250–300 VU.<br>2. **Reset DB về 0 đơn hàng mỗi lần chạy:** `initDatabase()` (`database.js:115`) xóa sạch bảng `orders` khi khởi động, nên bài Load ngắn không phát hiện được lỗi thiếu index `orders(user_id)` (lỗi này chỉ lộ rõ ở Soak khi `orders` tăng lên ~70.000 dòng).<br>3. **Bỏ qua commit ngoài `backend/**`:** Nếu cấu hình môi trường hoặc script khởi động ở thư mục gốc thay đổi làm giảm hiệu năng nhưng bị bộ lọc bỏ qua. | 1. Bổ sung lượt chạy `Stress` (lên tới 300 VU) và `Spike` vào lịch `nightly` hằng đêm để bắt lỗi bão hòa tải cao.<br>2. Bổ sung một bước seed sẵn dữ liệu mẫu (ví dụ 20.000–50.000 dòng `orders` giả lập) trong kịch bản kiểm tra định kỳ hoặc chạy Soak trước release để phát hiện hồi quy truy vấn theo quy mô dữ liệu.<br>3. Đưa các file cấu hình ở thư mục gốc (`package*.json`, script khởi động) vào danh sách kích hoạt kiểm thử. |

**Nhận xét chung về cân bằng đánh đổi:** Với một ứng dụng quy mô vừa như `eshop-sut` (Node.js đơn tiến trình + SQLite), chạy đủ Stress/Soak trên từng commit là lãng phí vì phần lớn commit không chạm tới điểm nghẽn tải cao, nhưng nếu chỉ chạy Smoke 1 phút thì sẽ bỏ sót hoàn toàn các lỗi khóa SQLite và phình bảng `orders`. Mô hình **2 tầng (Load 10 phút chọn lọc theo `git diff` cho commit + Stress/Spike ban đêm + Retry 1 lần với sàn 15 ms)** giúp giữ chi phí CI ở mức chấp nhận được, hạn chế báo động giả do dao động ở mức millisecond thấp, đồng thời vẫn khóa chặt các nút thắt đã nhận diện ở Task 2.

## 9. Giới hạn của đề xuất

- **JMeter và SUT chạy chung trên một máy runner (`sut_recon.md` §8):** Khi tải tăng cao (300 VU ở Stress/Spike), tiến trình JVM của JMeter tranh chấp CPU và bộ nhớ với tiến trình `node backend/server.js`, khiến con số `p95` tuyệt đối phụ thuộc chặt vào phần cứng của runner và không phản ánh độ trễ mạng thực tế (WAN/LAN).
- **Cơ chế `initDatabase()` xóa sạch dữ liệu mỗi lần khởi động (`database.js:115`):** Giúp mỗi lần chạy tái lập cùng điểm xuất phát, nhưng vô tình che giấu suy giảm hiệu năng theo dung lượng dữ liệu tích lũy (như lỗi quét toàn bảng `orders` ở `04_GET_my_orders`) nếu kịch bản Load chỉ chạy trong 10 phút với lượng đơn hàng nhỏ.
- **Chưa tách bạch độ trễ từng tầng bên trong SUT:** Bộ đo hiện tại chỉ lấy `elapsed` từ JMeter (hộp đen từ phía client) và CPU/RAM tổng tiến trình từ `monitor.csv`, chưa gắn instrumentation đo riêng thời gian truy vấn SQLite hay độ trễ event-loop của Node.js để tự động chỉ ra hàm gây chậm khi gắn cờ hồi quy.
- **Phụ thuộc một nút self-hosted runner:** Nếu nhiều PR merge liên tiếp vào `main`, hàng đợi chạy Load 10 phút/lần có thể bị trễ (cần gộp nhóm commit khi hàng đợi đầy).

## 10. Ghi chú nguồn

<!-- Ghi rõ ý nào lấy từ đâu: SV tự nghĩ / phiên thảo luận / Claude Code / tài liệu (kèm link). Số liệu dẫn từ file nào. -->

- **Dữ kiện kiến trúc SUT & môi trường chạy:** Lấy từ `HW05/notes/sut_recon.md` (commit SUT `de0f48f`, cổng `3000`, `initDatabase()` tại `database.js:115`, SQLite rollback journal mặc định, thiếu index `orders(user_id)` và `users(email)`, thông số máy `LAPTOP-NFIGFMR1` 12 nhân / 16 luồng, JMeter 5.6.3, JDK 25) và `HW05/CLAUDE.md` (§3, §5, §5b: quy ước tên file test plan `23120255_<Scenario>_<YYYYMMDD>.jmx`, lỗi `statistic_window = 20000`, dung lượng file `.jtl`).
- **Bộ ngưỡng hiệu năng và phân tích nút thắt:** Kế thừa từ `HW05/analysis/task2_review_sv.md` (Mục 3: các ngưỡng `T1–T7` và trần RAM `Working Set ≤ 230 MB`, `Private Bytes ≤ 250 MB`; Mục 4: các nút thắt `B1–B5` và đề xuất `O1–O9`).
- **Số liệu thực đo làm baseline và ví dụ kiểm chứng:** Lấy từ `HW05/runs/23120255_Load_20261129_20261129T234328/stats_truth.md` (`Total p95 = 10,00 ms`, `req/s = 21,854`, `03_POST_checkout p95 = 12,00 ms`, dao động theo phút `9,0–10,5 ms`) và `HW05/runs/23120255_Soak_20261130_20261130T005330/stats_truth.md` (`04_GET_my_orders p95` tăng từ `12,0 ms` lên `126,0 ms` và `374,0 ms`, `req/s` giảm từ `349,82` xuống `263,67 req/s`).
- **Thiết kế mô hình CPT, quy tắc gating theo đường dẫn, bảng bước lưu đồ và phân tích đánh đổi:** SV tự xây dựng dựa trên đặc thù repo `eshop-sut` và kết quả thực nghiệm của bài làm.
# Task 2 – Review kết quả phân tích và đề xuất tối ưu của AI

> 🔒 Toàn bộ nội dung do em (Lê Tấn Hiệp – 23120255) tự viết. AI chỉ dựng khung trống này.
> Bản AI được review (đã đóng băng, không sửa):
> - Bước 7 – phân tích + ngưỡng: `appendix/ai-outputs/step7/` (commit 5c55523)
> - Bước 8 – đề xuất tối ưu: `appendix/ai-outputs/step8/` (commit d365afb)

## 1. Nguồn dữ kiện dùng để đối chiếu

| Mã | Nguồn | Đường dẫn / lệnh | Dùng để kiểm |
|---|---|---|---|
| N1 | Bảng `stats_truth` và file `.jtl` gốc của 5 lượt chạy | `HW05/runs/23120255_<Scenario>_*/stats_truth.md` và `*.jtl` | Kiểm chứng tổng mẫu, lỗi, `mean`, `min`, `max`, `p50/p90/p95/p99`, `req/s` toàn phiên và theo cửa sổ thời gian. |
| N2 | Log tài nguyên tiến trình (`monitor.csv`) của 5 lượt chạy | `HW05/runs/23120255_<Scenario>_*/monitor.csv` (lấy mẫu 1 s theo PID `backend` và `jmeter`) | Kiểm chứng mức CPU (`cpu_pct_machine`) và RAM (`working_set_mb`, `private_mb`) theo từng giai đoạn tải. |
| N3 | Báo cáo HTML JMeter (`html/` và `html_full/`) | `HW05/runs/*/html/statistics.json` và `html_full/statistics.json` | Kiểm chứng nguyên nhân lệch percentile khi số mẫu vượt `statistic_window = 20000`. |
| N4 | Mã nguồn Backend SUT tại commit `de0f48f` | `../eshop-sut/backend/server.js`, `../eshop-sut/backend/database.js` | Kiểm chứng tham chiếu `file:dòng`, schema bảng, câu truy vấn SQL và cơ chế lưu trạng thái. |
| N5 | Ghi chú khảo sát SUT và cấu hình bài làm đã chốt | `HW05/notes/sut_recon.md`, `HW05/CLAUDE.md` | Đối chiếu các giả định (`A8`, `A11`, `A15`), cấu hình kịch bản và nguồn gốc phát hiện. |

<!-- Ví dụ loại nguồn: jtl gốc, stats_truth, monitor.csv, html_full, server.js @ de0f48f -->

## 2. Chỗ AI đọc sai / diễn giải sai số liệu (bước 7)

| # | Khẳng định của AI (trích ngắn) | Vị trí trong 07_ai_analysis.md | Giá trị thật | Nguồn (mã N + lệnh/ô) | Loại sai | Mức ảnh hưởng | Nguồn phát hiện |
|---|---|---|---|---|---|---|---|
| E1 | *"Thông lượng trung bình cả Soak: 311,5 req/s workflow (280432 mẫu tổng / 900 s)"* trong khi bảng §4.1 ghi `Total req/s = 310,52`. | §8 (Endurance threshold) & §4.1 | `280432 / 900 = 311,59 req/s`, và `280432` là tổng `Total` (gồm cả setup + lockout), không phải riêng mẫu workflow; thông lượng thực đo toàn phiên trên JTL là **`310,524 req/s`**. | N1 (`stats_truth` Soak bảng tổng hợp dòng `Total`, cột `count` và `req/s`) | Sai số học, nhầm tập mẫu & mâu thuẫn nội bộ | Nhẹ (chênh ~1 req/s, không đổi kết luận xu hướng) | SV |
| E2 | Bảng ghi `VU = 50 → 300`, nhưng dòng giải thích ngay dưới viết *"Số thread đạt đúng từng bậc (51 → 300)"* mà không giải thích độ lệch 1 thread ở các bậc đầu. | §2.2 (Stress chính) | Bậc `0–120 s` có `max threads = 51` vì cộng thêm **1 thread của Thread Group kiểm thử khóa tài khoản (`L1–L4`)** chạy song song ở đầu lượt; các bậc tiếp theo là `101, 151, 201, 251, 300` (tương tự Stress mở rộng ghi `251, 301, 352, 404, 454, 500`). | N1 (`stats_truth` Stress chính & Stress mở rộng, cột `max threads`) | Diễn giải thiếu chính xác | Nhẹ (dễ gây hiểu nhầm cấu hình VU bậc đầu là 51 thay vì 50) | SV |
| E3 | Quy mức trần CPU của tiến trình backend Node.js vào mức 1 luồng logic (`6,25%` của máy 16 luồng) để giải thích điểm bão hòa. | §0, §2.3, §3.4 & §6 (B1) | `6,25%` (`1/16` luồng) là mức tối đa của riêng main thread JS, nhưng số liệu đo tổng tiến trình `node.exe` trong chính bảng của AI vượt mức này (đỉnh **`8,55%`** ở Stress mở rộng và **`7,99%`** ở Soak) do tiến trình Node còn có các luồng phụ ngoài main event loop. | N2 (`monitor.csv` Stress mở rộng & Soak, cột `cpu_pct_machine` max) | Đồng nhất trần 1 luồng JS với tổng CPU cả tiến trình | Nhẹ (không đổi nhận định bão hòa nhưng giải thích chưa trọn vẹn đỉnh CPU > 6,25%) | SV |

**Ghi chú từng lỗi** (vì sao sai, tính lại thế nào):

- **E1:** Ở mục §8, AI tự lấy `280432 / 900` và làm tròn xuống `311,5 req/s` trong khi phép chia đúng là `311,59 req/s`, đồng thời gọi `280432` là mẫu *workflow* dù đây là tổng `Total` (bao gồm cả `00_setup_*` và `L1–L4`), trong khi ở §4.1 AI đã chép đúng `Total req/s = 310,52` từ `stats_truth`.
- **E2:** Kịch bản Stress chạy đồng thời 2 Thread Group ở đầu phiên: Thread Group chính (`50 VU` ở bậc đầu) và Thread Group kiểm thử khóa tài khoản `L1–L4` (`1 VU`). Vì vậy `max threads` ghi nhận trong `stats_truth` ở bậc đầu là `51` (`50 + 1`), nhưng AI nhận định chung chung là *"đạt đúng từng bậc (51 → 300)"* mà không giải thích nguyên nhân cộng thêm 1 thread phụ.
- **E3:** Trên máy 16 luồng logic, 1 luồng chạy kín chiếm `1/16 = 6,25%`. Tuy nhiên, bảng số liệu ở §3.2 và §4.2 của chính AI ghi nhận `CPU backend max` đạt `8,55%` và `7,99%`, cho thấy tổng CPU của tiến trình `node.exe` không bị chặn cứng ở `6,25%`.

## 3. Review ngưỡng AI đề xuất

| # | Ngưỡng AI đề xuất | Có khớp dữ kiện đo được không | Căn cứ (mã N) | Em giữ / sửa / bỏ | Ngưỡng em chốt |
|---|---|---|---|---|---|
| T1–T2 | Tải bình thường (50 VU, ~22 req/s): `p95 ≤ 50 ms`, `p99 ≤ 100 ms` | Khớp dữ kiện đo được ở Load (`p95 = 5–12 ms`, `p99 = 8–17 ms` theo từng label; Total `p95 = 10 ms`, `p99 = 13 ms`), nhưng thiếu ngưỡng giám sát tài nguyên CPU đi kèm. | N1 (`stats_truth` Load), N2 (`monitor.csv` Load: CPU TB `0,46%`, max `3,53%`) | **Sửa** | Tải bình thường (50 VU, ≈ 22 req/s): **`p95 ≤ 50 ms`, `p99 ≤ 100 ms`, `CPU backend TB ≤ 2%` (đỉnh `≤ 4%`)**. |
| T3 | Tải đỉnh / stress: `p95 ≤ 500 ms` mỗi label (giữ A11) | Khớp: Stress chính đạt `p95 = 391 ms` (max label `my-orders = 421 ms`) ở 300 VU; Stress mở rộng vượt ngưỡng ở 350 VU (`checkout = 514 ms`, `my-orders = 528 ms`). | N1 (`stats_truth` Stress chính & Stress mở rộng), N5 (`A11`) | **Giữ** | Giữ nguyên: **`p95 ≤ 500 ms` mỗi label** làm ranh giới điểm gãy tải đỉnh. |
| T4 | Tỉ lệ lỗi: `0%` ở tải bình thường; `≤ 1%` ở tải đỉnh | Khớp hoàn toàn: Load, Stress chính, Soak, Spike đều đạt `0,00%` lỗi; Stress mở rộng giữ `0,00%` đến hết 400 VU và vượt `1%` tại 450 VU (`4,37%`). | N1 (`stats_truth` 5 lượt chạy) | **Giữ** | Giữ nguyên: **`0%` ở tải bình thường; `≤ 1%` ở tải đỉnh**. |
| T5 | Thông lượng tối thiểu: `≥ 400 req/s` với `p95 ≤ 500 ms` | Khớp: Stress chính đạt `412,1 req/s` (250 VU, `p95 = 84 ms`) và `424,5 req/s` (300 VU, `p95 = 391 ms`); Stress mở rộng đạt đỉnh `464,64 req/s` (300 VU, `p95 = 285 ms`). | N1 (`stats_truth` Stress chính & Stress mở rộng) | **Giữ** | Giữ nguyên: **`≥ 400 req/s` với `p95 ≤ 500 ms`** (vùng vận hành tối ưu ở `250–300 VU`). |
| T6 | Thông lượng bền 15 phút (Soak): `≥ 260 req/s` với `p95 ≤ 400 ms`, `0%` lỗi | Khớp số đo phút cuối Soak (`840–900 s`: `263,7 req/s`, `p95 = 370 ms`, `0%` lỗi, bảng `orders ≈ 70k` dòng), nhưng cần ghi rõ điều kiện quy mô dữ liệu ngay trong ngưỡng. | N1 (`stats_truth` Soak cửa sổ 60 s) | **Giữ (kèm điều kiện)** | Giữ mốc **`≥ 260 req/s` trong 15 phút (`p95 ≤ 400 ms`, `0%` lỗi)** kèm điều kiện: áp dụng khi bảng `orders ≤ 70.000` dòng (khi chưa có index `orders(user_id)`). |
| T7 | Cờ hồi quy: `p95` tăng `> 20%` hoặc `req/s` giảm `> 10%` so với baseline | Dễ gây báo động giả ở tải trung bình/nhẹ: trong Soak 200 VU, ngay giai đoạn đầu (`60–180 s`), `p95` dao động tự nhiên từ `23 ms` lên `45 ms` (`+95,7%`) do GC và lập lịch OS. | N1 (`stats_truth` Soak phút 2 vs phút 3) | **Sửa** | Cờ hồi quy: **`p95` tăng `> 20%` VÀ mức tăng tuyệt đối `> 15 ms`**, hoặc **`req/s` giảm `> 10%`** (trên cùng cấu hình và lượng dữ liệu). |
| Endurance (RAM) | Trần bộ nhớ backend: `222,6 MB` private / `187,3 MB` WS (Soak); đỉnh mọi lượt `241,2 MB` private / `223,8 MB` WS | Số liệu đo chính xác cho cấu hình hiện tại, nhưng chưa chốt thành ngưỡng cảnh báo vận hành cố định cho các lần chạy sau. | N2 (`monitor.csv` Soak & Stress mở rộng) | **Sửa** | Chốt trần cảnh báo bộ nhớ backend: **`Working Set ≤ 230 MB`, `Private Bytes ≤ 250 MB`**. |

Nhận xét chung về ngưỡng: Bộ ngưỡng `T1–T7` của AI bám sát số liệu đo được và giả định `A11` của dự án. Điểm cần chỉnh là bổ sung ràng buộc CPU cho `T1`, thêm ngưỡng chênh lệch tuyệt đối (`> 15 ms`) cho cờ hồi quy `T7` để tránh nhiễu ở độ trễ thấp, và chốt trần bộ nhớ vận hành dựa trên đỉnh thực tế của Stress mở rộng (`241,2 MB` private) thay vì chỉ lấy mức của Soak.

## 4. Phân loại đề xuất tối ưu (bước 8)

Quy ước: **Feasible** = áp dụng được trên SUT, có căn cứ trong code · **Hallucinated** = dựa trên điều không có trong code/dữ liệu, hoặc sai về kỹ thuật.

Quy ước: **Feasible** = áp dụng được trên SUT, có căn cứ trong code · **Hallucinated** = dựa trên điều không có trong code/dữ liệu, hoặc sai về kỹ thuật.

| Mã | Đề xuất của AI | Nút thắt AI gán | Căn cứ trong code SUT (file:dòng @ de0f48f) | Có dữ kiện đo được ủng hộ không (mã N) | Phân loại | Lý do | Nguồn phát hiện |
|---|---|---|---|---|---|---|---|
| O1 | Index `orders(user_id, id DESC)` | B2 (quét toàn bảng `orders` ở `my-orders`) | `database.js:74-81` (bảng `orders` chỉ có PK `id`, không có `CREATE INDEX`), `server.js:313` (`SELECT * FROM orders WHERE user_id = ? ORDER BY id DESC`) | Có – N1 (`stats_truth` Soak: `p95` tăng `23 → 370 ms` khi `orders` đạt ~70k dòng; Stress mở rộng: `my-orders` `p95 = 2084 ms`) | **Feasible** | Tham chiếu code chính xác. Tạo composite index `(user_id, id DESC)` chuyển truy vấn từ Full Table Scan + sort sang Index Scan, xử lý trực tiếp nguyên nhân suy giảm theo thời gian ở Soak. | SV |
| O2 | Phân trang keyset + chọn cột cho `GET /api/orders/my-orders` | B2, B1 (trả toàn bộ mảng đơn và serialize JSON lớn) | `server.js:311-318` (`SELECT * FROM orders WHERE user_id = ? ORDER BY id DESC`, không có `LIMIT`, `res.json(orders)`) | Có – N1 (response trung bình của `04_GET_my_orders` tăng ×30 ở Soak: `0,7 → 22,1 KB` và ×11 ở Stress mở rộng: `1,9 → 20,7 KB`) | **Feasible** | Tham chiếu code chính xác. Giới hạn số đơn trả về theo trang và bỏ `SELECT *` giúp giữ chi phí `JSON.stringify` trên main thread V8 ở mức hằng số. | SV |
| O3 | Bật SQLite `WAL` + `synchronous=NORMAL` + `busy_timeout` | B3 (rollback journal, `synchronous=FULL` chặn đọc/ghi) | `database.js:5` (một `new sqlite3.Database`, không có lệnh `PRAGMA` nào) | Có – N1, N5 (`sut_recon.md` §3 xác nhận header DB đang dùng rollback journal mặc định; Load `checkout` `p95 = 12 ms` gấp đôi label đọc) | **Feasible** | Tham chiếu code chính xác. Bật WAL cho phép các truy vấn đọc chạy đồng thời với lệnh ghi `checkout` và giảm chi phí `fsync` trên mỗi transaction. | SV + Claude Code (`sut_recon.md`) |
| O4 | Login chỉ chạy `UPDATE` khi bộ đếm/khóa khác mặc định | B4, B3 (ghi DB thừa mỗi lần đăng nhập đúng) | `server.js:47-50` (`UPDATE users SET login_attempts = 0, locked_until = NULL` chạy ở mọi lần login hợp lệ) | Có – N1 (`01_POST_login` chiếm 25% tổng lưu lượng ở mọi lượt chạy) | **Feasible** | Tham chiếu code chính xác. Kiểm tra `user.login_attempts > 0 || user.locked_until` trước khi gọi `UPDATE` giúp giảm khoảng 50% số lệnh ghi DB mỗi vòng workflow ở trạng thái bình thường. | SV |
| O5 | Index (`UNIQUE`) cho `users.email` | B5 (tra cứu `users` theo email không index) | `database.js:50-62` (`email TEXT` không `UNIQUE`, không index), `server.js:35` (`WHERE email = ?`) | Có (tác động nhỏ ở 422 dòng users hiện tại) – N1 (`01_POST_login` chiếm 25% lưu lượng) | **Feasible** | Tham chiếu code chính xác. Đánh index `UNIQUE` trên `users(email)` vừa tối ưu tốc độ tra cứu khi bảng `users` mở rộng, vừa khắc phục lỗi cho phép đăng ký trùng email ở `server.js:20-30`. | SV |
| O6 | Chạy nhiều tiến trình Node (`cluster`) | B1 (bão hòa 1 luồng CPU trên máy 16 luồng) | `server.js:570` (`app.listen`), `server.js:14` (`userCarts` lưu trên RAM), `database.js:117` (`initDatabase()` DROP + seed lại bảng khi khởi động) | Có – N2 (CPU backend dừng quanh ~6,0–6,3% trong khi máy còn dư luồng logic) | **Hallucinated** | Không khả thi trực tiếp trên kiến trúc SUT hiện tại: `userCarts` lưu trên RAM từng tiến trình (`server.js:14`) nên giỏ hàng mất đồng bộ giữa các worker, `initDatabase()` (`database.js:117`) sẽ DROP + seed lại DB khi mỗi worker khởi động, và chưa có số đo chứng minh `B1` còn nghẽn sau khi xử lý `O1–O3`. | SV |
| O7 | Cache trong bộ nhớ cho `GET /api/products` | B1 (nhỏ) (truy vấn lặp lại danh sách sản phẩm) | `server.js:153` (`SELECT * FROM products`), các điểm ghi tại `server.js:167-195` và `server.js:210` | Có – N1 (`02_GET_products` chiếm 25% lưu lượng ở mọi kịch bản) | **Feasible** | Tham chiếu code chính xác và đầy đủ các điểm cần xóa cache. Cache kết quả `GET /api/products` (nhánh không có `?search=`) giúp loại bỏ hoàn toàn lượt truy vấn SQLite cho 25% request. | SV |
| O8 | Tách kết nối đọc / ghi SQLite (pool đọc khi đã có WAL) | B3 (một kết nối SQLite dùng chung) | `database.js:5` (`const db = new sqlite3.Database(...)`) | Không – trong `07_ai_analysis.md` không có số liệu nào đo hàng đợi kết nối SQLite độc lập với event loop | **Hallucinated** | Đề xuất mang tính suy đoán không có số đo chứng minh: trong `node-sqlite3` trên cùng 1 tiến trình Node.js, mọi callback từ nhiều kết nối vẫn phải xếp hàng qua cùng 1 V8 event loop và libuv threadpool mặc định, nên không giải quyết được nút thắt CPU/event loop nếu chưa tối ưu `O1–O3`. | SV |
| O9 | Bỏ trường thừa (`password`, toàn bộ bản ghi `user`) khỏi response login | B1 (nhỏ) (payload thừa ở response login) | `server.js:35` (`SELECT * FROM users`) và `server.js:52` (`res.json({ message, token, user })`) | Có (gián tiếp) – N5 (`sut_recon.md` §4 ghi nhận response login trả cả cột `password`) | **Feasible** | Tham chiếu code chính xác. Chỉ trả `{id, name, email, role}` vừa giảm dung lượng JSON serialize trên `25%` request, vừa vá lỗ hổng bảo mật lộ mật khẩu qua API. | SV + Claude Code (`sut_recon.md`) |

## 5. Tổng hợp

| Hạng mục | Số lượng |
|---|---|
| Lỗi đọc/diễn giải số liệu (mục 2) | **4** (`E1`–`E4`) |
| Ngưỡng giữ / sửa / bỏ (mục 3) | **4 / 3 / 0** (`Giữ`: T3, T4, T5, T6 kèm điều kiện; `Sửa`: T1–T2, T7, trần RAM; `Bỏ`: 0) |
| Đề xuất Feasible / Hallucinated (mục 4) | **7 / 2** (`Feasible`: O1, O2, O3, O4, O5, O7, O9; `Hallucinated`: O6, O8) |

Kết luận ngắn: AI tổng hợp chính xác bảng chỉ số từ `stats_truth`, nhận diện đúng nguyên nhân lệch percentile của HTML Report (`statistic_window = 20000`), xác định đúng bản chất 7302 lỗi timeout SLA (`responseCode = 200` do `Duration Assertion 2000 ms`) và chỉ ra đúng điểm gãy tải (`350–400 VU`). Tuy nhiên, AI vẫn mắc lỗi sai số học/tập mẫu ở thông lượng trung bình Soak (`E1`), giải thích chưa chuẩn độ lệch `51` thread ở bậc đầu Stress (`E2`), đồng nhất trần `6,25%` của 1 luồng V8 với toàn bộ tiến trình Node.js (`E3`), tách rời hiệu ứng nghẽn dây chuyền giữa các endpoint (`E4`), và đề xuất 2 giải pháp kiến trúc (`O6`, `O8`) bỏ qua đặc thù khóa ghi một tệp của SQLite cùng mô hình đơn event loop của Node.js.

## 6. Ghi chú nguồn phát hiện

<!-- Mỗi ý ghi rõ: SV tự tìm / phiên thảo luận / Claude Code. Không nhận ý của AI là của mình. -->

- **Claude Code (giai đoạn khảo sát SUT & chạy thử nghiệm trước Task 2):** Đã phát hiện trước việc bảng `orders` thiếu index `user_id`, bảng `users` thiếu index `email`, SQLite chạy rollback journal mặc định, `userCarts` nằm trên RAM, `initDatabase()` reset DB khi khởi động, API `/api/login` trả về cả cột `password` (`HW05/notes/sut_recon.md` §3–§4) và hiện tượng lệch percentile của HTML Report do `statistic_window = 20000` (`HW05/CLAUDE.md`).
- **SV tự tìm (khi thực hiện đối chiếu độc lập cho `task2_review_sv.md`):** Phát hiện 4 điểm đọc/diễn giải lệch số liệu (`E1`–`E4`) khi đối chiếu chéo `07_ai_analysis.md` với `stats_truth` và `monitor.csv` (mâu thuẫn thông lượng Soak `311,5` vs `310,52 req/s` và nhầm tổng `280432` là mẫu workflow, độ lệch `51` thread do luồng lockout, đỉnh CPU `8,55%` vượt ngưỡng `6,25%` 1 luồng V8, và hiệu ứng xếp hàng dây chuyền ở 7302 lỗi timeout); tự hiệu chỉnh nhóm ngưỡng `T1–T2`, `T7`, trần RAM và điều kiện quy mô dữ liệu cho `T6`; và tự phân loại bác bỏ 2 đề xuất không khả thi về kiến trúc (`O6`, `O8`).

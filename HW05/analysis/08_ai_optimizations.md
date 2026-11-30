# HW05 Task 2 – Bước 8: AI đề xuất tối ưu cho SUT (bản AI)

> **Bản AI, chưa qua review.** Claude Code (Opus 5.5) viết ngày 30/11/2026 theo skill `jmeter-perf-testing` bước 8. Bản đóng băng nằm ở `HW05/appendix/ai-outputs/step8/`. SV tự phân loại khả thi hay bịa ở file riêng; file này không sửa sau khi đóng băng.

- Mã SUT: `../eshop-sut/backend` @ `de0f48f`.
- Số liệu dẫn từ `HW05/analysis/07_ai_analysis.md` (bản đóng băng `step7/`) và `stats_truth.md` / `monitor.csv` của 5 lượt chính thức.
- Mã nút thắt B1–B5 theo §6 của bản phân tích bước 7.
- AI chưa thử nghiệm đề xuất nào. "Tác động kỳ vọng" là ước lượng định tính hoặc theo cơ chế, chưa đo.

## Tổng hợp

| # | Đề xuất | Nút thắt | Ưu tiên | Công sức |
|---|---|---|---|---|
| O1 | Index `orders(user_id, id)` | B2 | Cao | Rất thấp (1 câu SQL) |
| O2 | Phân trang + chọn cột cho `GET /api/orders/my-orders` | B2, B1 | Cao | Thấp (đổi API, cần sửa web/mobile) |
| O3 | Bật SQLite WAL + `synchronous=NORMAL` + `busy_timeout` | B3 | Cao | Rất thấp (3 PRAGMA) |
| O4 | Login chỉ UPDATE khi bộ đếm/khoá khác mặc định | B4, B3 | Trung bình | Rất thấp |
| O5 | Index (UNIQUE) cho `users.email` | B5 | Thấp ở dữ liệu hiện tại | Rất thấp (UNIQUE cần dọn dữ liệu trùng) |
| O6 | Chạy nhiều tiến trình Node (cluster) | B1 | Trung bình, sau O1–O3 | Trung bình |
| O7 | Cache trong bộ nhớ cho `GET /api/products` | B1 (nhỏ) | Thấp | Thấp |
| O8 | Tách kết nối đọc / ghi SQLite (pool đọc khi đã có WAL) | B3 | Thấp, sau O3 | Trung bình |
| O9 | Bỏ trường thừa (`password`, toàn bộ `user`) khỏi response login | B1 (nhỏ) | Thấp (hiệu năng); bảo mật là chuyện riêng | Rất thấp |

## O1 – Index `orders(user_id, id)`

- **Nội dung:** thêm sau `CREATE TABLE orders`:

  ```sql
  CREATE INDEX idx_orders_user_id ON orders(user_id, id DESC);
  ```

- **Căn cứ mã:**
  - `database.js:74-81`: bảng `orders` chỉ có khoá chính `id`, cả `database.js` không có `CREATE INDEX` nào.
  - `server.js:313`: `SELECT * FROM orders WHERE user_id = ? ORDER BY id DESC` lọc theo cột không có index, nên SQLite phải quét toàn bảng.
  - `server.js:323` (`cancel`) cũng lọc `id AND user_id`, nhưng đã có PK `id` nên không cần.
- **Căn cứ kết quả:**
  - Ở tải không đổi (Soak 200 VU), p95 tăng 23 → 370 ms khi bảng `orders` tăng 7,9k → 70k dòng.
  - Ở Stress mở rộng, my-orders có p95 cao nhất (2084 ms) và chiếm 53,6% lỗi.
  - CPU backend dừng ở ≈ 1 luồng trong khi req/s giảm, tức chi phí mỗi request tăng.
- **Tác động kỳ vọng:**
  - Truy vấn my-orders chuyển từ quét toàn bảng O(tổng số đơn) sang tra index O(log N + số đơn của user).
  - Cột `id` nằm trong index nên thứ tự `ORDER BY id DESC` đọc thẳng từ index, không phải sort.
  - Phần quét bảng mất đi, nhưng phần serialize JSON vẫn tăng theo số đơn của user. Vì vậy cần đi kèm O2 mới chặn được suy giảm theo thời gian.
  - INSERT checkout tốn thêm một lần ghi index, nhỏ so với phần tiết kiệm.
- **Cách kiểm:** `EXPLAIN QUERY PLAN` trước/sau (`SCAN orders` → `SEARCH orders USING INDEX`), rồi chạy lại Soak 200 VU và so p95 theo phút với `07_ai_analysis.md` §4.2.

## O2 – Phân trang và chọn cột cho my-orders

- **Nội dung:**
  - `GET /api/orders/my-orders?limit=20&before_id=<id>`: phân trang keyset, `WHERE user_id = ? AND id < ? ORDER BY id DESC LIMIT ?`; giới hạn `limit` tối đa, ví dụ 50.
  - Chỉ SELECT các cột web cần thay cho `SELECT *`.
- **Căn cứ mã:**
  - `server.js:311-318`: trả toàn bộ mảng đơn của user, không `LIMIT`, `res.json(orders)` serialize cả mảng trên event loop.
  - `server.js:510-520` (`/api/admin/orders`) cũng trả toàn bộ bảng kèm JOIN users. Ngoài workflow C, nhưng cùng dạng rủi ro.
- **Căn cứ kết quả:**
  - Response my-orders trung bình tăng ×30 ở Soak (0,7 → 22,1 KB) và ×11 ở Stress mở rộng (1,9 → 20,7 KB).
  - Bốn label chậm như nhau, kể cả products, gợi ý my-orders chiếm event loop chung (B1).
- **Tác động kỳ vọng:**
  - Kích thước response và chi phí serialize trở thành hằng số theo `limit`, không tăng theo số đơn.
  - Nếu giả thuyết B1/B2 đúng, đường suy giảm theo thời gian ở Soak phẳng lại, và thông lượng đỉnh không còn giảm theo lượng dữ liệu tích luỹ.
- **Lưu ý:** đây là thay đổi hợp đồng API. Trang "Đơn hàng của tôi" ở web/mobile phải hỗ trợ tải thêm; assertion my-orders của test plan (JSONPath lọc theo `orderId`, A3) vẫn đúng vì đơn mới nhất nằm trang đầu.

## O3 – SQLite WAL + `synchronous=NORMAL` + `busy_timeout`

- **Nội dung:** ngay sau khi mở kết nối:

  ```js
  db.exec("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL; PRAGMA busy_timeout=5000;");
  ```

- **Căn cứ mã:**
  - `database.js:5`: một `new sqlite3.Database` dùng cho mọi request.
  - Mã không có `PRAGMA` nào, nên dùng mặc định rollback journal, `synchronous=FULL`. `sut_recon.md` §3 đã ghi header file cho thấy không phải WAL.
  - Mỗi vòng workflow có 2 câu ghi autocommit: UPDATE ở login (`server.js:47-50`) và INSERT ở checkout (`server.js:301-303`).
- **Căn cứ kết quả:**
  - Ở Load, checkout (p95 12 ms) chậm gấp đôi các label đọc (5–6 ms).
  - Trong Spike, RT tăng tới p95 557 ms khi CPU backend chỉ 3,3–3,8% (chưa bão hoà), nên AI nghi chờ I/O ghi (B3, chưa có số đo disk).
- **Tác động kỳ vọng:**
  - WAL: người đọc không bị chặn bởi người ghi; mỗi commit chỉ append vào file WAL; với `synchronous=NORMAL`, fsync dồn về lúc checkpoint thay vì mỗi transaction. Độ trễ ghi (checkout, login) giảm.
  - `busy_timeout` tránh lỗi `SQLITE_BUSY` khi sau này có nhiều kết nối/tiến trình (O6, O8).
- **Đánh đổi:** `synchronous=NORMAL` trong WAL có thể mất vài transaction cuối nếu mất điện (không hỏng CSDL). Có thêm file `-wal`/`-shm` cạnh `database.sqlite`.

## O4 – Login chỉ UPDATE khi cần

- **Nội dung:** ở nhánh mật khẩu đúng, chỉ chạy UPDATE reset khi `user.login_attempts > 0 || user.locked_until`.
- **Căn cứ mã:** `server.js:47-50` chạy `UPDATE users SET login_attempts = 0, locked_until = NULL` ở **mọi** lần đăng nhập đúng, kể cả khi giá trị đã bằng 0/NULL. Mỗi lần là một transaction ghi.
- **Căn cứ kết quả:**
  - Workflow có login mỗi vòng (A1), nên số câu ghi giảm một nửa: từ 2 xuống 1 câu mỗi vòng ở trạng thái bình thường.
  - Login là label lỗi nhiều thứ hai ở Stress mở rộng (1802 mẫu > 2000 ms), dù chỉ đọc một user.
- **Tác động kỳ vọng:** bớt khoảng 50% lượng ghi CSDL trên workflow, giảm tranh chấp ghi (B3). Hành vi lockout giữ nguyên.

## O5 – Index cho `users.email`

- **Nội dung:** `CREATE UNIQUE INDEX idx_users_email ON users(email);`. Nếu chưa dọn được email trùng thì dùng index thường.
- **Căn cứ mã:**
  - `database.js:50-62`: `email TEXT` không UNIQUE, không index.
  - `server.js:35` (login) và `server.js:70` (forgot-password) tra `WHERE email = ?`.
  - `server.js:20-30` (register) không chặn email trùng.
- **Căn cứ kết quả:** chưa thấy tác động rõ. Bảng `users` chỉ ≈ 422 dòng trong các lượt (2 seed + 400 + 20), và login p95 ở Load là 6 ms.
- **Tác động kỳ vọng:**
  - Tra cứu login chuyển từ quét O(số user) sang O(log N). Lợi ích chỉ đáng kể khi số user lớn.
  - UNIQUE còn chặn đăng ký trùng email. Đó là lợi ích về đúng đắn, không phải hiệu năng.

## O6 – Chạy nhiều tiến trình Node (cluster)

- **Nội dung:** chạy N tiến trình worker, ví dụ `node:cluster` hoặc PM2 cluster mode, với N ≈ số nhân dành cho backend; tất cả dùng chung `database.sqlite` ở chế độ WAL (O3).
- **Căn cứ mã:** `server.js:570` `app.listen(PORT…)` chỉ một tiến trình; không có cluster/worker.
- **Căn cứ kết quả:**
  - CPU backend dừng ở ≈ 6,0–6,3% của máy, tức ≈ 1/16 luồng logic, ở Stress chính 480–720 s, Soak từ phút 7, Stress mở rộng từ 120 s.
  - Đúng lúc đó req/s ngừng tăng (Stress chính ×1,03 khi VU ×1,2) hoặc giảm (Stress mở rộng 464,6 → 309,6 req/s). Máy còn nhiều luồng trống.
- **Tác động kỳ vọng:**
  - Năng lực xử lý CPU tăng gần tuyến tính theo số worker, cho tới khi gặp giới hạn ghi của SQLite (một người ghi tại một thời điểm).
  - Phải làm sau O1–O3: nếu my-orders vẫn quét toàn bảng thì nhiều worker chỉ dời nút thắt sang SQLite.
- **Lưu ý:**
  - `userCarts` nằm trong RAM của từng tiến trình (`server.js:14`). Cluster làm giỏ hàng không nhất quán giữa các worker, nên phải chuyển giỏ vào CSDL hoặc dùng sticky session.
  - Mỗi worker gọi `initDatabase()` khi `require` (`database.js:117`) sẽ DROP + seed lại CSDL. Phải tách bước khởi tạo ra khỏi worker.

## O7 – Cache `GET /api/products`

- **Nội dung:** giữ kết quả `SELECT * FROM products` trong bộ nhớ (nhánh không có `search`); xoá cache khi có ghi sản phẩm.
- **Căn cứ mã:**
  - `server.js:153` truy vấn toàn bảng mỗi request.
  - Sản phẩm chỉ đổi qua `server.js:167-195` (POST/PUT/DELETE `/api/products`) và `server.js:210` (INSERT products). Đó là các điểm cần xoá cache.
- **Căn cứ kết quả:** products là label nhanh nhất ở mọi lượt (Load p95 5 ms), nhưng chiếm 25% số request và vẫn đi qua hàng đợi chung (Soak phút 15 p95 376 ms).
- **Tác động kỳ vọng:**
  - Bỏ một lượt vào SQLite cho 25% request, giảm tải lên kết nối chung (B3).
  - Phần serialize vẫn còn; có thể cache luôn chuỗi JSON đã serialize. Lợi ích nhỏ so với O1–O3.
- **Lưu ý:** nhánh `?search=` (`server.js:145-151`) nối chuỗi trực tiếp vào SQL. Không cache nhánh này. Chỗ nối chuỗi là vấn đề bảo mật, ngoài phạm vi hiệu năng.

## O8 – Tách kết nối đọc / ghi (pool đọc)

- **Nội dung:** sau khi bật WAL (O3), mở thêm vài kết nối `sqlite3.OPEN_READONLY` làm pool cho truy vấn đọc (products, my-orders); giữ một kết nối duy nhất cho ghi.
- **Căn cứ mã:** `database.js:5` một kết nối cho mọi truy vấn đọc lẫn ghi.
- **Căn cứ kết quả:** bốn label cùng chậm như nhau ở Soak/Stress, gợi ý xếp hàng ở tài nguyên chung (B1/B3).
- **Tác động kỳ vọng:**
  - Với WAL, đọc chạy song song trên nhiều kết nối trong threadpool libuv, không chờ câu ghi đang chạy.
  - Lợi ích chỉ rõ khi nút thắt là kết nối SQLite chứ không phải CPU event loop. Nếu B1 là nút thắt chính, O8 đơn lẻ tác động ít; nên đo lại sau O1–O3 trước khi làm.
- **Lưu ý:** threadpool libuv mặc định 4 luồng (`UV_THREADPOOL_SIZE`). Pool đọc lớn hơn 4 kết nối cần tăng biến này.

## O9 – Bỏ trường thừa khỏi response login

- **Nội dung:** chỉ trả `{token, user: {id, name, email, role}}` thay vì toàn bộ bản ghi.
- **Căn cứ mã:** `server.js:52` `res.json({ message, token, user })`, với `user` lấy từ `SELECT *` (`server.js:35`), gồm cả `password`, `reset_token`, `login_attempts`, `locked_until`.
- **Căn cứ kết quả:** login chiếm 25% request; mỗi response mang thêm các trường không dùng.
- **Tác động kỳ vọng:** về hiệu năng chỉ giảm nhẹ byte và chi phí serialize. Lý do chính để sửa là bảo mật (đã có issue #279), không phải hiệu năng.

## Thứ tự gợi ý và cách đo lại

1. O1 + O3 + O4: chỉ sửa CSDL/truy vấn, không đổi API. Chạy lại Soak 200 VU và Stress mở rộng, so theo cửa sổ với bản phân tích bước 7:
   - p95 theo phút ở Soak có còn tăng không;
   - req/s đỉnh và bậc gãy ở Stress mở rộng.
2. O2: đổi API. Đo lại Soak; kỳ vọng kích thước response my-orders không tăng theo thời gian.
3. O6 / O8: chỉ làm khi CPU backend vẫn dừng ở ≈ 1 luồng sau bước 1–2.
4. Khi đo lại: thêm đo disk I/O và event-loop lag vào monitor để kiểm giả thuyết B1/B3, vì bản phân tích bước 7 chưa có hai số đo này.

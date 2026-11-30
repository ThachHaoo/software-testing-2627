# HW05 Task 2 – Bước 7: AI phân tích kết quả hiệu năng (bản AI)

> **Bản AI, chưa qua review.** Claude Code (Opus 5.5) viết ngày 30/11/2026 theo skill `jmeter-perf-testing` bước 7, vai Performance Test Engineer. Bản đóng băng nằm ở `HW05/appendix/ai-outputs/step7/`. SV đối chiếu với jtl rồi ghi chỗ đọc sai ở file riêng; file này không sửa sau khi đóng băng.

## 0. Đầu vào và cách tính

| Lượt | Thư mục `HW05/runs/` | VU | think_scale | Thời lượng |
|---|---|---|---|---|
| Load | `23120255_Load_20261129_20261129T234328/` | 50 | 1,0 | 660 s (ramp 60 s) |
| Stress | `23120255_Stress_20261129_20261130T000147/` | 50 → 300, +50/120 s | 0,25 | 720 s |
| Soak | `23120255_Soak_20261130_20261130T005330/` | 200 | 0,25 | 900 s (ramp 60 s) |
| Spike | `23120255_Spike_20261130_20261130T012210/` | 50 → 300 (t = 180 s, ramp 5 s) → 50 (t = 300 s) | 0,5 | 600 s |
| Stress mở rộng | `23120255_Stress_20261130_20261130T015156/` | 250 → 500, +50/120 s | 0,25 | 720 s |

- Số liệu theo label và theo cửa sổ lấy từ `stats_truth.md` của từng lượt (`jtl_stats.py`, percentile commons-math p(n+1), tính trên mọi mẫu của jtl).
  - Stress chính: `html/` lệch tới 94,6% ở p50 (statistic_window 20000), nên không dùng; `html_full/` khớp stats_truth 0,00%.
- Gốc thời gian cửa sổ = mẫu `01_` đầu tiên; chỉ tính 4 label workflow (`01_`–`04_`).
- CPU/RAM từ `monitor.csv` (mỗi 1 s, theo PID). `cpu_pct_machine` là % của cả máy 16 luồng logic, nên **6,25% ≈ 1 luồng logic chạy kín**. Monitor bắt đầu sớm hơn mẫu `01_` đầu tiên 14,6–16,6 s; AI đã trừ độ lệch này khi gộp theo cửa sổ.
- Một số chỉ số phụ AI tính thêm thẳng từ jtl: kích thước response `04_GET_my_orders` (cột `bytes`), số đơn tích luỹ (đếm mẫu `03_`), cửa sổ 10 s và 1 s quanh đỉnh Spike, đối chiếu mẫu lỗi với `elapsed`.
- Ngưỡng đang dùng (perf_plan `thresholds`, giả định A11): p95 ≤ 500 ms mỗi label, lỗi ≤ 1%, mẫu > 2000 ms bị Duration Assertion tính là lỗi (A8).

Quy ước trong phần nhận định: **[DK]** = dữ kiện đọc thẳng từ file; **[GT]** = giả thuyết của AI, chưa kiểm chứng bằng đo đạc riêng.

## 1. Load (50 VU)

### 1.1 Theo label

| Label | count | lỗi % | p50 | p90 | p95 | p99 | max | req/s |
|---|---|---|---|---|---|---|---|---|
| 01_POST_login | 3515 | 0,00 | 3 | 5 | 6 | 10 | 31 | 5,34 |
| 02_GET_products | 3504 | 0,00 | 2 | 4 | 5 | 8 | 28 | 5,35 |
| 03_POST_checkout | 3489 | 0,00 | 8 | 11 | 12 | 17 | 43 | 5,34 |
| 04_GET_my_orders | 3479 | 0,00 | 3 | 4 | 6 | 9 | 30 | 5,34 |
| Total (cả setup + lockout) | 14487 | 0,00 | 3 | 9 | 10 | 13 | 52 | 21,85 |

- Thông lượng workflow ≈ 21,4 req/s (4 × 5,34), khớp ước lượng Little's Law trong plan (≈ 22 req/s).
- Luồng lockout L1–L4: 20/20 mẫu đạt mỗi label, không lỗi.

### 1.2 Theo thời gian

- Timeline theo phút: p95 dao động 9–10,5 ms từ phút 0 đến phút 11, mean 4,2–5,5 ms; không có xu hướng tăng.
- Kích thước response my-orders tăng từ 395 B (phút đầu) lên 1395 B (phút cuối) do bảng `orders` lớn dần (A14), nhưng RT my-orders không đổi theo.

### 1.3 Tài nguyên

- Backend: CPU trung bình 0,46%, max 3,53% (của cả máy); working set 54 → 67 MB, private ≤ 77 MB.
- JMeter: CPU trung bình 0,45%; private ≈ 1,2 GB (heap cố định 1 GB). RAM trống thấp nhất 6247 MB.

### 1.4 Nhận định

- **[DK]** Ở tải bình thường giả định, cả 4 endpoint có p95 ≤ 12 ms, 0% lỗi, RT ổn định suốt 11 phút. Cách ngưỡng 500 ms khoảng 40 lần.
- **[DK]** Checkout chậm nhất (p95 12 ms, gấp đôi các label khác) và là request duy nhất ghi vào CSDL trên đường đi chính, bên cạnh UPDATE trong login (xem §6).

## 2. Stress (50 → 300 VU)

### 2.1 Gộp cả lượt (chỉ để tham khảo, không dùng kết luận)

| Label | count | lỗi % | p50 | p90 | p95 | p99 | max | req/s |
|---|---|---|---|---|---|---|---|---|
| 01_POST_login | 50223 | 0,00 | 9 | 119 | 223 | 429 | 969 | 69,78 |
| 02_GET_products | 50137 | 0,00 | 8 | 105 | 186 | 389 | 948 | 69,71 |
| 03_POST_checkout | 50058 | 0,00 | 12 | 127 | 237 | 427 | 946 | 69,67 |
| 04_GET_my_orders | 50012 | 0,00 | 11 | 129 | 245 | 450 | 922 | 69,65 |
| Total | 200930 | 0,00 | 10 | 119 | 222 | 427 | 969 | 278,09 |

### 2.2 Theo 6 cửa sổ 120 s (mỗi cửa sổ = một bậc)

| Cửa sổ (s) | VU | req/s | Δ req/s so bậc trước | p95 | p99 | max | lỗi % | p95 cao nhất theo label | CPU backend TB / max | WS backend max |
|---|---|---|---|---|---|---|---|---|---|---|
| 0–120 | 50 | 77,7 | – | 9 | 13 | 73 | 0 | checkout 12 | 1,50 / 2,80 | 117 MB |
| 120–240 | 100 | 164,7 | ×2,12 | 14 | 25 | 531 | 0 | checkout 17 | 2,71 / 3,75 | 119 MB |
| 240–360 | 150 | 253,1 | ×1,54 | 16 | 25 | 55 | 0 | checkout 18 | 4,14 / 5,50 | 173 MB |
| 360–480 | 200 | 338,1 | ×1,34 | 29 | 49 | 94 | 0 | checkout 31 | 5,13 / 6,62 | 177 MB |
| 480–600 | 250 | 412,1 | ×1,22 | 84 | 172 | 969 | 0 | checkout 88 | 5,90 / 7,40 | 182 MB |
| 600–720 | 300 | 424,5 | ×1,03 | 391 | 568 | 855 | 0 | my-orders 421 | 6,11 / 7,30 | 191 MB |

- Số đơn tích luỹ cuối mỗi cửa sổ: 2,3k · 7,3k · 14,8k · 25,0k · 37,3k · 50,1k.
- Response my-orders trung bình theo cửa sổ: 702 B → 1,9 KB → 3,9 KB → 6,7 KB → 10,3 KB → 14,3 KB.
- JMeter: CPU trung bình 0,85–1,36% mỗi cửa sổ; private ≤ 1254 MB. RAM trống thấp nhất 5314 MB. Số thread đạt đúng từng bậc (51 → 300).

### 2.3 Nhận định

- **[DK] Điểm bão hoà nằm giữa 250 và 300 VU, khoảng 412–425 req/s.**
  - Đến bậc 250 VU, req/s tăng gần tỉ lệ số VU (×1,22 so với lý tưởng ×1,25).
  - Lên 300 VU, req/s chỉ tăng ×1,03 (lý tưởng ×1,20), còn p95 tăng ×4,7 (84 → 391 ms) và p99 tăng ×3,3.
- **[DK] Không có điểm gãy theo ngưỡng trong lượt này.** Bậc cuối (300 VU) có p95 391 ms ≤ 500 ms, 0% lỗi, max 969 ms < 2000 ms.
- **[DK]** CPU backend tiến dần tới khoảng 6% của máy ở 2 bậc cuối (TB 5,90% và 6,11%), tức xấp xỉ 1 luồng logic chạy kín.
- **[GT]** Backend là một tiến trình Node đơn luồng (`server.js:570`, không có cluster/worker). CPU dừng quanh 6,25% đúng lúc req/s ngừng tăng, nên AI cho rằng event loop của Node là tài nguyên bão hoà đầu tiên.
- **[DK]** Cửa sổ 120–240 s có max 531 ms trong khi p99 chỉ 25 ms: một số ít mẫu lẻ, không kéo p95.

## 3. Stress mở rộng (250 → 500 VU)

### 3.1 Gộp cả lượt (tham khảo)

| Label | count | lỗi | lỗi % | p50 | p90 | p95 | p99 | max | req/s |
|---|---|---|---|---|---|---|---|---|---|
| 01_POST_login | 68374 | 1802 | 2,64 | 137 | 1233 | 1646 | 2361 | 3758 | 94,85 |
| 02_GET_products | 68244 | 628 | 0,92 | 86 | 637 | 1095 | 1970 | 3762 | 94,71 |
| 03_POST_checkout | 68211 | 960 | 1,41 | 175 | 1146 | 1476 | 2127 | 3521 | 94,80 |
| 04_GET_my_orders | 68127 | 3912 | 5,74 | 209 | 1647 | 2084 | 2587 | 3784 | 94,72 |
| Total | 273456 | 7302 | 2,67 | 138 | 1224 | 1655 | 2397 | 3784 | 377,16 |

### 3.2 Theo 6 cửa sổ 120 s

| Cửa sổ (s) | VU | req/s | p95 | p99 | max | lỗi | lỗi % | p95 login / products / checkout / my-orders | CPU backend TB / max | WS backend max |
|---|---|---|---|---|---|---|---|---|---|---|
| 0–120 | 250 | 324,7 | 52 | 119 | 651 | 0 | 0,00 | 51 / 50 / 56 / 50 | 4,72 / 6,93 | 186 MB |
| 120–240 | 300 | **464,6** | 285 | 470 | 664 | 0 | 0,00 | 246 / 198 / 337 / 315 | 6,24 / 7,87 | 187 MB |
| 240–360 | 350 | 458,1 | 495 | 646 | 967 | 0 | 0,00 | 488 / 432 / **514** / **528** | 6,29 / 7,61 | 187 MB |
| 360–480 | 400 | 393,7 | **1191** | 1371 | 1637 | 0 | 0,00 | 1178 / 1001 / 1120 / 1280 | 6,13 / 7,51 | 204 MB |
| 480–600 | 450 | 323,8 | 1954 | 2347 | 2826 | 1697 | **4,37** | 1908 / 1615 / 1736 / 2261 | 6,03 / 8,55 | 214 MB |
| 600–720 | 500 | 309,6 | 2466 | 3019 | 3784 | 5605 | **15,09** | 2436 / 2016 / 2260 / 2752 | 5,97 / 7,40 | 224 MB |

- Số đơn tích luỹ cuối mỗi cửa sổ: 9,7k · 23,6k · 37,4k · 49,2k · 59,0k · 68,2k. Response my-orders trung bình: 1,9 KB → 5,6 KB → 10,1 KB → 14,2 KB → 17,6 KB → 20,7 KB.
- Lỗi theo phút: phút 0–7 không lỗi; phút 8: 217; phút 9: 1480; phút 10: 2878; phút 11: 2232; phút 12 (đuôi): 495/646.
- JMeter: CPU trung bình 1,02–2,57% mỗi cửa sổ; private ≤ 1279 MB; thread đạt đủ 500. RAM trống thấp nhất 5299 MB.

### 3.3 Bản chất của 7302 lỗi

- **[DK]** Mọi mẫu lỗi đều có `responseCode` 200 và `failureMessage` rỗng. Trong jtl, số mẫu workflow có `elapsed` > 2000 ms là 7302, đúng bằng số mẫu lỗi, và không có mẫu lỗi nào ≤ 2000 ms. Không có mã 4xx/5xx nào trong cả lượt (272956/272956 mẫu workflow là 200).
- **[GT]** Vì vậy AI suy luận toàn bộ lỗi đến từ Duration Assertion 2000 ms (A8), tức "quá chậm", không phải lỗi chức năng. `failureMessage` rỗng là do lỗi thứ tự assertion của jmx đã chạy (vá ở `91a8b44`, jmx này không sinh lại).
- **[DK]** Phân bố lỗi: my-orders 3912 (53,6%), login 1802 (24,7%), checkout 960 (13,1%), products 628 (8,6%).

### 3.4 Nhận định

- **[DK] Thông lượng đỉnh 464,6 req/s ở bậc 300 VU** (120–240 s), cao hơn bậc 300 VU của Stress chính (424,5 req/s). Từ 350 VU trở đi req/s **giảm** dù VU tăng (458 → 394 → 324 → 310): hệ thống đã qua điểm bão hoà và rơi vào vùng thông lượng thoái lui.
- **[DK] Điểm gãy theo ngưỡng p95:**
  - Theo label: bậc **350 VU** (240–360 s), checkout 514 ms và my-orders 528 ms vượt 500 ms, dù p95 gộp là 495 ms.
  - Theo p95 gộp: bậc **400 VU** (360–480 s), 1191 ms.
- **[DK] Điểm gãy theo lỗi:** bậc **450 VU** (480–600 s), 4,37% > 1%; mẫu lỗi đầu tiên ở phút 8. Bậc 500 VU lên 15,09%.
- **[DK]** CPU backend dừng ở khoảng 6,0–6,3% (≈ 1 luồng logic) từ cửa sổ 120–240 s đến hết, trong khi req/s giảm. CPU không tăng thêm nhưng mỗi giây phục vụ ít request hơn, tức chi phí CPU cho mỗi request đã tăng.
- **[GT]** Chi phí mỗi request tăng là do khối lượng dữ liệu: bảng `orders` tăng từ 9,7k lên 68,2k dòng, response my-orders trung bình tăng 11 lần (1,9 → 20,7 KB). Mỗi lần gọi my-orders, SQLite quét toàn bảng `orders` (không có index `user_id`), rồi Node serialize mảng JSON ngày càng dài trên event loop (§6, B1–B2).
- **[DK] So với Stress chính:** cùng 250 VU, Stress mở rộng có p95 52 ms (khi có 0–9,7k đơn), còn Stress chính có p95 84 ms (khi có 25–37k đơn). Cùng 300 VU: 285 ms (9,7–23,6k đơn) so với 391 ms (37–50k đơn).
- **[GT]** Do đó điểm gãy đo được phụ thuộc đồng thời vào số VU và lượng dữ liệu tích luỹ trong lượt. Con số "350–400 VU" chỉ đúng cho trạng thái CSDL tương ứng (khoảng 23–49k đơn); không nên coi là năng lực cố định của SUT.
- **[DK] Máy sinh tải không phải nút thắt:** CPU JMeter ≤ 2,6% trung bình mỗi cửa sổ, thread đạt đủ số VU dự kiến, RAM trống ≥ 5,3 GB. Theo tiêu chí A15, lượt này không bị giới hạn bởi máy sinh tải.

## 4. Soak (200 VU, 15 phút)

### 4.1 Gộp cả lượt

| Label | count | lỗi % | p50 | p90 | p95 | p99 | max | req/s |
|---|---|---|---|---|---|---|---|---|
| 01_POST_login | 70078 | 0,00 | 20 | 178 | 237 | 341 | 1041 | 77,89 |
| 02_GET_products | 70040 | 0,00 | 18 | 176 | 236 | 339 | 1020 | 77,89 |
| 03_POST_checkout | 69961 | 0,00 | 22 | 177 | 235 | 336 | 1013 | 77,87 |
| 04_GET_my_orders | 69933 | 0,00 | 22 | 181 | 239 | 340 | 1014 | 77,87 |
| Total | 280432 | 0,00 | 21 | 178 | 236 | 339 | 1041 | 310,52 |

### 4.2 Theo phút (cửa sổ 60 s)

| Cửa sổ (s) | req/s | mean | p95 | p99 | max | đơn tích luỹ | my-orders TB | CPU backend TB / max | WS backend min → max | private backend max |
|---|---|---|---|---|---|---|---|---|---|---|
| 0–60 (ramp) | 178,9 | 5,3 | 14 | 22 | 42 | 2,6k | 0,7 KB | 2,64 / 5,93 | 53 → 178 | 219 |
| 60–120 | 349,8 | 8,3 | 23 | 36 | 75 | 7,9k | 2,0 KB | 5,17 / 6,20 | 178 → 181 | 221 |
| 120–180 | 346,1 | 13,3 | 45 | 73 | 170 | 13,1k | 3,7 KB | 5,07 / 6,41 | 65 → 183 | 223 |
| 180–240 | 348,7 | 11,0 | 30 | 48 | 96 | 18,3k | 5,3 KB | 5,35 / 6,52 | 75 → 76 | 90 |
| 240–300 | 347,5 | 13,1 | 39 | 62 | 95 | 23,5k | 7,0 KB | 5,35 / 6,67 | 76 → 91 | 108 |
| 300–360 | 343,3 | 20,6 | 60 | 103 | 282 | 28,7k | 8,7 KB | 5,75 / 6,94 | 90 → 92 | 109 |
| 360–420 | 342,7 | 20,3 | 56 | 84 | 131 | 33,8k | 10,3 KB | 5,97 / 6,84 | 91 → 93 | 110 |
| 420–480 | 343,0 | 21,5 | 58 | 77 | 117 | 39,0k | 12,0 KB | 6,02 / 7,26 | 92 → 122 | 146 |
| 480–540 | 333,4 | 38,5 | 123 | 170 | 224 | 44,0k | 13,6 KB | 5,97 / 7,28 | 120 → 125 | 148 |
| 540–600 | 314,9 | 73,8 | 189 | 235 | 345 | 48,7k | 15,2 KB | 6,28 / 7,99 | 121 → 126 | 148 |
| 600–660 | 299,1 | 104,0 | 258 | 314 | 446 | 53,2k | 16,7 KB | 6,24 / 7,20 | 122 → 126 | 148 |
| 660–720 | 293,4 | 118,7 | 282 | 361 | 470 | 57,6k | 18,1 KB | 6,34 / 7,29 | 123 → 127 | 150 |
| 720–780 | 288,8 | 130,5 | 297 | 387 | 491 | 61,9k | 19,5 KB | 6,25 / 7,18 | 125 → 129 | 150 |
| 780–840 | 273,7 | 167,1 | 331 | 501 | 1041 | 66,0k | 20,9 KB | 6,16 / 7,01 | 128 → 185 | 222 |
| 840–900 | 263,7 | 187,0 | 370 | 446 | 602 | 70,0k | 22,1 KB | 6,17 / 7,22 | 177 → 187 | 223 |

- WS/private tính bằng MB. JMeter: CPU trung bình 0,87–2,34% mỗi phút; private ≤ 1254 MB. RAM trống máy thấp nhất 6333 MB.

### 4.3 Nhận định

- **[DK] Có suy giảm theo thời gian ở tải không đổi.** Cùng 200 VU, p95 tăng từ 23 ms (phút 2) lên 370 ms (phút 15), tức ×16; mean tăng từ 8,3 lên 187 ms. Thông lượng giảm từ 349,8 xuống 263,7 req/s (−24,6%).
  - Diễn biến có hai pha: phút 2–8 p95 23–60 ms, req/s ≈ 343–350, tương đối phẳng; từ phút 9 (≈ 39k đơn) p95 tăng đều khoảng 30 ms/phút và req/s giảm dần.
- **[DK]** Toàn lượt vẫn **đạt ngưỡng**: p95 lớn nhất mỗi phút là 370 ms < 500 ms, 0% lỗi, không mẫu nào > 2000 ms (max 1041 ms).
- **[DK]** Mức giảm thông lượng khớp mô hình vòng kín (closed loop): X ≈ N / (Z + R), với N = 200, Z ≈ 0,56 s/request (think 2,25 s/vòng 4 request).
  - R = 0,008 s → X ≈ 354 req/s (đo 349,8).
  - R = 0,187 s → X ≈ 268 req/s (đo 263,7).
  - Thông lượng giảm hoàn toàn do RT tăng, không có request bị mất.
- **[DK]** CPU backend tăng từ khoảng 5,2% lên khoảng 6,0–6,3% từ phút 7 rồi dừng ở đó (≈ 1 luồng logic). Response my-orders tăng ×30 (0,7 → 22,1 KB). Bốn label có p95 gần như bằng nhau ở mọi phút (ví dụ phút 15: 364 / 376 / 366 / 374 ms).
- **[GT]** Bốn label cùng chậm như nhau, kể cả `GET /api/products` vốn không đụng bảng `orders`. AI cho rằng đó là dấu hiệu xếp hàng chung ở một tài nguyên tuần tự: event loop Node và/hoặc kết nối SQLite duy nhất (`database.js:5`). Request my-orders ngày càng tốn kém (quét toàn bảng + serialize mảng dài) chiếm tài nguyên đó, khiến mọi request khác phải chờ.
- **[DK] Bộ nhớ backend:** working set dao động 65–187 MB, private lớn nhất 222,6 MB. Có lúc giảm mạnh, ví dụ 183 → 65 MB trong phút 3 (giống GC/trim). Từ phút 4 đến phút 15, mức nền tăng dần 76 → 187 MB.
- **[GT]** 15 phút chưa đủ để kết luận rò rỉ bộ nhớ. Mức nền tăng khớp với lượng dữ liệu phải giữ tạm khi serialize response my-orders lớn dần, hơn là rò rỉ thuần.

## 5. Spike (50 → 300 → 50 VU)

### 5.1 Gộp cả lượt (tham khảo)

| Label | count | lỗi % | p50 | p90 | p95 | p99 | max | req/s |
|---|---|---|---|---|---|---|---|---|
| 01_POST_login | 12649 | 0,00 | 4 | 107 | 249 | 512 | 816 | 21,13 |
| 02_GET_products | 12572 | 0,00 | 3 | 92 | 190,35 | 437,81 | 816 | 21,05 |
| 03_POST_checkout | 12465 | 0,00 | 9 | 146 | 300 | 543 | 818 | 20,93 |
| 04_GET_my_orders | 12423 | 0,00 | 4 | 130 | 299 | 531,76 | 825 | 20,89 |
| Total | 50609 | 0,00 | 6 | 115 | 261 | 511,9 | 825 | 83,97 |

### 5.2 Theo pha

| Pha | Cửa sổ (s) | VU | req/s | p95 | p99 | max | lỗi | CPU backend TB / max | WS backend |
|---|---|---|---|---|---|---|---|---|---|
| Nền trước | 0–180 (30–180 ổn định) | 50 | 44,0–44,5 | 9 | 12–14 | 31 | 0 | 0,82 / 1,60 | 54 → 120 MB |
| Đột biến – 30 s đầu | 180–210 | 300 | 251,7 | 13,4 | 21 | 44 | 0 | 3,77 / 4,68 | 120 → 175 MB |
| Đột biến | 210–240 | 300 | 260,3 | 95 | 144 | 193 | 0 | 3,75 / 4,97 | 173 → 176 MB |
| Đột biến | 240–270 | 300 | 246,5 | 341 | 415 | 517 | 0 | 3,51 / 4,57 | 174 → 178 MB |
| Đột biến – 30 s cuối | 270–300 | 300 | 229,1 | **557** | 683 | 825 | 0 | 3,34 / 4,78 | 175 → 179 MB |
| Hồi phục – 30 s đầu | 300–330 | 50 | 44,1 | 9 | 13 | 15 | 0 | 0,92 / 1,51 | 176 → 179 MB |
| Nền sau | 330–600 | 50 | 42,0–44,3 | 8–9 | 10,7–13,7 | 31 | 0 | 0,90 / 1,75 | 175 → 179 MB |

Chi tiết cửa sổ 10 s trong pha đột biến: p95 14 → 13 → 14 → 49 → 111 → 98 → 168 → 262 → 391 → 481 → 651 → **13** (290–300 s); req/s 226 → 265 → 264 → 263 → 259 → 259 → 256 → 256 → 227 → 231 → 217 → 239.

- 30 s cuối pha đột biến có p95 557 ms > 500 ms; theo label: login 570, products 488, checkout 579, my-orders 562.
- JMeter: CPU trung bình ≤ 1,75% mỗi pha; RAM trống thấp nhất 5817 MB.

### 5.3 Nhận định

- **[DK] SUT hấp thụ được bước nhảy ×6 VU trong 5 s.** 30 s đầu sau đột biến, req/s tăng ×5,7 (44 → 252) mà p95 chỉ 9 → 13 ms. Cả lượt 0% lỗi, max 825 ms < 2000 ms.
- **[DK] Nếu giữ đỉnh lâu, RT tăng dần:** p95 vượt 500 ms ở 30 s cuối của pha đột biến (557 ms), dù số VU không đổi. Đây là lần duy nhất trong Spike vượt ngưỡng p95.
- **[DK] Hồi phục nhanh, trọn vẹn:** ngay cửa sổ 30 s đầu sau khi giảm về 50 VU (300–330 s), p95 = 9 ms, bằng mức nền trước đột biến. Từ 300 s đến cuối lượt, mọi cửa sổ 10 s có p95 8–9 ms. Thời gian hồi phục < 10 s, không có lỗi kéo dài hay trạng thái hỏng.
- **[DK]** RT trở về 13–40 ms ở giây 290–299, khi 300 VU vẫn đang chạy (req/s ≈ 239). Trong giây 280–289, RT có nhiều đợt vọt lên 600–825 ms.
- **[DK]** CPU backend trong pha đột biến chỉ 3,3–3,8% trung bình (khoảng 0,6 luồng), chưa tới mức ≈ 6% như ở Stress/Soak.
- **[GT]** Do đó nghẽn trong Spike không giống Stress/Soak (CPU event loop). AI nghi ngờ thời gian chờ I/O ghi của SQLite: rollback journal, mỗi câu ghi là một transaction riêng, hai câu ghi mỗi vòng (UPDATE ở login, INSERT ở checkout). Giả thuyết này chưa kiểm được vì `monitor.csv` không đo disk I/O. Nguyên nhân RT tự hạ ở giây 290 cũng chưa xác định từ dữ liệu hiện có.
- **[DK]** Bộ nhớ backend không trả về mức trước đột biến: WS giữ khoảng 175–179 MB tới cuối lượt, trong khi nền trước đột biến là 54–120 MB. RT nền sau vẫn bằng nền trước.

## 6. Nút thắt nghi ngờ – căn cứ mã SUT

Mã SUT: `../eshop-sut/backend` @ `de0f48f`.

| # | Nút thắt nghi ngờ | Dữ kiện từ kết quả [DK] | Căn cứ mã | Mức chắc chắn |
|---|---|---|---|---|
| B1 | **Event loop Node đơn luồng** bão hoà CPU | CPU backend dừng ở ≈ 6–6,3% của máy (≈ 1/16 luồng) ở Stress 480–720 s, Soak từ phút 7, Stress mở rộng từ 120 s; req/s ngừng tăng hoặc giảm đúng lúc đó | `server.js:570` `app.listen(PORT…)` một tiến trình, không cluster; `server.js:8` cổng cố định | GT – mạnh (CPU khớp đúng 1 luồng) |
| B2 | **`GET /api/orders/my-orders` không phân trang, không index `user_id`** | Response tăng ×30 ở Soak (0,7 → 22,1 KB); RT tăng theo số đơn ở tải không đổi; my-orders có p95 cao nhất (Stress mở rộng 2084 ms) và chiếm 53,6% lỗi | `server.js:311-316`: `SELECT * FROM orders WHERE user_id = ? ORDER BY id DESC`, trả toàn bộ mảng; `database.js:74-81` bảng `orders` chỉ có PK, không `CREATE INDEX` | GT – mạnh cho response size (đo được); phần quét toàn bảng suy từ schema, chưa đo `EXPLAIN QUERY PLAN` |
| B3 | **Một kết nối SQLite dùng chung, rollback journal, mỗi câu ghi một transaction** | Checkout chậm nhất ở Load (p95 12 ms so với 5–6 ms); trong Spike, RT tăng khi CPU backend chưa bão hoà (3,5%) | `database.js:5` một `new sqlite3.Database` cho mọi request; không có `PRAGMA` (journal_mode, synchronous) trong mã; `server.js:301-303` INSERT orders không gom | GT – trung bình (chưa có số đo I/O) |
| B4 | **Login luôn ghi CSDL** dù đăng nhập đúng | Login là label lỗi nhiều thứ hai ở Stress mở rộng (1802) dù chỉ đọc 1 user | `server.js:47-50` `UPDATE users SET login_attempts = 0, locked_until = NULL` ở mọi lần đăng nhập đúng, kể cả khi đã bằng 0 | GT – trung bình |
| B5 | Login tra `users` theo email không index, trả cả bản ghi user | Ảnh hưởng nhỏ ở quy mô hiện tại (~402 dòng users) | `server.js:35` `SELECT * FROM users WHERE email = ?`; `database.js:50-62` không index/UNIQUE email; `server.js:52` trả `user` | GT – yếu ở dữ liệu hiện tại |

- **Loại trừ:** máy sinh tải không phải nút thắt (JMeter CPU ≤ 2,6% trung bình mỗi cửa sổ ở mọi lượt, thread đạt đủ, RAM trống ≥ 5,3 GB). Không có rate limit hay middleware chặn tải (`server.js:11-12` chỉ `cors()` và `bodyParser.json()`).
- **Hạn chế đo:** JMeter và SUT chạy chung máy; monitor không đo disk I/O, event-loop lag hay GC của Node. B1–B4 là suy luận từ tương quan giữa CPU, kích thước response, RT và mã nguồn, chưa có thí nghiệm cô lập (ví dụ chạy lại khi đã có index).

## 7. Đề xuất ngưỡng hiệu năng

SRS không có yêu cầu hiệu năng (A9). Các ngưỡng dưới đây là đề xuất của AI dựa trên số đo, để SV chốt.

| # | Chỉ số | Ngưỡng đề xuất | Áp dụng | Lý do |
|---|---|---|---|---|
| T1 | p95 mỗi label | **≤ 50 ms** | Tải bình thường (≈ 50 VU, ≈ 22 req/s) | Load đo p95 5–12 ms. 50 ms ≈ 4 lần mức đo của label chậm nhất (checkout 12 ms): đủ rộng cho nhiễu máy cục bộ, vẫn bắt được hồi quy cỡ ×4 mà ngưỡng 500 ms bỏ qua |
| T2 | p99 mỗi label | ≤ 100 ms | Tải bình thường | Load đo p99 8–17 ms; giữ tỉ lệ p99/p95 ≈ 2 |
| T3 | p95 mỗi label | **≤ 500 ms** (giữ A11) | Tải đỉnh / stress | Ranh giới thực tế: Stress mở rộng vượt 500 ms ở 350 VU theo label. Dùng làm ranh giới điểm gãy, không phải mục tiêu vận hành |
| T4 | Tỉ lệ lỗi | **0%** ở tải bình thường; **≤ 1%** ở tải đỉnh | Mọi lượt | Load/Stress/Soak/Spike đều 0%. Lỗi chỉ xuất hiện ở ≥ 450 VU và đều là mẫu > 2000 ms, nên > 0% ở tải bình thường đã là bất thường |
| T5 | Thông lượng tối thiểu | **≥ 400 req/s** với p95 ≤ 500 ms | Năng lực đỉnh | Stress chính đạt 412 req/s (p95 84 ms) ở 250 VU và 424,5 req/s ở 300 VU; Stress mở rộng 464,6 req/s ở 300 VU. 400 req/s chừa khoảng 5–15% dưới mức đỉnh đo được |
| T6 | Thông lượng bền 15 phút | **≥ 260 req/s** với p95 ≤ 400 ms, 0% lỗi | Soak | Phút cuối Soak đạt 263,7 req/s, p95 370 ms |
| T7 | Cờ hồi quy | p95 tăng > 20% hoặc req/s giảm > 10% so với baseline cùng cấu hình và cùng lượng dữ liệu | So sánh giữa các lượt | Lặp Load cho p95 ổn định 9–10,5 ms/phút; 20% ≈ 2 ms vẫn trên mức nhiễu theo phút. Cần cố định lượng dữ liệu vì RT phụ thuộc số đơn (§3.4, §4.3) |

## 8. Endurance threshold

| Thành phần | Giá trị | Căn cứ |
|---|---|---|
| **Max stable RPS (bền 15 phút)** | **≈ 264 req/s** workflow (200 VU, think ×0,25) | Cửa sổ cuối Soak (840–900 s): 263,7 req/s, p95 370 ms, 0% lỗi; suốt 15 phút không cửa sổ nào vượt p95 500 ms hay lỗi 1% |
| Max stable RPS (ngắn hạn, CSDL ít đơn) | ≈ 343–350 req/s trong 8 phút đầu (≤ 39k đơn), p95 ≤ 60 ms | Soak 60–480 s |
| Thông lượng trung bình cả Soak | 311,5 req/s workflow (280432 mẫu tổng / 900 s) | stats_truth Soak |
| **Trần bộ nhớ backend** | **222,6 MB private / 187,3 MB working set** (Soak); lớn nhất mọi lượt 241,2 MB private / 223,8 MB WS (Stress mở rộng, 500 VU) | `monitor.csv` |
| CPU backend ở mức bền | ≈ 6,2% của máy ≈ 1 luồng logic, kín từ phút 7 | `monitor.csv` |
| Thời gian tới khi vượt ngưỡng (ngoại suy) | p95 tăng ≈ 28 ms/phút trong 4 phút cuối (258 → 370 ms). Nếu tuyến tính, p95 vượt 500 ms khoảng phút 19–20 (≈ 85–90k đơn) | **[GT]** ngoại suy tuyến tính, chưa chạy kiểm chứng |

Kết luận endurance:

- Ở 200 VU, SUT bền trong 15 phút theo ngưỡng (p95 ≤ 500 ms, 0% lỗi), nhưng **không ở trạng thái ổn định**: RT tăng và thông lượng giảm đều theo lượng đơn tích luỹ.
- Endurance threshold nên phát biểu kèm điều kiện dữ liệu: **≈ 264 req/s trong 15 phút khi bảng `orders` tăng tới ≈ 70k dòng; trần bộ nhớ backend ≈ 223 MB.**
- Không thấy rò rỉ bộ nhớ không giới hạn trong 15 phút.

## 9. Tóm tắt

1. **Load:** đạt ngưỡng dư dả (p95 ≤ 12 ms, 0% lỗi, RT phẳng).
2. **Điểm bão hoà:** khoảng 250–300 VU, ≈ 412–465 req/s. CPU backend chạm ≈ 1 luồng logic, req/s ngừng tăng.
3. **Điểm gãy theo ngưỡng:** Stress chính (≤ 300 VU) chưa gãy. Stress mở rộng gãy p95 ở 350 VU (theo label) / 400 VU (gộp), gãy lỗi ở 450 VU (4,37%); lỗi đều là mẫu > 2000 ms.
4. **Soak:** suy giảm theo thời gian ở tải không đổi (p95 23 → 370 ms, req/s −24,6%), vẫn trong ngưỡng.
5. **Spike:** chịu được ×6 VU; giữ đỉnh 2 phút thì p95 lên 557 ms; hồi phục về nền trong < 10 s.
6. **Nút thắt nghi ngờ chính:**
   - event loop Node đơn luồng (B1);
   - my-orders trả toàn bộ đơn, không index, không phân trang (B2);
   - SQLite một kết nối, rollback journal, mỗi câu ghi một transaction (B3).

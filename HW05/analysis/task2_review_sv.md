# Task 2 – Review kết quả phân tích và đề xuất tối ưu của AI

> 🔒 Toàn bộ nội dung do em (Lê Tấn Hiệp – 23120255) tự viết. AI chỉ dựng khung trống này.
> Bản AI được review (đã đóng băng, không sửa):
> - Bước 7 – phân tích + ngưỡng: `appendix/ai-outputs/step7/` (commit 5c55523)
> - Bước 8 – đề xuất tối ưu: `appendix/ai-outputs/step8/` (commit d365afb)

## 1. Nguồn dữ kiện dùng để đối chiếu

| Mã | Nguồn | Đường dẫn / lệnh | Dùng để kiểm |
|---|---|---|---|
| N1 | `<SV điền>` | `<SV điền>` | `<SV điền>` |
| N2 | | | |
| N3 | | | |

<!-- Ví dụ loại nguồn: jtl gốc, stats_truth, monitor.csv, html_full, server.js @ de0f48f -->

## 2. Chỗ AI đọc sai / diễn giải sai số liệu (bước 7)

| # | Khẳng định của AI (trích ngắn) | Vị trí trong 07_ai_analysis.md | Giá trị thật | Nguồn (mã N + lệnh/ô) | Loại sai | Mức ảnh hưởng | Nguồn phát hiện |
|---|---|---|---|---|---|---|---|
| E1 | `<SV điền>` | `<mục/dòng>` | `<SV điền>` | `<SV điền>` | `<SV điền>` | `<SV điền>` | SV |
| E2 | | | | | | | |
| E3 | | | | | | | |

**Ghi chú từng lỗi** (vì sao sai, tính lại thế nào):

- **E1:** `<SV viết>`
- **E2:** `<SV viết>`

## 3. Review ngưỡng AI đề xuất

| # | Ngưỡng AI đề xuất | Có khớp dữ kiện đo được không | Căn cứ (mã N) | Em giữ / sửa / bỏ | Ngưỡng em chốt |
|---|---|---|---|---|---|
| T1 | Tải bình thường: p95 ≤ 50 ms, p99 ≤ 100 ms, lỗi 0% | `<SV điền>` | | | |
| T2 | Tải đỉnh: p95 ≤ 500 ms, lỗi ≤ 1%, ≥ 400 req/s | | | | |
| T3 | Cờ hồi quy: p95 tăng > 20% hoặc req/s giảm > 10% | | | | |
| T4 | Endurance: ≈ 264 req/s bền 15 phút (orders ≈ 70k dòng) | | | | |
| T5 | Trần bộ nhớ: 222,6 MB private / 187,3 MB working set | | | | |

`<SV viết: nhận xét chung về ngưỡng>`

## 4. Phân loại đề xuất tối ưu (bước 8)

Quy ước: **Feasible** = áp dụng được trên SUT, có căn cứ trong code · **Hallucinated** = dựa trên điều không có trong code/dữ liệu, hoặc sai về kỹ thuật.

| Mã | Đề xuất của AI | Nút thắt AI gán | Căn cứ trong code SUT (file:dòng @ de0f48f) | Có dữ kiện đo được ủng hộ không (mã N) | Phân loại | Lý do | Nguồn phát hiện |
|---|---|---|---|---|---|---|---|
| O1 | Index orders(user_id, id) | `<SV điền>` | `<SV điền>` | `<SV điền>` | `<Feasible/Hallucinated>` | `<SV viết>` | SV |
| O2 | Phân trang keyset + chọn cột cho my-orders | | | | | | |
| O3 | WAL + synchronous=NORMAL + busy_timeout | | | | | | |
| O4 | Login chỉ UPDATE khi bộ đếm/khoá khác mặc định | | | | | | |
| O5 | Index UNIQUE users.email | | | | | | |
| O6 | Cluster nhiều tiến trình Node | | | | | | |
| O7 | Cache GET /api/products | | | | | | |
| O8 | Pool kết nối đọc khi đã bật WAL | | | | | | |
| O9 | Bỏ trường thừa trong response login | | | | | | |

## 5. Tổng hợp

| Hạng mục | Số lượng |
|---|---|
| Lỗi đọc/diễn giải số liệu (mục 2) | `<n>` |
| Ngưỡng giữ / sửa / bỏ (mục 3) | `<n> / <n> / <n>` |
| Đề xuất Feasible / Hallucinated (mục 4) | `<n> / <n>` |

`<SV viết: kết luận ngắn – AI phân tích đúng/sai ở đâu, vì sao>`

## 6. Ghi chú nguồn phát hiện

<!-- Mỗi ý ghi rõ: SV tự tìm / phiên thảo luận / Claude Code. Không nhận ý của AI là của mình. -->

- `<SV điền nếu có ý nào không do em tự tìm>`

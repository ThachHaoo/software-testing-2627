# Task 3 – Đề xuất mô hình Continuous Performance Testing (G9.6)

> 🔒 Toàn bộ nội dung do em (Lê Tấn Hiệp – 23120255) tự viết. AI chỉ dựng khung trống này.
> Lưu đồ Mermaid ở mục 2 do Claude Code vẽ **đúng theo bảng bước em viết ở mục 2.1**, không thêm bước.
> Yêu cầu của đề (Task 3): mô hình theo dõi commit của SUT, quyết định có chạy perf test không, gắn cờ hồi quy p95; có lưu đồ và thảo luận đánh đổi (chi phí, báo động giả).

## 0. Bối cảnh áp dụng

| Mục | Nội dung |
|---|---|
| SUT / repo được theo dõi | `<SV điền>` |
| Nơi chạy pipeline | `<SV điền>` |
| Môi trường chạy perf test | `<SV điền>` |
| Bộ test dùng lại từ bài này | `<SV điền: jmx/kịch bản nào, cấu hình nào>` |
| Baseline lấy từ đâu | `<SV điền: lượt chạy / commit / file nào>` |

## 1. Mô hình tổng quan

`<SV viết: mô tả mô hình trong vài đoạn – các thành phần và cách chúng nối với nhau>`

## 2. Lưu đồ

### 2.1 Bảng bước (nguồn để vẽ lưu đồ)

| Mã | Loại (bắt đầu / hành động / quyết định / kết thúc) | Nội dung bước | Nếu Có → | Nếu Không → |
|---|---|---|---|---|
| S1 | `<SV điền>` | `<SV điền>` | `<mã>` | `<mã / –>` |
| S2 | | | | |
| S3 | | | | |
| S4 | | | | |
| S5 | | | | |

<!-- Thêm/bớt dòng tuỳ ý. Bước hành động chỉ điền cột "Nếu Có" làm bước kế tiếp. -->

### 2.2 Lưu đồ Mermaid

<!-- Claude Code vẽ từ bảng 2.1 sau khi em commit bảng. -->

```mermaid
%% <CC vẽ theo bảng 2.1>
```

## 3. Kích hoạt (watch commit)

| Câu hỏi | Em chọn | Lý do |
|---|---|---|
| Sự kiện nào kích hoạt pipeline? | `<SV điền>` | `<SV viết>` |
| Nhánh nào được theo dõi? | `<SV điền>` | `<SV viết>` |
| Có lịch chạy định kỳ không? | `<SV điền>` | `<SV viết>` |

## 4. Quyết định có chạy perf test cho một commit

| Điều kiện | Kết quả quyết định | Căn cứ (file/đường dẫn trong SUT, dữ kiện bài này) |
|---|---|---|
| `<SV điền>` | `<Chạy đầy đủ / Chạy rút gọn / Bỏ qua>` | `<SV viết>` |
| | | |
| | | |

`<SV viết: giải thích ngắn cách áp bảng trên, xử lý khi không chắc>`

## 5. Chạy gì

| Mức chạy | Kịch bản / cấu hình | Thời lượng | Khi nào dùng |
|---|---|---|---|
| `<SV điền>` | `<SV điền>` | `<SV điền>` | `<SV điền>` |
| | | | |

## 6. Phát hiện hồi quy p95

| Mục | Nội dung |
|---|---|
| Chỉ số so sánh | `<SV điền: p95 theo label / Total / cả hai>` |
| Baseline | `<SV điền>` |
| Quy tắc gắn cờ | `<SV điền: ngưỡng, điều kiện>` |
| Liên hệ ngưỡng đã chốt ở Task 2 | `<SV điền: T… ở task2_review_sv.md>` |
| Cách giảm nhiễu trước khi kết luận | `<SV điền>` |
| Khi gắn cờ thì làm gì | `<SV điền>` |

`<SV viết: ví dụ áp quy tắc trên số đo thật của bài này (nêu file nguồn)>`

## 7. Báo kết quả

| Mục | Nội dung |
|---|---|
| Kênh báo | `<SV điền>` |
| Nội dung báo cáo gồm | `<SV điền>` |
| Lưu kết quả/baseline ở đâu | `<SV điền>` |
| Có chặn merge/deploy không | `<SV điền>` |

## 8. Đánh đổi

### 8.1 Chi phí

| Yếu tố chi phí | Ước lượng / căn cứ | Cách em giảm |
|---|---|---|
| `<SV điền>` | `<SV điền>` | `<SV viết>` |
| | | |

### 8.2 Báo động giả và bỏ sót

| Tình huống | Nguyên nhân | Cách em xử lý |
|---|---|---|
| Báo động giả: `<SV điền>` | `<SV viết>` | `<SV viết>` |
| Bỏ sót: `<SV điền>` | `<SV viết>` | `<SV viết>` |

`<SV viết: nhận xét chung về cân bằng giữa chi phí, báo động giả và bỏ sót>`

## 9. Giới hạn của đề xuất

- `<SV viết>`

## 10. Ghi chú nguồn

<!-- Ghi rõ ý nào lấy từ đâu: SV tự nghĩ / phiên thảo luận / Claude Code / tài liệu (kèm link). Số liệu dẫn từ file nào. -->

- `<SV điền>`

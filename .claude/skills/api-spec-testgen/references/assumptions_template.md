# Khảo sát – <tên API> (`<METHOD> <endpoint>`)

<!-- Script đọc các bảng theo mã ở cột đầu (V-, S-, T-, A-xx). Giữ nguyên số cột; dấu | trong ô viết \|.
     Ô "<SV duyệt>" do SV điền ở bước 1; AI không điền. -->

## 1. Nguồn đã đọc

Chỉ đặc tả (hộp đen). Ghi file + dòng.

- `README.md:<dòng>` – <FR/SEC nào>
- `api_specification.md:<dòng>` – API-<mục>

## 2. Biến đầu vào

Mọi trường body, path param, query, header và token.

| Mã | Biến | Vị trí | Ràng buộc đặc tả nêu | Trích từ |
|---|---|---|---|---|
| V-01 | | body | (trích nguyên văn; im lặng → "không nêu, xem A-xx") | |

## 3. Trạng thái

| Mã | Trạng thái | Cách quan sát (API đọc lại) | Trích từ |
|---|---|---|---|
| S-01 | | | |

## 4. Chuyển trạng thái

Liệt kê cả cặp (trạng thái × sự kiện) không hợp lệ. API không có máy trạng thái nghiệp vụ → dùng trạng thái
dữ liệu hoặc phiên mà đặc tả có căn cứ.

| Mã | Từ | Sự kiện | Đến | Hợp lệ? | Trích từ |
|---|---|---|---|---|---|
| T-01 | S-01 | | S-02 | có | |

## 5. API phụ cho setup / đọc lại / dọn

- `<METHOD> <path>` – dùng để … (api_specification.md:<dòng>)

## 6. Giả định

Loại: `schema` (hình dạng response) · `status` (mã HTTP) · `miền` · `trạng thái` · `mâu thuẫn` (README thắng api_specification).
SV duyệt: `OK` (có thể thêm ghi chú sau OK) hoặc `BỎ` + lý do.

| Mã | Loại | Đặc tả nói gì (file:dòng) | Giả định | Vì sao | SV duyệt |
|---|---|---|---|---|---|
| A-01 | schema | | | | <SV duyệt> |

## 7. Duyệt phạm vi

- Biến, trạng thái, chuyển trạng thái và SEC trong `api.toml`: <SV duyệt>

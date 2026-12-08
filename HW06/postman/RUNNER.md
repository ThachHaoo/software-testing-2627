# Chạy data-driven bằng Collection Runner

1. Bật backend (`cd ../eshop-sut/backend; node server.js`). Trong Postman: Import `HW06_API.postman_collection.json` và `env.local.json`, chọn environment **HW06 local**.
2. Chuột phải folder **04-data-driven-coupon** → **Run folder**.
3. Ở ô chọn file dữ liệu (Data / Test data file), chọn `postman/data/coupon_dom.csv`; Iterations tự thành **9**. Bấm Preview để xem 9 dòng.
4. Bấm **Run**. Mỗi dòng tạo một user mới rồi áp mã; Expected lấy từ CSV (sinh từ `api2-coupon/tc.json`).
5. Kết quả giống lượt chính thức: 5 dòng pass (CPN-DOM-02, 03, 05, 07, 10), 4 dòng fail (CPN-DOM-01, 04, 06, 08; xem `ci/known_bugs.md`). Chụp màn hình kết quả.

Lệnh Newman tương đương, chạy trong `HW06/`: `npx newman run postman/HW06_API.postman_collection.json -e postman/env.local.json --folder 04-data-driven-coupon -d postman/data/coupon_dom.csv`

# Chạy data-driven với file CSV

Collection Runner của Postman desktop chỉ cho chọn data file ở gói trả phí (`evidence/postman_runner_paywall.png`), nên chạy bằng Newman:

1. Bật backend: trong `eshop-sut/backend` chạy `node server.js`.
2. Trong `HW06/` chạy `npm ci` (lần đầu), rồi:

   ```
   npx newman run postman/HW06_API.postman_collection.json -e postman/env.local.json --folder 04-data-driven-coupon -d postman/data/coupon_dom.csv -r cli,htmlextra --reporter-htmlextra-export newman/official/datadriven.html
   ```

3. Newman chạy 9 iteration, mỗi dòng CSV một lần. Mỗi dòng tạo một user mới rồi áp mã; Expected lấy từ CSV (sinh từ `api2-coupon/tc.json` bằng `scripts/data_driven.py`).
4. Kết quả đúng như lượt chính thức: 5 dòng pass (CPN-DOM-02, 03, 05, 07, 10), 4 dòng fail (CPN-DOM-01, 04, 06, 08; xem `ci/known_bugs.md`).

Có gói trả phí thì chạy được trong Postman: chuột phải folder `04-data-driven-coupon` → Run folder → chọn `postman/data/coupon_dom.csv`.

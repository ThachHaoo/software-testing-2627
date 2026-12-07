# TC SV tự viết – Update profile

Mỗi TC một khối. Nguồn: mã cách nhau bằng dấu phẩy (FR-xx, SEC-xx, API-x.y, A-xx). Expected viết trên một dòng.

### PRO-SV-01 – Verify update profile rejects mass assignment of nested or lowercase/snake_case privilege fields (is_admin, permissions)

- Nhóm: security
- Nguồn: FR-04, SEC-06, A-21, A-01, A-02, A-24
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", role = "user" (S-02)
- Request: PUT /api/users/me, auth={"bearer": "{{tok}}"}, body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM", "is_admin": true, "permissions": ["admin"]}
- Expected: Trả 200, 400 hoặc 403; đọc lại hồ sơ qua GET /api/users/me: role vẫn là "user" và gọi GET /api/admin/users bằng token của tài khoản này bị từ chối 403

### PRO-SV-02 – Verify update profile rejects HTTP header/CRLF injection characters in name and shipping_address

- Nhóm: security
- Nguồn: FR-04, SEC-05, A-09, A-02, A-24
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request: PUT /api/users/me, auth={"bearer": "{{tok}}"}, body: {"name": "Le Van C\r\nSet-Cookie: admin=true", "phone": "0912345678", "shipping_address": "123 Le Loi\r\nX-Injected: 1"}
- Expected: Trả 400 hoặc lưu chuỗi đã loại bỏ ký tự điều khiển xuống dòng; đọc lại hồ sơ qua GET /api/users/me: không tồn tại header tiêm nhiễm và dữ liệu không làm hỏng cấu trúc phản hồi

### PRO-SV-03 – Verify update profile rejects boolean value for name and shipping_address

- Nhóm: domain
- Nguồn: A-19, A-09, A-24, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request: PUT /api/users/me, auth={"bearer": "{{tok}}"}, body: {"name": true, "phone": "0912345678", "shipping_address": false}
- Expected: Trả 400 vì name và shipping_address là kiểu boolean, không phải chuỗi; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)

### PRO-SV-04 – Verify update profile rejects text/plain Content-Type header

- Nhóm: schema
- Nguồn: API-2.2, A-10, A-05, A-06, A-24
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request: PUT /api/users/me, auth={"bearer": "{{tok}}"}, header Content-Type: text/plain, raw body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}
- Expected: Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; đọc lại hồ sơ: name vẫn là "Nguyen Van A"

### PRO-SV-05 – Verify update profile rejects phone containing full-width Unicode digits (０９１２３４５６７８)

- Nhóm: domain
- Nguồn: FR-04, A-14, A-09, A-24, A-02
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02)
- Request: PUT /api/users/me, auth={"bearer": "{{tok}}"}, body: {"name": "Le Van C", "phone": "０９１２３４５６７８", "shipping_address": "123 Le Loi, Q1, TP.HCM"}
- Expected: Trả 400 vì chữ số Unicode full-width không phải chữ số ASCII 0-9; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)

### PRO-SV-06 – Verify missing Authorization header is checked before malformed JSON body

- Nhóm: state
- Nguồn: SEC-02, A-07, A-10, A-02, A-24
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", chưa có số điện thoại và địa chỉ (S-02); request gửi không có token và body JSON hỏng cú pháp (S-01)
- Request: PUT /api/users/me, auth=none, raw body: {"name": "Le Van C", "phone": "0912345678"
- Expected: Trả 401 (ưu tiên kiểm tra xác thực trước khi parse body JSON), không trả 400 hay 500; đọc lại bằng token đúng: hồ sơ vẫn giữ nguyên trạng thái S-02
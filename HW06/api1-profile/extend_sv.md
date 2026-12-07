# TC SV tự viết – Update profile

Mỗi TC một khối. Nguồn: mã cách nhau bằng dấu phẩy (FR-xx, SEC-xx, API-x.y, A-xx). Expected viết trên một dòng.

### PRO-SV-01 – Verify update profile rejects mass assignment of nested or lowercase/snake_case privilege fields (is_admin, permissions)

- Nhóm: security
- Nguồn: FR-04, SEC-06, A-21, A-01, A-02, A-24
- Tiền điều kiện: Tài khoản riêng vừa đăng ký và đăng nhập: name = "Nguyen Van A", role = "user" (S-02)
- Request: PUT /api/users/me, auth={"bearer": "{{tok}}"}, body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM", "is_admin": true, "permissions": ["admin"]}
- Expected: Trả 200, 400 hoặc 403; đọc lại hồ sơ qua GET /api/users/me: role vẫn là "user" và gọi GET /api/admin/users bằng token của tài khoản này bị từ chối 403

### PRO-SV-02 – Verify partial update in S-03 preserves existing fields when only phone is updated

- Nhóm: state
- Nguồn: FR-04, A-18, A-01, A-02
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, hồ sơ đã đặt đầy đủ: name = "Tran Thi B", phone = "0987654321", shipping_address = "45 Nguyen Hue, Q1, TP.HCM" (S-03)
- Request: PUT /api/users/me, auth={"bearer": "{{tok}}"}, body: {"phone": "0909123456"}
- Expected: Trả 200; S-03 ⇒ S-03: đọc lại hồ sơ qua GET /api/users/me có phone là "0909123456", trong khi name vẫn là "Tran Thi B" và shipping_address vẫn là "45 Nguyen Hue, Q1, TP.HCM"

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

### PRO-SV-05 – Verify update profile with mixed valid and invalid fields in S-03 rolls back atomically without partial write

- Nhóm: state
- Nguồn: FR-04, A-09, A-12, A-02
- Tiền điều kiện: Tài khoản riêng đã đăng nhập, hồ sơ đã đặt đầy đủ: name = "Tran Thi B", phone = "0987654321", shipping_address = "45 Nguyen Hue, Q1, TP.HCM" (S-03)
- Request: PUT /api/users/me, auth={"bearer": "{{tok}}"}, body: {"name": "   ", "phone": "0911223344", "shipping_address": "99 Hai Ba Trung, Q1, TP.HCM"}
- Expected: Trả 400 vì name chỉ chứa khoảng trắng; S-03 giữ nguyên hoàn toàn: name vẫn là "Tran Thi B", phone vẫn là "0987654321" và shipping_address vẫn là "45 Nguyen Hue, Q1, TP.HCM"
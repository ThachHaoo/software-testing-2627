# TC SV tự viết – Admin order status

Mỗi TC một khối. Nguồn: mã cách nhau bằng dấu phẩy (FR-xx, SEC-xx, API-x.y, A-xx). Expected viết trên một dòng.

### ORD-SV-01 – Verify admin cannot transition order after user has already canceled it

- Nhóm: state
- Nguồn: FR-10, FR-18, API-4.6, A-17, A-04, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending, sau đó chính user gọi PUT /api/orders/:id/cancel để hủy đơn sang canceled
- Request: PUT /api/admin/orders/{{oid}}/status, auth=admin, body: {"status": "confirmed"}
- Expected: Trả 400 vì đơn đã ở trạng thái kết thúc canceled do user hủy trước đó; đọc lại đơn qua GET /api/orders/{{oid}}: vẫn là canceled

### ORD-SV-02 – Verify user cannot cancel order after admin has moved it to shipping

- Nhóm: state
- Nguồn: FR-10, FR-18, API-4.6, A-04, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng được admin chuyển lần lượt pending -> confirmed -> shipping qua PUT /api/admin/orders/:id/status
- Request: PUT /api/orders/{{oid}}/cancel, auth={"bearer": "{{tok}}"}
- Expected: Trả 400 hoặc 403 vì đơn đã ở trạng thái shipping nên user không được tự hủy; đọc lại đơn qua GET /api/orders/{{oid}}: vẫn là shipping

### ORD-SV-03 – Verify update order status rejects token of a deleted admin/user account

- Nhóm: security
- Nguồn: SEC-02, SEC-03, FR-19, A-06, A-04, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending; tạo một tài khoản phụ lấy token rồi dùng admin xóa tài khoản đó qua DELETE /api/admin/users/:id
- Request: PUT /api/admin/orders/{{oid}}/status, auth={"bearer": "{{deletedTok}}"}, body: {"status": "confirmed"}
- Expected: Trả 401 vì tài khoản gắn với token không còn tồn tại; đọc lại đơn: vẫn là pending

### ORD-SV-04 – Verify update order status rejects status containing newline or null byte control characters

- Nhóm: domain
- Nguồn: FR-10, A-10, A-11, A-04, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Request: PUT /api/admin/orders/{{oid}}/status, auth=admin, body: {"status": "confirmed\r\n"}
- Expected: Trả 400 vì status chứa ký tự điều khiển xuống dòng không thuộc 5 giá trị hợp lệ; đọc lại đơn: vẫn là pending

### ORD-SV-05 – Verify update order status rejects text/plain Content-Type header

- Nhóm: schema
- Nguồn: API-6.2, A-13, A-02, A-03, A-18, A-20
- Tiền điều kiện: User riêng có một đơn riêng đang ở pending
- Request: PUT /api/admin/orders/{{oid}}/status, auth=admin, header Content-Type: text/plain, raw body: {"status": "confirmed"}
- Expected: Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; đọc lại đơn: vẫn là pending

### ORD-SV-06 – Verify admin can still transition an order even after the owner user account is deleted

- Nhóm: state
- Nguồn: FR-10, FR-18, FR-19, API-6.2, A-01, A-18, A-20, A-21
- Tiền điều kiện: User riêng tạo một đơn hàng ở trạng thái pending, sau đó admin xóa tài khoản user này qua DELETE /api/admin/users/:id nhưng đơn hàng vẫn tồn tại trong hệ thống
- Request: PUT /api/admin/orders/{{oid}}/status, auth=admin, body: {"status": "confirmed"}
- Expected: Trả 200 (hoặc 404 nếu xóa user kéo theo xóa đơn); kiểm tra qua GET /api/admin/orders trạng thái đơn phản ánh đúng kết quả và không trả lỗi 500
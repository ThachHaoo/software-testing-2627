# TC SV tự viết – Apply coupon

Mỗi TC một khối. Nguồn: mã cách nhau bằng dấu phẩy (FR-xx, SEC-xx, API-x.y, A-xx). Expected viết trên một dòng.

### CPN-SV-01 – Verify apply coupon rejects token of a deleted user account

- Nhóm: security
- Nguồn: SEC-02, FR-09, FR-19, A-06, A-02, A-03, A-25
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập lấy token, sau đó tài khoản này bị admin xóa qua DELETE /api/admin/users/:id
- Request: POST /api/apply-coupon, auth={"bearer": "{{tok}}"}, raw: {"code": "SAVE10", "total_amount": 500000}
- Expected: Trả 401 vì tài khoản gắn với JWT không còn tồn tại; không có discount_amount và final_amount trong response

### CPN-SV-02 – Verify apply coupon ignores client-supplied discount_amount and final_amount overrides in body

- Nhóm: security
- Nguồn: FR-09, API-5.1, A-01, A-22
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Request: POST /api/apply-coupon, auth={"bearer": "{{tok}}"}, raw: {"code": "SAVE10", "total_amount": 500000, "discount_amount": 499000, "final_amount": 1000}
- Expected: Trả 200; server tự tính discount_amount = 50000 và final_amount = 450000, bỏ qua giá trị giả mạo do client gửi trong body

### CPN-SV-03 – Verify apply coupon rejects non-integer or floating-point subnormal total_amount (1e-324)

- Nhóm: domain
- Nguồn: FR-09, A-07, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Request: POST /api/apply-coupon, auth={"bearer": "{{tok}}"}, raw: {"code": "SAVE10", "total_amount": 1e-324, "user_id": {{uid}}}
- Expected: Trả 400 vì total_amount nhỏ hơn ngưỡng tối thiểu (bị đọc thành 0 trong JS runtime); không có discount_amount và final_amount trong response

### CPN-SV-04 – Verify apply coupon rejects boolean value for total_amount

- Nhóm: domain
- Nguồn: A-13, A-02, A-03
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Request: POST /api/apply-coupon, auth={"bearer": "{{tok}}"}, raw: {"code": "SAVE10", "total_amount": true, "user_id": {{uid}}}
- Expected: Trả 400 vì total_amount là kiểu boolean, không phải số; không có discount_amount và final_amount trong response

### CPN-SV-05 – Verify apply coupon rejects text/plain Content-Type header

- Nhóm: schema
- Nguồn: API-5.1, A-09, A-02, A-03, A-04, A-26
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu SAVE10 (10%, ngưỡng 300.000)
- Request: POST /api/apply-coupon, auth={"bearer": "{{tok}}"}, header Content-Type: text/plain, raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}}
- Expected: Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; không có discount_amount và final_amount trong response; dữ liệu không đổi (đọc lại)

### CPN-SV-06 – Verify two-use coupon is rejected on second attempt if admin deletes the coupon after the first use

- Nhóm: state
- Nguồn: FR-09, FR-17, API-6.4, A-07, A-02, A-03, A-24
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập; mã riêng giảm 10.000, ngưỡng 0, max_uses_per_user = 2; user đã áp thành công lần 1 (còn 1 lượt), sau đó admin xóa mã qua DELETE /api/admin/coupons/:id
- Request: POST /api/apply-coupon, auth={"bearer": "{{tok}}"}, raw: {"code": "{{code}}", "total_amount": 500000, "user_id": {{uid}}}
- Expected: Trả 400 vì mã không còn tồn tại trong CSDL dù user vẫn còn lượt dùng; không có discount_amount và final_amount trong response

### CPN-SV-07 – Verify exhausted user cannot bypass usage limit by sending coupon internal fields in body

- Nhóm: security
- Nguồn: FR-09, API-5.1, A-07, A-02, A-03, A-17
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập; mã mẫu SAVE10 (10%, ngưỡng 300.000, 1 lượt); user đã dùng hết 1 lượt của SAVE10
- Request: POST /api/apply-coupon, auth={"bearer": "{{tok}}"}, raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}, "max_uses_per_user": 99, "used_count": 0, "is_active": 1}
- Expected: Trả 400 vì user đã dùng hết lượt theo dữ liệu CSDL, bỏ qua các thuộc tính cấu hình mã giả mạo trong body; không có discount_amount và final_amount trong response

### CPN-SV-08 – Verify apply fixed coupon rejects or calculates safely without precision loss at MAX_SAFE_INTEGER boundary

- Nhóm: domain
- Nguồn: FR-09, API-5.1, A-01, A-22, A-27
- Tiền điều kiện: User riêng vừa đăng ký và đăng nhập, chưa dùng mã nào; mã mẫu BIGBUY (giảm 50.000, ngưỡng 500.000)
- Request: POST /api/apply-coupon, auth={"bearer": "{{tok}}"}, raw: {"code": "BIGBUY", "total_amount": 9007199254740992, "user_id": {{uid}}}
- Expected: Trả 200 với discount_amount = 50000, final_amount = 9007199254690992 theo công thức FR-09
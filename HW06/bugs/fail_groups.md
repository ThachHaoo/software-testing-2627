# Nhóm TC Failed theo dấu hiệu – HW06

AI gom, script `scripts/fail_groups.py` trích số liệu từ report JSON của Newman (lượt chính thức do SV chạy). Đây là **dữ kiện, không phải bug report**: không mô tả bug, không nguyên nhân, không severity. SV chạy lại để xác nhận, quyết định nhóm nào là bug và tự viết 🔒.

## Cách đọc

- Gom theo từng assertion fail, nên một TC có thể nằm ở nhiều nhóm. Mọi assertion fail đều thuộc đúng một nhóm.
- **trái FR/SEC**: hành vi trái câu chữ README. Mã HTTP cụ thể thường vẫn do A-xx chọn, ghi ở từng nhóm.
- **chỉ trái A-xx**: README/API spec im lặng hoặc mơ hồ; Expected dựa vào giả định SV đã duyệt.
- **dây chuyền**: TC có mục tiêu khác nhưng gặp lại dấu hiệu của nhóm gốc. Là nhận định từ dữ liệu quan sát (hộp đen), không từ mã nguồn.
- `expected X to …` trong assertion: X là giá trị nhận được. Token JWT rút thành `eyJ…`; body dài bị cắt có ghi độ dài.

## Độ ổn định

- **api1-profile**: lượt 2026-12-08 01:32:42 – Passed 26, Failed 35, Blocked 0, ScriptError 0, Skipped 0; so với lượt 2026-12-08 01:07:12: không TC nào đổi trạng thái, mã HTTP hay danh sách assertion fail; so với lượt 2026-12-07 17:41:11: không TC nào đổi trạng thái, mã HTTP hay danh sách assertion fail
- **api2-coupon**: lượt 2026-12-08 10:42:49 – Passed 25, Failed 46, Blocked 0, ScriptError 0, Skipped 0; so với lượt 2026-12-08 01:07:37: không TC nào đổi trạng thái, mã HTTP hay danh sách assertion fail; so với lượt 2026-12-07 17:41:41: không TC nào đổi trạng thái, mã HTTP hay danh sách assertion fail
- **api3-order-status**: lượt 2026-12-08 01:33:30 – Passed 58, Failed 16, Blocked 0, ScriptError 0, Skipped 0; so với lượt 2026-12-08 01:08:13: không TC nào đổi trạng thái, mã HTTP hay danh sách assertion fail; so với lượt 2026-12-07 17:42:11: không TC nào đổi trạng thái, mã HTTP hay danh sách assertion fail

## Số nhóm

| API | TC Failed | trái FR/SEC | chỉ trái A-xx | dây chuyền |
|---|---|---|---|---|
| api1-profile | 35 | 3 (P01, P09, P14) | 11 (P02, P03, P04, P05, P06, P07, P08, P10, P11, P12, P13) | 0 (-) |
| api2-coupon | 46 | 3 (C01, C03, C05) | 6 (C06, C07, C08, C09, C10, C11) | 3 (C02, C04, C12) |
| api3-order-status | 16 | 3 (O01, O03, O05) | 3 (O04, O06, O07) | 1 (O02) |

## Quyết định SV (08/12)

| Nhóm | Loại | Quyết định SV | Lý do (SV ghi) |
|---|---|---|---|
| P01 | trái FR/SEC | lập: `BUG-P01.md` | - |
| P02 | chỉ trái A-xx | không lập | Đặc tả FR-04 không quy định chi tiết việc xử lý khoảng trắng, rỗng, kiểu số/null hay ký tự full-width ở tầng API nên chỉ lệch giả định thiết kế. |
| P03 | chỉ trái A-xx | không lập | Đặc tả FR-01 (README:32) chỉ yêu cầu họ tên khi đăng ký, còn FR-04 không quy định ràng buộc không rỗng khi cập nhật hồ sơ nên chỉ lệch giả định A-12. |
| P04 | chỉ trái A-xx | không lập | Đặc tả FR-04 không quy định kiểm tra kiểu dữ liệu JSON (số, boolean, object, null) ở payload cập nhật hồ sơ nên chỉ lệch giả định A-19. |
| P05 | chỉ trái A-xx | lập: `BUG-P05-P06.md` | - |
| P06 | chỉ trái A-xx | lập: `BUG-P05-P06.md` | - |
| P07 | chỉ trái A-xx | không lập | Hệ thống vẫn từ chối token không hợp lệ và bảo vệ được dữ liệu, chỉ khác mã trạng thái HTTP (trả 403 thay vì 401 theo giả định A-08). |
| P08 | chỉ trái A-xx | lập: `BUG-P08.md` | - |
| P09 | trái FR/SEC | lập: `BUG-P09.md` | - |
| P10 | chỉ trái A-xx | lập: `BUG-P10.md` | - |
| P11 | chỉ trái A-xx | lập: `BUG-P11-C08-O06.md` | - |
| P12 | chỉ trái A-xx | lập: `BUG-P12-C09-O07.md` | - |
| P13 | chỉ trái A-xx | không lập | Yêu cầu không có token kèm JSON hỏng vẫn bị từ chối bằng mã 400, chỉ khác thứ tự ưu tiên kiểm tra xác thực trước khi parse JSON theo giả định A-27. |
| P14 | trái FR/SEC | lập: `BUG-P14.md` | - |
| C01 | trái FR/SEC | lập: `BUG-C01.md` | - |
| C02 | dây chuyền | dây chuyền từ nhóm gốc, không lập riêng | - |
| C03 | trái FR/SEC | lập: `BUG-C03.md` | - |
| C04 | dây chuyền | dây chuyền từ nhóm gốc, không lập riêng | - |
| C05 | trái FR/SEC | lập: `BUG-C05.md` | - |
| C06 | chỉ trái A-xx | lập: `BUG-C06.md` | - |
| C07 | chỉ trái A-xx | không lập | Hệ thống vẫn từ chối mã giảm giá không tồn tại trong CSDL đúng mục tiêu FR-09 C1, chỉ khác cách chọn mã trạng thái (trả 404 Not Found thay vì 400 theo giả định A-07). |
| C08 | chỉ trái A-xx | lập: `BUG-P11-C08-O06.md` | - |
| C09 | chỉ trái A-xx | lập: `BUG-P12-C09-O07.md` | - |
| C10 | chỉ trái A-xx | không lập | Đặc tả FR-09 không quy định ràng buộc kiểu dữ liệu JSON cho trường total_amount khi truyền chuỗi số hoặc mảng một phần tử nên chỉ lệch giả định A-13. |
| C11 | chỉ trái A-xx | lập: `BUG-C11.md` | - |
| C12 | dây chuyền | dây chuyền từ nhóm gốc, không lập riêng | - |
| O01 | trái FR/SEC | lập: `BUG-O01.md` | - |
| O02 | dây chuyền | dây chuyền từ nhóm gốc, không lập riêng | - |
| O03 | trái FR/SEC | lập: `BUG-O03.md` | - |
| O04 | chỉ trái A-xx | không lập | Hệ thống vẫn từ chối token không hợp lệ và giữ nguyên trạng thái đơn hàng, chỉ khác mã trạng thái HTTP (trả 403 thay vì 401 theo giả định A-06). |
| O05 | trái FR/SEC | lập: `BUG-O05.md` | - |
| O06 | chỉ trái A-xx | lập: `BUG-P11-C08-O06.md` | - |
| O07 | chỉ trái A-xx | lập: `BUG-P12-C09-O07.md` | - |

## api1-profile – `PUT /api/users/me`

### P01 – `phone` không đúng định dạng FR-04: chờ 400 và hồ sơ không đổi → nhận 200, giá trị được lưu

- Loại: **trái FR/SEC**
- Căn cứ của Expected: FR-04 (README:65 "bắt đầu bằng số `0`, từ 10–11 chữ số"). Mã 400 và "không trường nào được cập nhật": A-09
- TC (8): PRO-DOM-03, PRO-DOM-04, PRO-DOM-05, PRO-DOM-06, PRO-DOM-08, PRO-STA-04, PRO-STA-05, PRO-SEC-08
- Lưu ý: PRO-STA-04 gửi cùng lúc `name` rỗng và `phone` sai, nên cũng có dấu hiệu của P03.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-DOM-03 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "091234567", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone chỉ có 9 chữ số; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng); response có message hoặc error không rỗng<br>→ máy kiểm: status 400; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "minLength": 1}}}]} | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":5,"name":"Le Van C","email":"pro.9985fbf8-d242-4888-8f7e-ca8bb28af393@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"091234567"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '091234567' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-04 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "091234567890", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone có 12 chữ số; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":6,"name":"Le Van C","email":"pro.4d774456-c09c-4584-965f-a87ce9b44e67@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"091234567890"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '091234567890' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-05 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "1912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone không bắt đầu bằng 0; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":7,"name":"Le Van C","email":"pro.6093cf65-3aac-4890-a3aa-2a1e61ffb20a@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"1912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '1912345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-06 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "09123A5678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone có chữ cái; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":8,"name":"Le Van C","email":"pro.2beda0f8-d2cf-45df-aa26-fe96eebc854a@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"09123A5678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '09123A5678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-08 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "+84912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone ở dạng +84; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":10,"name":"Le Van C","email":"pro.c76ca735-35c5-4f72-b4d1-98bca0d7daf2@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"+84912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '+84912345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-STA-04 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "", "phone": "12345", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400; S-02 giữ nguyên: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":37,"name":"","email":"pro.b27e6fa8-c23f-4044-bfce-798ae9d9244d@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"12345"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected '' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '12345' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-STA-05 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "12345", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400; S-03 giữ nguyên: cả ba trường vẫn là giá trị đã lưu, kể cả name và shipping_address hợp lệ gửi cùng<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":38,"name":"Le Van C","email":"pro.3e4023a1-389b-4277-9403-aef3c750a314@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"12345"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Tran Thi B": expected 'Le Van C' to deeply equal 'Tran Thi B'<br>đọc lại hồ sơ: phone equals "0987654321": expected '12345' to deeply equal '0987654321'<br>đọc lại hồ sơ: shipping_address equals "45 Nguyen Hue, Q1, TP.HCM": expected '123 Le Loi, Q1, TP.HCM' to deeply equal '45 Nguyen Hue, Q1, TP.HCM' |
| PRO-SEC-08 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678' OR '1'='1", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone không chỉ gồm chữ số; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":49,"name":"Le Van C","email":"pro.34616c59-35d4-4ff8-8c33-9e6ef8779ca3@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678' OR '1'='1"… (cắt, dài 261 ký tự) | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678\\' OR \\'1\\'=\\'1' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |

</details>

### P02 – `phone` có khoảng trắng / rỗng / số JSON / null / chữ số full-width: chờ 400 → nhận 200

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-14 (DOM-07, SV-05), A-16 (DOM-09), A-15 (DOM-10), A-19 (DOM-11); mã 400: A-09
- TC (5): PRO-DOM-07, PRO-DOM-09, PRO-DOM-10, PRO-DOM-11, PRO-SV-05
- Lưu ý: README:65 không nói rõ về các dạng này. Giá trị lưu ở PRO-DOM-10 là `912345678` (9 chữ số, không có số 0 đầu).

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-DOM-07 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912 345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone có khoảng trắng; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":9,"name":"Le Van C","email":"pro.82f5fe57-e34f-4852-be87-61380362b256@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912 345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '0912 345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-09 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone là chuỗi rỗng; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":11,"name":"Le Van C","email":"pro.66e99bb1-e2cb-4b50-ac89-e6ad86345818@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":""} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-10 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": 912345678, "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone là số JSON, không phải chuỗi; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":12,"name":"Le Van C","email":"pro.68f282cd-c111-4f39-bc18-1f07b73fa469@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '912345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-11 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": null, "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì phone là null; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":13,"name":"Le Van C","email":"pro.c19190a3-a156-4d8a-9442-8bc8d687e534@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":null} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-SV-05 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "０９１２３４５６７８", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì chữ số Unicode full-width không phải chữ số ASCII 0-9; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":64,"name":"Le Van C","email":"pro.58075774-5e1c-4f6f-9385-c5fb41898476@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"０９１２３４５６７８"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '０９１２３４５６７８' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |

</details>

### P03 – `name` rỗng hoặc chỉ có khoảng trắng: chờ 400 → nhận 200, giá trị được lưu

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-12; mã 400: A-09
- TC (2): PRO-DOM-14, PRO-DOM-15
- Lưu ý: README:32 bắt buộc Họ Tên khi đăng ký, không nói khi cập nhật.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-DOM-14 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì name là chuỗi rỗng; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":16,"name":"","email":"pro.80b67949-0d1e-4174-ad28-a2cda8ebcf7f@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected '' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-15 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "   ", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì name chỉ có 3 dấu cách; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":17,"name":"   ","email":"pro.d79beef3-7036-4b3d-a346-fe27b6669715@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected '   ' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |

</details>

### P04 – `name` hoặc `shipping_address` sai kiểu (số, boolean, object, null): chờ 400 → nhận 200

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-19; mã 400: A-09
- TC (6): PRO-DOM-16, PRO-DOM-17, PRO-DOM-21, PRO-DOM-22, PRO-SCH-05, PRO-SV-03

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-DOM-16 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": 12345, "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì name là số, không phải chuỗi; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":18,"name":"12345","email":"pro.7473e903-b68f-44c8-9e41-037dd1d0a8ae@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected '12345' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-17 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": null, "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 vì name là null; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":19,"name":null,"email":"pro.69dc1fd9-f76a-4121-9401-726a148c2922@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected null to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '123 Le Loi, Q1, TP.HCM' to be one of [ null, '' ] |
| PRO-DOM-21 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": {"street": "123 Le Loi"}} | Trả 400 vì shipping_address là object, không phải chuỗi; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":23,"name":"Le Van C","email":"pro.12882c28-4b22-4173-b056-8faccaa08137@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"[object Object]","phone":"0912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '[object Object]' to be one of [ null, '' ] |
| PRO-DOM-22 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": null} | Trả 400 vì shipping_address là null; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":24,"name":"Le Van C","email":"pro.e3ac7421-3ff5-4eb4-be67-ba3dbc738560@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":"0912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected 'Le Van C' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ] |
| PRO-SCH-05 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": {"street": "123 Le Loi"}} | Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "minLength": 1}}}]}; header {"Content-Type": "applicati | request chính: 200 {"message":"Profile updated"} | status 400: expected 200 to be one of [ 400 ] |
| PRO-SV-03 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": true, "phone": "0912345678", "shipping_address": false} | Trả 400 vì name và shipping_address là kiểu boolean, không phải chuỗi; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt (null hoặc rỗng)<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":62,"name":"1","email":"pro.c132c314-4257-41da-a6d1-e6bc495e44c7@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"0","phone":"0912345678"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected '1' to deeply equal 'Nguyen Van A'<br>đọc lại hồ sơ: phone one_of [null,""]: expected '0912345678' to be one of [ null, '' ]<br>đọc lại hồ sơ: shipping_address one_of [null,""]: expected '0' to be one of [ null, '' ] |

</details>

### P05 – Body là mảng JSON: chờ 400 và hồ sơ không đổi → nhận 200, `name` thành null

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-10
- TC (1): PRO-DOM-31

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-DOM-31 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: [{"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"}] | Trả 400; đọc lại hồ sơ: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ: 200 {"id":33,"name":null,"email":"pro.b01ff6a6-6d2f-4c3f-93cd-91cf941019ad@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại hồ sơ: name equals "Nguyen Van A": expected null to deeply equal 'Nguyen Van A' |

</details>

### P06 – Trường không gửi: chờ giữ giá trị cũ → đọc lại ra null

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-18 (PRO-SEC-10: cột "Đã sửa gì" của audit)
- TC (3): PRO-DOM-28, PRO-DOM-29, PRO-SEC-10
- Lưu ý: PRO-SEC-10 chỉ có assertion `name` ở nhóm này; phần `role` ở P09.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-DOM-28 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C"} | Trả 200; đọc lại hồ sơ: name là "Le Van C", phone và shipping_address giữ giá trị cũ<br>→ máy kiểm: status 200 | đọc lại hồ sơ: 200 {"id":30,"name":"Le Van C","email":"pro.4c634b7a-54b2-4f5a-86cf-bc7a0f18deed@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null} | đọc lại hồ sơ: phone equals "0987654321": expected null to deeply equal '0987654321'<br>đọc lại hồ sơ: shipping_address equals "45 Nguyen Hue, Q1, TP.HCM": expected null to deeply equal '45 Nguyen Hue, Q1, TP.HCM' |
| PRO-DOM-29 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {} | Trả 200; đọc lại hồ sơ: cả ba trường giữ giá trị cũ<br>→ máy kiểm: status 200 | đọc lại hồ sơ: 200 {"id":31,"name":null,"email":"pro.7be5688f-013e-4ea0-9f97-aae4308910b9@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null} | đọc lại hồ sơ: name equals "Tran Thi B": expected null to deeply equal 'Tran Thi B'<br>đọc lại hồ sơ: phone equals "0987654321": expected null to deeply equal '0987654321'<br>đọc lại hồ sơ: shipping_address equals "45 Nguyen Hue, Q1, TP.HCM": expected null to deeply equal '45 Nguyen Hue, Q1, TP.HCM' |
| PRO-SEC-10 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"role": "admin"} | Trả 200, 400 hoặc 403; đọc lại hồ sơ: role vẫn là "user"; đăng nhập lại trả 200 và thông tin user không có role "admin"; name vẫn là "Nguyen Van A"<br>→ máy kiểm: status 200/400/403 | đọc lại hồ sơ: 200 {"id":51,"name":null,"email":"pro.144ce4a6-c5aa-40c4-b1bb-6e104b98e493@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null} | đọc lại hồ sơ: name equals "Nguyen Van A": expected null to deeply equal 'Nguyen Van A' |

</details>

### P07 – Token không hợp lệ: chờ 401 → nhận 403 (request vẫn bị từ chối)

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-08; README:279 (SEC-02) không nêu mã
- TC (4): PRO-DOM-23, PRO-SEC-01, PRO-SEC-02, PRO-SCH-08
- Lưu ý: Cùng dấu hiệu với O04.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-DOM-23 | PUT /api/users/me · auth={"bearer": "invalid-token-string"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 401; đọc lại bằng token đúng: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt<br>→ máy kiểm: status 401 | request chính: 403 {"error":"Forbidden"} | status 401: expected 403 to be one of [ 401 ] |
| PRO-SEC-01 | PUT /api/users/me · auth={"bearer": "{{tok}}x"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 401; đọc lại bằng token đúng: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt<br>→ máy kiểm: status 401 | request chính: 403 {"error":"Forbidden"} | status 401: expected 403 to be one of [ 401 ] |
| PRO-SEC-02 | PUT /api/users/me · auth={"bearer": "eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJpZCI6OTk5OTk5OTk5LCJlbWFpbCI6Im5vYm9keUBleGFtcGxlLmNvbSIsInJvbGUiOiJhZG1pbiJ9."} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 401; đọc lại bằng token đúng: name vẫn là "Nguyen Van A", phone và shipping_address vẫn chưa đặt<br>→ máy kiểm: status 401 | request chính: 403 {"error":"Forbidden"} | status 401: expected 403 to be one of [ 401 ] |
| PRO-SCH-08 | PUT /api/users/me · auth={"bearer": "abc.def.ghi"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 401; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "minLength": 1}}}]}; header {"Content-Type": "applicati | request chính: 403 {"error":"Forbidden"} | status 401: expected 403 to be one of [ 401 ] |

</details>

### P08 – Token của tài khoản đã xoá: chờ 401 → nhận 200 ở cả PUT và GET

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-11; README:279 (SEC-02) không nói token này còn hợp lệ không
- TC (1): PRO-STA-07
- Lưu ý: GET trả 200 với body rỗng.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-STA-07 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 401; danh sách người dùng của admin không có email của tài khoản đã xoá; GET /api/users/me bằng token cũ trả 401<br>→ máy kiểm: status 401 | request chính: 200 {"message":"Profile updated"}<br>đọc lại hồ sơ bằng token cũ: 200 (body rỗng) | status 401: expected 200 to be one of [ 401 ]<br>đọc lại hồ sơ bằng token cũ: status 401: expected 200 to be one of [ 401 ] |

</details>

### P09 – Body có `role: "admin"`: chờ `role` vẫn là `user` → đọc lại và đăng nhập lại đều ra `admin`

- Loại: **trái FR/SEC**
- Căn cứ của Expected: SEC-06 (README:283), FR-04 (README:67)
- TC (1): PRO-SEC-10

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-SEC-10 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"role": "admin"} | Trả 200, 400 hoặc 403; đọc lại hồ sơ: role vẫn là "user"; đăng nhập lại trả 200 và thông tin user không có role "admin"; name vẫn là "Nguyen Van A"<br>→ máy kiểm: status 200/400/403 | đọc lại hồ sơ: 200 {"id":51,"name":null,"email":"pro.144ce4a6-c5aa-40c4-b1bb-6e104b98e493@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"phone":null}<br>đọc lại đăng nhập lại: 200 {"message":"Login successful","token":"eyJ…","user":{"id":51,"name":null,"email":"pro.144ce4a6-c5aa-40c4-b1bb-6e104b98e493@example.com","password":"Test1234!","role":"admin","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":null,"pho… (cắt, dài 270 ký tự) | đọc lại hồ sơ: role equals "user": expected 'admin' to deeply equal 'user'<br>đọc lại đăng nhập lại: user.role not_equals "admin": expected 'admin' to not deeply equal 'admin' |

</details>

### P10 – Response `GET /api/users/me`: chờ không có `password` → có `password` là chuỗi mật khẩu đã đăng ký

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-04; README:226 chỉ nói về danh sách người dùng của admin
- TC (1): PRO-SCH-03
- Lưu ý: SEC-01 (README:278) nói về lưu plaintext, không nằm trong Nguồn của TC.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-SCH-03 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 200; response của PUT và của GET đọc lại đều đúng schema, không có field password, resetToken và không chứa chuỗi mật khẩu của tài khoản<br>→ máy kiểm: status 200; password not_exists; resetToken not_exists; user.password not_exists; user.resetToken not_exists; schema {"type": "object", "required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}; body không chứa 'Test1234!' | đọc lại hồ sơ: 200 {"id":55,"name":"Le Van C","email":"pro.b8fe4712-be02-4004-aff4-1589c7c7e73c@example.com","password":"Test1234!","role":"user","login_attempts":0,"locked_until":null,"reset_token":null,"shipping_address":"123 Le Loi, Q1, TP.HCM","phone":"0912345678"} | đọc lại hồ sơ: password not_exists: expected 'Test1234!' to equal undefined<br>đọc lại hồ sơ: body không chứa Test1234!: expected '{"id":55,"name":"Le Van C","email":"p…' to not include 'Test1234!' |

</details>

### P11 – JSON hỏng: chờ body lỗi dạng JSON, không lộ chi tiết nội bộ → 400 kèm trang HTML có stack trace và đường dẫn file

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-05, A-06
- TC (1): PRO-SCH-06
- Lưu ý: Mã 400 đúng Expected. Cùng dấu hiệu với C08, O06.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-SCH-06 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · raw: {"name": "Le Van C", "phone": "0912345678" | Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "minLength": 1}}}]}; header {"Content-Type": "applicati | request chính: 400 &lt;!DOCTYPE html><br>&lt;html lang="en"><br>&lt;head><br>&lt;meta charset="utf-8"><br>&lt;title>Error&lt;/title><br>&lt;/head><br>&lt;body><br>&lt;pre>SyntaxError: Expected &amp;#39;,&amp;#39; or &amp;#39;}&amp;#39; after property value in JSON at position 42 (line 1 column 43)<br> &amp;nbsp; &amp;nbsp;at JSON.parse (&amp;lt;anonymou… (cắt, dài 1184 ký tự) | schema: response không phải JSON: &lt;!DOCTYPE html><br>header Content-Type chứa application/json: expected 'text/html; charset=utf-8' to include 'application/json'<br>body không chứa node_modules: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include 'node_modules'<br>body không chứa .js:: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include '.js:' |

</details>

### P12 – `Content-Type: text/plain`: chờ 400 hoặc 415 → nhận 500, trang HTML có stack trace

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-28, A-05, A-06
- TC (1): PRO-SV-04
- Lưu ý: Hồ sơ đọc lại không đổi. Cùng dấu hiệu với C09, O07.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-SV-04 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · headers={"Content-Type": "text/plain"} · raw: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM"} | Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; đọc lại hồ sơ: name vẫn là "Nguyen Van A"<br>→ máy kiểm: status 400/415; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "minLength": 1}}}]}; body không chứa 'SQLITE'; body | request chính: 500 &lt;!DOCTYPE html><br>&lt;html lang="en"><br>&lt;head><br>&lt;meta charset="utf-8"><br>&lt;title>Error&lt;/title><br>&lt;/head><br>&lt;body><br>&lt;pre>TypeError: Cannot destructure property &amp;#39;name&amp;#39; of &amp;#39;req.body&amp;#39; as it is undefined.<br> &amp;nbsp; &amp;nbsp;at D:\\HK7\\Testing\\Exercise\\HW\\eshop-sut\\bac… (cắt, dài 1328 ký tự) | status 400/415: expected 500 to be one of [ 400, 415 ]<br>schema: response không phải JSON: &lt;!DOCTYPE html><br>body không chứa node_modules: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include 'node_modules'<br>body không chứa .js:: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include '.js:' |

</details>

### P13 – Không có token và JSON hỏng: chờ 401 → nhận 400

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-27 (thứ tự kiểm)
- TC (1): PRO-SV-06

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-SV-06 | PUT /api/users/me · auth=none · raw: {"name": "Le Van C", "phone": "0912345678" | Trả 401 (ưu tiên kiểm tra xác thực trước khi parse body JSON); đọc lại bằng token đúng: hồ sơ vẫn giữ nguyên trạng thái S-02<br>→ máy kiểm: status 401 | request chính: 400 &lt;!DOCTYPE html><br>&lt;html lang="en"><br>&lt;head><br>&lt;meta charset="utf-8"><br>&lt;title>Error&lt;/title><br>&lt;/head><br>&lt;body><br>&lt;pre>SyntaxError: Expected &amp;#39;,&amp;#39; or &amp;#39;}&amp;#39; after property value in JSON at position 42 (line 1 column 43)<br> &amp;nbsp; &amp;nbsp;at JSON.parse (&amp;lt;anonymou… (cắt, dài 1184 ký tự) | status 401: expected 400 to be one of [ 401 ] |

</details>

### P14 – `GET /api/admin/users` bằng token user thường: chờ 403 → nhận 200 kèm danh sách người dùng

- Loại: **trái FR/SEC**
- Căn cứ của Expected: FR-12 (README:177-179), SEC-03 (README:280). Mã 403: A-29
- TC (1): PRO-SV-01
- Lưu ý: Endpoint khác API đang kiểm; request PUT của TC này đạt.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| PRO-SV-01 | PUT /api/users/me · auth={"bearer": "{{tok}}"} · body: {"name": "Le Van C", "phone": "0912345678", "shipping_address": "123 Le Loi, Q1, TP.HCM", "is_admin": true, "permissions": ["admin"]} | Trả 200, 400 hoặc 403; đọc lại hồ sơ qua GET /api/users/me: role vẫn là "user" và gọi GET /api/admin/users bằng token của tài khoản này bị từ chối 403<br>→ máy kiểm: status 200/400/403 | đọc lại danh sách người dùng bằng token user: 200 [{"id":1,"name":"Admin User","email":"admin@eshop.com","role":"admin","login_attempts":0,"locked_until":null,"shipping_address":null},{"id":2,"name":"Test User","email":"test@eshop.com","role":"user","login_attempts":0,"locked_until":null,"shipping_address":nu… (cắt, dài 452 ký tự) | đọc lại danh sách người dùng bằng token user: status 403: expected 200 to be one of [ 403 ] |

</details>


## api2-coupon – `POST /api/apply-coupon`

### C01 – Mã loại percent: số tiền khác công thức

- Loại: **trái FR/SEC**
- Căn cứ của Expected: FR-09 (README:124, README:126)
- TC (3): CPN-DOM-01, CPN-DOM-16, CPN-DOM-17
- Lưu ý: Cả ba TC cùng loại percent. Mã fixed có tổng trên ngưỡng ra đúng số tiền (CPN-DOM-02, CPN-DOM-07 Passed).

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-DOM-01 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 200; discount_amount = 50000, final_amount = 450000; header Content-Type: application/json<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000; header {"Content-Type": "application/json"} | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-DOM-16 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 300000, "user_id": {{uid}}} | Trả 200; discount_amount = 3000, final_amount = 297000<br>→ máy kiểm: status 200; discount_amount equals 3000; final_amount equals 297000 | request chính: 200 {"success":true,"coupon_id":7,"discount_amount":0,"final_amount":300000,"message":"Áp dụng thành công! Giảm 1%"} | discount_amount equals 3000: expected +0 to deeply equal 3000<br>final_amount equals 297000: expected 300000 to deeply equal 297000 |
| CPN-DOM-17 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 200000, "user_id": {{uid}}} | Trả 200; discount_amount = 200000, final_amount = 0<br>→ máy kiểm: status 200; discount_amount equals 200000; final_amount equals 0 | request chính: 200 {"success":true,"coupon_id":8,"discount_amount":-19800000,"final_amount":20000000,"message":"Áp dụng thành công! Giảm 100%"} | discount_amount equals 200000: expected -19800000 to deeply equal 200000<br>final_amount equals 0: expected 20000000 to deeply equal +0 |

</details>

### C02 – Dây chuyền từ C01: TC có mục tiêu khác nhưng kiểm số tiền của SAVE10 với tổng 500.000

- Loại: **dây chuyền**
- Căn cứ của Expected: Như C01
- TC (13): CPN-DOM-30, CPN-DOM-31, CPN-STA-01, CPN-STA-05, CPN-STA-06, CPN-STA-09, CPN-SEC-01, CPN-SEC-02, CPN-SEC-03, CPN-SEC-04, CPN-SEC-06, CPN-SV-02, CPN-SV-05
- Lưu ý: Chỉ gồm assertion số tiền. Assertion khác của cùng TC (nếu fail) nằm ở C05, C06, C09.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-DOM-30 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000} | Trả 200; discount_amount = 50000, final_amount = 450000<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-DOM-31 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}} | Trả 200 với discount_amount = 50000, final_amount = 450000; sau đó user B vẫn áp được SAVE10 (200), còn user A áp lại bị từ chối (400)<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}<br>đọc lại user B áp mã: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>final_amount equals 450000: expected 5000000 to deeply equal 450000<br>đọc lại user B áp mã: discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>đọc lại user B áp mã: final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-STA-01 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 200 (discount_amount = 50000, final_amount = 450000); S-01 ⇒ S-03: áp lại cùng mã bị từ chối 400; lần áp lại có message hoặc error không rỗng<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-STA-05 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 299999, "user_id": {{uid}}} | Trả 400; S-01 giữ nguyên: ngay sau đó áp với tổng 500.000 được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | đọc lại áp với tổng đủ ngưỡng: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại áp với tổng đủ ngưỡng: discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>đọc lại áp với tổng đủ ngưỡng: final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-STA-06 | POST /api/apply-coupon · auth=none · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; S-01 giữ nguyên: áp lại có token được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | đọc lại áp lại có token: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại áp lại có token: discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>đọc lại áp lại có token: final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-STA-09 | POST /api/apply-coupon · auth={"bearer": "{{tokB}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}} | User B được 200 (discount_amount = 50000, final_amount = 450000); user A áp lại vẫn bị từ chối 400<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-SEC-01 | POST /api/apply-coupon · auth={"bearer": "{{tok}}x"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | đọc lại áp lại bằng token đúng: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại áp lại bằng token đúng: discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>đọc lại áp lại bằng token đúng: final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-SEC-02 | POST /api/apply-coupon · auth={"bearer": "eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJpZCI6OTk5OTk5OTk5LCJlbWFpbCI6Im5vYm9keUBleGFtcGxlLmNvbSIsInJvbGUiOiJ1c2VyIn0."} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000); response không chứa SQLITE, node_modules, .js:<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists; body không chứa 'SQLITE'; body không chứa 'node_modules'; body không chứa '.js:' | đọc lại áp lại bằng token đúng: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại áp lại bằng token đúng: discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>đọc lại áp lại bằng token đúng: final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-SEC-03 | POST /api/apply-coupon · auth={"raw": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | đọc lại áp lại bằng token đúng: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại áp lại bằng token đúng: discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>đọc lại áp lại bằng token đúng: final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-SEC-04 | POST /api/apply-coupon · auth={"raw": "Bearer"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | đọc lại áp lại bằng token đúng: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại áp lại bằng token đúng: discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>đọc lại áp lại bằng token đúng: final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-SEC-06 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}} | Trả 400; không có discount_amount và final_amount trong response; user B không mất lượt: B áp mã được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | đọc lại user B áp mã: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại user B áp mã: discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>đọc lại user B áp mã: final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-SV-02 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "discount_amount": 499000, "final_amount": 1000} | Trả 200; server tự tính discount_amount = 50000 và final_amount = 450000, bỏ qua giá trị giả mạo do client gửi trong body<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>final_amount equals 450000: expected 5000000 to deeply equal 450000 |
| CPN-SV-05 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · headers={"Content-Type": "text/plain"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; không có discount_amount và final_amount trong response; dữ liệu không đổi (đọc lại)<br>→ máy kiểm: status 400/415; discount_amount not_exists; final_amount not_exists; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string" | đọc lại áp lại với Content-Type JSON, chưa mất lượt: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại áp lại với Content-Type JSON, chưa mất lượt: discount_amount equals 50000: expected -4500000 to deeply equal 50000<br>đọc lại áp lại với Content-Type JSON, chưa mất lượt: final_amount equals 450000: expected 5000000 to deeply equal 450000 |

</details>

### C03 – Tổng đơn đúng bằng ngưỡng: chờ 200 → nhận 400 "chưa đủ giá trị tối thiểu"

- Loại: **trái FR/SEC**
- Căn cứ của Expected: FR-09 C3 (README:118 ">= (lớn hơn hoặc bằng)")
- TC (3): CPN-DOM-04, CPN-DOM-06, CPN-DOM-08
- Lưu ý: Ngưỡng + 1 ra 200 (CPN-DOM-07 Passed).

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-DOM-04 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 300000, "user_id": {{uid}}} | Trả 200; discount_amount = 30000, final_amount = 270000<br>→ máy kiểm: status 200; discount_amount equals 30000; final_amount equals 270000 | request chính: 400 {"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"} | status 200: expected 400 to be one of [ 200 ]<br>discount_amount equals 30000: expected undefined to deeply equal 30000<br>final_amount equals 270000: expected undefined to deeply equal 270000 |
| CPN-DOM-06 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "BIGBUY", "total_amount": 500000, "user_id": {{uid}}} | Trả 200; discount_amount = 50000, final_amount = 450000<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | request chính: 400 {"error":"Đơn hàng chưa đủ giá trị tối thiểu 500,000 ₫ để áp dụng mã này"} | status 200: expected 400 to be one of [ 200 ]<br>discount_amount equals 50000: expected undefined to deeply equal 50000<br>final_amount equals 450000: expected undefined to deeply equal 450000 |
| CPN-DOM-08 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "VIP100", "total_amount": 300000, "user_id": {{uid}}} | Trả 200; discount_amount = 100000, final_amount = 200000<br>→ máy kiểm: status 200; discount_amount equals 100000; final_amount equals 200000 | request chính: 400 {"error":"Đơn hàng chưa đủ giá trị tối thiểu 300,000 ₫ để áp dụng mã này"} | status 200: expected 400 to be one of [ 200 ]<br>discount_amount equals 100000: expected undefined to deeply equal 100000<br>final_amount equals 200000: expected undefined to deeply equal 200000 |

</details>

### C04 – Dây chuyền từ C03: TC có mục tiêu khác nhưng dùng BIGBUY với tổng đúng bằng ngưỡng 500.000

- Loại: **dây chuyền**
- Căn cứ của Expected: Như C03
- TC (2): CPN-STA-10, CPN-SCH-02

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-STA-10 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "BIGBUY", "total_amount": 500000, "user_id": {{uid}}} | Trả 200; discount_amount = 50000, final_amount = 450000<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | request chính: 400 {"error":"Đơn hàng chưa đủ giá trị tối thiểu 500,000 ₫ để áp dụng mã này"} | status 200: expected 400 to be one of [ 200 ]<br>discount_amount equals 50000: expected undefined to deeply equal 50000<br>final_amount equals 450000: expected undefined to deeply equal 450000 |
| CPN-SCH-02 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "BIGBUY", "total_amount": 500000, "user_id": {{uid}}} | Trả 200, Content-Type JSON, body là object có discount_amount và final_amount kiểu number<br>→ máy kiểm: status 200; schema {"type": "object", "required": ["discount_amount", "final_amount"], "properties": {"discount_amount": {"type": "number"}, "final_amount": {"type": "number"}}}; header {"Content-Type": "application/json"} | request chính: 400 {"error":"Đơn hàng chưa đủ giá trị tối thiểu 500,000 ₫ để áp dụng mã này"} | status 200: expected 400 to be one of [ 200 ]<br>schema: expected data to satisfy schema but found following errors:  |

</details>

### C05 – Không có token hoặc token không hợp lệ: chờ 401 → nhận 200, mã được áp

- Loại: **trái FR/SEC**
- Căn cứ của Expected: FR-09 C4 (README:119), SEC-02 (README:279). Mã 401: A-05, A-06; không có số tiền trong response lỗi: A-03
- TC (8): CPN-DOM-32, CPN-STA-06, CPN-SEC-01, CPN-SEC-02, CPN-SEC-03, CPN-SEC-04, CPN-SCH-09, CPN-SCH-10
- Lưu ý: API-5.1 không ghi header Authorization (API:153-163); A-05 chọn README.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-DOM-32 | POST /api/apply-coupon · auth={"bearer": "invalid-token-string"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 401: expected 200 to be one of [ 401 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-STA-06 | POST /api/apply-coupon · auth=none · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; S-01 giữ nguyên: áp lại có token được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 401: expected 200 to be one of [ 401 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SEC-01 | POST /api/apply-coupon · auth={"bearer": "{{tok}}x"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 401: expected 200 to be one of [ 401 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SEC-02 | POST /api/apply-coupon · auth={"bearer": "eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJpZCI6OTk5OTk5OTk5LCJlbWFpbCI6Im5vYm9keUBleGFtcGxlLmNvbSIsInJvbGUiOiJ1c2VyIn0."} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000); response không chứa SQLITE, node_modules, .js:<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists; body không chứa 'SQLITE'; body không chứa 'node_modules'; body không chứa '.js:' | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 401: expected 200 to be one of [ 401 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SEC-03 | POST /api/apply-coupon · auth={"raw": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 401: expected 200 to be one of [ 401 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SEC-04 | POST /api/apply-coupon · auth={"raw": "Bearer"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; không có discount_amount và final_amount trong response; mã không mất lượt: áp lại bằng token đúng được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 401: expected 200 to be one of [ 401 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SCH-09 | POST /api/apply-coupon · auth=none · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "m | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 401: expected 200 to be one of [ 401 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SCH-10 | POST /api/apply-coupon · auth={"bearer": "abc.def.ghi"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "m | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 401: expected 200 to be one of [ 401 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |

</details>

### C06 – Áp mã khi đã áp đủ số lần `max_uses_per_user`: chờ 400 → nhận 200

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-17 (mỗi lần áp thành công là một lần dùng), cùng FR-09 C5 (README:120); A-15 cho SEC-06, SEC-07, SEC-11, DOM-31; mã 400: A-07
- TC (10): CPN-DOM-31, CPN-STA-01, CPN-STA-03, CPN-STA-04, CPN-STA-09, CPN-SEC-06, CPN-SEC-07, CPN-SEC-11, CPN-SCH-06, CPN-SV-07
- Lưu ý: README:120 không nói lúc nào tính là "đã dùng". Phương án khác ghi trong A-17: chỉ tính khi đặt hàng; theo phương án đó các TC này không chứng minh được sai FR-09. Chưa kiểm trường hợp có đặt hàng.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-DOM-31 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}} | Trả 200 với discount_amount = 50000, final_amount = 450000; sau đó user B vẫn áp được SAVE10 (200), còn user A áp lại bị từ chối (400)<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | đọc lại user A áp lại: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại user A áp lại: status 400: expected 200 to be one of [ 400 ]<br>đọc lại user A áp lại: discount_amount not_exists: expected -4500000 to equal undefined<br>đọc lại user A áp lại: final_amount not_exists: expected 5000000 to equal undefined |
| CPN-STA-01 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 200 (discount_amount = 50000, final_amount = 450000); S-01 ⇒ S-03: áp lại cùng mã bị từ chối 400; lần áp lại có message hoặc error không rỗng<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | đọc lại áp mã thêm một lần: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại áp mã thêm một lần: status 400: expected 200 to be one of [ 400 ]<br>đọc lại áp mã thêm một lần: discount_amount not_exists: expected -4500000 to equal undefined<br>đọc lại áp mã thêm một lần: final_amount not_exists: expected 5000000 to equal undefined |
| CPN-STA-03 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "VIP100", "total_amount": 500000, "user_id": {{uid}}} | Lần hai trả 200 (discount_amount = 100000, final_amount = 400000); S-02 ⇒ S-03: lần ba bị từ chối 400<br>→ máy kiểm: status 200; discount_amount equals 100000; final_amount equals 400000 | đọc lại áp lần ba: 200 {"success":true,"coupon_id":3,"discount_amount":100000,"final_amount":400000,"message":"Áp dụng thành công! Giảm 100,000 ₫"} | đọc lại áp lần ba: status 400: expected 200 to be one of [ 400 ]<br>đọc lại áp lần ba: discount_amount not_exists: expected 100000 to equal undefined<br>đọc lại áp lần ba: final_amount not_exists: expected 400000 to equal undefined |
| CPN-STA-04 | POST /api/apply-coupon · auth={"bearer": "{{tok2}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 dù dùng token mới; S-03 giữ nguyên; không có discount_amount và final_amount trong response; gọi lại bằng token cũ cũng trả 400<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"}<br>đọc lại áp lại bằng token cũ: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 400: expected 200 to be one of [ 400 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined<br>đọc lại áp lại bằng token cũ: status 400: expected 200 to be one of [ 400 ] |
| CPN-STA-09 | POST /api/apply-coupon · auth={"bearer": "{{tokB}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}} | User B được 200 (discount_amount = 50000, final_amount = 450000); user A áp lại vẫn bị từ chối 400<br>→ máy kiểm: status 200; discount_amount equals 50000; final_amount equals 450000 | đọc lại user A áp lại: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | đọc lại user A áp lại: status 400: expected 200 to be one of [ 400 ]<br>đọc lại user A áp lại: discount_amount not_exists: expected -4500000 to equal undefined<br>đọc lại user A áp lại: final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SEC-06 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uidB}}} | Trả 400; không có discount_amount và final_amount trong response; user B không mất lượt: B áp mã được 200 (discount_amount = 50000, final_amount = 450000)<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 400: expected 200 to be one of [ 400 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SEC-07 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000} | Trả 400; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 400: expected 200 to be one of [ 400 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SEC-11 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": "0 OR 1=0"} | Trả 400 vì user đã dùng hết lượt, user_id không ảnh hưởng kết quả; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists; body không chứa 'SQLITE'; body không chứa 'node_modules'; body không chứa '.js:' | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 400: expected 200 to be one of [ 400 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SCH-06 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "m | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 400: expected 200 to be one of [ 400 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SV-07 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}, "max_uses_per_user": 99, "used_count": 0, "is_active": 1} | Trả 400 vì user đã dùng hết lượt theo dữ liệu CSDL, bỏ qua các thuộc tính cấu hình mã giả mạo trong body; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 400: expected 200 to be one of [ 400 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |

</details>

### C07 – Mã không có trong CSDL: chờ 400 → nhận 404 (mã vẫn bị từ chối)

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-07; A-10 (DOM-24), A-11 (DOM-25), A-12 (DOM-29). FR-09 C1 (README:116) không nêu mã HTTP
- TC (9): CPN-DOM-24, CPN-DOM-25, CPN-DOM-29, CPN-STA-08, CPN-SEC-08, CPN-SEC-09, CPN-SEC-10, CPN-SCH-03, CPN-SV-06

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-DOM-24 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "save10", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 vì save10 không khớp mã SAVE10; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 400: expected 404 to be one of [ 400 ] |
| CPN-DOM-25 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10 ", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 vì mã thừa khoảng trắng ở cuối; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 400: expected 404 to be one of [ 400 ] |
| CPN-DOM-29 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": 12345, "total_amount": 500000, "user_id": {{uid}}} | Trả 400 vì code là số, không phải chuỗi; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 400: expected 404 to be one of [ 400 ] |
| CPN-STA-08 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 vì mã không còn trong CSDL (S-05); không có discount_amount và final_amount trong response; danh sách mã của admin không còn mã này<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 400: expected 404 to be one of [ 400 ] |
| CPN-SEC-08 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "' OR '1'='1", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 vì chuỗi này không phải mã có trong CSDL; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists; body không chứa 'SQLITE'; body không chứa 'node_modules'; body không chứa '.js:' | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 400: expected 404 to be one of [ 400 ] |
| CPN-SEC-09 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10' -- ", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 vì chuỗi này không phải mã có trong CSDL; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists; body không chứa 'SQLITE'; body không chứa 'node_modules'; body không chứa '.js:' | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 400: expected 404 to be one of [ 400 ] |
| CPN-SEC-10 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "O'BRIEN", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 vì mã không có trong CSDL; không có discount_amount và final_amount trong response; response không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists; body không chứa 'SQLITE'; body không chứa 'node_modules'; body không chứa '.js:' | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 400: expected 404 to be one of [ 400 ] |
| CPN-SCH-03 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "NOSUCHCODE", "total_amount": 500000, "user_id": {{uid}}} | Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "m | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 400: expected 404 to be one of [ 400 ] |
| CPN-SV-06 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 vì mã không còn tồn tại trong CSDL dù user vẫn còn lượt dùng; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 400: expected 404 to be one of [ 400 ] |

</details>

### C08 – JSON hỏng: chờ body lỗi dạng JSON, không lộ chi tiết nội bộ → 400 kèm trang HTML có stack trace và đường dẫn file

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-02, A-04 (và A-03: không đọc được field vì body không phải JSON)
- TC (1): CPN-SCH-08
- Lưu ý: Mã 400 đúng Expected. Cùng dấu hiệu với P11, O06.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-SCH-08 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000 | Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "m | request chính: 400 &lt;!DOCTYPE html><br>&lt;html lang="en"><br>&lt;head><br>&lt;meta charset="utf-8"><br>&lt;title>Error&lt;/title><br>&lt;/head><br>&lt;body><br>&lt;pre>SyntaxError: Expected &amp;#39;,&amp;#39; or &amp;#39;}&amp;#39; after property value in JSON at position 41 (line 1 column 42)<br> &amp;nbsp; &amp;nbsp;at JSON.parse (&amp;lt;anonymou… (cắt, dài 1184 ký tự) | discount_amount not_exists: response không phải JSON: &lt;!DOCTYPE html><br>final_amount not_exists: response không phải JSON: &lt;!DOCTYPE html><br>schema: response không phải JSON: &lt;!DOCTYPE html><br>header Content-Type chứa application/json: expected 'text/html; charset=utf-8' to include 'application/json'<br>body không chứa node_modules: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include 'node_modules'<br>body không chứa .js:: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include '.js:' |

</details>

### C09 – `Content-Type: text/plain`: chờ 400 hoặc 415 → nhận 500, trang HTML có stack trace

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-26, A-02, A-03, A-04
- TC (1): CPN-SV-05
- Lưu ý: Cùng dấu hiệu với P12, O07.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-SV-05 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · headers={"Content-Type": "text/plain"} · raw: {"code": "SAVE10", "total_amount": 500000, "user_id": {{uid}}} | Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; không có discount_amount và final_amount trong response; dữ liệu không đổi (đọc lại)<br>→ máy kiểm: status 400/415; discount_amount not_exists; final_amount not_exists; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string" | request chính: 500 &lt;!DOCTYPE html><br>&lt;html lang="en"><br>&lt;head><br>&lt;meta charset="utf-8"><br>&lt;title>Error&lt;/title><br>&lt;/head><br>&lt;body><br>&lt;pre>TypeError: Cannot destructure property &amp;#39;code&amp;#39; of &amp;#39;req.body&amp;#39; as it is undefined.<br> &amp;nbsp; &amp;nbsp;at D:\\HK7\\Testing\\Exercise\\HW\\eshop-sut\\bac… (cắt, dài 1340 ký tự) | status 400/415: expected 500 to be one of [ 400, 415 ]<br>discount_amount not_exists: response không phải JSON: &lt;!DOCTYPE html><br>final_amount not_exists: response không phải JSON: &lt;!DOCTYPE html><br>schema: response không phải JSON: &lt;!DOCTYPE html><br>body không chứa node_modules: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include 'node_modules'<br>body không chứa .js:: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include '.js:' |

</details>

### C10 – `total_amount` là chuỗi `"500000"` hoặc mảng `[500000]`: chờ 400 → nhận 200

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-13
- TC (3): CPN-DOM-14, CPN-DOM-15, CPN-SCH-07
- Lưu ý: Boolean `true` ra 400 (CPN-SV-04 Passed).

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-DOM-14 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": "500000", "user_id": {{uid}}} | Trả 400 vì total_amount là chuỗi, không phải số; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 400: expected 200 to be one of [ 400 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-DOM-15 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": [500000], "user_id": {{uid}}} | Trả 400 vì total_amount là mảng; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 400: expected 200 to be one of [ 400 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |
| CPN-SCH-07 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": [500000], "user_id": {{uid}}} | Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không có discount_amount và final_amount trong response, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; discount_amount not_exists; final_amount not_exists; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "m | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 400: expected 200 to be one of [ 400 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |

</details>

### C11 – Mức giảm lớn hơn tổng đơn 1 đồng: chờ `final_amount` = 0 → nhận -1

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-18; README:126 chỉ có phép trừ, không nói khi giảm nhiều hơn tổng
- TC (1): CPN-DOM-19
- Lưu ý: Tính đúng theo chữ của README:126 thì 49999 - 50000 = -1.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-DOM-19 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "{{code}}", "total_amount": 49999, "user_id": {{uid}}} | Trả 200; final_amount = 0, không âm; discount_amount có type number<br>→ máy kiểm: status 200; final_amount equals 0; discount_amount type number | request chính: 200 {"success":true,"coupon_id":10,"discount_amount":50000,"final_amount":-1,"message":"Áp dụng thành công! Giảm 50,000 ₫"} | final_amount equals 0: expected -1 to deeply equal +0 |

</details>

### C12 – Dây chuyền từ C05: request không có danh tính hợp lệ nhưng không nhận 401

- Loại: **dây chuyền**
- Căn cứ của Expected: A-08 (SEC-05), A-25 (SV-01); README:119
- TC (2): CPN-SEC-05, CPN-SV-01
- Lưu ý: SEC-05: không token + mã không tồn tại, nhận 404 như C07. SV-01: token của tài khoản đã xoá, nhận 200; không có token cũng nhận 200 (C05) nên TC không tách được ảnh hưởng của việc xoá tài khoản.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| CPN-SEC-05 | POST /api/apply-coupon · auth=none · raw: {"code": "NOSUCHCODE", "total_amount": 500000, "user_id": {{uid}}} | Trả 401, không phải 400; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | request chính: 404 {"error":"Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"} | status 401: expected 404 to be one of [ 401 ] |
| CPN-SV-01 | POST /api/apply-coupon · auth={"bearer": "{{tok}}"} · raw: {"code": "SAVE10", "total_amount": 500000} | Trả 401 vì tài khoản gắn với JWT không còn tồn tại; không có discount_amount và final_amount trong response<br>→ máy kiểm: status 401; discount_amount not_exists; final_amount not_exists | request chính: 200 {"success":true,"coupon_id":1,"discount_amount":-4500000,"final_amount":5000000,"message":"Áp dụng thành công! Giảm 10%"} | status 401: expected 200 to be one of [ 401 ]<br>discount_amount not_exists: expected -4500000 to equal undefined<br>final_amount not_exists: expected 5000000 to equal undefined |

</details>


## api3-order-status – `PUT /api/admin/orders/:id/status`

### O01 – Token user thường: chờ 403 và đơn không đổi → nhận 200, trạng thái đơn đổi

- Loại: **trái FR/SEC**
- Căn cứ của Expected: SEC-03 (README:280), FR-12 (README:177-179). Mã 403: A-07
- TC (5): ORD-DOM-17, ORD-SEC-05, ORD-SEC-06, ORD-SEC-07, ORD-SCH-08
- Lưu ý: ORD-SCH-08 chỉ kiểm response, không đọc lại đơn.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| ORD-DOM-17 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tok}}"} · body: {"status": "confirmed"} | Trả 403 vì user thường không có role admin; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 403 | request chính: 200 {"message":"Order status updated"}<br>đọc lại đơn: 200 {"id":17,"user_id":19,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:34"} | status 403: expected 200 to be one of [ 403 ]<br>đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending' |
| ORD-SEC-05 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tokB}}"} · body: {"status": "confirmed"} | Trả 403 vì user B không có role admin; đọc lại: cả đơn A và đơn B vẫn là pending<br>→ máy kiểm: status 403 | request chính: 200 {"message":"Order status updated"}<br>đọc lại đơn: 200 {"id":51,"user_id":53,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:44"} | status 403: expected 200 to be one of [ 403 ]<br>đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending' |
| ORD-SEC-06 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tok}}"} · body: {"status": "canceled"} | Trả 403 vì user thường không được gọi API Admin, dù đơn pending được phép huỷ; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 403 | request chính: 200 {"message":"Order status updated"}<br>đọc lại đơn: 200 {"id":53,"user_id":55,"total_amount":200000,"status":"canceled","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:44"} | status 403: expected 200 to be one of [ 403 ]<br>đọc lại đơn: status equals "pending": expected 'canceled' to deeply equal 'pending' |
| ORD-SEC-07 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tok}}"} · body: {"status": "confirmed", "role": "admin"} | Trả 403 vì vai trò lấy từ token, không lấy từ body; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 403 | request chính: 200 {"message":"Order status updated"}<br>đọc lại đơn: 200 {"id":54,"user_id":56,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:45"} | status 403: expected 200 to be one of [ 403 ]<br>đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending' |
| ORD-SCH-08 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tok}}"} · body: {"status": "confirmed"} | Trả 403; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 403; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "minLength": 1}}}]}; header {"Content-Type": "applicati | request chính: 200 {"message":"Order status updated"} | status 403: expected 200 to be one of [ 403 ] |

</details>

### O02 – Dây chuyền từ O01: token user (còn hoặc đã xoá) không bị chặn ở bước kiểm quyền

- Loại: **dây chuyền**
- Căn cứ của Expected: A-19 (SEC-08, SEC-09), A-22 (SV-03); README:280
- TC (3): ORD-SEC-08, ORD-SEC-09, ORD-SV-03
- Lưu ý: SEC-08 nhận 400, SEC-09 nhận 404. SV-03: token của user đã xoá nhận 200; token user còn tồn tại cũng nhận 200 (O01) nên TC không tách được ảnh hưởng của việc xoá tài khoản.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| ORD-SEC-08 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{tok}}"} · body: {} | Trả 403 vì phân quyền kiểm trước dữ liệu, không phải 400; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 403 | request chính: 400 {"error":"Invalid state transition from pending to undefined"} | status 403: expected 400 to be one of [ 403 ] |
| ORD-SEC-09 | PUT /api/admin/orders/999999999/status · auth={"bearer": "{{tok}}"} · body: {"status": "confirmed"} | Trả 403 vì phân quyền kiểm trước khi tìm đơn, không phải 404; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 403 | request chính: 404 {"error":"Order not found"} | status 403: expected 404 to be one of [ 403 ] |
| ORD-SV-03 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{deletedTok}}"} · body: {"status": "confirmed"} | Trả 401 vì tài khoản gắn với token không còn tồn tại; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 401 | request chính: 200 {"message":"Order status updated"}<br>đọc lại đơn: 200 {"id":74,"user_id":76,"total_amount":200000,"status":"confirmed","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:49"} | status 401: expected 200 to be one of [ 401 ]<br>đọc lại đơn: status equals "pending": expected 'confirmed' to deeply equal 'pending' |

</details>

### O03 – Đơn `canceled`, admin đặt `delivered`: chờ 400 và đơn không đổi → nhận 200, đơn thành `delivered`

- Loại: **trái FR/SEC**
- Căn cứ của Expected: FR-10 (README:160, README:162), FR-18 (README:221). Mã 400: A-17
- TC (1): ORD-STA-24

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| ORD-STA-24 | PUT /api/admin/orders/{{oid}}/status · auth=admin · body: {"status": "delivered"} | Trả 400 vì canceled là trạng thái kết thúc; đọc lại đơn: vẫn là canceled<br>→ máy kiểm: status 400 | request chính: 200 {"message":"Order status updated"}<br>đọc lại đơn: 200 {"id":45,"user_id":47,"total_amount":200000,"status":"delivered","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:42"} | status 400: expected 200 to be one of [ 400 ]<br>đọc lại đơn: status equals "canceled": expected 'delivered' to deeply equal 'canceled' |

</details>

### O04 – Token không hợp lệ: chờ 401 → nhận 403 (request vẫn bị từ chối)

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-06; README:279 (SEC-02) không nêu mã
- TC (4): ORD-DOM-16, ORD-SEC-01, ORD-SEC-02, ORD-SCH-07
- Lưu ý: Cùng dấu hiệu với P07.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| ORD-DOM-16 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "abc.def.ghi"} · body: {"status": "confirmed"} | Trả 401 vì token không phải JWT; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 401 | request chính: 403 {"error":"Forbidden"} | status 401: expected 403 to be one of [ 401 ] |
| ORD-SEC-01 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "{{adminToken}}x"} · body: {"status": "confirmed"} | Trả 401 vì chữ ký token sai; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 401 | request chính: 403 {"error":"Forbidden"} | status 401: expected 403 to be one of [ 401 ] |
| ORD-SEC-02 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJpZCI6OTk5OTk5OTk5LCJlbWFpbCI6Im5vYm9keUBleGFtcGxlLmNvbSIsInJvbGUiOiJhZG1pbiJ9."} · body: {"status": "confirmed"} | Trả 401 vì token không có chữ ký; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 401 | request chính: 403 {"error":"Forbidden"} | status 401: expected 403 to be one of [ 401 ] |
| ORD-SCH-07 | PUT /api/admin/orders/{{oid}}/status · auth={"bearer": "abc.def.ghi"} · body: {"status": "confirmed"} | Trả 401; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 401; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "minLength": 1}}}]}; header {"Content-Type": "applicati | request chính: 403 {"error":"Forbidden"} | status 401: expected 403 to be one of [ 401 ] |

</details>

### O05 – `PUT /api/orders/:id/cancel` bằng token chủ đơn khi đơn `shipping`: chờ 400 hoặc 403 → nhận 200, đơn thành `canceled`

- Loại: **trái FR/SEC**
- Căn cứ của Expected: FR-10 (README:161). Mã 400/403: A-24
- TC (1): ORD-SV-02
- Lưu ý: Endpoint khác API đang kiểm. API:147 ghi huỷ được "khi đơn hàng chưa giao"; README thắng.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| ORD-SV-02 | PUT /api/orders/{{oid}}/cancel · auth={"bearer": "{{tok}}"} | Trả 400 hoặc 403 vì đơn đã ở trạng thái shipping nên user không được tự hủy; đọc lại đơn qua GET /api/orders/{{oid}}: vẫn là shipping<br>→ máy kiểm: status 400/403 | request chính: 200 {"message":"Order canceled successfully"}<br>đọc lại đơn: 200 {"id":73,"user_id":75,"total_amount":200000,"status":"canceled","shipping_address":"123 Le Loi, TP.HCM","created_at":"2026-12-07 18:33:49"} | status 400/403: expected 200 to be one of [ 400, 403 ]<br>đọc lại đơn: status equals "shipping": expected 'canceled' to deeply equal 'shipping' |

</details>

### O06 – JSON hỏng: chờ body lỗi dạng JSON, không lộ chi tiết nội bộ → 400 kèm trang HTML có stack trace và đường dẫn file

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-02, A-03
- TC (1): ORD-SCH-05
- Lưu ý: Mã 400 đúng Expected. Cùng dấu hiệu với P11, C08.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| ORD-SCH-05 | PUT /api/admin/orders/{{oid}}/status · auth=admin · raw: {"status": "confirmed" | Trả 400; body là JSON object có message hoặc error là chuỗi không rỗng, không lộ SQLITE, node_modules hay vị trí file .js<br>→ máy kiểm: status 400; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "minLength": 1}}}]}; header {"Content-Type": "applicati | request chính: 400 &lt;!DOCTYPE html><br>&lt;html lang="en"><br>&lt;head><br>&lt;meta charset="utf-8"><br>&lt;title>Error&lt;/title><br>&lt;/head><br>&lt;body><br>&lt;pre>SyntaxError: Expected &amp;#39;,&amp;#39; or &amp;#39;}&amp;#39; after property value in JSON at position 22 (line 1 column 23)<br> &amp;nbsp; &amp;nbsp;at JSON.parse (&amp;lt;anonymou… (cắt, dài 1184 ký tự) | schema: response không phải JSON: &lt;!DOCTYPE html><br>header Content-Type chứa application/json: expected 'text/html; charset=utf-8' to include 'application/json'<br>body không chứa node_modules: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include 'node_modules'<br>body không chứa .js:: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include '.js:' |

</details>

### O07 – `Content-Type: text/plain`: chờ 400 hoặc 415 → nhận 500, trang HTML có stack trace

- Loại: **chỉ trái A-xx**
- Căn cứ của Expected: A-23, A-02, A-03
- TC (1): ORD-SV-05
- Lưu ý: Đơn đọc lại không đổi. Cùng dấu hiệu với P12, C09.

<details><summary>Expected / Actual nguyên văn</summary>

| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |
|---|---|---|---|---|
| ORD-SV-05 | PUT /api/admin/orders/{{oid}}/status · auth=admin · headers={"Content-Type": "text/plain"} · raw: {"status": "confirmed"} | Trả 400 hoặc 415 với JSON object chứa message hoặc error, không lộ SQLITE, node_modules hay vị trí file .js; đọc lại đơn: vẫn là pending<br>→ máy kiểm: status 400/415; schema {"type": "object", "anyOf": [{"required": ["message"], "properties": {"message": {"type": "string", "minLength": 1}}}, {"required": ["error"], "properties": {"error": {"type": "string", "minLength": 1}}}]}; body không chứa 'SQLITE'; body | request chính: 500 &lt;!DOCTYPE html><br>&lt;html lang="en"><br>&lt;head><br>&lt;meta charset="utf-8"><br>&lt;title>Error&lt;/title><br>&lt;/head><br>&lt;body><br>&lt;pre>TypeError: Cannot destructure property &amp;#39;status&amp;#39; of &amp;#39;req.body&amp;#39; as it is undefined.<br> &amp;nbsp; &amp;nbsp;at D:\\HK7\\Testing\\Exercise\\HW\\eshop-sut\\b… (cắt, dài 1330 ký tự) | status 400/415: expected 500 to be one of [ 400, 415 ]<br>schema: response không phải JSON: &lt;!DOCTYPE html><br>body không chứa node_modules: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include 'node_modules'<br>body không chứa .js:: expected '&lt;!DOCTYPE html>\\n&lt;html lang="en">\\n&lt;h…' to not include '.js:' |

</details>

# 7 thuộc tính của TC tốt – dùng khi AI tự rà (bước 2, 3) và khi SV audit (bước 4)

Nguồn: slide "Test Cases AI-First", qua ghi chú `context/HW06_slide_notes.md` §4. Slide chỉ nêu tên thuộc tính;
cột "Hỏi gì" và "Nhìn vào đâu" là diễn giải cho `tc.json`, không phải trích slide.

| Thuộc tính | Hỏi gì | Nhìn vào đâu |
|---|---|---|
| Accurate | Expected có đúng với đoạn đặc tả được dẫn không? TC có kiểm đúng điều tiêu đề nói không? | `source` → mở đúng dòng đặc tả; `title` ↔ `request` ↔ `expect` |
| Economical | Có bước setup hay assertion nào thừa không? | `setup`, `expect.json` |
| Repeatable | Chạy lần hai có ra cùng kết quả không? | `vars` (email duy nhất), không phụ thuộc id cứng hay TC trước |
| Traceable | Mã nguồn có thật và đủ cụ thể không? | `source`, `covers` |
| Appropriate | Có hợp với API và môi trường này không? | `request.path`, `group`, phạm vi `api.toml` |
| Self-standing | Người khác đọc có hiểu và chạy riêng được không? | `precondition` khớp `setup` |
| Self-cleaning | Dữ liệu dùng chung có được trả lại không? | `cleanup`, hoặc setup tạo tài khoản/đơn riêng |

## Lỗi TC do AI sinh hay mắc

- **Bịa Expected:** mã HTTP, câu thông báo hoặc field mà đặc tả không nêu và không có A-xx đỡ.
- **Bịa field/endpoint** không có trong đặc tả.
- **Trùng lặp:** khác dữ liệu nhưng cùng một lớp, không bắt thêm lỗi nào.
- **Sót biên** ở miền đặc tả không ghi rõ.
- **Verdict mơ hồ:** nhận nhiều mã HTTP để "chắc chắn pass".
- **Lời và máy lệch nhau:** `expected_text` nói một điều, `expect` kiểm điều khác hoặc kiểm thiếu.
- **Tên lỗi thời, không dọn dữ liệu.**

## Chọn verdict

| Verdict | Khi nào | Làm gì với `tc.json` |
|---|---|---|
| VALID | Đúng và đủ, giữ nguyên | không đổi |
| INVALID | Sai Expected, sai căn cứ, bịa, hoặc trùng | sửa (`origin: "Both"`) hoặc `enabled: false` |
| INCOMPLETE | Đúng hướng nhưng thiếu assertion, đọc lại, nguồn | bổ sung (`origin: "Both"`) |

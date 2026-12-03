# HW06 – Ghi chú slide (rút gọn cho Claude Code)

> Phiên thảo luận claude.ai đọc 7 file slide gốc và tóm tắt lại bằng lời của mình, ngày 03/12/2026.
> PDF gốc không nằm trong repo. Ghi chú này là **artifact AI** và phải khai trong Audit.
> Khi trích dẫn trong report, ghi tên slide gốc, không dẫn file này.

## 1. API Testing (Redesigned) – Requirements, Techniques, Examples
- Một TC API phải kiểm: **status code · giá trị body · schema** (tên và kiểu field) · **header** · **thời gian phản hồi** · **side-effect** (gọi API khác đọc lại để xác nhận trạng thái đã đổi). Chỉ kiểm "200" là chưa đủ.
- Kỹ thuật cho yêu cầu chức năng: positive / negative (id hợp lệ, id không tồn tại, thiếu token); EP + BVA trên input; read-back cho các lời gọi làm thay đổi dữ liệu.
- Contract testing: schema chính là yêu cầu. Kiểm mọi response so với spec (OpenAPI). Công cụ được slide nêu: Schemathesis, Dredd, Pact.
- Error handling: mỗi kiểu lỗi một ca negative; đúng mã HTTP cho từng lỗi (400 input sai · 401 thiếu/sai xác thực · 403 đã xác thực nhưng không có quyền · 404 không tồn tại · 429 vượt giới hạn · 500 lỗi server); body lỗi chuẩn hoá; **không lộ stack trace**.
- Bảo mật: ma trận auth (không token → 401, token hết hạn → 401, sai vai trò → 403). BOLA: user A không được đọc object của user B. Danh mục cần phủ: **OWASP API Security Top 10 (2023)**: API1 BOLA · API2 Broken Authentication · API3 Broken Object Property Level Auth · API4 Unrestricted Resource Consumption · API5 Broken Function Level Auth · API6 Unrestricted Access to Sensitive Flows · API7 SSRF · API8 Security Misconfiguration · API9 Improper Inventory Management · API10 Unsafe Consumption of APIs.
- 9 NFR (performance, scalability, security, availability, reliability/idempotency, rate limiting, logging, error handling, maintainability): mỗi NFR phải có ngưỡng đo được. HW06 không bắt buộc NFR; chỉ test NFR nào SRS có căn cứ.
- Chiến lược trong CI: Push/PR → Newman (functional + contract) → Schemathesis (schema/fuzz) → k6 smoke → gate. TC functional/contract hỏng thì chặn merge.
- AI-first: sinh khung TC positive + negative từ spec để **review**; fuzz dựa trên property (Schemathesis); AI hỗ trợ triage lỗi. Cảnh báo của slide: test do AI sinh có thể assert sai hoặc bỏ sót rủi ro thật, chỉ là bản nháp.
- Bộ công cụ miễn phí slide gợi ý: Postman/Newman (functional + contract), Schemathesis + Spectral (spec/fuzz), k6, OWASP ZAP, WireMock/Mockoon (mock).

## 2. S11.1 Security Testing
- Nguyên tắc: Confidentiality, Integrity, Authentication, Authorization, Availability, Non-repudiation.
- Nhóm TC ví dụ của slide:
  - Authentication: luật mật khẩu; dò user tồn tại qua thông báo lỗi khác nhau (username enumeration); lỗ hổng khôi phục tài khoản; xác thực lỗi mà vẫn cho truy cập (fail-open).
  - Input validation: fuzz tham số; SQL / LDAP / XML / XXE injection.
  - Business logic: lỗi logic trong quy trình nhiều bước (bỏ qua bước); xử lý input không đầy đủ; quan hệ tin cậy (user truy cập chức năng admin).
  - Khác: XSS, thiếu security header, tham số URL chứa thông tin nhạy cảm.
- Loại kiểm thử: vulnerability scanning, risk assessment, security scanning, penetration testing, auditing, ethical hacking, posture assessment. Công cụ: SAST, DAST (fuzz lúc chạy), IAST, SCA.

## 3. S06.1 State Transition Testing
- Mô tả SUT bằng máy trạng thái hữu hạn (sơ đồ), sau đó lập **bảng trạng thái liệt kê mọi cặp (trạng thái × sự kiện), kể cả không hợp lệ**. Mục đích: bắt lỗi cài đặt cho phép đi đường không hợp lệ. Nhược điểm: bảng to nhanh.
- Độ phủ = số trạng thái/chuyển đổi đã test ÷ tổng số. Có hai mức: All States và All Transitions.
- N-switch: 0-switch phủ từng chuyển đổi đơn; 1-switch phủ mọi chuỗi 2 chuyển đổi liên tiếp.
- Mẫu TC lấy từ bảng: `#TC | Precondition (State) | Condition (Event) | Expected Result (Action) | Note (Sx ⇒ Sy)`.

## 4. Test Cases AI-First
- Giải phẫu TC: ID + tiêu đề + mục đích (truy vết yêu cầu) · setup/precondition · bước · dữ liệu · **Expected ghi trước khi chạy** · kết quả thực tế · trạng thái (Pass / Fail / Blocked / Skipped) · bug ID.
- Tiêu đề theo cú pháp **Action + Function + Condition** (ví dụ "Verify login with valid username and wrong password").
- 7 thuộc tính của TC tốt (dùng làm thước đo khi audit TC do AI sinh): **Accurate, Economical, Repeatable, Traceable, Appropriate, Self-standing, Self-cleaning**.
- TC xuất sắc: có xác suất bắt lỗi hợp lý; không quá đơn giản hay quá phức tạp; không trùng TC khác; là ứng viên mạnh nhất trong lớp của nó; làm lỗi lộ rõ (Pass/Fail không gây tranh cãi).
- 7 lỗi hay gặp: quá dài · setup hỏng · thiếu bước · tên lỗi thời · không rõ ai thực hiện · verdict mơ hồ · không dọn dữ liệu. Slide lưu ý AI hay mắc #4, #6, #7.
- Mẫu prompt: **ROLE / CONTEXT** (dán spec thật) **/ TASK / FORMAT** (bảng ép cấu trúc) **/ CONSTRAINTS**. Sau đó hỏi lặp "còn input nào bị sót?".
- Các kiểu sai của TC do AI sinh: **bịa Expected** (tự tin nhưng sai) · trùng lặp bề ngoài khác dữ liệu · sót biên miền mà spec không ghi rõ · **bịa nút/field không tồn tại**. Quy tắc: không TC AI nào vào bộ test trước khi người đối chiếu Expected với spec.

## 5. CI/CD + Test Harness (2 file)
- Demo của thầy trên **chính EShop**: mỗi commit kích hoạt GitHub Actions → dựng SUT → chạy lại toàn bộ harness → quality gate → lưu report/artifact. Trước khi vá bug FR-09: 10 pass / 29 fail; sau khi vá 2 bug FR-09: 12 pass / 27 fail. Cùng một test đổi đỏ → xanh là bằng chứng harness bắt được thay đổi.
- Ý chính: oracle lấy từ đặc tả, nên test đỏ là lỗi thật và test xanh là đã sửa đúng. Gate có thể chặn merge khi SUT đã sạch lỗi.
- Giải phẫu pipeline: Trigger (push / pull_request) → Build → Test → Report (artifact) → Gate. Sắp các stage từ rẻ đến đắt (fail fast).
- Mẫu `ci.yml`: `on: pull_request / push`; `runs-on: ubuntu-latest`; `actions/checkout@v4`; `actions/setup-node@v4` (`cache: npm`); `npm ci`; chạy test; `actions/upload-artifact@v4` để lưu report.
- Flaky test có 3 nhóm nguyên nhân: timing / ordering / environment. Cách sửa: chờ theo điều kiện thay vì chờ cố định; cô lập và reset trạng thái cho từng test; ghim version.
- Cảnh báo của slide: pipeline xanh chưa chắc đúng (test không có thì vẫn xanh); AI có thể đưa nguyên nhân sai mà nghe rất tự tin; đưa test vào quarantine có thể che bug thật.

## 6. AI Coding Methodologies (dùng cho thiết kế Agent Skill, G9.5)
- 4 tầng kỹ thuật: **Prompt** (prompt rõ, một lượt) → **Context** (cho AI đúng thông tin trước khi trả lời: spec, CLAUDE.md, memory) → **Harness** (lớp điều phối bao quanh AI: quy tắc, công cụ, bước kiểm tra) → **Loop** (AI lập kế hoạch → làm → tự đánh giá → thử lại).
- Spec-driven development: spec là artifact có version; thay prompt một lượt bằng chuỗi bước, mỗi bước sinh artifact cho bước sau, tất cả nằm trong git để có vết audit.
- Rủi ro khi AI tự chủ cao: code vẫn chạy, test vẫn pass nhưng lệch khỏi ý định ban đầu ("silent drift"); tốn token; prompt injection khi agent được dùng công cụ.

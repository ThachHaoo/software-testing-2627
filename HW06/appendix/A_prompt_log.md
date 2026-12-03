# Prompt Log – HW06
**Họ tên:** Lê Tấn Hiệp | **MSSV:** 23120255 | **Công cụ AI:** Claude (không rõ model), Claude Opus 5.5

> Prompt và output được trích tự động, nguyên văn, từ transcript của công cụ AI bằng script `tools/extract_prompt_log.py` (không qua AI). Section, Mục đích và Xử lý do em tự ghi.

---

## #1 | 17:25 03/12/2026 | Claude Opus 5.5 | [...]
**Mục đích:** [...]

**Prompt:**
```
HW06 (API Testing) – bước 0: dựng khung + môi trường. Đọc HW06/report_plan.md trước.

1. Prompt log: hook Stop đang ghi theo HW05. Đổi sang ghi HW06/appendix/A_prompt_log.md,
   chỉ lấy lượt từ 2026-12-03 17:00 trở đi. HW05 đã nộp (tag hw05-submitted): không sửa gì trong HW05/.
   Nếu HW05/appendix/A_prompt_log.md đã bị ghi thêm sau tag thì chỉ báo lại, chưa revert.
2. Tạo cây thư mục HW06 theo §11 report_plan (chỉ thư mục + .gitkeep, chưa viết nội dung).
3. SUT: chạy backend eshop-sut tại localhost:3000 theo setup_guide.md. Smoke test bằng curl:
   GET /api/products, POST /api/login (tài khoản user + admin mẫu lấy từ setup_guide/seed).
   Hộp đen: KHÔNG đọc logic route trong server.js, chỉ đọc setup/seed.
4. Công cụ: tạo HW06/package.json, devDependencies newman + newman-reporter-htmlextra (ghi version).
   Kiểm tra node -v.
5. Tìm file Excel incremental mới nhất của các HW trước (đường dẫn + tên sheet), chưa sửa.
6. Cập nhật cột Trạng thái §4 report_plan bằng ls thật.
7. Commit: "HW06: khung bài, report_plan, hook prompt log, môi trường Newman".

Cuối cùng in khối Báo cáo ngắn: hook đổi gì, smoke test (status code), tài khoản mẫu,
version node/newman, Excel tìm thấy ở đâu, HW05 log có bị ghi thêm không.
```

**Output:**
```
(không có output dạng văn bản)
```

**Xử lý:** [...]

---

## #2 | 17:25 03/12/2026 | Claude (không rõ model) | [...]
**Mục đích:** [...]

**Prompt:**
```
[Request interrupted by user]
```

**Output:**
```
(không có output dạng văn bản)
```

**Xử lý:** [...]

---

## #3 | 17:29 03/12/2026 | Claude Opus 5.5 | [...]
**Mục đích:** [...]

**Prompt:**
```
HW06 (API Testing) – bước 0: khung bài theo HARNESS_SETUP.md §6. Đọc HW06/report_plan.md trước.

A. Sửa harness chung:
 1. CLAUDE.md gốc:
    - Bảng bài: HW05 đã nộp, thêm HW06 đang làm.
    - Bảng skill: bổ sung các skill có trong .claude/skills/ mà chưa liệt kê.
    - §1: api_specification.md mặc định không phải căn cứ; riêng HW06 dùng cả nó và README,
      mâu thuẫn thì README thắng + ghi giả định.
    - Thêm mục "Bài học HW05" (4 ý, lấy từ HW05/CLAUDE.md hoặc report của HW05; không có nguồn thì hỏi):
    - §0 mục 5: đổi thành "đọc context/HWxx_slide_notes.md nếu có; chỉ mở PDF bài giảng khi cần tra chi tiết".
      forms không ghi đè ô SV · AI-02 có mốc cắt · đo zip sớm · lệnh tự đủ định nghĩa.
 2. HARNESS_SETUP.md: §1 sửa ý "repo Private" (repo đã public theo đề);
    §6 thêm bước "rà quy tắc chung của CLAUDE.md gốc so với đề mới".

B. Checklist §6 cho HW06:
 - tools/hw.toml: hw = "HW06", since = "2026-12-03 17:00"; giữ cấu hình HW05 dạng comment.
   Kiểm số lượt của HW05 không đổi (HW05 đã nộp, tag hw05-submitted, không sửa gì trong HW05/).
 - settings.json: 4 luật deny cho HW06 + allow "Bash(npx newman*)".
 - HW06/CLAUDE.md (≤120 dòng) tóm từ report_plan: 3 API, D1–D6, hộp đen (không đọc logic route server.js),
   mẫu commit "HW06: <API> bước <k> – …".
 - context/HW06_assignment.md và context/HW06_slide_notes.md đã có sẵn (do SV đặt vào); ghi tên 2 file này vào HW06/CLAUDE.md.
 - HW06/.gitattributes: report_plan.md export-ignore, kiểm bằng git archive.
 - Tạo cây thư mục theo §11 của report_plan (.gitkeep) + prompt_log_notes.toml / prompt_log_extra.toml.
 - HW06/package.json: devDependencies newman + newman-reporter-htmlextra.

C. Smoke test SUT (PowerShell, backend :3000): GET /api/products,
   POST /api/login bằng tài khoản user và admin ghi trong CLAUDE.md §1.
D. Tìm file Excel incremental mới nhất của các HW trước (đường dẫn + tên sheet), chưa sửa.
E. Cập nhật cột Trạng thái §4 report_plan bằng ls. on_stop.py --manual.
   Commit: "HW06: khung bài, cập nhật harness, môi trường Newman".

Báo cáo theo mẫu CLAUDE.md: các file đã sửa, số lượt log HW05 trước/sau, smoke test (status), version newman, vị trí Excel.
```

**Output:**
```
Đang dò file: `report_plan.md` nằm ở `../HW06/` (ngoài repo), 2 file context nằm trong `context/private/`. Đọc report_plan trước.

Đã đổi `hw.toml` + `settings.json`. Giờ đọc HW05/CLAUDE.md, mẫu notes để soạn HW06/CLAUDE.md và sửa CLAUDE.md gốc.

Đủ nguồn 4 ý. Sửa CLAUDE.md gốc.

Giờ dựng cây HW06 + file khung.

Newman 6.2.3 + htmlextra 1.23.1 cài xong. Giờ smoke test SUT.

Smoke OK. Tìm Excel incremental.

Excel: HW03 là bản mới nhất. Viết HW06/CLAUDE.md.
```
*File AI ghi/gửi trong lượt này:* `prompt_log_notes.toml`, `prompt_log_extra.toml`, `.gitattributes`, `package.json`, `CLAUDE.md`

**Xử lý:** [...]

---

**Tổng:** 3 lượt; Claude Opus 5.5 2 lượt (#1, #3); Claude (không rõ model) 1 lượt (#2).

**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**
**CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**
**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

# AI Audit Report — Mẫu 5 mục cho mỗi Artifact

*Phụ lục bắt buộc đính kèm cho mọi bài tập có dùng AI (HW#01–HW#06, Seminar).*

## 1. Thông tin Sinh viên

| Mục | Giá trị |
|---|---|
| Họ tên sinh viên (in hoa): | LÊ TẤN HIỆP |
| MSSV: | 23120255 |
| Lớp / Khoá: | Software Testing - 23_3 |
| Mã bài tập: | HW05-AI – Performance Testing on EShop |
| Ngày làm bài: | 23/11/2026 – [...] |
| Công cụ AI đã dùng: | Claude (Anthropic) qua Claude Code và claude.ai — Claude (không rõ model) 113 lượt; Claude Opus 5.5 66 lượt (tổng 179 lượt theo dòng Tổng của `appendix/A_prompt_log.md`; claude.ai 109 lượt, Claude Code 70 lượt, trong đó 4 lượt Claude Code không ghi model) – AI-03 mục 1 |
| Có sử dụng AI: | [x] Có [ ] Không |

**Tuyên bố sử dụng AI (đề):** xem mục 3.6 và report chính §11 Mandatory Disclosure.

## 2. Hướng dẫn

- Mỗi commit HW05 (từ mốc prompt log 23/11/2026 12:39) là một artifact: (1) công cụ + thời gian + commit, (2) output = bản đóng băng `appendix/ai-outputs/` hoặc file trong commit, (5) bản sửa = commit sau đó chạm cùng file, gắn [SV] (em sửa) hoặc [AI] (AI sửa theo review/lệnh của em); (3) Verdict và (4) Lý do do em viết.
- Prompt và output nguyên văn: `appendix/A_prompt_log.md` (cột #n điền sau khi chốt log); bản đóng băng: `appendix/ai-outputs/` (`INDEX.md`).
- Commit do em làm (viết/sửa/chạy chính thức/chụp ảnh) ghi "— (SV làm…)" và không tính vào tỉ lệ verdict.
- Bảng 3.1–3.4 sinh bằng `python tools/forms_hw05.py` (chỉ ghi giữa marker; ô Verdict/Lý do em đã điền được giữ khi sinh lại).

## 3. Bảng Audit — 1 hàng / artifact

### 3.1 Theo commit

<!-- FORMS:audit:BEGIN -->
| # | Thời điểm | Commit | Artifact (message) | Prompt tóm tắt · #n | Output (ai-outputs / file) | Verdict | Lý do | Bản sửa sau đó (git; [SV] em sửa, [AI] AI sửa theo review/lệnh) |
|---|---|---|---|---|---|---|---|---|
| 1 | 23/11/2026 12:53 | `2dbc8d3` | HW05: chuyển hook prompt log sang HW05 | Chuyển hook prompt log sang HW05 (mốc since, notes/extra), thêm luật deny cho log và ai-outputs · #5 | `tools/hw.toml`, `.claude/settings.json` | `<SV chấm>` | `<SV viết>` | [AI] `b67caae` HW05: chuyển notes/extra prompt log vào HW05/appendix |
| 2 | 23/11/2026 12:56 | `46d12b3` | HW05: khảo sát SUT và môi trường | Khảo sát SUT (endpoint, auth, lockout, schema, file:dòng) và môi trường máy · #5 | `HW05/notes/sut_recon.md` | `<SV chấm>` | `<SV viết>` | không có |
| 3 | 23/11/2026 13:20 | `b67caae` | HW05: chuyển notes/extra prompt log vào HW05/appendix | Chuyển notes/extra prompt log về `HW05/appendix/` (sửa lệnh đặt sai chỗ) · #9 | `HW05/appendix/prompt_log_extra.toml`, `HW05/appendix/prompt_log_notes.toml`, `tools/hw.toml` | `<SV chấm>` | `<SV viết>` | [SV] `bebd1ea` HW05: SV viết prompt_log_notes; [SV] `37068ed` HW05: SV sửa prompt_log_notes.toml; [AI] `a5574ee` HW05: sửa khoá notes #99 (10:42#1 → 10:42, cú pháp; theo quyết định SV) |
| 4 | 23/11/2026 13:22 | `bb89545` | HW05: report_plan và dàn ý | Lập report_plan (biểu mẫu, rubric, danh sách nộp, mâu thuẫn đề) và dàn ý report · #9 | `HW05/report_plan.md`, `HW05/23120255_HW05_Report.md` | `<SV chấm>` | `<SV viết>` | [AI] `40103cd` HW05: report_plan khai skill jmeter-perf-testing v1 và nguồn perf-skills; [AI] `c363be6` vá harness – bố cục runs/<plan>_<ts>/, -Official đánh dấu lượt chính thức, smoke export-ignore; [AI] `9f513fc` vá harness – listener không ghi file, bằng chứng report view qua GUI Browse jtl; … (+28) |
| 5 | 23/11/2026 13:25 | `5e9d58b` | HW05: thêm transcript phiên thảo luận p1 | Trích lại prompt log sau khi thêm transcript phiên thảo luận p1 · #11 | `HW05/appendix/A_prompt_log.md` | `<SV chấm>` | `<SV viết>` | không có |
| 6 | 23/11/2026 13:48 | `e07df0b` | HW05: Agent Skill jmeter-perf-testing v1 | Tạo Agent Skill `jmeter-perf-testing` v1 (SKILL.md bước 0–9, schema, practices, 7 script, example) · #15 | `.claude/skills/jmeter-perf-testing/` | `<SV chấm>` | `<SV viết>` | [AI] `76abedc` vá harness – run_scenario: backend không giữ handle pipe (lệnh gọi treo), console JMeter ghi UTF-8; [AI] `c363be6` vá harness – bố cục runs/<plan>_<ts>/, -Official đánh dấu lượt chính thức, smoke export-ignore; [AI] `9f513fc` vá harness – listener không ghi file, bằng chứng report view qua GUI Browse jtl; … (+25) |
| 7 | 23/11/2026 13:50 | `76abedc` | vá harness – run_scenario: backend không giữ handle pipe (lệnh gọi treo), console JMeter ghi UTF-8 | Vá run_scenario khi E2E lộ lỗi treo (handle pipe) và console UTF-16 · #15 | `.claude/skills/jmeter-perf-testing/scripts/run_scenario.ps1` | `<SV chấm>` | `<SV viết>` | [AI] `c363be6` vá harness – bố cục runs/<plan>_<ts>/, -Official đánh dấu lượt chính thức, smoke export-ignore; [AI] `9f513fc` vá harness – listener không ghi file, bằng chứng report view qua GUI Browse jtl; [AI] `5a93817` vá harness – giám sát CPU/RAM theo PID backend + JMeter ra monitor.csv (bỏ typeperf), RUN.md ghi heap + RAM trống; … (+4) |
| 8 | 23/11/2026 13:51 | `40103cd` | HW05: report_plan khai skill jmeter-perf-testing v1 và nguồn perf-skills | Khai skill v1 và nguồn perf-skills vào report_plan · #15 | `HW05/report_plan.md` | `<SV chấm>` | `<SV viết>` | [AI] `c363be6` vá harness – bố cục runs/<plan>_<ts>/, -Official đánh dấu lượt chính thức, smoke export-ignore; [AI] `9f513fc` vá harness – listener không ghi file, bằng chứng report view qua GUI Browse jtl; [AI] `5a93817` vá harness – giám sát CPU/RAM theo PID backend + JMeter ra monitor.csv (bỏ typeperf), RUN.md ghi heap + RAM trống; … (+7) |
| 9 | 23/11/2026 14:16 | `c363be6` | vá harness – bố cục runs/<plan>_<ts>/, -Official đánh dấu lượt chính thức, smoke export-ignore | Vá theo review phiên thảo luận A1: bố cục `runs/<plan>_<ts>/`, `-Official`, smoke export-ignore · #17 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/run_scenario.ps1`, `HW05/.gitattributes` … (+4) | `<SV chấm>` | `<SV viết>` | [AI] `9f513fc` vá harness – listener không ghi file, bằng chứng report view qua GUI Browse jtl; [AI] `5a93817` vá harness – giám sát CPU/RAM theo PID backend + JMeter ra monitor.csv (bỏ typeperf), RUN.md ghi heap + RAM trống; [AI] `d47ce3a` vá harness – think_scale theo scenario (nhân think time của workflow); … (+41) |
| 10 | 23/11/2026 14:16 | `9f513fc` | vá harness – listener không ghi file, bằng chứng report view qua GUI Browse jtl | Vá theo review A2: listener không ghi file, bằng chứng report view qua GUI Browse jtl · #17 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/assets/example_plan.json`, `.claude/skills/jmeter-perf-testing/references/jmeter-practices.md` … (+4) | `<SV chấm>` | `<SV viết>` | [AI] `5a93817` vá harness – giám sát CPU/RAM theo PID backend + JMeter ra monitor.csv (bỏ typeperf), RUN.md ghi heap + RAM trống; [AI] `d47ce3a` vá harness – think_scale theo scenario (nhân think time của workflow); [AI] `b8c96ad` HW05 T1-4: sửa smoke – mẫu lockout 4xx bị tính lỗi (thêm ignore_status); … (+27) |
| 11 | 23/11/2026 14:19 | `5a93817` | vá harness – giám sát CPU/RAM theo PID backend + JMeter ra monitor.csv (bỏ typeperf), RUN.md ghi heap + RAM trống | Vá theo review A3: monitor.csv theo PID backend + JMeter, RUN.md ghi heap + RAM trống · #17 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/references/jmeter-practices.md`, `.claude/skills/jmeter-perf-testing/scripts/run_scenario.ps1` … (+2) | `<SV chấm>` | `<SV viết>` | [AI] `d47ce3a` vá harness – think_scale theo scenario (nhân think time của workflow); [AI] `209702c` HW05 T1-5: sửa theo review SV; [AI] `76aeb15` vá harness – skill: bài học delay_s không có duration, thử âm assertion mảng JSON; … (+23) |
| 12 | 23/11/2026 14:21 | `88c7cf9` | HW05 T1-1: AI thiết kế workflow (bản AI) | Skill bước 1: thiết kế workflow C + sinh CSV · #17 | `HW05/appendix/ai-outputs/step1/` | `<SV chấm>` | `<SV viết>` | [AI] `fa7cee5` HW05 T1-2: AI chọn tham số kịch bản (bản AI); [AI] `25c7029` HW05 T1-3: sinh test plan (bản AI); [AI] `b8c96ad` HW05 T1-4: sửa smoke – mẫu lockout 4xx bị tính lỗi (thêm ignore_status); … (+6) |
| 13 | 25/11/2026 00:23 | `d47ce3a` | vá harness – think_scale theo scenario (nhân think time của workflow) | Vá gen_jmx: `think_scale` theo scenario (AI tự thêm khi làm bước 2) · #19 | `.claude/skills/jmeter-perf-testing/references/schema.md`, `.claude/skills/jmeter-perf-testing/scripts/gen_jmx.py`, `HW05/report_plan.md` | `<SV chấm>` | `<SV viết>` | [AI] `b8c96ad` HW05 T1-4: sửa smoke – mẫu lockout 4xx bị tính lỗi (thêm ignore_status); [AI] `968200b` vá harness – delay_s cho TG theo loops; [AI] `70619a1` HW05 T1-5: my-orders – Substring → JSONPathAssertion (review SV); … (+9) |
| 14 | 25/11/2026 00:24 | `fa7cee5` | HW05 T1-2: AI chọn tham số kịch bản (bản AI) | Skill bước 2: chọn tham số smoke/load/stress/soak/spike (Little's Law, rationale) · #19 | `HW05/appendix/ai-outputs/step2/` | `<SV chấm>` | `<SV viết>` | [AI] `25c7029` HW05 T1-3: sinh test plan (bản AI); [AI] `b8c96ad` HW05 T1-4: sửa smoke – mẫu lockout 4xx bị tính lỗi (thêm ignore_status); [AI] `70619a1` HW05 T1-5: my-orders – Substring → JSONPathAssertion (review SV); … (+5) |
| 15 | 25/11/2026 00:25 | `25c7029` | HW05 T1-3: sinh test plan (bản AI) | Skill bước 3: sinh 5 .jmx từ perf_plan.json + check_plan · #19 | `HW05/appendix/ai-outputs/step3/` | `<SV chấm>` | `<SV viết>` | [AI] `b8c96ad` HW05 T1-4: sửa smoke – mẫu lockout 4xx bị tính lỗi (thêm ignore_status); [AI] `4bca95c` HW05 T1-5: sinh lại 5 .jmx sau review SV (check_plan 0 lỗi); [AI] `96eed11` HW05 T1-5: sửa smoke – Invalid duration 0 ở Lockout TG (duration trần 3600 s, check_plan kiểm); … (+3) |
| 16 | 25/11/2026 00:27 | `b8c96ad` | HW05 T1-4: sửa smoke – mẫu lockout 4xx bị tính lỗi (thêm ignore_status) | Skill bước 4: sửa smoke – mẫu lockout 4xx bị tính lỗi (ignore_status) · #19 | `.claude/skills/jmeter-perf-testing/references/schema.md`, `.claude/skills/jmeter-perf-testing/scripts/gen_jmx.py`, `HW05/design/04_smoke_log.md` … (+5) | `<SV chấm>` | `<SV viết>` | [AI] `e23abba` HW05 T1-4: smoke sạch (lượt 2), nhật ký smoke; [AI] `968200b` vá harness – delay_s cho TG theo loops; [AI] `70619a1` HW05 T1-5: my-orders – Substring → JSONPathAssertion (review SV); … (+10) |
| 17 | 25/11/2026 00:29 | `e23abba` | HW05 T1-4: smoke sạch (lượt 2), nhật ký smoke | Skill bước 4: smoke lượt 2 sạch, ghi nhật ký smoke · #19 | `HW05/design/04_smoke_log.md` | `<SV chấm>` | `<SV viết>` | [AI] `96eed11` HW05 T1-5: sửa smoke – Invalid duration 0 ở Lockout TG (duration trần 3600 s, check_plan kiểm); [AI] `18d92ef` HW05 T1-5: smoke sạch sau review SV (lượt 4, L1 ≈ 30,7 s); [AI] `7cd6b72` HW05 T1-5: thử âm my-orders JSONPath (orderId sai → Fail 12/12) |
| 18 | 25/11/2026 12:04 | `91051ae` | HW05: SV viết review_sv.md | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 19 | 25/11/2026 12:10 | `9feaab7` | HW05: đối chiếu dữ kiện review_sv | Đối chiếu dữ kiện trong review_sv.md của SV với code/plan (không thêm điểm mới) · #24 | `HW05/design/review_check.md` | `<SV chấm>` | `<SV viết>` | [AI] `f8dc7fa` HW05: đối chiếu lần 2 review_sv |
| 20 | 25/11/2026 12:16 | `5d1920f` | HW05: SV sửa review_sv theo review_check | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 21 | 25/11/2026 12:26 | `cc44e92` | HW05: SV sửa tiếp reviwe_sv | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 22 | 29/11/2026 16:44 | `90ccced` | HW05: SV sửa tiếp reviwe_sv | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 23 | 29/11/2026 16:46 | `f8dc7fa` | HW05: đối chiếu lần 2 review_sv | Đối chiếu lần 2 review_sv.md · #28 | `HW05/design/review_check.md` | `<SV chấm>` | `<SV viết>` | không có |
| 24 | 29/11/2026 16:50 | `80cff7a` | HW05: SV sửa tiếp review_sv theo đối chiếu | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 25 | 29/11/2026 16:54 | `5ae5a11` | HW05: SV sửa tiếp review_sv theo đối chiếu | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 26 | 29/11/2026 16:55 | `968200b` | vá harness – delay_s cho TG theo loops | Vá gen_jmx: delay_s cho Thread Group theo loops · #30 | `.claude/skills/jmeter-perf-testing/references/schema.md`, `.claude/skills/jmeter-perf-testing/scripts/gen_jmx.py` | `<SV chấm>` | `<SV viết>` | [AI] `70619a1` HW05 T1-5: my-orders – Substring → JSONPathAssertion (review SV); [AI] `96eed11` HW05 T1-5: sửa smoke – Invalid duration 0 ở Lockout TG (duration trần 3600 s, check_plan kiểm); [AI] `7493c15` vá harness – gen_jmx/check_plan: scenario bổ sung có 'type' (vd stress_ext), chặn trùng tên plan; … (+1) |
| 27 | 29/11/2026 16:55 | `70619a1` | HW05 T1-5: my-orders – Substring → JSONPathAssertion (review SV) | Bước 5 theo review SV: my-orders Substring → JSONPathAssertion · #30 | `.claude/skills/jmeter-perf-testing/references/schema.md`, `HW05/perf_plan.json` | `<SV chấm>` | `<SV viết>` | [AI] `209702c` HW05 T1-5: sửa theo review SV; [AI] `96eed11` HW05 T1-5: sửa smoke – Invalid duration 0 ở Lockout TG (duration trần 3600 s, check_plan kiểm); [AI] `ab0d377` HW05 T1-6: Soak 200 VU theo Stress chính thức; sinh lại Soak/Spike _20261130; … (+2) |
| 28 | 29/11/2026 16:56 | `209702c` | HW05 T1-5: sửa theo review SV | Bước 5: sửa perf_plan/script theo các điểm review SV · #30 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/run_scenario.ps1`, `HW05/design/01_workflow_design.md` … (+2) | `<SV chấm>` | `<SV viết>` | [AI] `76aeb15` vá harness – skill: bài học delay_s không có duration, thử âm assertion mảng JSON; [AI] `e5b0362` vá harness – jtl_stats: cửa sổ thời gian (--window-s), ghi chú statistic_window 20000 của HTML report; [AI] `048b596` vá harness – run_scenario: statistic_window=-1 khi sinh HTML report (percentile trên mọi mẫu); … (+16) |
| 29 | 29/11/2026 16:57 | `4bca95c` | HW05 T1-5: sinh lại 5 .jmx sau review SV (check_plan 0 lỗi) | Sinh lại 5 .jmx sau review SV (check_plan 0 lỗi) · #30 | `HW05/testplans/` | `<SV chấm>` | `<SV viết>` | [AI] `96eed11` HW05 T1-5: sửa smoke – Invalid duration 0 ở Lockout TG (duration trần 3600 s, check_plan kiểm); [AI] `53a55c5` HW05: test plan chính thức 20261129 |
| 30 | 29/11/2026 17:00 | `96eed11` | HW05 T1-5: sửa smoke – Invalid duration 0 ở Lockout TG (duration trần 3600 s, check_plan kiểm) | Sửa smoke – Invalid duration 0 ở Lockout TG, check_plan kiểm · #30 | `.claude/skills/jmeter-perf-testing/references/schema.md`, `.claude/skills/jmeter-perf-testing/scripts/check_plan.py`, `.claude/skills/jmeter-perf-testing/scripts/gen_jmx.py` … (+140) | `<SV chấm>` | `<SV viết>` | [AI] `18d92ef` HW05 T1-5: smoke sạch sau review SV (lượt 4, L1 ≈ 30,7 s); [AI] `7cd6b72` HW05 T1-5: thử âm my-orders JSONPath (orderId sai → Fail 12/12); [AI] `53a55c5` HW05: test plan chính thức 20261129; … (+4) |
| 31 | 29/11/2026 17:04 | `18d92ef` | HW05 T1-5: smoke sạch sau review SV (lượt 4, L1 ≈ 30,7 s) | Smoke lượt 4 sạch sau review SV · #30 | `HW05/design/04_smoke_log.md` | `<SV chấm>` | `<SV viết>` | [AI] `7cd6b72` HW05 T1-5: thử âm my-orders JSONPath (orderId sai → Fail 12/12) |
| 32 | 29/11/2026 17:04 | `7cd6b72` | HW05 T1-5: thử âm my-orders JSONPath (orderId sai → Fail 12/12) | Thử âm assertion my-orders (orderId sai → Fail 12/12) · #30 | `HW05/design/04_smoke_log.md` | `<SV chấm>` | `<SV viết>` | không có |
| 33 | 29/11/2026 17:05 | `76aeb15` | vá harness – skill: bài học delay_s không có duration, thử âm assertion mảng JSON | Ghi bài học vào SKILL.md: delay_s không có duration, thử âm assertion mảng JSON · #30 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/references/jmeter-practices.md` | `<SV chấm>` | `<SV viết>` | [AI] `e5b0362` vá harness – jtl_stats: cửa sổ thời gian (--window-s), ghi chú statistic_window 20000 của HTML report; [AI] `048b596` vá harness – run_scenario: statistic_window=-1 khi sinh HTML report (percentile trên mọi mẫu); [AI] `91a8b44` vá harness – gen_jmx: xếp JSON assertion cuối để jtl giữ failureMessage của Duration/Response Assertion; bài học SKILL.md; … (+11) |
| 34 | 29/11/2026 17:15 | `e297c55` | HW05: SV thêm vào Sửa theo reviwe | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 35 | 29/11/2026 23:09 | `53a55c5` | HW05: test plan chính thức 20261129 | Sinh test plan chính thức ngày 20261129 · #51 | `HW05/testplans/` | `<SV chấm>` | `<SV viết>` | [AI] `ab0d377` HW05 T1-6: Soak 200 VU theo Stress chính thức; sinh lại Soak/Spike _20261130 |
| 36 | 29/11/2026 23:10 | `969e982` | HW05: env/hardware.md bảng spec máy chạy | Viết bảng spec máy `env/hardware.md` (sau đó gỡ vì SV tự viết, §11 đề) · #51 | `HW05/env/hardware.md` | `<SV chấm>` | `<SV viết>` | [AI] `93d2135` HW05: gỡ env/hardware.md do AI sinh – SV tự viết bảng spec (§11); [AI] `8ce23f8` HW05: khung bảng env/hardware.md (ô trống, SV điền); [SV] `ca7ae63` HW05: SV điền bảng phần cứng |
| 37 | 29/11/2026 23:12 | `93d2135` | HW05: gỡ env/hardware.md do AI sinh – SV tự viết bảng spec (§11) | Gỡ `env/hardware.md` do AI sinh · #53 | `HW05/env/hardware.md` | `<SV chấm>` | `<SV viết>` | [AI] `8ce23f8` HW05: khung bảng env/hardware.md (ô trống, SV điền); [SV] `ca7ae63` HW05: SV điền bảng phần cứng |
| 38 | 29/11/2026 23:13 | `8ce23f8` | HW05: khung bảng env/hardware.md (ô trống, SV điền) | Khung bảng `env/hardware.md` ô trống cho SV điền · #54 | `HW05/env/hardware.md` | `<SV chấm>` | `<SV viết>` | [SV] `ca7ae63` HW05: SV điền bảng phần cứng |
| 39 | 29/11/2026 23:22 | `ca7ae63` | HW05: SV điền bảng phần cứng | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 40 | 29/11/2026 23:58 | `1c2ead2` | HW05 T1-6: chạy chính thức Load | SV chạy (H2) `run_scenario.ps1 -Official` (Load), CC commit kết quả | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 41 | 30/11/2026 00:20 | `e5b0362` | vá harness – jtl_stats: cửa sổ thời gian (--window-s), ghi chú statistic_window 20000 của HTML report | Vá jtl_stats: `--window-s`, ghi chú statistic_window 20000 · #61 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/jtl_stats.py` | `<SV chấm>` | `<SV viết>` | [AI] `048b596` vá harness – run_scenario: statistic_window=-1 khi sinh HTML report (percentile trên mọi mẫu); [AI] `91a8b44` vá harness – gen_jmx: xếp JSON assertion cuối để jtl giữ failureMessage của Duration/Response Assertion; bài học SKILL.md; [AI] `1ee4d6b` HW05: kết thúc session chạy chính thức – CLAUDE.md, report_plan, prompt log; … (+10) |
| 42 | 30/11/2026 00:24 | `b287ae3` | HW05 T1-6: chạy chính thức Stress | SV chạy (H2) `run_scenario.ps1 -Official` (Stress), CC commit kết quả | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 43 | 30/11/2026 00:25 | `048b596` | vá harness – run_scenario: statistic_window=-1 khi sinh HTML report (percentile trên mọi mẫu) | Vá run_scenario: `statistic_window=-1` khi sinh HTML report · #64 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/run_scenario.ps1` | `<SV chấm>` | `<SV viết>` | [AI] `c660723` vá harness – run_scenario: hiện console JMeter trực tiếp (đọc tail file, không pipe/Tee), console UTF-8; [AI] `91a8b44` vá harness – gen_jmx: xếp JSON assertion cuối để jtl giữ failureMessage của Duration/Response Assertion; bài học SKILL.md; [AI] `1ee4d6b` HW05: kết thúc session chạy chính thức – CLAUDE.md, report_plan, prompt log; … (+11) |
| 44 | 30/11/2026 00:25 | `beb1e70` | HW05 T1-6: html_full cho Load và Stress (sinh lại từ jtl gốc, statistic_window=-1; khớp stats_truth 0,00%) | Sinh `html_full/` cho Load/Stress từ jtl gốc (statistic_window=-1), so stats_truth · #64 | `HW05/runs/23120255_Load_20261129_20261129T234328/html_full.log`, `HW05/runs/23120255_Load_20261129_20261129T234328/html_full/content/css/dashboard.css`, `HW05/runs/23120255_Load_20261129_20261129T234328/html_full/content/css/jquery-ui.min.css` … (+253) | `<SV chấm>` | `<SV viết>` | không có |
| 45 | 30/11/2026 00:25 | `ab0d377` | HW05 T1-6: Soak 200 VU theo Stress chính thức; sinh lại Soak/Spike _20261130 | Chỉnh Soak 200 VU theo Stress chính thức; sinh lại plan Soak/Spike `_20261130` · #64 | `HW05/perf_plan.json`, `HW05/report_plan.md`, `HW05/testplans/23120255_Soak_20261130.jmx` … (+1) | `<SV chấm>` | `<SV viết>` | [AI] `bfc43cf` HW05 T1-7: plan Stress mở rộng 250→500 VU; [AI] `1ee4d6b` HW05: kết thúc session chạy chính thức – CLAUDE.md, report_plan, prompt log; [AI] `51609d5` HW05: điền dữ kiện §1–§4 report (AI điền/chép); … (+3) |
| 46 | 30/11/2026 00:44 | `c660723` | vá harness – run_scenario: hiện console JMeter trực tiếp (đọc tail file, không pipe/Tee), console UTF-8 | Vá run_scenario: console JMeter trực tiếp, UTF-8 · #67 | `.claude/skills/jmeter-perf-testing/scripts/run_scenario.ps1` | `<SV chấm>` | `<SV viết>` | [AI] `f946e1b` HW05 skill: run_scenario tính sha256 bằng .NET, không phụ thuộc PSModulePath/shell gọi (E16) |
| 47 | 30/11/2026 01:14 | `c32a12e` | HW05 T1-6: chạy chính thức Soak | SV chạy (H2) `run_scenario.ps1 -Official` (Soak), CC commit kết quả | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 48 | 30/11/2026 01:38 | `39ba054` | HW05 T1-6: chạy chính thức Spike | SV chạy (H2) `run_scenario.ps1 -Official` (Spike), CC commit kết quả | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 49 | 30/11/2026 01:45 | `7493c15` | vá harness – gen_jmx/check_plan: scenario bổ sung có 'type' (vd stress_ext), chặn trùng tên plan | Vá gen_jmx/check_plan: scenario bổ sung có `type`, chặn trùng tên plan · #78 | `.claude/skills/jmeter-perf-testing/references/schema.md`, `.claude/skills/jmeter-perf-testing/scripts/check_plan.py`, `.claude/skills/jmeter-perf-testing/scripts/gen_jmx.py` | `<SV chấm>` | `<SV viết>` | [AI] `91a8b44` vá harness – gen_jmx: xếp JSON assertion cuối để jtl giữ failureMessage của Duration/Response Assertion; bài học SKILL.md; [AI] `3e8f01a` HW05 skill: check_plan thêm --no-jmx và --scenarios cho bước 1 và phạm vi rút gọn (E4, E6); [AI] `0b5d094` HW05 skill: --no-jmx bỏ qua khoá chưa có ở bước 1 (F1) |
| 50 | 30/11/2026 01:45 | `bfc43cf` | HW05 T1-7: plan Stress mở rộng 250→500 VU | Sinh plan Stress mở rộng 250→500 VU (`stress_ext`) · #78 | `HW05/testplans/23120255_Stress_20261130.jmx` | `<SV chấm>` | `<SV viết>` | không có |
| 51 | 30/11/2026 02:11 | `68ed481` | HW05 T1-7: chạy chính thức Stress mở rộng | SV chạy (H2) `run_scenario.ps1 -Official` (Stress mở rộng), CC commit kết quả | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 52 | 30/11/2026 02:20 | `91a8b44` | vá harness – gen_jmx: xếp JSON assertion cuối để jtl giữ failureMessage của Duration/Response Assertion; bài học SKILL.md | Vá gen_jmx: xếp JSON assertion cuối để jtl giữ failureMessage; bài học SKILL.md · #83 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/gen_jmx.py` | `<SV chấm>` | `<SV viết>` | [AI] `1ee4d6b` HW05: kết thúc session chạy chính thức – CLAUDE.md, report_plan, prompt log; [AI] `3e8f01a` HW05 skill: check_plan thêm --no-jmx và --scenarios cho bước 1 và phạm vi rút gọn (E4, E6); [AI] `21bbc65` HW05 skill: jtl_stats --monitor tóm tắt tài nguyên theo role, render_md --table lấy bảng stats (E12, E14); … (+8) |
| 53 | 30/11/2026 02:25 | `4d83729` | HW05: prompt log sau các lượt chạy chính thức | Trích lại prompt log sau các lượt chạy chính thức · #86 | `HW05/appendix/A_prompt_log.md` | `<SV chấm>` | `<SV viết>` | không có |
| 54 | 30/11/2026 02:35 | `ae48a97` | HW05: ảnh report view (GUI Browse jtl) | ảnh report view SV chụp (GUI Browse jtl) | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 55 | 30/11/2026 02:43 | `90272c9` | HW05 report: Task 1 – dữ kiện từ repo (plan, tham số, stats_truth, cửa sổ, RAM/CPU, reset lockout); nhận định để SV viết | Điền dữ kiện Task 1 vào report (plan, tham số, stats_truth, cửa sổ, CPU/RAM, reset lockout); nhận định để SV viết · #91 | `HW05/23120255_HW05_Report.md` | `<SV chấm>` | `<SV viết>` | [AI] `0771dc8` HW05: chép nguyên văn Task 2, Task 3 của SV vào report (AI chép); [SV] `c5c2d00` HW05: SV viết phần §1–§3 Report; [SV] `ac122ec` HW05: Bổ sung các evidence cho task 1; … (+16) |
| 56 | 30/11/2026 02:53 | `1ee4d6b` | HW05: kết thúc session chạy chính thức – CLAUDE.md, report_plan, prompt log | Kết thúc session chạy chính thức: cập nhật CLAUDE.md, report_plan, prompt log · #95 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `HW05/CLAUDE.md`, `HW05/report_plan.md` | `<SV chấm>` | `<SV viết>` | [AI] `51609d5` HW05: điền dữ kiện §1–§4 report (AI điền/chép); [AI] `789b959` HW05: bổ sung nguồn phát hiện §3.11, sửa trích dẫn §2.1, ghi quyết định workflow; [AI] `3e8f01a` HW05 skill: check_plan thêm --no-jmx và --scenarios cho bước 1 và phạm vi rút gọn (E4, E6); … (+13) |
| 57 | 30/11/2026 10:49 | `5c55523` | HW05 T2-7: AI phân tích kết quả (bản AI) | Skill bước 7: AI phân tích jtl, đề xuất ngưỡng (đối chiếu stats_truth) · #100 | `HW05/appendix/ai-outputs/step7/07_ai_analysis.md` | `<SV chấm>` | `<SV viết>` | [AI] `d365afb` HW05 T2-8: AI đề xuất tối ưu (bản AI) |
| 58 | 30/11/2026 10:50 | `d365afb` | HW05 T2-8: AI đề xuất tối ưu (bản AI) | Skill bước 8: AI đề xuất tối ưu, file:dòng · #100 | `HW05/appendix/ai-outputs/step8/08_ai_optimizations.md` | `<SV chấm>` | `<SV viết>` | không có |
| 59 | 30/11/2026 11:35 | `1e7cba7` | HW05: AI dựng format task2_review_sv.md | claude.ai (phiên thảo luận) dựng khung bảng `task2_review_sv.md` (ô trống cho SV); em commit · #102 | `HW05/analysis/task2_review_sv.md` | `<SV chấm>` | `<SV viết>` | [SV] `8709b47` HW05: SV viết task2_review_sv.md; [SV] `b75965c` HW05: SV sửa task2_review_sv.md theo review của AI; [SV] `4d8c2d0` HW05: SV sửa tiếp task2_review_sv.md theo review của AI; … (+2) |
| 60 | 30/11/2026 11:35 | `8709b47` | HW05: SV viết task2_review_sv.md | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 61 | 30/11/2026 11:49 | `b75965c` | HW05: SV sửa task2_review_sv.md theo review của AI | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 62 | 30/11/2026 11:57 | `4d8c2d0` | HW05: SV sửa tiếp task2_review_sv.md theo review của AI | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 63 | 30/11/2026 12:02 | `5ef2c0f` | HW05: SV lại sửa tiếp task2_review_sv.md theo review của AI | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 64 | 30/11/2026 12:08 | `22a5a7b` | HW05: SV lại tiếp tục sửa task2_review_sv.md theo review của AI | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 65 | 30/11/2026 13:02 | `7118988` | HW05: AI dựng format task3_cpt_sv.md | claude.ai (phiên thảo luận) dựng khung bảng `task3_cpt_sv.md` (ô trống cho SV); em commit · #108 | `HW05/analysis/task3_cpt_sv.md` | `<SV chấm>` | `<SV viết>` | [SV] `61bc777` HW05: SV viết task3_cpt_sv.md; [SV] `80680a0` HW05: SV update task3_cpt_sv.md; [SV] `191df78` HW05: SV sửa task3_cpt_sv.md theo dữ kiện của AI; … (+2) |
| 66 | 30/11/2026 13:19 | `61bc777` | HW05: SV viết task3_cpt_sv.md | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 67 | 30/11/2026 13:23 | `80680a0` | HW05: SV update task3_cpt_sv.md | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 68 | 30/11/2026 13:30 | `191df78` | HW05: SV sửa task3_cpt_sv.md theo dữ kiện của AI | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 69 | 30/11/2026 13:43 | `04d42c3` | HW05: SV sửa tiếp task3_cpt_sv.md theo dữ kiện của AI | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 70 | 30/11/2026 13:46 | `5b3fd36` | HW05 T3: CC vẽ Mermaid theo bảng 2.1 của SV | Vẽ lưu đồ Mermaid theo bảng 2.1 SV viết · #112 | `HW05/analysis/task3_cpt_sv.md` | `<SV chấm>` | `<SV viết>` | không có |
| 71 | 30/11/2026 13:54 | `0771dc8` | HW05: chép nguyên văn Task 2, Task 3 của SV vào report (AI chép) | Chép nguyên văn Task 2, Task 3 của SV vào report §5, §6 (AI chép) · #115 | `HW05/23120255_HW05_Report.md` | `<SV chấm>` | `<SV viết>` | [SV] `c5c2d00` HW05: SV viết phần §1–§3 Report; [SV] `ac122ec` HW05: Bổ sung các evidence cho task 1; [AI] `51609d5` HW05: điền dữ kiện §1–§4 report (AI điền/chép); … (+15) |
| 72 | 30/11/2026 13:57 | `c5c2d00` | HW05: SV viết phần §1–§3 Report | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 73 | 30/11/2026 14:13 | `ac122ec` | HW05: Bổ sung các evidence cho task 1 | ảnh JMeter + Task Manager SV lấy từ video | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 74 | 30/11/2026 14:19 | `51609d5` | HW05: điền dữ kiện §1–§4 report (AI điền/chép) | Điền dữ kiện / chép phần SV vào §1–§4 report (AI điền/chép) · #120 | `HW05/23120255_HW05_Report.md`, `HW05/report_plan.md` | `<SV chấm>` | `<SV viết>` | [AI] `789b959` HW05: bổ sung nguồn phát hiện §3.11, sửa trích dẫn §2.1, ghi quyết định workflow; [SV] `f1dfb80` HW05: SV viết 3.11; [AI] `db1fa86` HW05: điền link 5 clip vào report; … (+13) |
| 75 | 30/11/2026 14:24 | `789b959` | HW05: bổ sung nguồn phát hiện §3.11, sửa trích dẫn §2.1, ghi quyết định workflow | Bổ sung cột nguồn phát hiện §3.11, sửa trích dẫn §2.1, ghi quyết định workflow (GR) · #122 | `HW05/23120255_HW05_Report.md`, `HW05/CLAUDE.md` | `<SV chấm>` | `<SV viết>` | [SV] `f1dfb80` HW05: SV viết 3.11; [AI] `db1fa86` HW05: điền link 5 clip vào report; [AI] `686d466` HW05: điền thời lượng clip §3.12 (SV cung cấp); … (+12) |
| 76 | 30/11/2026 14:28 | `f1dfb80` | HW05: SV viết 3.11 | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 77 | 30/11/2026 14:49 | `a9b4fc0` | W05: AI dựng khung BUG-104, BUG-105 | claude.ai (phiên thảo luận) dựng khung BUG-104, BUG-105 (chỉ dữ kiện, ô mô tả trống); em commit · #126 | `HW05/bugs/` | `<SV chấm>` | `<SV viết>` | [SV] `8d37707` HW05: SV viết BUG; [SV] `20169f1` HW05: SV sửa BUG theo nhận định AI; [SV] `c0e94fb` HW05: SV sửa BUG-104 theo nhận định AI; … (+2) |
| 78 | 30/11/2026 14:51 | `8d37707` | HW05: SV viết BUG | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 79 | 30/11/2026 14:56 | `20169f1` | HW05: SV sửa BUG theo nhận định AI | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 80 | 30/11/2026 15:00 | `c0e94fb` | HW05: SV sửa BUG-104 theo nhận định AI | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 81 | 30/11/2026 16:31 | `db1fa86` | HW05: điền link 5 clip vào report | Điền link 5 clip YouTube vào report · #133 | `HW05/23120255_HW05_Report.md` | `<SV chấm>` | `<SV viết>` | [AI] `686d466` HW05: điền thời lượng clip §3.12 (SV cung cấp); [AI] `1e9181f` HW05: tạo issue BUG-104, BUG-105 từ file SV viết; điền §4 (AI chép); [AI] `bd2ad89` HW05: thêm ảnh trang GitHub Issues §4; … (+9) |
| 82 | 30/11/2026 16:35 | `60ea56a` | HW05: SV cập nhật BUG | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 83 | 30/11/2026 16:36 | `686d466` | HW05: điền thời lượng clip §3.12 (SV cung cấp) | Điền thời lượng clip §3.12 (SV cung cấp) · #135 | `HW05/23120255_HW05_Report.md` | `<SV chấm>` | `<SV viết>` | [AI] `1e9181f` HW05: tạo issue BUG-104, BUG-105 từ file SV viết; điền §4 (AI chép); [AI] `bd2ad89` HW05: thêm ảnh trang GitHub Issues §4; [AI] `0f56450` HW05: điền §7 Agent Skill + link video skill; … (+8) |
| 84 | 30/11/2026 16:37 | `1e9181f` | HW05: tạo issue BUG-104, BUG-105 từ file SV viết; điền §4 (AI chép) | Tạo issue #317, #318 bằng `gh issue create --body-file` từ file SV viết; điền §4 (AI chép) · #135 | issue #317, #318 trên `tkob-team/eshop-sut` | `<SV chấm>` | `<SV viết>` | [AI] `bd2ad89` HW05: thêm ảnh trang GitHub Issues §4; [AI] `0f56450` HW05: điền §7 Agent Skill + link video skill; [AI] `fcaeebf` HW05: AI nháp §8 Kết luận (SV duyệt); … (+7) |
| 85 | 30/11/2026 16:41 | `bd2ad89` | HW05: thêm ảnh trang GitHub Issues §4 | Chèn ảnh trang GitHub Issues vào §4 · #138 | `HW05/bugs/github_issues_page.png` | `<SV chấm>` | `<SV viết>` | [AI] `0f56450` HW05: điền §7 Agent Skill + link video skill; [AI] `fcaeebf` HW05: AI nháp §8 Kết luận (SV duyệt); [SV] `3ebd8b9` HW08: SV thêm nhận định vào kết luận Report; … (+6) |
| 86 | 30/11/2026 16:55 | `1ac5eb3` | HW05: lưu kết quả chạy thử E2E skill lần 1 | Chạy thử E2E skill lần 1, ghi điểm vướng · #142 | `HW05/notes/skill_e2e_issues.md` | `<SV chấm>` | `<SV viết>` | [AI] `0f36af1` HW05: thêm trạng thái vá skill vào skill_e2e_issues, ghi chú hồi quy gen_jmx |
| 87 | 30/11/2026 16:56 | `3e8f01a` | HW05 skill: check_plan thêm --no-jmx và --scenarios cho bước 1 và phạm vi rút gọn (E4, E6) | Vá skill E4, E6: check_plan `--no-jmx`, `--scenarios` · #142 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/check_plan.py` | `<SV chấm>` | `<SV viết>` | [AI] `21bbc65` HW05 skill: jtl_stats --monitor tóm tắt tài nguyên theo role, render_md --table lấy bảng stats (E12, E14); [AI] `d00ede6` HW05 skill: quy định đường dẫn smoke_log/report, freeze CSV, RT giả định ở bước 2, thử âm chép data + StopBackend, marker bước 9 (E5, E7, E8, E9, E10, E13); [AI] `0936dc9` HW05 skill: chế độ demo có kiểu E2E 0→9, không commit, nhóm endpoint ghi bằng tên, kiểm git status so trước/sau (E1, E2, E3, E15); … (+6) |
| 88 | 30/11/2026 16:57 | `21bbc65` | HW05 skill: jtl_stats --monitor tóm tắt tài nguyên theo role, render_md --table lấy bảng stats (E12, E14) | Vá skill E12, E14: jtl_stats `--monitor`, render_md `--table` · #142 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/jtl_stats.py`, `.claude/skills/jmeter-perf-testing/scripts/render_md.py` | `<SV chấm>` | `<SV viết>` | [AI] `d00ede6` HW05 skill: quy định đường dẫn smoke_log/report, freeze CSV, RT giả định ở bước 2, thử âm chép data + StopBackend, marker bước 9 (E5, E7, E8, E9, E10, E13); [AI] `0936dc9` HW05 skill: chế độ demo có kiểu E2E 0→9, không commit, nhóm endpoint ghi bằng tên, kiểm git status so trước/sau (E1, E2, E3, E15); [AI] `aa0cb02` HW05 skill: render_md bỏ BOM của source, hạ cấp tiêu đề khi chèn, thêm --keep-headings (E17); … (+5) |
| 89 | 30/11/2026 16:57 | `d00ede6` | HW05 skill: quy định đường dẫn smoke_log/report, freeze CSV, RT giả định ở bước 2, thử âm chép data + StopBackend, marker bước 9 (E5, E7, E8, E9, E10, E13) | Vá skill E5, E7–E10, E13: đường dẫn smoke_log/report, freeze CSV, thử âm, marker bước 9 · #142 | `.claude/skills/jmeter-perf-testing/SKILL.md` | `<SV chấm>` | `<SV viết>` | [AI] `0936dc9` HW05 skill: chế độ demo có kiểu E2E 0→9, không commit, nhóm endpoint ghi bằng tên, kiểm git status so trước/sau (E1, E2, E3, E15); [AI] `aa0cb02` HW05 skill: render_md bỏ BOM của source, hạ cấp tiêu đề khi chèn, thêm --keep-headings (E17); [AI] `4472f98` HW05 skill: SKILL.md ghi đủ --out cho freeze, tên report demo, giữ thư mục demo khi lệnh yêu cầu (N1, N2, N3); … (+4) |
| 90 | 30/11/2026 16:58 | `0936dc9` | HW05 skill: chế độ demo có kiểu E2E 0→9, không commit, nhóm endpoint ghi bằng tên, kiểm git status so trước/sau (E1, E2, E3, E15) | Vá skill E1–E3, E15: chế độ demo E2E 0→9, kiểm git status · #142 | `.claude/skills/jmeter-perf-testing/SKILL.md` | `<SV chấm>` | `<SV viết>` | [AI] `aa0cb02` HW05 skill: render_md bỏ BOM của source, hạ cấp tiêu đề khi chèn, thêm --keep-headings (E17); [AI] `4472f98` HW05 skill: SKILL.md ghi đủ --out cho freeze, tên report demo, giữ thư mục demo khi lệnh yêu cầu (N1, N2, N3); [AI] `0b5d094` HW05 skill: --no-jmx bỏ qua khoá chưa có ở bước 1 (F1); … (+3) |
| 91 | 30/11/2026 17:01 | `0f36af1` | HW05: thêm trạng thái vá skill vào skill_e2e_issues, ghi chú hồi quy gen_jmx | Ghi trạng thái vá vào skill_e2e_issues, ghi chú hồi quy gen_jmx · #144 | `HW05/notes/skill_e2e_issues.md` | `<SV chấm>` | `<SV viết>` | không có |
| 92 | 30/11/2026 17:11 | `a0c3134` | HW05: lưu kết quả chạy thử E2E skill lần 2 | Chạy thử E2E skill lần 2, ghi điểm vướng · #147 | `HW05/notes/skill_e2e_issues_2.md` | `<SV chấm>` | `<SV viết>` | [AI] `96fdf57` HW05: cập nhật trạng thái vá E16, E17, N1–N5 trong skill_e2e_issues_2 |
| 93 | 30/11/2026 17:12 | `f946e1b` | HW05 skill: run_scenario tính sha256 bằng .NET, không phụ thuộc PSModulePath/shell gọi (E16) | Vá skill E16: sha256 bằng .NET · #147 | `.claude/skills/jmeter-perf-testing/scripts/run_scenario.ps1` | `<SV chấm>` | `<SV viết>` | không có |
| 94 | 30/11/2026 17:13 | `aa0cb02` | HW05 skill: render_md bỏ BOM của source, hạ cấp tiêu đề khi chèn, thêm --keep-headings (E17) | Vá skill E17: render_md bỏ BOM, hạ cấp tiêu đề, `--keep-headings` · #147 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/render_md.py` | `<SV chấm>` | `<SV viết>` | [AI] `4472f98` HW05 skill: SKILL.md ghi đủ --out cho freeze, tên report demo, giữ thư mục demo khi lệnh yêu cầu (N1, N2, N3); [AI] `0b5d094` HW05 skill: --no-jmx bỏ qua khoá chưa có ở bước 1 (F1); [AI] `9705d37` HW05 skill: kiểm file:dòng trước khi đóng băng (F2); … (+2) |
| 95 | 30/11/2026 17:14 | `4472f98` | HW05 skill: SKILL.md ghi đủ --out cho freeze, tên report demo, giữ thư mục demo khi lệnh yêu cầu (N1, N2, N3) | Vá skill N1–N3: SKILL.md ghi đủ `--out`, tên report demo, giữ thư mục demo · #147 | `.claude/skills/jmeter-perf-testing/SKILL.md` | `<SV chấm>` | `<SV viết>` | [AI] `0b5d094` HW05 skill: --no-jmx bỏ qua khoá chưa có ở bước 1 (F1); [AI] `9705d37` HW05 skill: kiểm file:dòng trước khi đóng băng (F2); [AI] `acdfd8a` HW05 skill: ghi chú chu kỳ monitor ~1,26 s và mã hoá console Git Bash (F3, F4); … (+1) |
| 96 | 30/11/2026 17:14 | `96fdf57` | HW05: cập nhật trạng thái vá E16, E17, N1–N5 trong skill_e2e_issues_2 | Ghi trạng thái vá E16, E17, N1–N5 · #147 | `HW05/notes/skill_e2e_issues_2.md` | `<SV chấm>` | `<SV viết>` | không có |
| 97 | 30/11/2026 17:52 | `d786e17` | HW05: lưu kết quả E2E lần 3 (lượt quay video) | Chạy E2E skill lần 3 (lượt quay video skill), ghi điểm vướng · #154 | `HW05/notes/skill_e2e_issues_3.md` | `<SV chấm>` | `<SV viết>` | [AI] `69aeecb` HW05: cập nhật trạng thái vá F1–F4 và hồi quy trong skill_e2e_issues_3 |
| 98 | 30/11/2026 17:52 | `0b5d094` | HW05 skill: --no-jmx bỏ qua khoá chưa có ở bước 1 (F1) | Vá skill F1: `--no-jmx` bỏ qua khoá chưa có ở bước 1 · #154 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/check_plan.py` | `<SV chấm>` | `<SV viết>` | [AI] `9705d37` HW05 skill: kiểm file:dòng trước khi đóng băng (F2); [AI] `acdfd8a` HW05 skill: ghi chú chu kỳ monitor ~1,26 s và mã hoá console Git Bash (F3, F4); [AI] `1252fa9` HW05 skill: check_refs tách LỆCH / CẦN XEM, freeze thêm --refs-reviewed (F2, sau hồi quy 07/08) |
| 99 | 30/11/2026 17:54 | `9705d37` | HW05 skill: kiểm file:dòng trước khi đóng băng (F2) | Vá skill F2: kiểm file:dòng trước khi đóng băng · #154 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/check_refs.py`, `.claude/skills/jmeter-perf-testing/scripts/freeze.py` | `<SV chấm>` | `<SV viết>` | [AI] `acdfd8a` HW05 skill: ghi chú chu kỳ monitor ~1,26 s và mã hoá console Git Bash (F3, F4); [AI] `1252fa9` HW05 skill: check_refs tách LỆCH / CẦN XEM, freeze thêm --refs-reviewed (F2, sau hồi quy 07/08) |
| 100 | 30/11/2026 17:54 | `acdfd8a` | HW05 skill: ghi chú chu kỳ monitor ~1,26 s và mã hoá console Git Bash (F3, F4) | Vá skill F3, F4: ghi chú chu kỳ monitor, mã hoá console Git Bash · #154 | `.claude/skills/jmeter-perf-testing/SKILL.md` | `<SV chấm>` | `<SV viết>` | [AI] `1252fa9` HW05 skill: check_refs tách LỆCH / CẦN XEM, freeze thêm --refs-reviewed (F2, sau hồi quy 07/08) |
| 101 | 30/11/2026 17:57 | `1252fa9` | HW05 skill: check_refs tách LỆCH / CẦN XEM, freeze thêm --refs-reviewed (F2, sau hồi quy 07/08) | check_refs tách LỆCH / CẦN XEM, freeze `--refs-reviewed` (ngoài lệnh, F2 sau hồi quy) · #154 | `.claude/skills/jmeter-perf-testing/SKILL.md`, `.claude/skills/jmeter-perf-testing/scripts/check_refs.py`, `.claude/skills/jmeter-perf-testing/scripts/freeze.py` | `<SV chấm>` | `<SV viết>` | không có |
| 102 | 30/11/2026 17:57 | `69aeecb` | HW05: cập nhật trạng thái vá F1–F4 và hồi quy trong skill_e2e_issues_3 | Ghi trạng thái vá F1–F4 và hồi quy · #154 | `HW05/notes/skill_e2e_issues_3.md` | `<SV chấm>` | `<SV viết>` | không có |
| 103 | 30/11/2026 18:00 | `0f56450` | HW05: điền §7 Agent Skill + link video skill | Điền §7 Agent Skill (📝 AI nháp quy trình, giới hạn) + link video skill · #156 | `HW05/23120255_HW05_Report.md`, `HW05/report_plan.md` | `<SV chấm>` | `<SV viết>` | [AI] `fcaeebf` HW05: AI nháp §8 Kết luận (SV duyệt); [SV] `3ebd8b9` HW08: SV thêm nhận định vào kết luận Report; [SV] `b2fe569` HW05: SV sửa 2 điểm trong kết luận; … (+6) |
| 104 | 30/11/2026 18:13 | `5dc9870` | HW05: chốt trạng thái cuối session (CLAUDE.md) | Chốt trạng thái cuối session (CLAUDE.md §5c) · #165 | `HW05/CLAUDE.md` | `<SV chấm>` | `<SV viết>` | không có |
| 105 | 30/11/2026 18:21 | `fcaeebf` | HW05: AI nháp §8 Kết luận (SV duyệt) | 📝 AI nháp §8 Kết luận từ §3–§7 + stats_truth (SV duyệt) · #170 | `HW05/23120255_HW05_Report.md`, `HW05/report_plan.md` | `<SV chấm>` | `<SV viết>` | [SV] `3ebd8b9` HW08: SV thêm nhận định vào kết luận Report; [SV] `b2fe569` HW05: SV sửa 2 điểm trong kết luận; [SV] `5d5c988` HW05: Sửa 3.9; … (+5) |
| 106 | 30/11/2026 18:26 | `3ebd8b9` | HW08: SV thêm nhận định vào kết luận Report | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 107 | 30/11/2026 18:29 | `b2fe569` | HW05: SV sửa 2 điểm trong kết luận | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 108 | 30/11/2026 18:33 | `5d5c988` | HW05: Sửa 3.9 | SV sửa §3.9 | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 109 | 30/11/2026 18:43 | `5d45bd9` | HW05: SV viết AI Critique | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 110 | 30/11/2026 18:49 | `5610942` | HW05: SV sửa AI Critique theo đề xuất AI | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 111 | 30/11/2026 19:02 | `cc78d0f` | HW05: tools/forms_hw05.py – sinh khung AI-02/03/05 và §10–§11 (chỉ ghi giữa marker, dừng nếu đã ký) | Viết script sinh khung AI-02/03/05 và §10–§11 (chỉ ghi giữa marker, dừng nếu đã ký) · #178 | `tools/forms_hw05.py` | `<SV chấm>` | `<SV viết>` | [AI] `3f993af` HW05: forms_hw05.py – điền #n theo prompt log (đối chiếu log), §3.1, §5.1, số lượt; R1 ghi chú H2; commit khung claude.ai map lượt claude.ai |
| 112 | 30/11/2026 19:02 | `6172dc2` | HW05: AI-02 Audit – khung 1 hàng/commit, bản đóng băng, khai Audit (verdict/lý do chờ SV, #n chờ chốt log) | Sinh khung AI-02: 1 hàng/commit, bản đóng băng, khai Audit (verdict/lý do để SV) · #178 | `HW05/ai-forms/AI-02_Audit_Report_23120255.md` | `<SV chấm>` | `<SV viết>` | [AI] `9f17435` HW05: AI-02 – điền #n (84 commit AI + X1–X4), số lượt 179, R1 |
| 113 | 30/11/2026 19:02 | `d46422f` | HW05: AI-03 Disclosure – khung (số lượt/#n chờ chốt log) | Sinh khung AI-03 (số lượt/#n chờ chốt log) · #178 | `HW05/ai-forms/AI-03_Disclosure_Form_23120255.md` | `<SV chấm>` | `<SV viết>` | [AI] `91a4085` HW05: AI-03 – số lượt theo model/nguồn, #n lượt chính |
| 114 | 30/11/2026 19:02 | `57292e3` | HW05: AI-05 Privacy – tick mục có bằng chứng, mục cam kết để SV | Sinh AI-05: tick mục có bằng chứng, mục cam kết để SV · #178 | `HW05/ai-forms/AI-05_Privacy_Checklist_23120255.md` | `<SV chấm>` | `<SV viết>` | [AI] `1e609f9` HW05: AI-05 – số lượt prompt log |
| 115 | 30/11/2026 19:02 | `b2fa39a` | HW05: report §10 tóm tắt Audit, §11 Mandatory Disclosure (từ report_plan mục h) | Điền report §10 (tóm tắt Audit theo nhóm) và §11 (chép report_plan mục h) · #178 | `HW05/23120255_HW05_Report.md` | `<SV chấm>` | `<SV viết>` | [AI] `89268d7` HW05: chép Agent Skill jmeter-perf-testing (snapshot @1252fa9) vào HW05/skills + VideoLinks; §7, README ghi đường dẫn; [AI] `5e51d2b` HW05: report §3.1 bảng bước + #n, §5.1 #n, §10 dải # và số lượt, §11 theo report_plan h mới |
| 116 | 30/11/2026 19:02 | `d5b36ed` | HW05: README – tự chấm (chờ SV), test summary, cấu trúc thư mục, cách chạy lại | Viết README: tự chấm (ô SV), test summary, cấu trúc thư mục, cách chạy lại · #178 | `HW05/README.md` | `<SV chấm>` | `<SV viết>` | [AI] `89268d7` HW05: chép Agent Skill jmeter-perf-testing (snapshot @1252fa9) vào HW05/skills + VideoLinks; §7, README ghi đường dẫn |
| 117 | 30/11/2026 19:09 | `89268d7` | HW05: chép Agent Skill jmeter-perf-testing (snapshot @1252fa9) vào HW05/skills + VideoLinks; §7, README ghi đường dẫn | Chép snapshot skill @1252fa9 vào HW05/skills + VideoLinks; ghi đường dẫn ở §7, README · #179 | `HW05/skills/` | `<SV chấm>` | `<SV viết>` | [AI] `5e51d2b` HW05: report §3.1 bảng bước + #n, §5.1 #n, §10 dải # và số lượt, §11 theo report_plan h mới |
| 118 | 30/11/2026 19:11 | `f9c495e` | HW05: prompt log trích lại với transcript claude.ai p1 + p2 (179 lượt) | Trích lại prompt log với transcript claude.ai p1 + p2 từ bản xuất dữ liệu · #179 | `HW05/appendix/A_prompt_log.md` | `<SV chấm>` | `<SV viết>` | không có |
| 119 | 30/11/2026 19:11 | `6c3bced` | HW05: report_plan mục h – thay dòng 'Dự kiến' bằng artifact AI theo git (R2) | Sửa report_plan mục h: thay dòng 'Dự kiến' bằng artifact AI theo git (R2) · #179 | `HW05/report_plan.md` | `<SV chấm>` | `<SV viết>` | không có |
| 120 | 30/11/2026 19:17 | `3f993af` | HW05: forms_hw05.py – điền #n theo prompt log (đối chiếu log), §3.1, §5.1, số lượt; R1 ghi chú H2; commit khung claude.ai map lượt claude.ai | Script forms: điền #n theo prompt log (đối chiếu log), bảng §3.1, #n §5.1, số lượt; R1 · #179 | `tools/forms_hw05.py` | `<SV chấm>` | `<SV viết>` | không có |
| 121 | 30/11/2026 19:17 | `9f17435` | HW05: AI-02 – điền #n (84 commit AI + X1–X4), số lượt 179, R1 | Sinh lại AI-02 có #n, số lượt, R1 · #179 | `HW05/ai-forms/AI-02_Audit_Report_23120255.md` | `<SV chấm>` | `<SV viết>` | không có |
| 122 | 30/11/2026 19:17 | `91a4085` | HW05: AI-03 – số lượt theo model/nguồn, #n lượt chính | Sinh lại AI-03 có số lượt theo model/nguồn, #n lượt chính · #179 | `HW05/ai-forms/AI-03_Disclosure_Form_23120255.md` | `<SV chấm>` | `<SV viết>` | không có |
| 123 | 30/11/2026 19:17 | `1e609f9` | HW05: AI-05 – số lượt prompt log | Sinh lại AI-05 có số lượt · #179 | `HW05/ai-forms/AI-05_Privacy_Checklist_23120255.md` | `<SV chấm>` | `<SV viết>` | không có |
| 124 | 30/11/2026 19:17 | `5e51d2b` | HW05: report §3.1 bảng bước + #n, §5.1 #n, §10 dải # và số lượt, §11 theo report_plan h mới | Điền report §3.1 (bảng bước + #n), §5.1 #n, §10 dải #, §11 theo report_plan h mới · #179 | `HW05/23120255_HW05_Report.md` | `<SV chấm>` | `<SV viết>` | không có |
| 125 | 30/11/2026 19:28 | `bebd1ea` | HW05: SV viết prompt_log_notes | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 126 | 30/11/2026 19:30 | `37068ed` | HW05: SV sửa prompt_log_notes.toml | — | — | — (SV làm, không thuộc phạm vi audit AI) | — | — |
| 127 | 30/11/2026 19:32 | `a5574ee` | HW05: sửa khoá notes #99 (10:42#1 → 10:42, cú pháp; theo quyết định SV) | Sửa cú pháp khoá notes #99 (10:42#1 → 10:42) theo quyết định SV, không đổi chữ SV · #180 (lượt đang chạy lúc trích log, hook ghi vào log sau) | `HW05/appendix/prompt_log_notes.toml` | `<SV chấm>` | `<SV viết>` | không có |
| 128 | 30/11/2026 19:32 | `ca851a0` | HW05: trích lại prompt log theo notes SV | Trích lại prompt log theo notes SV (0 khoá không khớp) · #180 (lượt đang chạy lúc trích log, hook ghi vào log sau) | `HW05/appendix/A_prompt_log.md` | `<SV chấm>` | `<SV viết>` | không có |
<!-- FORMS:audit:END -->

### 3.2 Tỉ lệ verdict

<!-- FORMS:ratio:BEGIN -->
| Verdict | Số artifact (commit AI) |
|---|---|
| VALID | 0 (–) |
| INVALID | 0 (–) |
| INCOMPLETE | 0 (–) |
| Tổng có verdict | 0 |
| Chờ SV chấm | 91 |

Tổng commit AI: 91. Không tính: 37 commit SV làm ("— (SV làm…)"). Tỉ lệ đếm lại bằng `python tools/forms_hw05.py` sau khi em điền cột Verdict.
<!-- FORMS:ratio:END -->

### 3.3 Bản đóng băng (`appendix/ai-outputs/INDEX.md`)

<!-- FORMS:freeze:BEGIN -->
| Bước | File gốc → bản đóng băng | Commit đóng băng | Commit sửa file gốc sau đó (git; [SV] em sửa, [AI] AI sửa theo review/lệnh) |
|---|---|---|---|
| 1 | `HW05/perf_plan.json` → `ai-outputs/step1/perf_plan.json` (sha256 4851d888abca) | `88c7cf9` | `70619a1` HW05 T1-5: my-orders – Substring → JSONPathAssertion (review SV); `209702c` HW05 T1-5: sửa theo review SV |
| 1 | `HW05/design/01_workflow_design.md` → `ai-outputs/step1/01_workflow_design.md` (sha256 f4e93e84e34c) | `88c7cf9` | `209702c` HW05 T1-5: sửa theo review SV |
| 1 | `HW05/data/users.csv` → `ai-outputs/step1/users.csv` (sha256 f938e765e6fd) | `88c7cf9` | không có commit sửa sau đó |
| 1 | `HW05/data/lockout_users.csv` → `ai-outputs/step1/lockout_users.csv` (sha256 398be9f025a8) | `88c7cf9` | không có commit sửa sau đó |
| 1 | `HW05/data/orders.csv` → `ai-outputs/step1/orders.csv` (sha256 d8a45a21364e) | `88c7cf9` | không có commit sửa sau đó |
| 2 | `HW05/perf_plan.json` → `ai-outputs/step2/perf_plan.json` (sha256 1a7fa89e2da3) | `fa7cee5` | `70619a1` HW05 T1-5: my-orders – Substring → JSONPathAssertion (review SV); `209702c` HW05 T1-5: sửa theo review SV |
| 2 | `HW05/design/02_scenarios.md` → `ai-outputs/step2/02_scenarios.md` (sha256 8111b92c20cd) | `fa7cee5` | `209702c` HW05 T1-5: sửa theo review SV |
| 2 | `HW05/data/users.csv` → `ai-outputs/step2/users.csv` (sha256 2ecdf42bec02) | `fa7cee5` | không có commit sửa sau đó |
| 3 | `HW05/testplans/23120255_Load_20261125.jmx` (file gốc không còn ở HEAD: sinh lại tên khác sau review) → `ai-outputs/step3/23120255_Load_20261125.jmx.txt` (sha256 13bedc2a5132) | `25c7029` | `4bca95c` HW05 T1-5: sinh lại 5 .jmx sau review SV (check_plan 0 lỗi) |
| 3 | `HW05/testplans/23120255_Smoke_20261125.jmx` (file gốc không còn ở HEAD: sinh lại tên khác sau review) → `ai-outputs/step3/23120255_Smoke_20261125.jmx.txt` (sha256 9fb84f8fdfbe) | `25c7029` | `4bca95c` HW05 T1-5: sinh lại 5 .jmx sau review SV (check_plan 0 lỗi) |
| 3 | `HW05/testplans/23120255_Soak_20261125.jmx` (file gốc không còn ở HEAD: sinh lại tên khác sau review) → `ai-outputs/step3/23120255_Soak_20261125.jmx.txt` (sha256 2e66313d7a2d) | `25c7029` | `4bca95c` HW05 T1-5: sinh lại 5 .jmx sau review SV (check_plan 0 lỗi) |
| 3 | `HW05/testplans/23120255_Spike_20261125.jmx` (file gốc không còn ở HEAD: sinh lại tên khác sau review) → `ai-outputs/step3/23120255_Spike_20261125.jmx.txt` (sha256 71197ccc4b2f) | `25c7029` | `4bca95c` HW05 T1-5: sinh lại 5 .jmx sau review SV (check_plan 0 lỗi) |
| 3 | `HW05/testplans/23120255_Stress_20261125.jmx` (file gốc không còn ở HEAD: sinh lại tên khác sau review) → `ai-outputs/step3/23120255_Stress_20261125.jmx.txt` (sha256 d00bce75a439) | `25c7029` | `4bca95c` HW05 T1-5: sinh lại 5 .jmx sau review SV (check_plan 0 lỗi) |
| 3 | `HW05/data/lockout_users.csv` → `ai-outputs/step3/lockout_users.csv` (sha256 398be9f025a8) | `25c7029` | không có commit sửa sau đó |
| 3 | `HW05/data/orders.csv` → `ai-outputs/step3/orders.csv` (sha256 d8a45a21364e) | `25c7029` | không có commit sửa sau đó |
| 3 | `HW05/data/users.csv` → `ai-outputs/step3/users.csv` (sha256 2ecdf42bec02) | `25c7029` | không có commit sửa sau đó |
| 7 | `HW05/analysis/07_ai_analysis.md` → `ai-outputs/step7/07_ai_analysis.md` (sha256 4adfe6d5bd26) | `5c55523` | không có commit sửa sau đó |
| 8 | `HW05/analysis/08_ai_optimizations.md` → `ai-outputs/step8/08_ai_optimizations.md` (sha256 39eccdec7685) | `d365afb` | không có commit sửa sau đó |
<!-- FORMS:freeze:END -->

### 3.4 Artifact AI không có commit (chạy thử / demo / kiểm, đã dọn)

<!-- FORMS:nocommit:BEGIN -->
| Mã | Việc | Nguồn | Kết quả | #n | Verdict | Lý do |
|---|---|---|---|---|---|---|
| X1 | Tự kiểm E2E skill v1 (23/11, `HW05/_e2e/`, đã xoá, không commit) | report_plan mục g | lỗi lộ ra → vá `76abedc` | #15 | `<SV chấm>` | `<SV viết>` |
| X2 | Lượt thử `failureMessage` (`HW05/_fmtest`, đã xoá) | report_plan mục g | nguyên nhân thật → vá `91a8b44` | #83 | `<SV chấm>` | `<SV viết>` |
| X3 | Demo skill khi quay video (E2E 0→9, nhóm Read-heavy, không commit) | `HW05/notes/skill_e2e_issues_3.md` | điểm F1–F4 → vá `0b5d094`, `9705d37`, `acdfd8a`, `1252fa9` | #154 | `<SV chấm>` | `<SV viết>` |
| X4 | Script so số §8 với §1–§7 + stats_truth (scratchpad, không commit) | khối báo cáo lệnh §8 | 126 số, không thiếu | #170 | `<SV chấm>` | `<SV viết>` |
<!-- FORMS:nocommit:END -->

### 3.5 Khai cho Audit

<!-- FORMS:khai:BEGIN -->
**a. Chép nguyên văn `report_plan.md` mục g (Khai cho Audit):**

- Harness HW05 (AI hỗ trợ tạo hoặc sửa):
  - `tools/hw.toml`: cấu hình HW05.
  - `tools/hooks/on_stop.py`: `--manual` chỉ chép transcript có hoạt động từ mốc `since`.
  - Chuyển 48 transcript cũ vào `.transcripts/HW02|HW03|HW04/`.
  - `HW05/CLAUDE.md`; khung thư mục `HW05/*/.gitkeep`.
  - `context/HW05_assignment.md`: pdftotext từ PDF đề. Lệnh không yêu cầu; AI tự làm để đọc §14.
- Việc AI làm ngoài lệnh hoặc sự cố:
  - **Claude Code tự thêm 4 luật deny HW05** (`Edit`/`Write` cho `HW05/appendix/A_prompt_log.md` và `HW05/appendix/ai-outputs/**`) vào `.claude/settings.json` (`2dbc8d3`). Lệnh không yêu cầu; AI làm theo bước 3 trong hướng dẫn ở đầu `tools/hw.toml`.
  - **Lệnh của phiên thảo luận đặt sai chỗ notes/extra**: ghi `HW05/prompt_log_*.toml` thay vì `HW05/appendix/` như quy ước. Claude Code làm theo lệnh (`2dbc8d3`) và hỏi lại (N1); đã chuyển về `HW05/appendix/` ở `b67caae`.
  - Lệnh kiểm phiên bản JMeter (`java -jar ApacheJMeter.jar --version`) sinh `jmeter.log` ở gốc repo. Đã xoá ngay; file chưa từng được commit.
  - `git restore HW04/appendix/A_prompt_log.md`: bỏ output #126 và các lượt #127–#128 sinh sau khi nộp HW04 (theo lệnh).
- **Agent Skill `jmeter-perf-testing` v1** (AI tạo theo lệnh H1 = a, H2 = a, H3 = b, H4): `.claude/skills/jmeter-perf-testing/`, commit `e07df0b`.
  - Gồm `SKILL.md` (bước 0–9), `references/schema.md`, `references/jmeter-practices.md`.
  - 7 script: `gen_csv.py`, `gen_jmx.py`, `check_plan.py`, `run_scenario.ps1`, `jtl_stats.py`, `freeze.py`, `render_md.py`.
  - Asset: `assets/example_plan.json`.
- **Tự kiểm E2E** (23/11, thư mục tạm `HW05/_e2e/`, đưa vào `.git/info/exclude`, đã xoá):
  - Các bước chạy: bước 3 sinh 5 `.jmx` từ example, check 0 lỗi → bước 4/6 smoke 1 VU × 30 s non-GUI → bước 7 `jtl_stats` so với `statistics.json`, lệch 0,00%.
  - Kiểm âm `check_plan`: thiếu `source`, thiếu assertion, listener trùng, thiếu lockout, sai tên, CSV không tồn tại, sampler mất assertion – đều báo LỖI.
- Lỗi lộ ra khi chạy E2E và đã vá (`76abedc`):
  - `run_scenario.ps1` khởi động node bằng `Start-Process -Redirect*`, nên node kế thừa handle pipe của tiến trình gọi. Lệnh gọi treo tới khi backend tắt; Claude Code phải dừng tác vụ nền.
  - `Tee-Object` của PS 5.1 ghi console bằng UTF-16.
- Backend SUT được khởi động 2 lần khi E2E (reseed CSDL) rồi dừng lại; trạng thái trước đó là không chạy.
- Vá harness theo review của **phiên thảo luận** (23/11):
  - A1: giữ bố cục `runs/<plan>_<ts>/`; sửa report_plan và dàn ý cho khớp; thêm `-Official` (RUN.md ghi lượt chính thức); smoke export-ignore.
  - A2: listener trong `.jmx` không ghi file (trước ghi CSV trùng jtl); bằng chứng report view = GUI → listener → Browse jtl chính thức → chụp.
  - A3: bỏ typeperf theo tên instance (dễ lệch khi nhiều node); lấy mẫu 1 s theo PID backend + PID JMeter → `monitor.csv`; RUN.md ghi heap JMeter + RAM trống lúc bắt đầu.
  - T1-2 (AI tự thêm khi làm bước 2, 25/11): `gen_jmx.py` hỗ trợ `scenarios.<s>.think_scale` – think time chung của workflow không cho stress/soak đạt req/s cao với số thread máy chịu được.
- **T1-6 – chạy chính thức (29–30/11):**
  - Plan chính thức sinh ngày 29/11, tên `_20261129` (`53a55c5`). Load chạy 23:43 ngày 29/11, trùng ngày trong tên.
  - **Lệch ngày ở Stress:** JMeter bắt đầu **00:01:50 ngày 30/11** (RUN.md `runs/23120255_Stress_20261129_20261130T000147/`), tên plan vẫn `_20261129`. SV chốt DT = a: giữ tên (không đổi tên sau khi chạy). Soak/Spike sinh lại thành `_20261130`.
  - `env/hardware.md`: AI viết bảng spec (`969e982`). SV chọn tự viết, nên AI gỡ (`93d2135`), tạo khung ô trống (`8ce23f8`), SV điền (`ca7ae63`).
  - **HTML report sai percentile khi jtl > 20000 mẫu:** JMeter mặc định `jmeter.reportgenerator.statistic_window = 20000`, chỉ tính trên 20000 mẫu cuối. Với Stress, `html/` lệch tới 94,6% so với stats_truth. Đã vá `run_scenario.ps1` thêm `-Jjmeter.reportgenerator.statistic_window=-1` (`048b596`).
  - Với Load/Stress đã chạy, AI sinh thêm `html_full/` từ jtl gốc theo lệnh, giữ nguyên `html/` gốc. Lệch 0,00% so với stats_truth (`beb1e70`).
  - `jtl_stats.py` có thêm tuỳ chọn cửa sổ thời gian `--window-s` cho stress bậc thang (`e5b0362`). AI tự thêm khi lệnh yêu cầu "6 cửa sổ 120 s".
  - jtl Stress 28,5 MB > 20 MB: commit bản gốc, khi nộp nén zip (≈ 2 MB) – SZ = a.
- **Bổ sung khi kết thúc session chạy chính thức (30/11):**
  - **Lệch ngày Stress:** đã ghi ở mục T1-6; report §1.2 và §3.8 cũng ghi rõ.
  - **`env/hardware.md`:** Claude Code (CC) tạo khung bảng ô trống (`8ce23f8`) sau khi gỡ bảng AI viết (`93d2135`). Số liệu do SV điền (`ca7ae63`).
  - **Thử `failureMessage`:** CC chạy JMeter (bản sao smoke, Duration = 1 ms, trong thư mục tạm `HW05/_fmtest`) thẳng vào backend đang chạy (PID 8120, còn lại từ lượt Stress mở rộng). Lượt thử không restart backend nên L1/L2 fail vì user lockout vẫn đang bị khoá. Không ảnh hưởng lượt chính thức; thư mục tạm đã xoá.
  - **Phiên thảo luận đoán sai nguyên nhân `failureMessage` rỗng** là do saveservice. CC kiểm bằng `javap` trên jar 5.6.3: `assertion_results_failure_message` mặc định đã bật. Nguyên nhân thật là `JSONPathAssertion` đặt `""` khi Pass, kèm `getFirstAssertionFailureMessage()` dừng ở chuỗi khác null đầu tiên. CC sửa thứ tự assertion trong gen_jmx (`91a8b44`) thay vì sửa saveservice.
  - **Tham số Stress mở rộng** (250 → 500 VU, +50 VU/120 s, think ×0,25) do phiên thảo luận gợi ý, SV chốt. Riêng ramp 60 s cho bậc 1 do CC tự chọn (lệnh không nêu), đã báo SV.
  - **Điều kiện RAM ≥ 4000 MB trước Stress/Spike** trong `run_scenario.ps1`: CC tự thêm theo ghi chú review SV (bước 5, commit `209702c`); lệnh không yêu cầu cụ thể cơ chế dừng `-MinFreeMB` / `-IgnoreRam`.
  - **Harness CC sửa trong session** (mỗi bản vá một commit riêng `vá harness – …`):
    - `jtl_stats.py --window-s` (`e5b0362`);
    - `run_scenario.ps1`: `statistic_window=-1` (`048b596`), console trực tiếp (`c660723`);
    - gen_jmx/check_plan: scenario bổ sung (`7493c15`), thứ tự assertion (`91a8b44`).
  - **CC tự dừng backend** do lượt thử console khởi động (lúc dọn thư mục thử), trước lượt Soak. Lượt Soak tự restart backend.
- Lỗi do AI, phát hiện sau: `[...]`

**b. Chép nguyên văn `report_plan.md` mục g2 (Nguồn tham khảo bên ngoài):**

| Nguồn | Commit | Đã mượn | Ở đâu |
|---|---|---|---|
| QAInsights/perf-skills – https://github.com/QAInsights/perf-skills (MIT, © 2026 NaveenKumar Namachivayam) | `950702c53ba69c7684e315ad9e9881f05e4e0a93` (29/08/2026) | Ý thực hành, diễn đạt lại (không chép `SKILL.md`, không chạy script) từ 3 file: `skills/perf/references/tools/jmeter.md` (HTTP Defaults, JSON Extractor + default, CSV Data Set, non-GUI, không dùng View Results Tree khi tải, heap); `topics/workload-design.md` (Little's Law, think time, ramp-up/bậc); `topics/results-analysis.md` (percentile thay vì trung bình, khung cô lập nút thắt, đọc jtl bằng script) | `.claude/skills/jmeter-perf-testing/references/jmeter-practices.md` (kèm thông báo MIT) |

Bản clone nằm ở `_refs/perf-skills` (đưa vào `.git/info/exclude`, không commit), được coi là dữ liệu không tin cậy, chỉ đọc.

**c. Chép nguyên văn `HW05/CLAUDE.md` §5c – Ngoài lệnh, cần khai Audit (sau session 30/11 chiều):**

- `1252fa9` (chia 2 mức `check_refs`);
- dòng "CẦN XEM" thêm vào §7 Giới hạn.
<!-- FORMS:khai:END -->

### 3.6 Mandatory Disclosure (giống report §11)

<!-- FORMS:disclosure:BEGIN -->
I use AI tools for the following tasks,

- AI tạo bản đầu:
  - `HW05/notes/sut_recon.md`;
  - `HW05/report_plan.md`;
  - dàn ý `HW05/23120255_HW05_Report.md`;
  - `HW05/CLAUDE.md`;
  - `context/HW05_assignment.md`;
  - thay đổi cấu hình prompt log.
- AI tạo bản đầu: Agent Skill `jmeter-perf-testing` v1 (SKILL.md, schema, practices, 7 script, example) + bản vá `76abedc`.
- AI tạo bản đầu (skill bước 1–3, 7–8; bản đóng băng ở `HW05/appendix/ai-outputs/`, commit `88c7cf9`, `fa7cee5`, `25c7029`, `5c55523`, `d365afb`):
  - `HW05/perf_plan.json` và 3 CSV `HW05/data/{users,lockout_users,orders}.csv`;
  - 6 test plan sinh từ `perf_plan.json` (`gen_jmx.py`): `23120255_{Smoke,Load,Stress}_20261129.jmx`, `23120255_{Soak,Spike}_20261130.jmx`, `23120255_Stress_20261130.jmx` (Stress mở rộng);
  - phân tích jtl `HW05/analysis/07_ai_analysis.md`, đề xuất tối ưu `HW05/analysis/08_ai_optimizations.md` (Task 2).
- AI nháp (📝 AI nháp – SV duyệt, 30/11): report §1.1 cột "Lý do" (4 dòng) và §2.1 câu "Giới hạn"; chỉ dùng dữ kiện từ đề §5, `notes/sut_recon.md`, `analysis/07_ai_analysis.md` §6.
- AI nháp (📝 AI nháp – SV duyệt, 30/11): report §7 "Quy trình skill thực hiện" và "Giới hạn"; chỉ dùng dữ kiện từ `.claude/skills/jmeter-perf-testing/SKILL.md` và `notes/skill_e2e_issues*.md`.
- AI nháp (📝 AI nháp – SV duyệt, 30/11): report §8 Kết luận (7 gạch đầu dòng, trừ dòng 🔒 nhận định dùng AI); chỉ dùng dữ kiện từ report §1–§7 và `runs/*/stats_truth.md`, không thêm số mới.
- SV xem xét và sửa: `[...]`
<!-- FORMS:disclosure:END -->

## 4. Kết luận chung

`<SV viết: verdict tổng + lý do>`

## 5. AI Critique

Xem report chính `23120255_HW05_Report.md` §9.

## Chữ ký

| Mục | Giá trị |
|---|---|
| Họ tên sinh viên (in hoa): | LÊ TẤN HIỆP |
| MSSV: | 23120255 |
| Lớp / Khoá: | Software Testing - 23_3 |
| Môn học: | CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên: | Thầy Lâm Quang Vũ, Thầy Trần Duy Hoàng, Cô Trần Thị Bích Hạnh, Thầy Trương Phước Lộc, Thầy Hồ Tuấn Thanh |
| Ngày: | [...] |
| Chữ ký: | [...] |

## Tham khảo

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.
- ISTQB Foundation Level Syllabus (latest version).
- Hardman, P. (2025). A Post-AI Learning Taxonomy.
- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

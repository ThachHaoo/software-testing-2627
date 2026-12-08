---
name: api-spec-testgen
description: Sinh test case API hộp đen từ đặc tả (api_specification + README/SRS) theo từng bước có điểm dừng cho người duyệt — khảo sát biến/trạng thái/giả định → TC miền (EP/BVA) và chuyển trạng thái → TC bảo mật và schema → người audit và tự viết thêm → render Postman collection → chạy Newman, chỉ sửa lỗi script → Excel và dữ kiện TC Fail. Output AI đóng băng trước khi sửa, Expected khoá trước khi chạy. Dùng khi người dùng nói "API testing", "sinh test case từ API spec", "Postman collection", "Newman", "schema validation", "audit TC API", "HW06", hoặc gọi /api-spec-testgen kèm thư mục API và số bước.
---

# Sinh test API từ đặc tả

Gọi: `/api-spec-testgen <api-dir> <bước>`, ví dụ `/api-spec-testgen HW06/api1-profile 0`.
Bước: `0 · 1🔒 · 2 · 3 · 4🔒 · 4b · 5 · 6 · 7`. **Mỗi lần gọi làm một bước rồi dừng**, để người dùng (SV) duyệt và commit từng bước. Ngoại lệ duy nhất: chế độ demo được chạy liền các bước AI, nhưng vẫn dừng ở bước 1 và 4 (mục "Chế độ demo").
Thiếu số bước → xem file nào đã có, nêu bước kế tiếp và hỏi lại.

## Nguyên tắc

1. **Hộp đen.** Chỉ đọc đặc tả ghi trong `api.toml`. Không đọc mã route của backend: Expected lấy từ code thì test chỉ xác nhận lại code, kể cả khi code sai. Phần setup/seed được đọc để dựng môi trường. Cũng không gọi thử API để "xem nó trả gì" trước bước 6.
2. **Mọi Expected có căn cứ**: `FR-xx`, `SEC-xx`, `API-<mục>`, hoặc giả định `A-xx` SV đã duyệt. Đặc tả im lặng mà chưa có A-xx → không viết Expected; nêu ra để SV chốt thêm giả định.
3. **README thắng `api_specification.md`** khi mâu thuẫn; ghi A-xx loại `mâu thuẫn`.
4. **Output AI đóng băng trước khi ai đó sửa** (`freeze.py`), nằm ở `<HW>/appendix/ai-outputs/`, ngoài thư mục Newman nạp. Không sửa file trong đó.
5. **Không đổi Expected sau khi khoá (bước 5).** Test fail vì SUT khác đặc tả chính là kết quả cần tìm.
6. **Phần 🔒 do SV làm.** Không điền ô `<SV …>`, không chấm verdict, không viết gap analysis, không viết mô tả bug. Trong bước 4 không gợi ý TC còn thiếu, kể cả khi đang giúp việc khác.
7. Quy định của khoá học hoặc `CLAUDE.md` chặt hơn skill này thì quy định đó thắng.

## File

```
<api-dir>/            vd HW06/api1-profile
  api.toml            phạm vi API
  assumptions.md      biến V-xx, trạng thái S-xx, chuyển T-xx, giả định A-xx       AI viết, SV duyệt
  tc.json             mọi TC (cấu trúc: references/tc_schema.json)                 AI viết, SV sửa
  audit.md            verdict + lý do từng TC AI                                   script dựng khung, SV điền
  extend_sv.md        TC SV tự viết bằng lời                                       script dựng khung, SV điền
  gap_ai_answers.md   AI trả lời đã nghĩ / không nghĩ tới                          AI viết
  gap_analysis_sv.md  phân tích vì sao AI sót                                      SV viết
  fail_facts.md       dữ kiện TC Failed                                            script sinh
<HW>/appendix/ai-outputs/   bản đóng băng + INDEX.md
<HW>/postman/               collection + environment
```

`api.toml`:

```toml
name = "Update profile"
prefix = "PRO"                      # 2–5 chữ hoa, đầu mã TC, không trùng giữa các API
method = "PUT"
endpoint = "/api/users/me"
fr = ["FR-04"]
basis = ["../eshop-sut/README.md", "../eshop-sut/api_specification.md"]
sec = ["SEC-06"]                    # SEC kiểm được qua API này
min_tc = 35
min_sv = 5
[sec_na]                            # SEC còn lại, kèm lý do; sec + sec_na phải đủ SEC-01..07
"SEC-07" = "API này không xử lý OTP"
```

Ký hiệu dùng trong mọi bước (lệnh viết cho Git Bash):

| Ký hiệu | Nghĩa | Ví dụ bài thật | Ví dụ demo |
|---|---|---|---|
| `<HW>` | thư mục bài, tính từ gốc repo | `HW06` | `HW06` |
| `<api-dir>` | thư mục API, **luôn tính từ gốc repo** | `HW06/api1-profile` | `HW06/_demo/profile-mini` |
| `<api>` | tên cuối của `<api-dir>`, cũng là tên folder trong collection | `api1-profile` | `profile-mini` |

Mọi lệnh chạy từ gốc repo, `S=.claude/skills/api-spec-testgen/scripts`. Ngoại lệ duy nhất là Newman ở bước 6, chạy trong `<HW>`.

## Chế độ demo

Dùng để chạy thử hoặc quay video mà không đụng bài thật. Bật bằng `demo = true` trong `api.toml`. Các bước và điểm dừng giữ nguyên, chỉ khác:

- **Điểm dừng SV vẫn phải dừng, nhưng được bỏ qua phần điền.** "Chạy liền" chỉ áp dụng cho các bước AI nằm giữa hai điểm dừng: 0, rồi 2–3, rồi 5–6. Ở bước 1 (sau bước 0) và bước 4 (sau bước 3), AI **phải kết thúc lượt**. Tại mỗi điểm dừng:
  1. In đúng một dòng cho mỗi file, rồi kết thúc lượt: không gọi thêm công cụ nào, chờ tin nhắn "tiếp" của người dùng:
     - Bước 1: `Điểm dừng SV – bài thật: <real>/assumptions.md`
     - Bước 4: `Điểm dừng SV – bài thật: <real>/audit.md` và `Điểm dừng SV – bài thật: <real>/extend_sv.md`

     `<real>` là khoá `real` trong `api.toml` của demo, vd `HW06/api1-profile`. Chỉ in đường dẫn, không mở file.
  2. Chỉ tính "tiếp" là tin nhắn mới người dùng gửi **sau** khi dòng điểm dừng đã in ra; mỗi điểm dừng cần một tin riêng. "Tiếp" viết sẵn trong lệnh gọi (vd "tới điểm dừng thì tự trả lời tiếp") không tính: vẫn dừng và nói rõ đang chờ.
  3. Nhận "tiếp" mới chạy `python $S/check_api_tc.py <api-dir> --skip-sv 1` (hoặc `4`). Lệnh ghi `bỏ qua (demo)` vào ô SV còn trống, giữ ô SV đã điền. Không tự gõ "tiếp", không chạy lệnh này trước khi có "tiếp".
  4. Làm tiếp: sau bước 1 là bước 2, 3; sau bước 4 là 5, 6. SV không viết TC nào thì bỏ qua 4b vì không có gì để so.
- **Giới hạn của việc bỏ qua:**
  - Chỉ có khi `demo = true`. Với API thật, `--skip-sv` từ chối chạy, và `bỏ qua (demo)` trong `assumptions.md`, `audit.md`, `extend_sv.md`, `gap_analysis_sv.md` là LỖI: không đóng băng, không render được. Không đổi API thật sang `demo = true` để lách.
  - AI không điền `OK`, verdict hay TC thay SV, kể cả trong demo. `bỏ qua (demo)` nghĩa là chưa có ai duyệt.
  - Check báo số ô bỏ qua thành cảnh báo. TC có audit bỏ qua phải giữ nguyên bản AI.
  - Kết quả Newman của lượt này dựa trên giả định chưa duyệt: chỉ cho thấy skill chạy được, không dùng để kết luận bug hay đưa vào số liệu.
- **Không commit**, kể cả khi bước đó ghi "commit". Thư mục demo phải nằm trong `.git/info/exclude`; kiểm bằng `git check-ignore <api-dir>` trước khi làm, không được bỏ qua thì dừng và báo.
- **Đầu ra nằm trong `<api-dir>/_out/`** (đổi tên bằng `out = "…"`, vẫn phải ở trong api-dir): bản đóng băng ở `_out/appendix/ai-outputs/`, collection ở `_out/postman/demo.postman_collection.json`. Script tự dựng collection này từ phần khung và folder `00-setup` của collection thật, collection thật chỉ được đọc.
- **Không đụng Excel, CI**, `known_bugs`, report hay `<HW>/newman/`. Bước 6 dùng khối biến demo ghi ở bước đó. Bước 7 thay `--xlsx` bằng `--facts`, chỉ sinh `fail_facts.md`.
- **Làm từ đặc tả**: không đọc hay chép `assumptions.md`, `tc.json`, `audit.md` của API thật cùng endpoint, nếu không thì lượt thử không cho biết skill tự chạy được hay không.
- `vars = ["…"]` trong `api.toml` giới hạn biến được khảo sát và sinh TC; trường khác giữ một giá trị hợp lệ cố định. `min_tc`, `min_sv` đặt nhỏ theo phạm vi.

## Bước 0 — AI khảo sát

1. Đọc `api.toml`, rồi đoạn FR/SEC và mục endpoint tương ứng trong `basis`, gồm cả endpoint cần để dựng và đọc lại trạng thái.
2. Chép `references/assumptions_template.md` thành `<api-dir>/assumptions.md` và điền mục 1–6:
   - **Biến:** mọi trường body, path, query và token. Ràng buộc trích nguyên văn kèm `file:dòng`.
   - **Trạng thái và chuyển trạng thái:** gồm cả cặp không hợp lệ. API không có máy trạng thái nghiệp vụ thì dùng trạng thái dữ liệu hoặc phiên mà đặc tả có căn cứ, và nói rõ điều đó.
   - **Giả định A-xx:** hình dạng response (tên field, kiểu, field không được lộ) là giả định loại `schema` trừ khi đặc tả nêu; mã HTTP của từng kiểu lỗi; biên mà đặc tả bỏ trống. Một giả định một dòng để SV duyệt riêng.
3. Xếp đủ SEC-01..07 vào `sec` hoặc `sec_na` trong `api.toml`.
4. `python $S/freeze.py <api-dir> --step 0 --note "#<lượt>"` (tự chạy check).
5. Dừng. Nêu số biến, số chuyển trạng thái, số A-xx và những A-xx ảnh hưởng nhiều Expected nhất.

## Bước 1 🔒 — SV duyệt

SV sửa `assumptions.md`, điền từng ô duyệt: `OK` hoặc `BỎ` + lý do, và dòng duyệt phạm vi ở mục 7.
AI chỉ trả lời câu hỏi về đặc tả và báo ô còn trống.

## Bước 2 — AI sinh TC miền + trạng thái

Đọc lại `assumptions.md` bản SV đã duyệt và `references/tc_schema.json`.

1. **Phân lớp** mỗi biến thành `partitions` (EC-xx). Khoảng giá trị → 1 lớp hợp lệ + 2 không hợp lệ; tập giá trị → mỗi giá trị xử lý khác nhau 1 lớp + 1 ngoài tập; "bắt buộc" → có/thiếu/rỗng; thêm lớp sai kiểu. Không có căn cứ để nói lớp đó hợp lệ hay không → cần A-xx trước.
2. **TC miền** (`DOM`): TC hợp lệ phủ nhiều lớp hợp lệ cùng lúc; TC không hợp lệ phủ **đúng một** lớp không hợp lệ, biến khác giữ giá trị hợp lệ, nếu không thì không biết lỗi nào bị từ chối. Biến có thứ tự (độ dài, số, ngày) thêm TC BVA ở LB−1, LB, LB+1, UB−1, UB, UB+1 khi có biên.
3. **TC trạng thái** (`STA`): mỗi T-xx ít nhất một TC, kể cả chuyển không hợp lệ. `setup` đưa hệ thống tới trạng thái đầu, `verify` đọc lại trạng thái cuối.
4. Viết TC theo mục "Viết một TC", tự rà bằng `references/checklist_7_attributes.md`, sửa trước khi đóng băng.
5. `python $S/freeze.py <api-dir> --step 2 --note "#<lượt>"`. Check FAIL → sửa rồi chạy lại. Dừng.

## Bước 3 — AI sinh TC bảo mật + schema

Thêm vào cùng `tc.json`, không sửa TC bước 2 (thấy TC bước 2 sai thì báo cho SV, để bước audit ghi nhận).

1. **Bảo mật** (`SEC`): mỗi SEC trong `sec` ít nhất một TC. Với yêu cầu phân quyền, lập ma trận token (không có / sai / sai vai trò / đúng) × hành động. TC chống ghi trái phép phải `verify` bằng đọc lại: response 4xx không chứng minh dữ liệu chưa đổi.
2. **Schema** (`SCH`): response thành công và từng kiểu response lỗi, theo A-xx loại `schema`. Ghi rõ `required`, kiểu từng field; chỉ đặt `additionalProperties: false` khi căn cứ nói tập field là đóng.
3. Tổng TC do AI sinh ≥ `min_tc`, đủ 4 nhóm. Thiếu thì tìm lớp, biên, chuyển trạng thái chưa kiểm; không nhân bản TC để đủ số.
4. Tự rà, rồi `python $S/freeze.py <api-dir> --step 3 --note "#<lượt>"`.
5. `python $S/check_api_tc.py <api-dir> --init-sv` dựng khung `audit.md`, `extend_sv.md`. **Dừng hẳn.**

## Bước 4 🔒 — SV audit + tự viết TC

- SV chấm từng dòng `audit.md`, sửa `tc.json` theo verdict (đổi `origin` thành `Both`, hoặc `enabled: false`; không xoá TC).
- SV viết ≥ `min_sv` TC bằng lời trong `extend_sv.md`.
- Khi SV bảo chép sang `tc.json`: AI chép **nguyên văn** tiêu đề, Nguồn, Expected (`origin: "SV"`, mã `…-SV-xx`), chỉ dựng phần `setup`/`request`/`expect`. Chỗ lời chưa đủ để dựng → hỏi, không tự thêm ý.
- AI được chạy `--init-sv` lại (giữ ô SV đã điền) và báo dòng còn thiếu. Không nhận xét verdict đúng hay sai, trừ khi SV hỏi về một đoạn đặc tả cụ thể.

## Bước 4b — AI trả lời, SV viết gap analysis

Chỉ làm khi `extend_sv.md` đã đủ TC. Với từng TC của SV, so với bản đóng băng bước 2–3 và các lượt đã làm, ghi `gap_ai_answers.md`:

| TC SV | Đã nghĩ tới? | Bằng chứng | TC AI gần nhất |
|---|---|---|---|

- `Đã nghĩ tới nhưng không đưa vào` chỉ khi có dấu vết trong hội thoại hoặc file đóng băng; trích ra.
- Không có dấu vết → `Không nghĩ tới`. Không dựng lại lý do nghe hợp lý sau khi đã thấy đáp án.
- AI đã có TC tương đương → nói thẳng là trùng, kèm mã.

`python $S/freeze.py <api-dir> --step 4b`. Dừng. `gap_analysis_sv.md` do SV viết 🔒; AI chỉ góp ý chỗ khẳng định quá mức.

## Bước 5 — Script render collection

1. `python $S/check_api_tc.py <api-dir> --stage 5`: kiểm lại toàn bộ, kể cả TC của SV (mã, nguồn, A-xx, khớp `extend_sv.md`). **FAIL → quay lại bước 4**; AI báo lỗi, SV quyết định cách sửa.
2. `python $S/freeze.py <api-dir> --step 5`: khoá tiêu đề, nguồn, request, Expected, `enabled`.
3. `python $S/render_postman.py <api-dir>`: thay đúng folder của API trong collection.

Render làm gì:
- Request chính tên `[<mã TC>] <tiêu đề>`. `setup` chạy trong pre-request của nó.
- `verify` và `cleanup` là request riêng ngay sau (`[<mã TC>] đọc lại …`, `[<mã TC>] dọn …`), nên số request nhiều hơn số TC; đếm TC theo mã. Tách vì report Newman chỉ giữ request/response cuối của mỗi item.
- X-Student-Id kế thừa pre-request cấp collection; request setup (`pm.sendRequest`) không kế thừa nên script tự gắn.
- Không sửa tay folder đã render: sửa `tc.json` hoặc script rồi render lại.

## Bước 6 — Chạy Newman, sửa lỗi script

Lượt thử ghi vào `newman/_trial/`, không commit; lượt chính thức do SV chạy. Làm ba lệnh theo thứ tự, đều gọi từ gốc repo.

Đặt biến cho bài thật (đường dẫn `COL`, `OUT` tính từ `<HW>`):

```bash
S=.claude/skills/api-spec-testgen/scripts; HW=HW06; D=HW06/api1-profile; API=${D##*/}
COL=postman/<file>.postman_collection.json; OUT=newman/_trial
```

Chế độ demo thay bằng:

```bash
S=.claude/skills/api-spec-testgen/scripts; HW=HW06; D=HW06/_demo/profile-mini; API=${D##*/}
COL=${D#$HW/}/_out/postman/demo.postman_collection.json; OUT=${D#$HW/}/_out/newman
```

Biến không giữ giữa hai lần gọi công cụ Bash: đặt biến và chạy lệnh trong cùng một lần gọi.

1. Khởi động lại backend để dữ liệu về seed. Lệnh này xoá dữ liệu đã tạo trong SUT và dừng mọi tiến trình `node server.js` trên máy:

   ```bash
   powershell -ExecutionPolicy Bypass -File tools/restart_backend.ps1
   ```

   Chờ dòng `backend restart xong`. Repo khác không có script này: dừng tiến trình đang giữ cổng của backend rồi chạy lại `node server.js` trong thư mục backend.
2. Newman, chạy trong `<HW>`. Dấu ngoặc giữ cho shell vẫn ở gốc repo sau khi chạy:

   ```bash
   ( cd "$HW" && npx newman run "$COL" -e postman/env.local.json --folder 00-setup --folder "$API"        -r cli,htmlextra,json --reporter-json-export "$OUT/$API.json" --reporter-htmlextra-export "$OUT/$API.html" )
   ```

   Exit 1 khi có assertion fail là bình thường; vẫn chạy lệnh 3.
3. Triage, chạy từ gốc repo:

   ```bash
   python $S/export_excel.py "$D" --newman "$HW/$OUT/$API.json" --triage
   ```

| Triage báo | Nghĩa | AI làm gì |
|---|---|---|
| `Failed` | assertion so Expected fail | **Không đụng.** Kết quả thật |
| `ScriptError` | lỗi JS (kể cả bên trong assertion, vd regex hỏng), request không gửi được, 0 assertion | sửa; Excel ghi Blocked nếu còn sau 2 vòng |
| `Blocked` | setup không 2xx | sửa nếu setup viết sai; SUT không dựng được trạng thái → giữ Blocked |
| `Skipped` | `known_bug` + `SKIP_KNOWN_BUGS=true` | – |

- Được sửa: `setup`, `cleanup`, `vars`, request của `verify` trong `tc.json`; script render; environment. Không được: phần đã khoá. Thấy phần khoá sai → báo SV, SV quyết định và nêu lý do, khi đó mới `freeze.py --step 5 --rebase "<lý do>"`.
- **Tối đa 2 vòng** (sửa → render → restart backend → chạy lại → triage), **mỗi vòng một commit** ghi `vòng 1`/`vòng 2`. Đếm vòng đã dùng bằng `git log --oneline -- <api-dir>`. Demo không commit: trước mỗi vòng ghi thêm một dòng `vòng <k> · <giờ> · <TC và lỗi triage> · <đã sửa gì>` vào `<api-dir>/_out/rounds.log` và đếm số dòng; chưa có file nghĩa là 0 vòng. Sau 2 vòng còn lỗi → để Blocked, liệt kê và dừng.
- Không biến Failed thành Pass bằng cách đổi setup. Trước khi sửa setup, nêu lỗi nào trong triage khiến phải sửa.

`known_bug` điền URL issue SV đã tạo. Issue chưa có thì ghi `chờ issue: <mã bug>`, thay bằng URL sau; nhóm SV quyết định không lập bug thì ghi `không lập bug: <nhóm>`. Lượt CI ổn định: thêm `--env-var SKIP_KNOWN_BUGS=true`. Muốn một TC có lỗi đã biết chạy lại trong lượt đó: đặt `known_bug: null` và render.

## Bước 7 — Excel + dữ kiện TC Fail

```bash
python $S/export_excel.py <api-dir> --newman <json lượt chính thức> --xlsx <HW>/excel/<tên>.xlsx --base <Excel HW trước>
```

- `--base` chỉ dùng lần đầu: chép bản HW trước rồi nối thêm dòng, không đụng dòng cũ.
- Ô SV đã sửa được giữ và liệt kê; cột `SV ghi chú` script không ghi. Giữ file `.state.json` cạnh Excel: đó là cách script biết ô nào của SV.
- `fail_facts.md` có request, response và assertion fail của từng TC Failed. SV chạy lại để xác nhận, rồi tự viết bug report 🔒. AI không nhóm thành bug, không nêu nguyên nhân, không đặt severity; chỉ kiểm trường còn thiếu trong bản SV đã viết.

## Viết một TC

```json
{
  "id": "ORD-STA-03",
  "title": "Verify cancel order when order is already delivered",
  "group": "state", "technique": "ST", "origin": "AI", "priority": "High",
  "source": ["FR-10", "A-04"], "covers": ["T-07"],
  "precondition": "Có một đơn ở trạng thái delivered, tạo riêng cho TC này",
  "vars": { "note": "t{{$timestamp}}" },
  "setup": [
    { "name": "tạo đơn", "method": "POST", "path": "/orders", "auth": "user", "body": { "note": "{{note}}" }, "save": { "orderId": "id" } }
  ],
  "request": { "method": "PUT", "path": "/orders/{{orderId}}", "auth": "admin", "body": { "status": "cancelled" } },
  "expected_text": "Trả 400; đơn vẫn ở delivered",
  "expect": { "status": [400], "json": [{ "path": "message", "op": "type", "value": "string" }] },
  "verify": [
    { "name": "đơn", "method": "GET", "path": "/orders/{{orderId}}", "auth": "admin",
      "expect": { "status": [200], "json": [{ "path": "status", "op": "equals", "value": "delivered" }] } }
  ],
  "cleanup": []
}
```

(Ví dụ minh hoạ cấu trúc, endpoint không có thật.)

- **Tiêu đề:** Action + Function + Condition.
- **`expected_text` và `expect` nói cùng một điều.** SV audit dựa vào lời; máy chỉ kiểm `expect`.
- **`status`** một giá trị. Nhiều giá trị chỉ khi A-xx cho phép, vì nhận nhiều mã là verdict mơ hồ.
- **Không chỉ kiểm status:** thêm giá trị body, schema, hoặc đọc lại khi TC đổi dữ liệu.
- **Độc lập:** dữ liệu riêng qua `vars` + `setup`. Giá trị trong `vars` tính một lần mỗi TC; `{{$timestamp}}` đặt thẳng trong body thì mỗi nơi một giá trị. Dùng dữ liệu seed chung thì `cleanup` phải trả lại.
- Ngày sát biên: `{{$day+0}}`, `{{$day+1}}`, `{{$day-1}}` = ngày UTC hôm nay ± N (YYYY-MM-DD). Chỉ dùng trong `vars` hoặc `setup`; request chính lấy qua biến đặt ở `vars`.
- `raw_body` cho JSON hỏng hoặc số lấy từ biến (`{"id": {{orderId}}}`).
- `expect.headers`: `{"X": "chuỗi con"}`; `{"X": null}` = response không được có header X. Phần tử trong danh sách: path `id={{oid}}.status`.
- `not_exists` cho field không được lộ; `null` và thiếu field là hai trường hợp khác nhau.

## Commit và khai báo

Mỗi bước một commit theo mẫu của bài (HW06: `HW06: <API> bước <k> – <mô tả>`). Sau commit, báo ngắn: file, kết quả check, bản đóng băng, việc SV cần làm tiếp.
Bản thân skill và script là artifact AI hỗ trợ viết theo thiết kế của SV: khai trong AI Audit.

## Liên quan

Đọc thêm khi cần, không phải bước bắt buộc; khác nhau thì theo skill này.

- `.claude/skills/domain-bva-testing/SKILL.md` (HW02): phân lớp tương đương và giá trị biên chi tiết hơn bước 2. Skill đó cho đọc mã nguồn; ở đây vẫn giữ hộp đen.
- `.claude/skills/playwright-ddt-automation/SKILL.md` (HW04): nguyên tắc không đổi Expected để test xanh, đóng băng ngoài thư mục công cụ nạp, lỗi harness là Blocked chứ không phải Failed. Trước khi quay video dùng skill, chạy thử trọn quy trình ở phiên mới.

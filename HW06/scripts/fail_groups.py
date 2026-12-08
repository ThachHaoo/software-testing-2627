#!/usr/bin/env python3
"""Gom dữ kiện TC Failed theo dấu hiệu → HW06/bugs/fail_groups.md. Không mô tả bug, không nguyên nhân, không severity.

  python HW06/scripts/fail_groups.py <thư mục lượt chính> [<thư mục lượt so sánh>…]     (mỗi thư mục có <api-dir>.json)

Gom theo TỪNG ASSERTION fail: một TC có thể nằm ở nhiều nhóm. Mỗi assertion fail vào nhóm đầu tiên khớp.
Thêm --bugs: tạo khung bugs/BUG-<mã>.md cho nhóm SV chọn lập (chỉ dữ kiện; file đã có thì KHÔNG đụng vào).
Thêm --refresh (kèm --bugs): file đã có thì làm mới phần "Dữ kiện", chỉ khi cả 6 ô <SV viết> còn trống; phần trên giữ nguyên.
Lượt chính thức: JSON ở newman/_trial/official/, HTML ở newman/official/.
Cột "Lý do (SV ghi)" trong fail_groups.md được giữ lại khi chạy lại.
Assertion không thuộc nhóm nào, hoặc TC khai trong nhóm mà không fail → dừng, không ghi file (bảng nhóm đã cũ so với lượt chạy).
"""
import re
import sys
from pathlib import Path

HW = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HW.parent / ".claude/skills/api-spec-testgen/scripts"))
from _common import die, expect_text, load_tc, md_cell, md_rows, request_text  # noqa: E402
from export_excel import body_of, fence, read_newman, sent_text  # noqa: E402

FR, AX, DC = "trái FR/SEC", "chỉ trái A-xx", "dây chuyền"
AMOUNT = r"(discount_amount|final_amount) equals"
# (mã, loại, dấu hiệu Expected → Actual, căn cứ, lưu ý, {TC: regex của assertion; "" = mọi assertion còn lại})
GROUPS = {
    "api1-profile": ("PRO", "PUT /api/users/me", [
        ("P01", FR, "`phone` không đúng định dạng FR-04: chờ 400 và hồ sơ không đổi → nhận 200, giá trị được lưu",
         "FR-04 (README:65 \"bắt đầu bằng số `0`, từ 10–11 chữ số\"). Mã 400 và \"không trường nào được cập nhật\": A-09",
         "PRO-STA-04 gửi cùng lúc `name` rỗng và `phone` sai, nên cũng có dấu hiệu của P03.",
         {i: "" for i in "DOM-03 DOM-04 DOM-05 DOM-06 DOM-08 STA-04 STA-05 SEC-08".split()}),
        ("P02", AX, "`phone` có khoảng trắng / rỗng / số JSON / null / chữ số full-width: chờ 400 → nhận 200",
         "A-14 (DOM-07, SV-05), A-16 (DOM-09), A-15 (DOM-10), A-19 (DOM-11); mã 400: A-09",
         "README:65 không nói rõ về các dạng này. Giá trị lưu ở PRO-DOM-10 là `912345678` (9 chữ số, không có số 0 đầu).",
         {i: "" for i in "DOM-07 DOM-09 DOM-10 DOM-11 SV-05".split()}),
        ("P03", AX, "`name` rỗng hoặc chỉ có khoảng trắng: chờ 400 → nhận 200, giá trị được lưu",
         "A-12; mã 400: A-09", "README:32 bắt buộc Họ Tên khi đăng ký, không nói khi cập nhật.", {i: "" for i in "DOM-14 DOM-15".split()}),
        ("P04", AX, "`name` hoặc `shipping_address` sai kiểu (số, boolean, object, null): chờ 400 → nhận 200",
         "A-19; mã 400: A-09", "", {i: "" for i in "DOM-16 DOM-17 DOM-21 DOM-22 SCH-05 SV-03".split()}),
        ("P05", AX, "Body là mảng JSON: chờ 400 và hồ sơ không đổi → nhận 200, `name` thành null", "A-10", "", {"DOM-31": ""}),
        ("P06", AX, "Trường không gửi: chờ giữ giá trị cũ → đọc lại ra null", "A-18 (PRO-SEC-10: cột \"Đã sửa gì\" của audit)",
         "PRO-SEC-10 chỉ có assertion `name` ở nhóm này; phần `role` ở P09.", {"DOM-28": "", "DOM-29": "", "SEC-10": r"name equals"}),
        ("P07", AX, "Token không hợp lệ: chờ 401 → nhận 403 (request vẫn bị từ chối)", "A-08; README:279 (SEC-02) không nêu mã",
         "Cùng dấu hiệu với O04.", {i: "" for i in "DOM-23 SEC-01 SEC-02 SCH-08".split()}),
        ("P08", AX, "Token của tài khoản đã xoá: chờ 401 → nhận 200 ở cả PUT và GET", "A-11; README:279 (SEC-02) không nói token này còn hợp lệ không",
         "GET trả 200 với body rỗng.", {"STA-07": ""}),
        ("P09", FR, "Body có `role: \"admin\"`: chờ `role` vẫn là `user` → đọc lại và đăng nhập lại đều ra `admin`",
         "SEC-06 (README:283), FR-04 (README:67)", "", {"SEC-10": r"role"}),
        ("P10", AX, "Response `GET /api/users/me`: chờ không có `password` → có `password` là chuỗi mật khẩu đã đăng ký",
         "A-04; README:226 chỉ nói về danh sách người dùng của admin",
         "SEC-01 (README:278) nói về lưu plaintext, không nằm trong Nguồn của TC.", {"SCH-03": ""}),
        ("P11", AX, "JSON hỏng: chờ body lỗi dạng JSON, không lộ chi tiết nội bộ → 400 kèm trang HTML có stack trace và đường dẫn file",
         "A-05, A-06", "Mã 400 đúng Expected. Cùng dấu hiệu với C08, O06.", {"SCH-06": ""}),
        ("P12", AX, "`Content-Type: text/plain`: chờ 400 hoặc 415 → nhận 500, trang HTML có stack trace", "A-28, A-05, A-06",
         "Hồ sơ đọc lại không đổi. Cùng dấu hiệu với C09, O07.", {"SV-04": ""}),
        ("P13", AX, "Không có token và JSON hỏng: chờ 401 → nhận 400", "A-27 (thứ tự kiểm)", "", {"SV-06": ""}),
        ("P14", FR, "`GET /api/admin/users` bằng token user thường: chờ 403 → nhận 200 kèm danh sách người dùng",
         "FR-12 (README:177-179), SEC-03 (README:280). Mã 403: A-29", "Endpoint khác API đang kiểm; request PUT của TC này đạt.", {"SV-01": ""}),
    ]),
    "api2-coupon": ("CPN", "POST /api/apply-coupon", [
        ("C01", FR, "Mã loại percent: số tiền khác công thức", "FR-09 (README:124, README:126)",
         "Cả ba TC cùng loại percent. Mã fixed có tổng trên ngưỡng ra đúng số tiền (CPN-DOM-02, CPN-DOM-07 Passed).", {i: AMOUNT for i in "DOM-01 DOM-16 DOM-17".split()}),
        ("C02", DC, "Dây chuyền từ C01: TC có mục tiêu khác nhưng kiểm số tiền của SAVE10 với tổng 500.000", "Như C01",
         "Chỉ gồm assertion số tiền. Assertion khác của cùng TC (nếu fail) nằm ở C05, C06, C09.",
         {i: AMOUNT for i in "DOM-30 DOM-31 STA-01 STA-05 STA-06 STA-09 SEC-01 SEC-02 SEC-03 SEC-04 SEC-06 SV-02 SV-05".split()}),
        ("C03", FR, "Tổng đơn đúng bằng ngưỡng: chờ 200 → nhận 400 \"chưa đủ giá trị tối thiểu\"", "FR-09 C3 (README:118 \">= (lớn hơn hoặc bằng)\")",
         "Ngưỡng + 1 ra 200 (CPN-DOM-07 Passed).", {i: "" for i in "DOM-04 DOM-06 DOM-08".split()}),
        ("C04", DC, "Dây chuyền từ C03: TC có mục tiêu khác nhưng dùng BIGBUY với tổng đúng bằng ngưỡng 500.000", "Như C03", "", {"STA-10": "", "SCH-02": ""}),
        ("C05", FR, "Không có token hoặc token không hợp lệ: chờ 401 → nhận 200, mã được áp", "FR-09 C4 (README:119), SEC-02 (README:279). Mã 401: A-05, A-06; không có số tiền trong response lỗi: A-03",
         "API-5.1 không ghi header Authorization (API:153-163); A-05 chọn README.", {i: "" for i in "DOM-32 STA-06 SEC-01 SEC-02 SEC-03 SEC-04 SCH-09 SCH-10".split()}),
        ("C06", AX, "Áp mã khi đã áp đủ số lần `max_uses_per_user`: chờ 400 → nhận 200", "A-17 (mỗi lần áp thành công là một lần dùng), cùng FR-09 C5 (README:120); A-15 cho SEC-06, SEC-07, SEC-11, DOM-31; mã 400: A-07",
         "README:120 không nói lúc nào tính là \"đã dùng\". Phương án khác ghi trong A-17: chỉ tính khi đặt hàng; theo phương án đó các TC này không chứng minh được sai FR-09. Chưa kiểm trường hợp có đặt hàng.",
         {i: "" for i in "DOM-31 STA-01 STA-03 STA-04 STA-09 SEC-06 SEC-07 SEC-11 SCH-06 SV-07".split()}),
        ("C07", AX, "Mã không có trong CSDL: chờ 400 → nhận 404 (mã vẫn bị từ chối)", "A-07; A-10 (DOM-24), A-11 (DOM-25), A-12 (DOM-29). FR-09 C1 (README:116) không nêu mã HTTP", "",
         {i: "" for i in "DOM-24 DOM-25 DOM-29 STA-08 SEC-08 SEC-09 SEC-10 SCH-03 SV-06".split()}),
        ("C08", AX, "JSON hỏng: chờ body lỗi dạng JSON, không lộ chi tiết nội bộ → 400 kèm trang HTML có stack trace và đường dẫn file", "A-02, A-04 (và A-03: không đọc được field vì body không phải JSON)",
         "Mã 400 đúng Expected. Cùng dấu hiệu với P11, O06.", {"SCH-08": ""}),
        ("C09", AX, "`Content-Type: text/plain`: chờ 400 hoặc 415 → nhận 500, trang HTML có stack trace", "A-26, A-02, A-03, A-04", "Cùng dấu hiệu với P12, O07.", {"SV-05": ""}),
        ("C10", AX, "`total_amount` là chuỗi `\"500000\"` hoặc mảng `[500000]`: chờ 400 → nhận 200", "A-13", "Boolean `true` ra 400 (CPN-SV-04 Passed).", {i: "" for i in "DOM-14 DOM-15 SCH-07".split()}),
        ("C11", AX, "Mức giảm lớn hơn tổng đơn 1 đồng: chờ `final_amount` = 0 → nhận -1", "A-18; README:126 chỉ có phép trừ, không nói khi giảm nhiều hơn tổng",
         "Tính đúng theo chữ của README:126 thì 49999 - 50000 = -1.", {"DOM-19": ""}),
        ("C12", DC, "Dây chuyền từ C05: request không có danh tính hợp lệ nhưng không nhận 401", "A-08 (SEC-05), A-25 (SV-01); README:119",
         "SEC-05: không token + mã không tồn tại, nhận 404 như C07. SV-01: token của tài khoản đã xoá, nhận 200; không có token cũng nhận 200 (C05) nên TC không tách được ảnh hưởng của việc xoá tài khoản.",
         {"SEC-05": "", "SV-01": ""}),
    ]),
    "api3-order-status": ("ORD", "PUT /api/admin/orders/:id/status", [
        ("O01", FR, "Token user thường: chờ 403 và đơn không đổi → nhận 200, trạng thái đơn đổi", "SEC-03 (README:280), FR-12 (README:177-179). Mã 403: A-07",
         "ORD-SCH-08 chỉ kiểm response, không đọc lại đơn.", {i: "" for i in "DOM-17 SEC-05 SEC-06 SEC-07 SCH-08".split()}),
        ("O02", DC, "Dây chuyền từ O01: token user (còn hoặc đã xoá) không bị chặn ở bước kiểm quyền", "A-19 (SEC-08, SEC-09), A-22 (SV-03); README:280",
         "SEC-08 nhận 400, SEC-09 nhận 404. SV-03: token của user đã xoá nhận 200; token user còn tồn tại cũng nhận 200 (O01) nên TC không tách được ảnh hưởng của việc xoá tài khoản.",
         {i: "" for i in "SEC-08 SEC-09 SV-03".split()}),
        ("O03", FR, "Đơn `canceled`, admin đặt `delivered`: chờ 400 và đơn không đổi → nhận 200, đơn thành `delivered`", "FR-10 (README:160, README:162), FR-18 (README:221). Mã 400: A-17",
         "", {"STA-24": ""}),
        ("O04", AX, "Token không hợp lệ: chờ 401 → nhận 403 (request vẫn bị từ chối)", "A-06; README:279 (SEC-02) không nêu mã", "Cùng dấu hiệu với P07.",
         {i: "" for i in "DOM-16 SEC-01 SEC-02 SCH-07".split()}),
        ("O05", FR, "`PUT /api/orders/:id/cancel` bằng token chủ đơn khi đơn `shipping`: chờ 400 hoặc 403 → nhận 200, đơn thành `canceled`",
         "FR-10 (README:161). Mã 400/403: A-24", "Endpoint khác API đang kiểm. API:147 ghi huỷ được \"khi đơn hàng chưa giao\"; README thắng.", {"SV-02": ""}),
        ("O06", AX, "JSON hỏng: chờ body lỗi dạng JSON, không lộ chi tiết nội bộ → 400 kèm trang HTML có stack trace và đường dẫn file", "A-02, A-03",
         "Mã 400 đúng Expected. Cùng dấu hiệu với P11, C08.", {"SCH-05": ""}),
        ("O07", AX, "`Content-Type: text/plain`: chờ 400 hoặc 415 → nhận 500, trang HTML có stack trace", "A-23, A-02, A-03", "Đơn đọc lại không đổi. Cùng dấu hiệu với P12, C09.", {"SV-05": ""}),
    ]),
}

# Quyết định của SV (08/12). Mỗi phần tử BUGS là một issue, có thể gộp nhiều nhóm.
BUGS = [["P01"], ["P09"], ["P14"], ["C01"], ["C03"], ["C05"], ["O01"], ["O03"], ["O05"], ["C06"], ["P10"], ["P05", "P06"], ["P08"],
        ["P12", "C09", "O07"], ["P11", "C08", "O06"], ["C11"]]
NO_BUG = ["P07", "O04", "C07", "P02", "P03", "P04", "P13", "C10"]
API_OF = {"P08": "PUT /api/users/me, GET /api/users/me", "P10": "GET /api/users/me", "P14": "GET /api/admin/users", "O05": "PUT /api/orders/:id/cancel"}
SV = "<SV viết>"
FACTS = "## Dữ kiện (AI chép bằng script)\n"
OFFICIAL = HW / "newman" / "_trial" / "official"


def shown(body, limit=260):
    body = re.sub(r"eyJ[\w-]+\.[\w-]+\.[\w-]*", "eyJ…", body)
    return (body[:limit] + f"… (cắt, dài {len(body)} ký tự)") if len(body) > limit else body or "(body rỗng)"


def hits(r, lines):
    """(tên, execution) của đúng những request có assertion fail trong nhóm."""
    out = []
    for ex in [r["ex"], *r["after"]]:
        name = ex["item"]["name"]
        m = re.search(r"\] đọc lại \d+ – (.*)$", name)
        hit = any(f"] đọc lại {m[1]}: " in x for x in lines) if m else name == r["ex"]["item"]["name"] and any("] đọc lại " not in x for x in lines)
        if hit:
            out.append((f"đọc lại {m[1]}" if m else "request chính", ex))
    return out


def steps_of(r, lines):
    return [f"{name}: {ex['response']['code']} {shown(body_of(ex['response']))}" for name, ex in hits(r, lines)]


def short(w):
    return w.split("] ", 1)[1].split("\n")[0][:200]


def bug_file(codes, data, run):
    """Khung một bug: dữ kiện chép từ tc.json + report; phần SV để trống."""
    name = "-".join(codes)
    apis = list(dict.fromkeys(data[c]["api"] for c in codes))
    out = [f"# BUG-{name}\n", f"- Tiêu đề: {SV}", f"- Severity: {SV}", f"- Priority: {SV}", f"- Ảnh: `HW06/evidence/bug_{name}.png` (SV chụp)\n",
           f"## Mô tả\n\n{SV}\n", f"## Steps\n\n{SV}\n", f"## Nhận định\n\n{SV}\n",
           FACTS, "SUT `tkob-team/eshop-sut` @ `de0f48f`, backend `http://localhost:3000`. Nhóm trong `HW06/bugs/fail_groups.md`: " + ", ".join(codes) + ".\n",
           "Report:\n"]
    off = run.resolve() == OFFICIAL
    folder = HW / "newman" / "official" if off else run.resolve()
    out += [f"- {a}: {'lượt chính thức (SV chạy)' if off else 'lượt thử'} {next(d['started'] for d in data.values() if d['api'] == a)} – "
            f"`{(folder / (a + '.html')).relative_to(HW.parent).as_posix()}`" for a in apis]
    for c in codes:
        d = data[c]
        out += [f"\n### {c} – `{API_OF.get(c, d['endpoint'])}`\n", f"- TC ({len(d['rows'])}): {', '.join(t['id'] for t, _, _ in d['rows'])}", f"- Nguồn của Expected: {d['basis']}\n"]
        for t, r, mine in d["rows"]:
            out += [f"#### {t['id']}\n", f"- Nguồn: {', '.join(t['source'])}", f"- Tiền điều kiện: {t['precondition']}", f"- Request (tc.json): `{request_text(t).split(' · biến:')[0]}`",
                    f"- Expected (đã khoá): {t['expected_text']}", "- Assertion fail:", *[f"  - `{short(w)}`" for w in mine], ""]
            steps = hits(r, mine)
            if all(ex is not r["ex"] for _, ex in steps):  # chỉ fail ở bước đọc lại → vẫn cần request chính
                steps = [("request chính", r["ex"]), *steps]
            for step, ex in steps:
                out += [f"Đã gửi ({step}):\n", fence(sent_text(ex["request"])), "Actual:\n", fence(f"{ex['response']['code']} {ex['response'].get('status', '')}\n\n{shown(body_of(ex['response']), 600)}")]
    return HW / "bugs" / f"BUG-{name}.md", "\n".join(out).rstrip() + "\n"


def code(v):
    """Ô bảng: giữ nguyên văn, tránh Markdown/HTML diễn giải."""
    return md_cell(v).replace("<br>", "\n").replace("&", "&amp;").replace("<", "&lt;").replace("\n", "<br>")


def main():
    if len(sys.argv) < 2:
        die("thiếu thư mục lượt chạy")
    runs = [Path(p) for p in sys.argv[1:] if not p.startswith("--")]
    head, body, total, data = [], [], [], {}
    for api, (px, endpoint, groups) in GROUPS.items():
        tcs = {t["id"]: t for t in load_tc(HW / api / "tc.json")["tcs"]}
        res, started = read_newman(runs[0] / f"{api}.json", tcs)
        failed = {i: r for i, r in res.items() if r["status"] == "Failed"}
        left = {i: list(r["why"]) for i, r in failed.items()}
        count = {k: sum(r["status"] == k for r in res.values()) for k in ("Passed", "Failed", "Blocked", "ScriptError", "Skipped")}
        line = f"- **{api}**: lượt {started} – " + ", ".join(f"{k} {v}" for k, v in count.items())
        for other in runs[1:]:
            old, at = read_newman(other / f"{api}.json", tcs)
            sig = lambda r: (r["status"], (r["ex"].get("response") or {}).get("code"), [w.split(": expected")[0] for w in r["why"]])
            diff = [i for i in tcs if (i in res) != (i in old) or (i in res and sig(res[i]) != sig(old[i]))]
            line += f"; so với lượt {at}: " + (f"**khác ở {', '.join(diff)}**" if diff else "không TC nào đổi trạng thái, mã HTTP hay danh sách assertion fail")
        head.append(line)
        body.append(f"\n## {api} – `{endpoint}`\n")
        kinds = {FR: [], AX: [], DC: []}
        for gid, kind, sign, basis, note, members in groups:
            rows = []
            data[gid] = {"api": api, "endpoint": endpoint, "kind": kind, "basis": basis, "started": started, "rows": []}
            for num, rx in members.items():
                i = f"{px}-{num}"
                mine = [w for w in left.get(i, []) if re.search(rx, w)]
                if not mine:
                    die(f"{gid}: {i} không có assertion fail nào khớp – bảng nhóm cũ so với lượt chạy")
                left[i] = [w for w in left[i] if w not in mine]
                t = tcs[i]
                data[gid]["rows"].append((t, failed[i], mine))
                rows.append("| " + " | ".join([i, code(request_text(t).split(" · biến:")[0]), code(t["expected_text"] + "\n→ máy kiểm: " + expect_text(t["expect"])[:260]),
                                               code("\n".join(steps_of(failed[i], mine))), code("\n".join(short(w) for w in mine))]) + " |")
            kinds[kind].append(gid)
            body += [f"### {gid} – {sign}\n", f"- Loại: **{kind}**", f"- Căn cứ của Expected: {basis}", f"- TC ({len(members)}): {', '.join(f'{px}-{m}' for m in members)}",
                     *([f"- Lưu ý: {note}"] if note else []), "", "<details><summary>Expected / Actual nguyên văn</summary>\n",
                     "| TC | Request | Expected (đã khoá) | Actual | Assertion fail thuộc nhóm |", "|---|---|---|---|---|", *rows, "\n</details>\n"]
        if rest := {i: w for i, w in left.items() if w}:
            die(f"{api}: assertion chưa thuộc nhóm nào: {rest}")
        total.append(f"| {api} | {len(failed)} | " + " | ".join(f"{len(v)} ({', '.join(v) or '-'})" for v in kinds.values()) + " |")
    out = HW / "bugs" / "fail_groups.md"
    bug_of = {c: "-".join(b) for b in BUGS for c in b}
    if bad := [c for c in [*bug_of, *NO_BUG] if c not in data]:
        die(f"mã nhóm không tồn tại: {bad}")
    old = md_rows(out.read_text(encoding="utf-8"), r"[PCO]\d\d")[0] if out.exists() else {}
    decide = []
    for c, d in data.items():
        what, why = (f"lập: `BUG-{bug_of[c]}.md`", "-") if c in bug_of else ("không lập", SV) if c in NO_BUG else ("dây chuyền từ nhóm gốc, không lập riêng", "-") if d["kind"] == DC else ("chưa có quyết định", SV)
        if c in old and len(old[c]) > 3 and old[c][3] not in ("-", SV):
            why = md_cell(" | ".join(old[c][3:]))  # SV đã ghi → giữ, kể cả khi gõ | không escape
        decide.append(f"| {c} | {d['kind']} | {what} | {why} |")
    out.write_text("\n".join([
        "# Nhóm TC Failed theo dấu hiệu – HW06\n",
        f"AI gom, script `scripts/fail_groups.py` trích số liệu từ report JSON của Newman ({'lượt chính thức do SV chạy' if runs[0].resolve() == OFFICIAL else 'lượt thử, không phải lượt chính thức'}). Đây là **dữ kiện, không phải bug report**: "
        "không mô tả bug, không nguyên nhân, không severity. SV chạy lại để xác nhận, quyết định nhóm nào là bug và tự viết 🔒.\n",
        "## Cách đọc\n",
        "- Gom theo từng assertion fail, nên một TC có thể nằm ở nhiều nhóm. Mọi assertion fail đều thuộc đúng một nhóm.",
        f"- **{FR}**: hành vi trái câu chữ README. Mã HTTP cụ thể thường vẫn do A-xx chọn, ghi ở từng nhóm.",
        f"- **{AX}**: README/API spec im lặng hoặc mơ hồ; Expected dựa vào giả định SV đã duyệt.",
        f"- **{DC}**: TC có mục tiêu khác nhưng gặp lại dấu hiệu của nhóm gốc. Là nhận định từ dữ liệu quan sát (hộp đen), không từ mã nguồn.",
        "- `expected X to …` trong assertion: X là giá trị nhận được. Token JWT rút thành `eyJ…`; body dài bị cắt có ghi độ dài.\n",
        "## Độ ổn định\n", *head, "", "## Số nhóm\n", f"| API | TC Failed | {FR} | {AX} | {DC} |", "|---|---|---|---|---|", *total, "",
        "## Quyết định SV (08/12)\n", "| Nhóm | Loại | Quyết định SV | Lý do (SV ghi) |", "|---|---|---|---|", *decide, *body]).rstrip() + "\n",
        encoding="utf-8", newline="\n")
    print(f"Đã ghi {out}")
    print("\n".join(head + total))
    if "--bugs" in sys.argv:
        for b in BUGS:
            p, text = bug_file(b, data, runs[0])
            if p.exists():
                now = p.read_text(encoding="utf-8")
                top = now.split(FACTS)[0]
                if "--refresh" not in sys.argv:
                    print(f"Giữ nguyên {p.name} (đã có)")
                elif now.count(FACTS) != 1 or top.count(SV) != 6:
                    print(f"Giữ nguyên {p.name} (SV đã viết)")
                else:
                    p.write_text(top + FACTS + text.split(FACTS)[1], encoding="utf-8", newline="\n")
                    print(f"Đã làm mới {p.name}")
            else:
                p.write_text(text, encoding="utf-8", newline="\n")
                print(f"Đã tạo {p.name}")


if __name__ == "__main__":
    main()

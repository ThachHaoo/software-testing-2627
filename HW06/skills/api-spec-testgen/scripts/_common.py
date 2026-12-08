"""Hàm dùng chung cho các script của skill api-spec-testgen (chỉ thư viện chuẩn)."""
import json
import re
import sys
import tomllib
from pathlib import Path

for _s in (sys.stdout, sys.stderr):  # Windows: in tiếng Việt khi output bị chuyển hướng
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SKILL = Path(__file__).resolve().parent.parent
PLACEHOLDER = "<SV"          # mọi ô chờ SV đều bắt đầu bằng chuỗi này
SKIP = "bỏ qua (demo)"       # ô SV bỏ qua: cảnh báo khi demo = true, lỗi với API thật
ALL_SEC = [f"SEC-0{i}" for i in range(1, 8)]
GROUP_CODE = {"domain": "DOM", "state": "STA", "security": "SEC", "schema": "SCH"}
# Phần tạo nên ý nghĩa của TC: không được đổi sau khi đã khoá ở bước 5.
LOCKED = ("title", "group", "source", "request", "expected_text", "expect", "enabled")


def die(msg):
    print(f"DỪNG: {msg}")
    raise SystemExit(1)


def load_api(api_dir):
    api_dir = Path(api_dir)
    p = api_dir / "api.toml"
    if not p.exists():
        die(f"không có {p}")
    api = tomllib.loads(p.read_text(encoding="utf-8"))
    for k in ("name", "prefix", "method", "endpoint", "fr"):
        if not api.get(k):
            die(f"{p}: thiếu '{k}'")
    api.setdefault("sec", [])
    api.setdefault("sec_na", {})
    api.setdefault("min_tc", 35)
    api.setdefault("min_sv", 5)
    api.setdefault("demo", False)
    if not isinstance(api["demo"], bool):
        die(f"{p}: demo phải là true hoặc false")
    if "out" in api and not api["demo"]:
        die(f"{p}: 'out' chỉ dùng khi demo = true")
    return api


def out_root(api_dir):
    """Nơi ghi bản đóng băng và collection: thư mục bài; chế độ demo: <api-dir>/<out>, mặc định _out."""
    d, api = Path(api_dir).resolve(), load_api(api_dir)
    if not api["demo"]:
        return d.parent
    root = (d / api.get("out", "_out")).resolve()
    if root == d or not root.is_relative_to(d):
        die(f"demo: thư mục đầu ra {root} phải nằm trong {d}")
    return root


def load_tc(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        die(f"không có {path}")
    except json.JSONDecodeError as e:
        die(f"{path} không phải JSON hợp lệ: {e}")


def frozen_dir(api_dir):
    return out_root(api_dir) / "appendix" / "ai-outputs"


def latest_frozen(api_dir, step):
    """Bản tc.json đóng băng mới nhất của một bước; None nếu chưa có."""
    name = Path(api_dir).resolve().name
    files = sorted(frozen_dir(api_dir).glob(f"{name}_step{step}_*_tc.json"))
    return files[-1] if files else None


def enabled(tc):
    return tc.get("enabled", True)


def locked_view(tc):
    v = {k: tc.get(k) for k in LOCKED}
    v["enabled"] = enabled(tc)
    v["verify_expect"] = [s["expect"] for s in tc.get("verify", [])]
    return v


# --- bảng Markdown -------------------------------------------------------
def md_cell(v):
    return str(v).replace("\\", "\\\\").replace("|", "\\|").replace("\r", "").replace("\n", "<br>")


def md_split(line):
    """Tách một dòng bảng thành ô, hiểu \\| và \\\\ (ngược với md_cell)."""
    cells, cur, i = [], "", 0
    s = line.strip()
    s = s[1:] if s.startswith("|") else s
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s) and s[i + 1] in "|\\":
            cur += s[i + 1]
            i += 2
            continue
        if s[i] == "|":
            cells.append(cur.strip())
            cur = ""
        else:
            cur += s[i]
        i += 1
    if cur.strip():
        cells.append(cur.strip())
    return cells


def md_rows(text, id_regex):
    """{mã: [ô…]} cho mọi dòng bảng có ô đầu khớp id_regex; báo mã trùng."""
    rows, dup = {}, []
    for line in text.splitlines():
        if line.lstrip().startswith("|"):
            c = md_split(line)
            if c and re.fullmatch(id_regex, c[0]):
                if c[0] in rows:
                    dup.append(c[0])
                rows[c[0]] = c
    return rows, dup


# --- tóm tắt người đọc được ----------------------------------------------
def short_json(v):
    return v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)


def request_text(tc):
    r = tc["request"]
    auth = r["auth"] if isinstance(r["auth"], str) else short_json(r["auth"])
    s = f"{r['method']} {r['path']} · auth={auth}"
    if r.get("headers"):
        s += f" · headers={short_json(r['headers'])}"
    if "raw_body" in r:
        s += f" · raw: {r['raw_body']}"
    elif "body" in r:
        s += f" · body: {short_json(r['body'])}"
    if tc.get("vars"):
        s += f" · biến: {short_json(tc['vars'])}"
    return s


def expect_text(e):
    out = ["status " + "/".join(map(str, e["status"]))]
    for j in e.get("json", []):
        out.append(f"{j['path'] or '(body)'} {j['op']}" + (f" {short_json(j['value'])}" if "value" in j else ""))
    if "schema" in e:
        out.append("schema " + short_json(e["schema"]))
    if e.get("headers"):
        out.append("header " + short_json(e["headers"]))
    for s in e.get("body_not_contains", []):
        out.append(f"body không chứa {s!r}")
    if "max_ms" in e:
        out.append(f"≤ {e['max_ms']} ms")
    return "; ".join(out)

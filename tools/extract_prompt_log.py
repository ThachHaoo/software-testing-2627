#!/usr/bin/env python3
"""
Trích prompt log từ transcript Claude Code (.jsonl) sang Markdown theo format HW01.

Script KHÔNG dùng AI: chỉ đọc transcript và chép nguyên văn prompt + output.
Các cột cần đánh giá của sinh viên (Section, Mục đích, Xử lý) lấy từ file ghi chú
TOML do sinh viên tự viết; chỗ nào chưa có thì để `[...]`.

Cách dùng:
  python extract_prompt_log.py SESSION.jsonl [SESSION2.jsonl ...] \
      --notes HW02/appendix/prompt_log_notes.toml \
      --extra HW02/appendix/prompt_log_extra.toml \
      --since 2026-10-12 --title "Prompt Log – HW02" \
      --name "Lê Tấn Hiệp" --mssv 23120255 \
      -o HW02/appendix/A_prompt_log.md

  # Liệt kê lượt (không ghi file) để biết số #n trước khi viết ghi chú:
  python extract_prompt_log.py SESSION.jsonl --list
  # Kèm commit đầu tiên sau mỗi lượt, ghi ra file (-o) để gom khoá khoảng:
  python extract_prompt_log.py SESSION.jsonl --list --commits -o HW02/appendix/prompt_log_turns.txt

Transcript của Claude Code nằm ở:
  Windows : %USERPROFILE%\\.claude\\projects\\<thư-mục-dự-án>\\<session-id>.jsonl
  macOS/Linux: ~/.claude/projects/<thư-mục-dự-án>/<session-id>.jsonl

File ghi chú (TOML, Python 3.11+ đọc được không cần cài thêm). Khoá là giờ của lượt (in bởi --list;
lượt thứ k trong cùng phút thêm "#k"), hoặc số thứ tự [n] (cách cũ; khoá giờ được ưu tiên).
Đổi khoá số sang khoá giờ: thêm --migrate-notes.
  ["2026-10-12 21:20"]
  section  = "Toàn bài"
  muc_dich = "Đưa context bài tập cho AI"
  xu_ly    = "Đọc và gửi tiếp đề bài"
  ai_output_file = "appendix/ai-outputs/xxx.md"   # tuỳ chọn
  dinh_kem = "file đề bài"                         # tuỳ chọn, ghi đè tên file tự nhận
Khoá khoảng (hai đầu tính cả, theo phút) áp cho mọi lượt trong khoảng; khoá giờ/số ghi đè từng trường:
  ["2026-10-19 16:00 .. 2026-10-19 17:30"]
  section  = "A_FR01 bước 1"

File lượt ngoài Claude Code (Gemini, ChatGPT…), cùng được đánh số theo thời gian:
  [[entry]]
  time   = "2026-10-20T09:15"        # giờ địa phương
  tool   = "Gemini Flash"
  source = "Chép tay từ giao diện …"   # tuỳ chọn, hiện thành dòng "*Nguồn:*" dưới tiêu đề lượt
Trường tuỳ chọn khác của ghi chú:
  nguon_luot   = "claude.ai"   # khoá (thường là khoá khoảng) chỉ áp cho lượt có nguồn này ("claude.ai" | "claude-code" | "extra")
  ghi_chu_model = "…"          # hiện thành dòng "*Ghi chú model:*" dưới tiêu đề lượt (cột model giữ nguyên)
  prompt = '''...'''
  output = '''...'''
"""
import argparse
import glob
import datetime as dt
import json
import re
import sys
from pathlib import Path

try:
    import tomllib  # Python 3.11+
except ModuleNotFoundError:  # pragma: no cover
    tomllib = None

LOCAL_TZ = dt.timezone(dt.timedelta(hours=7))  # Asia/Saigon

MODEL_RE = re.compile(r"claude-(opus|sonnet|haiku|fable|mythos)-(\d+)(?:-(\d{1,2}))?(?!\d)")

SYS_BLOCK = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
ATTACH_RE = re.compile(r"\[Attachment from earlier in this conversation: file [0-9a-f-]+(?: \((?P<name>[^)]+)\))?[^\]]*\]")
UPLOAD_RE = re.compile(r'@"[^"]*?/(?:[0-9a-f]{8}-)?(?P<name>[^/"]+)"')
SKIP_PREFIXES = (
    "Base directory for this skill",                     # nội dung skill được nạp
    "The files from earlier in this conversation",       # thông báo hệ thống giao file
    "Caveat: The messages below were generated",
    "<command-name>", "<local-command-stdout>",          # lệnh cục bộ (/add-dir, /compact…): không gửi cho AI
    "This session is being continued from a previous conversation",  # tóm tắt do hệ thống nén ngữ cảnh tạo
)
NO_MODEL = "Claude (không rõ model)"
NO_TEXT = "(chỉ gửi tệp đính kèm, không có chữ)"
# skill/slash command gửi cho AI: <command-message>x</command-message><command-name>/x</command-name><command-args>y</command-args>
CMD_RE = re.compile(r"<command-message>.*?</command-message>\s*<command-name>(?P<name>[^<]*)</command-name>"
                    r"\s*(?:<command-args>(?P<args>.*?)</command-args>)?", re.S)
PASTE_TAG = re.compile(r"</?pasted_content\b[^>]*>")
# lệnh dựng sẵn của Claude Code chạy cục bộ, không phải prompt gửi cho AI (dạng <command-message> cũng có)
LOCAL_CMD = re.compile(r"^/(compact|clear|add-dir|model|config|cost|help|status|memory|resume|exit|login|logout|context|skills|fast)\b")


def model_label(model_id: str) -> str:
    """claude-opus-5-5 -> Claude Opus 5.5; claude-sonnet-4-6 -> Claude Sonnet 4.6."""
    m = MODEL_RE.search(model_id or "")
    if not m:
        return model_id or "Claude"
    ver = m.group(2) + (f".{m.group(3)}" if m.group(3) else "")
    return f"Claude {m.group(1).capitalize()} {ver}"


def parse_ts(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(LOCAL_TZ)


def text_of(content):
    """Trả về (text, has_tool_result) từ content của message user."""
    if isinstance(content, str):
        return content, False
    parts, tool = [], False
    for b in content:
        if b.get("type") == "text":
            parts.append(b.get("text", ""))
        elif b.get("type") == "tool_result":
            tool = True
    return "\n".join(parts), tool


def clean_prompt(raw: str):
    """Bỏ khối hệ thống; tách tên file đính kèm; slash command → "/x y"; bỏ thẻ pasted_content, giữ nội dung."""
    attachments = [m.group("name") for m in ATTACH_RE.finditer(raw) if m.group("name")]
    attachments += [m.group("name") for m in UPLOAD_RE.finditer(raw)]
    txt = SYS_BLOCK.sub("", raw)
    txt = ATTACH_RE.sub("", txt)
    txt = UPLOAD_RE.sub("", txt)
    txt = CMD_RE.sub(lambda m: " ".join(x for x in (m.group("name").strip(), (m.group("args") or "").strip()) if x), txt)
    txt = PASTE_TAG.sub("", txt)
    return txt.strip(), attachments


def load_claude_ai_export(path: Path, keep_no_text=False):
    """Hội thoại claude.ai lấy từ bản xuất dữ liệu (conversations.json: một object có chat_messages, hoặc list các object).
    Mỗi tin 'human' = một lượt: text block + nội dung dán kèm (attachments.extracted_content), tên file → attachments.
    Tin 'assistant': text block + SendUserMessage → output. Bản xuất không ghi model → NO_MODEL.
    keep_no_text: tin chỉ có tệp đính kèm cũng là một lượt (không thì bị bỏ, output gộp vào lượt trước)."""
    data = json.loads(path.read_text(encoding="utf-8"))
    convs = data if isinstance(data, list) else [data]
    turns = []
    for conv in convs:
        cur = None
        for m in sorted(conv.get("chat_messages", []), key=lambda x: x["created_at"]):
            blocks = m.get("content") or []
            if m.get("sender") == "human":
                text = "\n".join(b.get("text", "") for b in blocks if b.get("type") == "text") or m.get("text", "")
                pasted = [a.get("extracted_content") for a in m.get("attachments", []) if a.get("extracted_content")]
                if pasted:
                    text = text + "".join(f"\n\n{p}" for p in pasted)
                prompt, att = clean_prompt(text)
                att += [f["file_name"] for f in m.get("files", []) if f.get("file_name")]
                att += [b["title"] for b in blocks if b.get("type") == "document" and b.get("title") and b["title"] not in att]
                if not prompt and keep_no_text and att:
                    prompt = NO_TEXT
                if not prompt:
                    continue
                cur = {"time": parse_ts(m["created_at"]), "tool": NO_MODEL, "models": [], "prompt": prompt,
                       "attachments": att, "output": [], "files": [], "origin": "claude.ai"}
                turns.append(cur)
            elif m.get("sender") == "assistant" and cur is not None:
                for b in blocks:
                    if b.get("type") == "text" and (b.get("text") or "").strip():
                        cur["output"].append(b["text"].strip())
                    elif b.get("type") == "tool_use" and b.get("name") == "SendUserMessage":
                        msg = (b.get("input") or {}).get("message")
                        if msg:
                            cur["output"].append(str(msg).strip())
    return turns


def load_session(path: Path, keep_no_text=False):
    """Gom transcript thành danh sách lượt {time, tool, prompt, attachments, output, files}."""
    if path.suffix == ".json":
        return load_claude_ai_export(path, keep_no_text)
    turns, cur, pending_attach = [], None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("isSidechain"):  # bỏ hội thoại của subagent
            continue
        t = d.get("type")
        if t == "user":
            raw, is_tool = text_of(d["message"].get("content", ""))
            if is_tool and not raw.strip():
                continue
            if d.get("isMeta") or raw.lstrip().startswith(SKIP_PREFIXES):
                continue
            prompt, att = clean_prompt(raw)
            if LOCAL_CMD.match(prompt):
                continue
            if not prompt:  # tin nhắn chỉ để giao file: giữ tên file cho lượt kế tiếp
                pending_attach += att
                continue
            cur = {"time": parse_ts(d["timestamp"]), "tool": NO_MODEL, "models": [], "prompt": prompt, "origin": "claude-code",
                   "attachments": pending_attach + att, "output": [], "files": []}
            pending_attach = []
            turns.append(cur)
        elif t == "assistant" and cur is not None:
            msg = d.get("message", {})
            label = model_label(msg.get("model", ""))
            if msg.get("model") and not msg["model"].startswith("<") and label not in cur["models"]:
                cur["models"].append(label)
            cur["tool"] = " + ".join(cur["models"]) or NO_MODEL
            for b in msg.get("content", []):
                if b.get("type") == "text" and b.get("text", "").strip():
                    cur["output"].append(b["text"].strip())
                elif b.get("type") == "tool_use":
                    inp = b.get("input", {})
                    if b.get("name") in ("Write",) and inp.get("file_path"):
                        cur["files"].append(inp["file_path"])
                    if b.get("name") == "SendUserMessage" and inp.get("message"):
                        cur["output"].append(inp["message"].strip())
                    if b.get("name") == "SendUserFile":
                        cur["files"] += inp.get("files", [])
    return turns


BASE_HEAD = re.compile(r"^## (?P<lab>#\d+|C\d+) \| (?P<time>\d\d:\d\d \d\d/\d\d/\d{4}) \| (?P<tool>.*?) \| ")


def load_base_log(spec):
    """Lượt Claude Code (#n) đọc lại từ một bản log đã commit, spec = "<commit>:<đường dẫn log>" (cú pháp git show).
    Dùng khi transcript gốc không còn ở máy đang làm: #n cũ giữ nguyên, lượt mới đánh số tiếp.
    Ghi chú SV (Section/Mục đích/Xử lý) không lấy từ bản cũ mà áp lại từ --notes. Giờ chỉ chính xác tới phút."""
    import subprocess
    r = subprocess.run(["git", "-C", str(Path(__file__).resolve().parents[1]), "show", spec],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit(f"Không đọc được log nền {spec}: {r.stderr.strip()}")
    turns, cur, field, lines = [], None, None, iter(r.stdout.split("\n"))
    for line in lines:
        m = BASE_HEAD.match(line)
        if m:
            cur = {"lab": m["lab"], "time": dt.datetime.strptime(m["time"], "%H:%M %d/%m/%Y").replace(tzinfo=LOCAL_TZ),
                   "tool": m["tool"], "prompt": "", "attachments": [], "output": [], "files": [], "origin": "claude-code"}
            turns.append(cur)
        elif cur is None:
            continue
        elif line in ("**Prompt:**", "**Output:**"):
            field = line
        elif field and re.fullmatch(r"`{3,}", line):  # khối nguyên văn: chép tới đúng hàng rào đóng
            body = []
            for b in lines:
                if b == line:
                    break
                body.append(b)
            else:
                sys.exit(f"Log nền {spec}: khối của {cur['lab']} không đóng")
            if field == "**Prompt:**":
                cur["prompt"] = "\n".join(body)
            else:
                cur["output"] = ["\n".join(body)]
            field = None
        elif line.startswith("*Đính kèm:* "):
            cur["attachments"] = re.findall(r"`([^`]+)`", line)
        elif line.startswith("*File AI ghi/gửi trong lượt này:* "):
            cur["files"] = re.findall(r"`([^`]+)`", line)
    # log chỉ ghi tới phút: lượt #n đứng sau lượt C cùng phút → đặt cuối phút để giữ thứ tự cũ
    for prev, t in zip(turns, turns[1:]):
        if t["lab"][0] == "#" and prev["time"].replace(second=0) == t["time"] and (prev["lab"][0] == "C" or prev["time"].second):
            t["time"] = t["time"].replace(second=59)
    turns = [t for t in turns if t["lab"].startswith("#")]
    if [t["lab"] for t in turns] != [f"#{i}" for i in range(1, len(turns) + 1)] or not turns:
        sys.exit(f"Log nền {spec}: dãy #n không liên tục từ #1")
    return turns


def load_toml(path):
    if not path:
        return {}
    if tomllib is None:
        sys.exit("Cần Python 3.11+ để đọc file .toml")
    p = Path(path)
    return tomllib.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def fence(body: str) -> str:
    longest = max((len(m) for m in re.findall(r"`{3,}", body)), default=2)
    f = "`" * max(3, longest + 1)
    return f"{f}\n{body}\n{f}"


def labels(turns, sep=False):
    """Nhãn lượt: #1, #2… theo thời gian. sep: lượt claude.ai đánh số riêng C1, C2…; #n chỉ đếm các lượt còn lại."""
    out, n, c = [], 0, 0
    for t in turns:
        if sep and t.get("origin") == "claude.ai":
            c += 1
            out.append(f"C{c}")
        else:
            n += 1
            out.append(f"#{n}")
    return out


def time_keys(turns, sep=False):
    """Khoá giờ cho ghi chú: "2026-10-19 16:10"; lượt thứ k trong cùng phút → "2026-10-19 16:10#k".
    Không đổi khi thêm/bớt lượt ở chỗ khác, khác với số thứ tự #n.
    sep: khoá của lượt claude.ai có tiền tố "C " ("C 2026-10-19 16:10"), đếm k riêng."""
    keys, seen = [], {}
    for t in turns:
        base = ("C " if sep and t.get("origin") == "claude.ai" else "") + f"{t['time']:%Y-%m-%d %H:%M}"
        seen[base] = seen.get(base, 0) + 1
        keys.append(base if seen[base] == 1 else f"{base}#{seen[base]}")
    return keys


RANGE_SEP = ".."


def parse_ranges(notes):
    """Khoá khoảng "YYYY-MM-DD HH:MM .. YYYY-MM-DD HH:MM" → [(đầu, cuối, ghi chú)], hai đầu tính cả."""
    ranges = []
    for k, v in notes.items():
        if RANGE_SEP not in k:
            continue
        try:
            a, b = (dt.datetime.strptime(x.strip(), "%Y-%m-%d %H:%M") for x in k.split(RANGE_SEP))
        except ValueError:
            sys.exit(f'Khoá khoảng sai cú pháp: ["{k}"] — cần "YYYY-MM-DD HH:MM .. YYYY-MM-DD HH:MM"')
        if a > b:
            sys.exit(f'Khoá khoảng ngược: ["{k}"]')
        ranges.append((a, b, v))
    return ranges


def note_for(notes, keys, i, turns=None, ranges=(), labs=None):
    """Ưu tiên khoá giờ, sau đó số thứ tự (1-based). Khoá khoảng cho giá trị mặc định từng trường;
    khoá giờ/số ghi đè từng trường. Nhiều khoảng chứa cùng lượt → gộp, khoảng hẹp hơn ghi đè từng trường của khoảng rộng hơn."""
    single = notes.get(keys[i - 1]) or notes.get(labs[i - 1].lstrip("#") if labs else str(i), {})
    if not ranges:
        return single
    t = turns[i - 1]["time"].replace(tzinfo=None, second=0, microsecond=0)
    origin = turns[i - 1].get("origin", "extra")
    hits = [r for r in ranges if r[0] <= t <= r[1] and r[2].get("nguon_luot", origin) == origin]
    if not hits:
        return single
    # gộp mọi khoảng chứa lượt: khoảng rộng trước, hẹp sau (hẹp ghi đè từng trường) → trường chỉ có ở khoảng rộng
    # (vd ghi_chu_model của khoảng claude.ai) không bị mất khi lượt cũng nằm trong khoảng hẹp hơn
    merged = {}
    for r in sorted(hits, key=lambda r: r[1] - r[0], reverse=True):
        merged.update(r[2])
    return {**merged, **single}


def warn_unmatched(notes, keys, turns, ranges, labs):
    """In ra stderr mọi khoá ghi chú không khớp lượt nào (kể cả khoá gõ sai cú pháp)."""
    times = [(t["time"].replace(tzinfo=None, second=0, microsecond=0), t.get("origin", "extra")) for t in turns]
    used_ranges = {id(r[2]) for r in ranges if any(r[0] <= x <= r[1] and r[2].get("nguon_luot", o) == o for x, o in times)}
    for k, v in notes.items():
        if RANGE_SEP in k:
            ok = id(v) in used_ranges
        else:
            ok = k in keys or k in {x.lstrip("#") for x in labs}
        if not ok:
            print(f'Cảnh báo: khoá ghi chú ["{k}"] không khớp lượt nào', file=sys.stderr)


STEP_RE = re.compile(r"HW02\[[A-D]-FR\d\d\] \d/7")


def suggest_ranges(turns, cms, gap_min=60, sep=False):
    """Khoảng gợi ý để gom ghi chú: tách khi tiền tố bước của commit kế tiếp (HW02[X-FRnn] k/7) đổi,
    hoặc khi hai lượt liền nhau cách > gap_min phút. Chỉ là dữ kiện; không điền section/mục đích/xử lý."""
    def prefix(c):
        if not c:
            return "(chưa có commit)"
        m = STEP_RE.search(c[2])
        return m.group(0) if m else c[2].split(":")[0]
    ranges, labs = [], labels(turns, sep)
    for i, (t, c) in enumerate(zip(turns, cms)):
        p = prefix(c)
        if not ranges or p != ranges[-1]["p"] or (t["time"] - turns[i - 1]["time"]).total_seconds() > gap_min * 60:
            ranges.append({"p": p, "idx": []})
        ranges[-1]["idx"].append(i)
    out = [f"# Khoảng gợi ý ({len(ranges)} khoảng; tách khi tiền tố bước của commit kế tiếp đổi hoặc hai lượt cách > {gap_min} phút)",
           "# khoá khoảng | số lượt | #đầu–#cuối | model | commit kế tiếp đầu / cuối"]
    for r in ranges:
        a, b = turns[r["idx"][0]], turns[r["idx"][-1]]
        models = sorted({m for i in r["idx"] for m in turns[i]["tool"].split(" + ")})
        c0, c1 = cms[r["idx"][0]], cms[r["idx"][-1]]
        fmt = lambda c: f"{c[0]} {c[2][:50]}" if c else "(chưa có)"
        groups = [[labs[i] for i in r["idx"] if labs[i][0] == p] for p in "#C"]
        span = ", ".join(f"{g[0]}–{g[-1]}" for g in groups if g)
        out.append(f'["{a["time"]:%Y-%m-%d %H:%M} .. {b["time"]:%Y-%m-%d %H:%M}"] | {len(r["idx"])} | '
                   f'{span} | {", ".join(models)} | {fmt(c0)} / {fmt(c1)}')
    return "\n".join(out) + "\n"


def commits_after(turns, repo="."):
    """Với mỗi lượt: commit đầu tiên có giờ commit sau giờ lượt → (hash ngắn, message) hoặc None."""
    import subprocess
    r = subprocess.run(["git", "-C", repo, "log", "--all", "--format=%h%x09%cI%x09%s"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit(f"git log lỗi: {r.stderr.strip()}")
    cs = []
    for line in r.stdout.splitlines():
        h, ts, msg = line.split("\t", 2)
        cs.append((dt.datetime.fromisoformat(ts).astimezone(LOCAL_TZ), h, msg))
    cs.sort()
    out = []
    for t in turns:
        nxt = next((c for c in cs if c[0] > t["time"]), None)
        out.append((nxt[1], f"{nxt[0]:%H:%M %d/%m}", nxt[2]) if nxt else None)
    return out


def migrate_notes(path, turns):
    """Đổi tiêu đề bảng [n] trong file notes thành ["<khoá giờ>"]; giữ nguyên nội dung và chú thích."""
    keys = time_keys(turns)
    p = Path(path)
    txt = p.read_text(encoding="utf-8")

    def sub(m):
        n = int(m.group(1))
        if not 1 <= n <= len(keys):
            sys.exit(f"[{n}] vượt quá {len(keys)} lượt hiện có — không đổi file")
        return f'["{keys[n - 1]}"]'
    new, cnt = re.subn(r"(?m)^\[(\d+)\]\s*$", sub, txt)
    p.write_text(new, encoding="utf-8")
    print(f"Đổi {cnt} khoá số sang khoá giờ trong {path}")


SEP_NOTE = (">\n> Cách đánh số: `#n` là lượt Claude Code, `C<n>` là lượt của phiên thảo luận claude.ai; hai dãy đánh số riêng, "
            "các lượt xếp chung theo thời gian. Bản xuất dữ liệu claude.ai không ghi model.")


def render(turns, notes, args):
    sep = args.separate_claude_ai
    keys, labs = time_keys(turns, sep), labels(turns, sep)
    ranges = parse_ranges(notes)
    warn_unmatched(notes, set(keys), turns, ranges, labs)
    tools = sorted({m for t in turns for m in t["tool"].split(" + ")})
    out = [f"# {args.title}",
           f"**Họ tên:** {args.name} | **MSSV:** {args.mssv} | **Công cụ AI:** {', '.join(tools)}",
           "",
           "> Prompt và output được trích tự động, nguyên văn, từ transcript của công cụ AI bằng script "
           "`tools/extract_prompt_log.py` (không qua AI). Section, Mục đích và Xử lý do em tự ghi.",
           *([SEP_NOTE] if sep else []),
           *([f">\n> Các lượt #1–#{args.base_count} lấy lại nguyên văn từ bản log đã commit `{args.base_log.split(':')[0]}` "
              "(transcript gốc ở nơi làm việc cũ); các lượt Claude Code sau đó trích từ transcript ở nơi làm việc mới."]
             if args.base_log else []), "", "---", ""]
    for i, t in enumerate(turns, 1):
        n = note_for(notes, keys, i, turns, ranges, labs)
        out.append(f"## {labs[i - 1]} | {t['time']:%H:%M %d/%m/%Y} | {t['tool']} | {n.get('section', '[...]')}")
        if t.get("source"):
            out.append(f"*Nguồn:* {t['source']}")
        if n.get("ghi_chu_model"):
            out.append(f"*Ghi chú model:* {n['ghi_chu_model']}")
        out.append(f"**Mục đích:** {n.get('muc_dich', '[...]')}")
        out += ["", "**Prompt:**", fence(t["prompt"])]
        if n.get("dinh_kem"):
            out.append(f"*Đính kèm:* {n['dinh_kem']}")
        elif t["attachments"]:
            out.append("*Đính kèm:* " + ", ".join(f"`{a}`" for a in dict.fromkeys(t["attachments"])))
        out += ["", "**Output:**"]
        if n.get("ai_output_file"):
            out.append(f"File do AI tạo, lưu nguyên bản tại `{n['ai_output_file']}`.")
        out.append(fence("\n\n".join(t["output"]) or "(không có output dạng văn bản)"))
        if t["files"]:
            out.append("*File AI ghi/gửi trong lượt này:* " + ", ".join(f"`{Path(f).name}`" for f in dict.fromkeys(t["files"])))
        out += ["", f"**Xử lý:** {n.get('xu_ly', '[...]')}", "", "---", ""]
    by_tool = {}
    for lab, t in zip(labs, turns):
        for m in t["tool"].split(" + "):
            by_tool.setdefault(m, []).append(lab)
    parts = [f"{k} {len(v)} lượt ({', '.join(v)})" for k, v in by_tool.items()]
    mixed = sum(1 for t in turns if " + " in t["tool"])
    note = f" {mixed} lượt có output từ hơn một model nên được đếm ở cả hai." if mixed else ""
    out.append(f"**Tổng:** {len(turns)} lượt; " + "; ".join(parts) + "." + note)
    return "\n".join(out) + "\n"


def parse_bound(s, end):
    """'YYYY-MM-DD' hoặc 'YYYY-MM-DD HH:MM' → mốc giờ địa phương.
    end=False: đầu ngày / đầu phút (tính cả). end=True: mốc mở ngay sau ngày / phút đó."""
    s = s.strip()
    if len(s) <= 10:
        d = dt.datetime.combine(dt.date.fromisoformat(s), dt.time())
        step = dt.timedelta(days=1)
    else:
        d = dt.datetime.strptime(s.replace("T", " "), "%Y-%m-%d %H:%M")
        step = dt.timedelta(minutes=1)
    d = d.replace(tzinfo=LOCAL_TZ)
    return d + step if end else d


def apply_exclude(turns, excl, sep=False):
    """Bỏ lượt theo danh sách khoá: "YYYY-MM-DD HH:MM", "YYYY-MM-DD HH:MM#k" (khoá giờ tính trên danh sách
    trước khi bỏ) hoặc khoảng "A .. B" (theo phút, hai đầu tính cả). Khoá không khớp lượt nào → cảnh báo."""
    if not excl:
        return turns
    keys = time_keys(turns, sep)
    ranges = []
    for e in excl:
        if RANGE_SEP in e:
            ranges += [(a, b, e) for a, b, _ in parse_ranges({e: {}})]
    singles = {e.strip() for e in excl if RANGE_SEP not in e}
    keep, used = [], set()
    for t, k in zip(turns, keys):
        m = t["time"].replace(tzinfo=None, second=0, microsecond=0)
        hit = [r[2] for r in ranges if r[0] <= m <= r[1]] + ([k] if k in singles else [])
        if hit:
            used.update(hit)
        else:
            keep.append(t)
    for e in excl:
        if e.strip() not in used and e not in used:
            print(f'cảnh báo: exclude "{e}" không khớp lượt nào', file=sys.stderr)
    return keep


def collect(paths, extra=None, since=None, until=None, exclude=(), sep=False, base=None):
    """Đọc mọi transcript + extra, bỏ lượt trùng, xếp theo giờ, lọc since/until/exclude.
    base: lượt Claude Code từ log nền; transcript Claude Code chỉ lấy lượt sau phút của lượt nền cuối."""
    turns = [t for s in paths for t in load_session(Path(s), keep_no_text=sep)]
    if base:
        cut = max(t["time"] for t in base).replace(second=0) + dt.timedelta(minutes=1)
        turns = base + [t for t in turns if t["origin"] != "claude-code" or t["time"] >= cut]
    for e in load_toml(extra).get("entry", []):
        turns.append({"time": dt.datetime.fromisoformat(e["time"]).replace(tzinfo=LOCAL_TZ),
                      "tool": e["tool"], "prompt": e["prompt"].strip(), "attachments": e.get("attachments", []),
                      "output": [e["output"].strip()], "files": [], "source": e.get("source", "")})
    for t in turns:
        t["tool"] = t.get("tool") or NO_MODEL
    # phiên tiếp nối (resume/fork) chép lại lịch sử phiên cũ → bỏ lượt trùng giờ + prompt, giữ bản có nhiều output hơn
    uniq = {}
    for t in turns:
        k = (t["time"], t["prompt"])
        if k not in uniq or len("".join(t["output"])) > len("".join(uniq[k]["output"])):
            uniq[k] = t
    turns = list(uniq.values())
    turns.sort(key=lambda t: t["time"])
    if since:
        lo = parse_bound(since, end=False)
        turns = [t for t in turns if t["time"] >= lo]
    if until:
        hi = parse_bound(until, end=True)
        turns = [t for t in turns if t["time"] < hi]
    return apply_exclude(turns, exclude, sep)


def main():
    for s in (sys.stdout, sys.stderr):  # Windows console không mặc định UTF-8
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("sessions", nargs="+", help="file .jsonl hoặc mẫu glob, vd ...\\*.jsonl")
    ap.add_argument("--notes")
    ap.add_argument("--extra")
    ap.add_argument("--since", help="'YYYY-MM-DD' hoặc 'YYYY-MM-DD HH:MM' (giờ Asia/Saigon), bỏ các lượt trước mốc này")
    ap.add_argument("--until", help="'YYYY-MM-DD' (cả ngày) hoặc 'YYYY-MM-DD HH:MM' (cả phút đó), bỏ các lượt sau mốc này")
    ap.add_argument("--exclude", action="append", default=[],
                    help="bỏ lượt theo khoá giờ 'YYYY-MM-DD HH:MM[#k]' hoặc khoảng 'A .. B'; lặp lại được")
    ap.add_argument("--title", default="Prompt Log")
    ap.add_argument("--name", default="Lê Tấn Hiệp")
    ap.add_argument("--mssv", default="23120255")
    ap.add_argument("--list", action="store_true", help="chỉ liệt kê lượt (kèm khoá giờ dùng trong notes)")
    ap.add_argument("--commits", action="store_true", help="cùng --list: in kèm commit đầu tiên sau mỗi lượt")
    ap.add_argument("--migrate-notes",action="store_true", help="đổi khoá [n] trong --notes sang khoá giờ rồi thoát")
    ap.add_argument("--separate-claude-ai", action="store_true", help="lượt claude.ai đánh số riêng C1, C2…; #n giữ cho Claude Code")
    ap.add_argument("--base-log", help="'<commit>:<đường dẫn log>': giữ các lượt #n của bản log đã commit, đánh số tiếp")
    ap.add_argument("-o", "--out")
    args = ap.parse_args()

    paths = sorted({Path(f) for pat in args.sessions for f in (glob.glob(pat) or [pat])})
    base = load_base_log(args.base_log) if args.base_log else None
    args.base_count = len(base or [])
    turns = collect(paths, args.extra, args.since, args.until, args.exclude, args.separate_claude_ai, base)

    if args.migrate_notes:
        if not args.notes:
            sys.exit("Cần --notes")
        migrate_notes(args.notes, turns)
        return

    if args.commits and not args.list:
        sys.exit("--commits chỉ dùng cùng --list")
    if args.list:
        cms = commits_after(turns) if args.commits else [None] * len(turns)
        lines, labs = [], labels(turns, args.separate_claude_ai)
        for i, (t, k, c) in enumerate(zip(turns, time_keys(turns, args.separate_claude_ai), cms)):
            first = t["prompt"].splitlines()[0][:80] if t["prompt"] else ""
            line = f'{labs[i]:<4} ["{k}"]  {t["tool"]:<16} {first}'
            if args.commits:
                line += f"\n      → commit kế tiếp: {c[0]} ({c[1]}) {c[2]}" if c else "\n      → commit kế tiếp: (chưa có)"
            lines.append(line)
        txt = "\n".join(lines) + "\n"
        if args.commits:
            txt = suggest_ranges(turns, cms, sep=args.separate_claude_ai) + "\n" + txt
        if args.out:
            hdr = ("# Danh sách lượt (sinh bởi tools/extract_prompt_log.py --list"
                   + (" --commits" if args.commits else "") + "). Dùng để gom khoá khoảng trong prompt_log_notes.toml.\n"
                   "# Commit kế tiếp = commit đầu tiên có giờ commit sau giờ lượt (git log --all).\n\n")
            Path(args.out).write_text(hdr + txt, encoding="utf-8")
            print(f"Đã ghi danh sách {len(turns)} lượt vào {args.out}")
        else:
            sys.stdout.write(txt)
        return

    md = render(turns, {str(k): v for k, v in load_toml(args.notes).items() if k != "entry"}, args)
    if args.out:
        Path(args.out).write_text(md, encoding="utf-8")
        print(f"Đã ghi {len(turns)} lượt vào {args.out}")
    else:
        sys.stdout.write(md)


if __name__ == "__main__":
    main()

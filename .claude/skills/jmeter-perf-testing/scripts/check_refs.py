#!/usr/bin/env python3
"""Kiểm mọi tham chiếu file:dòng trong output AI (bước 7, 8) TRƯỚC khi đóng băng (F2, E2E lần 3).

Với mỗi tham chiếu dạng `server.js:144` hoặc `database.js:64-71` trong file .md:
  1. file tồn tại: tìm trong <sut-dir>, <sut-dir>/backend, rồi theo tên file trong <sut-dir> (bỏ node_modules, .git);
     không thấy thì thử thư mục chứa file .md và thư mục hiện tại. Không thấy / nhiều file trùng tên → LỆCH;
  2. dòng hợp lệ: 1 ≤ đầu ≤ cuối ≤ số dòng của file, và khoảng dòng không trống hết → nếu không: LỆCH;
  3. nội dung được trích: các đoạn `code` cùng dòng .md (không phải tham chiếu/tên file, dài ≥ 3 ký tự)
     mà xuất hiện nguyên văn ở đâu đó trong file đích được coi là phần trích. Có phần trích mà KHÔNG đoạn nào
     nằm trong khoảng dòng được trỏ → LỆCH (vd ghi `server.js:146` cho `SELECT *` đang ở dòng 144).
     Đoạn code không có trong file (mã đề xuất, mô tả) thì bỏ qua, chỉ kiểm 1 và 2.

So khớp bỏ khác biệt khoảng trắng. Kết quả: bảng OK/LỆCH, thoát 1 nếu có LỆCH.
Usage: python check_refs.py HW05/analysis/08_ai_optimizations.md [...] [--sut-dir ../eshop-sut]
"""
import argparse
import re
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

EXT = r"(?:js|jsx|ts|tsx|mjs|cjs|json|md|py|ps1|sql|html|css|csv|toml|ya?ml)"
REF = re.compile(r"(?<![\w/.\\-])((?:[\w.-]+[/\\])*[\w.-]+\." + EXT + r"):(\d+)(?:-(\d+))?(?![\d\w])")
CODE = re.compile(r"`([^`\n]+)`")
FILE_ONLY = re.compile(r"^(?:[\w.-]+[/\\])*[\w.-]+\." + EXT + r"(?::\d+(?:-\d+)?)?$")
SKIP_DIRS = {"node_modules", ".git"}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


class Resolver:
    def __init__(self, sut_dir, extra):
        self.sut = sut_dir
        self.extra = extra
        self.cache = {}

    def find(self, name, md_dir):
        key = (name, md_dir)
        if key in self.cache:
            return self.cache[key]
        rel = Path(name.replace("\\", "/"))
        res = None
        for base in (self.sut, self.sut / "backend"):
            if (base / rel).is_file():
                res = ([base / rel], None)
                break
        if res is None and len(rel.parts) == 1 and self.sut.is_dir():
            hits = [p for p in self.sut.rglob(rel.name)
                    if p.is_file() and not SKIP_DIRS & set(p.relative_to(self.sut).parts)]
            if len(hits) == 1:
                res = (hits, None)
            elif len(hits) > 1:
                res = (None, "nhiều file trùng tên: " + ", ".join(h.relative_to(self.sut).as_posix() for h in hits))
        if res is None:
            for base in [md_dir, *self.extra]:
                if (base / rel).is_file():
                    res = ([base / rel], None)
                    break
        if res is None:
            res = (None, "không thấy file")
        self.cache[key] = res
        return res


def check_md(md, resolver):
    """Trả danh sách (dòng_md, tham_chiếu, ok, ghi chú)."""
    out = []
    text = md.read_text(encoding="utf-8-sig")
    lines_cache = {}
    for i, line in enumerate(text.splitlines(), 1):
        refs = list(REF.finditer(line))
        if not refs:
            continue
        snippets = [norm(c) for c in CODE.findall(line)]
        snippets = [s for s in snippets if len(s) >= 3 and not FILE_ONLY.match(s) and not REF.search(s)]
        for m in refs:
            name, a, b = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
            ref = m.group(0)
            files, why = resolver.find(name, md.parent)
            if not files:
                out.append((i, ref, False, why))
                continue
            f = files[0]
            if f not in lines_cache:
                lines_cache[f] = f.read_text(encoding="utf-8-sig", errors="replace").splitlines()
            fl = lines_cache[f]
            if not (1 <= a <= b <= len(fl)):
                out.append((i, ref, False, f"ngoài phạm vi: file có {len(fl)} dòng"))
                continue
            chunk = fl[a - 1:b]
            if not any(x.strip() for x in chunk):
                out.append((i, ref, False, "khoảng dòng trống"))
                continue
            whole = norm("\n".join(fl))
            rng = norm("\n".join(chunk))
            quoted = [s for s in snippets if s in whole]
            if quoted and not any(s in rng for s in quoted):
                where = []
                for s in quoted:
                    hit = [str(k) for k, x in enumerate(fl, 1) if s in norm(x)]
                    where.append(f"`{s}` ở dòng {', '.join(hit[:5]) or '(trải nhiều dòng)'}")
                out.append((i, ref, False, "nội dung trích không nằm trong khoảng dòng: " + "; ".join(where)))
                continue
            note = "khớp trích: " + ", ".join(f"`{s}`" for s in quoted if s in rng) if quoted else "file + dòng hợp lệ"
            out.append((i, ref, True, note))
    return out


def run(files, sut_dir, extra=(), quiet=False):
    """In kết quả; trả số tham chiếu LỆCH (dùng chung cho freeze.py)."""
    resolver = Resolver(Path(sut_dir), [Path(p) for p in extra] + [Path.cwd()])
    bad = 0
    for md in files:
        md = Path(md)
        res = check_md(md, resolver)
        nbad = sum(1 for r in res if not r[2])
        bad += nbad
        print(f"## {md.as_posix()}: {len(res)} tham chiếu, {nbad} LỆCH")
        for ln, ref, ok, note in res:
            if ok and quiet:
                continue
            print(f"- dòng {ln}: `{ref}` – {'OK' if ok else 'LỆCH'} – {note}")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--sut-dir", type=Path, default=Path("../eshop-sut"))
    ap.add_argument("--quiet", action="store_true", help="chỉ in tham chiếu LỆCH")
    a = ap.parse_args()
    if not a.sut_dir.is_dir():
        raise SystemExit(f"không thấy thư mục SUT {a.sut_dir} (--sut-dir)")
    bad = run(a.files, a.sut_dir, quiet=a.quiet)
    print(f"Tổng: {bad} LỆCH")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

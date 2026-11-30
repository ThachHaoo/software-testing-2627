#!/usr/bin/env python3
"""Đóng băng output AI của một bước (1 workflow, 2 scenarios, 7 phân tích, 8 đề xuất tối ưu) TRƯỚC khi SV sửa:
chép file vào <out>/step<k><tag>/ (giữ tên), ghi dòng vào <out>/INDEX.md kèm sha256. Không bao giờ ghi đè.
.jmx đóng băng đổi đuôi thành .jmx.txt để không bị mở/chạy nhầm như test plan chính thức.

Bước 7, 8: trước khi chép, chạy check_refs.py trên mọi file .md (file:dòng tồn tại, dòng có nội dung được trích);
có LỆCH thì dừng, KHÔNG đóng băng – sửa output AI rồi chạy lại (F2, E2E lần 3). Chỉ có CẦN XEM (có thể báo nhầm)
thì cũng dừng; người dùng xem từng mục, nếu đúng hết thì chạy lại kèm --refs-reviewed (ghi vào INDEX.md).

Usage: python freeze.py --step 1 --out HW05/appendix/ai-outputs HW05/perf_plan.json [--tag b] [--note "#12"]
       [--sut-dir ../eshop-sut] [--refs-reviewed]
"""
import argparse
import datetime as dt
import hashlib
import shutil
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

RENAME = {".jmx", ".ps1", ".py"}
REF_STEPS = {"7", "8"}  # bước có output trỏ file:dòng của SUT


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--step", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--tag", default="")
    ap.add_argument("--note", default="")
    ap.add_argument("--sut-dir", type=Path, default=Path("../eshop-sut"), help="mã SUT để kiểm file:dòng (bước 7, 8)")
    ap.add_argument("--refs-reviewed", action="store_true",
                    help="người dùng đã xem các mục CẦN XEM của check_refs và xác nhận đúng (không bỏ qua được LỆCH)")
    a = ap.parse_args()
    ref_note = ""
    dst = a.out / f"step{a.step}{a.tag}"
    if dst.exists():
        raise SystemExit(f"{dst} đã tồn tại – không ghi đè bản đóng băng (dùng --tag)")
    for f in a.files:
        if not f.is_file():
            raise SystemExit(f"không thấy {f}")
    if str(a.step) in REF_STEPS:
        mds = [f for f in a.files if f.suffix.lower() == ".md"]
        if mds:
            if not a.sut_dir.is_dir():
                raise SystemExit(f"không thấy thư mục SUT {a.sut_dir} (--sut-dir) – không kiểm được file:dòng, KHÔNG đóng băng")
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            import check_refs
            bad, rev = check_refs.run(mds, a.sut_dir, quiet=True)
            if bad:
                raise SystemExit(f"{bad} tham chiếu file:dòng LỆCH – KHÔNG đóng băng. Sửa output AI rồi chạy lại.")
            if rev and not a.refs_reviewed:
                raise SystemExit(f"{rev} tham chiếu CẦN XEM – KHÔNG đóng băng. Báo người dùng; nếu họ xác nhận đúng hết "
                                 "thì chạy lại kèm --refs-reviewed, nếu sai thì sửa output.")
            ref_note = f" · check_refs: 0 LỆCH, {rev} CẦN XEM" + (" (người dùng đã xác nhận)" if rev else "")
    dst.mkdir(parents=True)
    lines = []
    for f in a.files:
        d = dst / (f.name + ".txt" if f.suffix in RENAME else f.name)
        shutil.copy2(f, d)
        h = hashlib.sha256(d.read_bytes()).hexdigest()[:12]
        lines.append(f"- {dt.datetime.now():%H:%M %d/%m/%Y} · bước {a.step}{a.tag} · `{f.as_posix()}` → "
                     f"`{d.relative_to(a.out).as_posix()}` · sha256 {h} · {a.note}{ref_note}")
        print(f"Đã đóng băng {d}")
    with open(a.out / "INDEX.md", "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()

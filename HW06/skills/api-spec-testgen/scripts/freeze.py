#!/usr/bin/env python3
"""Đóng băng artifact vào <HW>/appendix/ai-outputs/ (ngoài postman/, Newman không nạp). Không ghi đè.
Chế độ demo (api.toml demo = true): vào <api-dir>/_out/appendix/ai-outputs/.

  python freeze.py <api-dir> --step 0|2|3|4b|5 [--note "#12"] [--rebase "lý do SV nêu"]

Bước 0, 2, 3, 5 tự chạy check trước; check FAIL → không đóng băng.
Bước 5 = mốc khoá Expected. Đã có mốc mà phần khoá đổi → từ chối, trừ khi SV yêu cầu --rebase (ghi vào INDEX.md).
"""
import argparse
import datetime as dt
import hashlib
from pathlib import Path

from _common import die, frozen_dir
from check_api_tc import Checker, report

FILES = {"0": "assumptions.md", "2": "tc.json", "3": "tc.json", "4b": "gap_ai_answers.md", "5": "tc.json"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("api_dir", type=Path)
    ap.add_argument("--step", required=True, choices=list(FILES))
    ap.add_argument("--note", default="", help="vd lượt prompt #n")
    ap.add_argument("--rebase", default="", help="chỉ bước 5, chỉ khi SV yêu cầu: lý do đổi phần đã khoá")
    a = ap.parse_args()
    if a.rebase and a.step != "5":
        die("--rebase chỉ dùng cho bước 5")
    if a.step != "4b":
        c = Checker(a.api_dir, ignore_lock=bool(a.rebase))
        if report(c, int(a.step), c.run(int(a.step))):
            die("check chưa PASS, không đóng băng")
    src = a.api_dir / FILES[a.step]
    if not src.exists():
        die(f"không có {src}")
    out, name = frozen_dir(a.api_dir), a.api_dir.resolve().name
    data = src.read_bytes()
    prev = sorted(out.glob(f"{name}_step{a.step}_*_{src.name}"))
    if prev and prev[-1].read_bytes() == data:
        print(f"Không đổi so với {prev[-1].name}, không tạo bản mới")
        return
    if prev and a.step in ("2", "3"):
        print(f"Lưu ý: bước {a.step} đã có {len(prev)} bản; bản mới sẽ là mốc so sánh cho audit")
    out.mkdir(parents=True, exist_ok=True)
    now = dt.datetime.now()
    dst = out / f"{name}_step{a.step}_{now:%Y%m%d-%H%M%S}_{src.name}"
    with open(dst, "xb") as f:  # x = lỗi nếu đã có
        f.write(data)
    line = f"- {now:%H:%M %d/%m/%Y} · `{dst.name}` · bước {a.step} · {a.note or '-'} · sha256 {hashlib.sha256(data).hexdigest()[:12]}"
    if a.rebase:
        line += f" · REBASE: {a.rebase}"
    with open(out / "INDEX.md", "a", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"Đã đóng băng {dst}")


if __name__ == "__main__":
    main()

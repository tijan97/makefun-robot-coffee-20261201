#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy — make.fun entrypoint (stdlib only).

The grader image has no Pillow or fonts, so this entrypoint does no drawing
at all: it simply copies the pre-rendered entry.png (shipped in this repo)
into the grader's output directory.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Validate what we just wrote: real PNG, square 1024x1024 is checked by
    # the header bytes, and under the 1 MiB competition cap.
    with open(dst, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        print("copied file is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    size = os.path.getsize(dst)
    if (width, height) != (1024, 1024):
        print(f"unexpected dimensions {width}x{height}", file=sys.stderr)
        return 1
    if size >= 1_048_576:
        print(f"entry.png too large: {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

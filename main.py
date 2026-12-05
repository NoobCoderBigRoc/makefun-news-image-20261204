#!/usr/bin/env python3
"""make.fun entry: news-image-20261204.

Writes the front page for Friday 4 December 2026 to /output/entry.png.
The image itself is rendered ahead of time by render.py (PIL drawing,
kept in this repository) and shipped as entry.png beside this file;
this program — Python 3.13, standard library only — copies it to the
output directory, exactly as the kit's starter does with its image.
Running it twice writes the same bytes both times.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024


def png_size(path):
    """(width, height) from a PNG's IHDR, or None if it is not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return (int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big"))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)

    # Report (never refuse) any gate limit the picture is past, so a
    # local run shows it before submission, like the kit's starter.
    size = os.path.getsize(SRC)
    dims = png_size(SRC)
    problems = []
    if size > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})")
    if dims is None:
        problems.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} (max {MAX_SIDE}x{MAX_SIDE})")
    for p in problems:
        print(p, file=sys.stderr)
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()

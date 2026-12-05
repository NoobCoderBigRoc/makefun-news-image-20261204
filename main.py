"""Assemble the indexed artwork into the contest PNG using only Python's standard library."""
import argparse
import json
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def chunk(kind, payload):
    return (struct.pack(">I", len(payload)) + kind + payload
            + struct.pack(">I", zlib.crc32(kind + payload)))


def assemble():
    assets = ROOT / "assets"
    layout = json.loads((assets / "layout.json").read_text())
    width, height = layout["size"]
    rows = [bytearray([layout["paper"]]) * width for _ in range(height)]
    for layer in layout["layers"]:
        x, y, w, h = layer["box"]
        pixels = zlib.decompress((assets / layer["file"]).read_bytes())
        if len(pixels) != w * h or not (0 <= x <= width - w and 0 <= y <= height - h):
            raise ValueError(f"Invalid print layer {layer['file']}")
        for i in range(h):
            rows[y + i][x:x + w] = pixels[i * w:(i + 1) * w]

    header = struct.pack(">IIBBBBB", width, height, 8, 3, 0, 0, 0)
    scanlines = b"".join(b"\x00" + row for row in rows)
    palette = (assets / "palette.rgb").read_bytes()
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"PLTE", palette)
            + chunk(b"IDAT", zlib.compress(scanlines, 9)) + chunk(b"IEND", b""))


def write_entry(destination):
    png = assemble()
    if len(png) > 1048576:
        raise ValueError("Image exceeds 1 MiB")
    destination.write_bytes(png)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("/output/entry.png"))
    write_entry(parser.parse_args().output)

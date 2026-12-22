#!/usr/bin/env python3
"""Entry point: copy the pre-rendered picture to the output directory.

The picture itself is drawn procedurally by draw.py (PIL). This script is
stdlib-only so the grader can run it with no dependencies. Before copying it
validates that the source is a real PNG of exactly 1024x1024, so a broken
render fails loudly instead of submitting a bad file.
"""
import os
import shutil
import struct
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def check_png(path: Path) -> None:
    """Raise ValueError unless path is a PNG of exactly 1024x1024."""
    data = path.read_bytes()
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path}: not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError(f"{path}: missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"{path}: expected 1024x1024, got {width}x{height}")
    if len(data) > 1_048_576:
        raise ValueError(f"{path}: {len(data)} bytes exceeds 1 MiB")
    # Full CRC check of every chunk, so a truncated file is caught.
    pos = 8
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError(f"{path}: truncated chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError(f"{path}: truncated {ctype!r} chunk")
        crc_stored = struct.unpack(">I", data[end - 4:end])[0]
        crc_actual = zlib.crc32(ctype + data[pos + 8:pos + 8 + length])
        if crc_actual != crc_stored:
            raise ValueError(f"{path}: bad CRC in {ctype!r} chunk")
        pos = end
        if ctype == b"IEND":
            break


def main() -> int:
    if not SRC.is_file():
        print(f"error: {SRC} not found — run draw.py first", file=sys.stderr)
        return 1
    try:
        check_png(SRC)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SRC, dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

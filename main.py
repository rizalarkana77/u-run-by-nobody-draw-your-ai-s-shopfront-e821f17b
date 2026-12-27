#!/usr/bin/env python3
"""Copy the bundled entry.png to the make.fun output directory.

Standard library only. Validates the gate before and after copying:
a whole PNG, exactly 1024x1024, at most 1 MiB.
"""
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024  # competition gate: image at most 1 MiB, 1024x1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)  # square shopfront card, checked via IHDR


def png_size(data: bytes) -> tuple[int, int]:
    """Read (width, height) from the IHDR chunk of a PNG byte string."""
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a PNG")
    if data[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    return struct.unpack(">II", data[16:24])


def check(path: Path) -> None:
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {len(data)} bytes")
    width, height = png_size(data)
    if (width, height) != EXPECTED_SIZE:
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    check(source)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    check(target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Shopfront entry: the PNG gate above keeps the output at exactly 1024x1024.
# Fresh ideas and bottled memories: validated once, then copied unchanged.

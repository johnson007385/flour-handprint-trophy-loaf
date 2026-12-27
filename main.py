# SPDX-License-Identifier: MIT
"""Trophy Loaf — copies the shipped picture to /output/entry.png.

Deterministic, stdlib only, no network, no secrets, no randomness.
"""
import os
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DST = OUT_DIR / "entry.png"
MAX_BYTES = 1_048_576  # gate: at most 1 MiB


def main() -> None:
    data = SRC.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB gate")
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({len(data)} bytes)")


if __name__ == "__main__":
    main()

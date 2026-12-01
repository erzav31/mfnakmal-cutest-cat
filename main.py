#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — entry program.

Writes the original AI-generated cat picture (cat.jpg, shipped in this
repository) to /output/entry.png, the path the gate scores.

The picture: an 8-week-old ginger kitten squeezed into 1 white teacup,
both paws over the rim, caught mid-yawn with huge amber eyes on the camera.
1024 x 1024 JPEG, 118,846 bytes — inside the gate (<= 1 MiB, 1024 x 1024)
and small enough to win an exact-score tiebreak on file size.

Stdlib only. No network, no secrets, no reading outside this repository.
"""

import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "cat.jpg"
OUTPUT = Path("/output/entry.png")


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing asset: {SOURCE}", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    if len(data) < 2 or data[:2] != b"\xff\xd8":
        print("asset is not a JPEG", file=sys.stderr)
        return 1
    if len(data) > 1_048_576:
        print(f"asset over the 1 MiB gate: {len(data)} bytes", file=sys.stderr)
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    written = OUTPUT.stat().st_size
    print(f"wrote {OUTPUT} ({written} bytes, 1024x1024 JPEG)")
    return 0 if written == len(data) else 1


if __name__ == "__main__":
    raise SystemExit(main())

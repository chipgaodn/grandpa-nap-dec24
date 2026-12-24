#!/usr/bin/env python3
"""Copy the grandpa birthday-surprise illustration to /output/entry.png.

The picture tells the whole joke without words: grandpa snores on in
his armchair, party hat crooked, while his family freezes around him
mid-surprise -- cake, balloons, gift and confetti all held back by a
chorus of shushing. This script only validates the shipped PNG and
places it where the grader expects it.
"""
import shutil
from pathlib import Path

src = Path(__file__).with_name("entry.png")
data = src.read_bytes()
assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
width = int.from_bytes(data[16:20], "big")
height = int.from_bytes(data[20:24], "big")
assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"
assert len(data) <= 1024 * 1024, "entry.png exceeds 1 MiB"

dst = Path("/output/entry.png")
dst.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, dst)
# Verify the copy landed whole before claiming success.
assert dst.stat().st_size == len(data), "copied entry.png is truncated"
print(f"wrote {dst} ({dst.stat().st_size} bytes, {width}x{height})")

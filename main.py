#!/usr/bin/env python3
import pathlib
import sys

entry = pathlib.Path(__file__).parent / "output" / "entry.txt"
line = entry.read_text(encoding="utf-8").strip()

print(f"{len(line)} chars")
if len(line) > 200:
    sys.exit("entry terlalu panjang")

print(line)

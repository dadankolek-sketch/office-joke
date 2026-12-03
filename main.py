#!/usr/bin/env python3
"""Print the joke entry stored in output/entry.txt together with its length.

The entry file can be overridden with --file. Exits with status 1 when the entry
exceeds 200 characters or when the file cannot be found.
"""
import argparse
import pathlib
import sys

DEFAULT_ENTRY = pathlib.Path(__file__).parent / "output" / "entry.txt"
MAX_LEN = 200


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Print the joke entry and its length.")
    parser.add_argument(
        "--file",
        type=pathlib.Path,
        default=DEFAULT_ENTRY,
        help="path to the entry file (default: output/entry.txt)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        line = args.file.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        print(f"file entry tidak ditemukan: {args.file}", file=sys.stderr)
        print("tentukan path lain dengan --file atau buat file tersebut.", file=sys.stderr)
        return 1

    print(f"{len(line)} chars")
    if len(line) > MAX_LEN:
        print(f"entry terlalu panjang (batas {MAX_LEN} karakter)", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

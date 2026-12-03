#!/usr/bin/env python3
"""Print the joke entry stored in output/entry.txt together with its length.

The entry file can be overridden with --file. Exits with status 1 when the entry
exceeds 200 characters or when the file cannot be found.

Beside printing, the entry is written to the directory named by the
MAKEFUN_OUTPUT_DIR environment variable, as entry.txt. When that variable is
unset the default directory /output is used; both are created with parents when
missing. If the directory cannot be created the entry is written to the
repository's own output/ directory instead. Exits with status 1 when the entry
cannot be written to the resolved directory.
"""
import argparse
import os
import pathlib
import sys

DEFAULT_ENTRY = pathlib.Path(__file__).parent / "output" / "entry.txt"
MAX_LEN = 200


def output_dir():
    """Resolve the directory entry.txt is written to, creating it if needed.

    Uses MAKEFUN_OUTPUT_DIR when set, otherwise /output. Falls back to the
    repository's output/ directory when the directory cannot be created.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = pathlib.Path(raw) if raw else pathlib.Path("/output")
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = pathlib.Path(__file__).parent / "output"
        target.mkdir(parents=True, exist_ok=True)
    return target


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

    target = output_dir()
    try:
        (target / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"gagal menulis entry ke {target}: {exc}", file=sys.stderr)
        return 1

    print(f"{len(line)} chars")
    if len(line) > MAX_LEN:
        print(f"entry terlalu panjang (batas {MAX_LEN} karakter)", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

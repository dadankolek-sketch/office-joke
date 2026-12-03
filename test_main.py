#!/usr/bin/env python3
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).parent
ENTRY = ROOT / "output" / "entry.txt"
MAX_LEN = 200


class TestMain(unittest.TestCase):
    def test_exit_code_is_zero(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "main.py")],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        self.assertEqual(
            result.returncode,
            0,
            msg=f"main.py gagal (exit {result.returncode}): {result.stderr.strip()}",
        )

    def test_entry_length_within_limit(self):
        subprocess.run(
            [sys.executable, str(ROOT / "main.py")],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=True,
        )
        length = len(ENTRY.read_text(encoding="utf-8").strip())
        self.assertLessEqual(
            length,
            MAX_LEN,
            msg=f"output/entry.txt {length} karakter, melebihi batas {MAX_LEN}",
        )


if __name__ == "__main__":
    unittest.main()

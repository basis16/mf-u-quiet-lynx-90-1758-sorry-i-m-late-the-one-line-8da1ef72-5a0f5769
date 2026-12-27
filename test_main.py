"""Grader-style checks for the one-line excuse entry."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main

REPO = Path(__file__).resolve().parent


def run_entry(out_dir: Path) -> bytes:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(out_dir))
    subprocess.run(
        [sys.executable, str(REPO / "main.py")],
        check=True,
        env=env,
        cwd=REPO,
    )
    return (out_dir / "entry.txt").read_bytes()


class EntryTest(unittest.TestCase):
    def test_line_fits_the_gate(self) -> None:
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 160)
        self.assertTrue(main.LINE.strip())
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("http", main.LINE.lower())
        self.assertNotIn("@", main.LINE)

    def test_two_runs_are_byte_identical(self) -> None:
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            first_bytes = run_entry(Path(first))
            second_bytes = run_entry(Path(second))
        self.assertEqual(first_bytes, second_bytes)

    def test_output_is_exactly_one_line(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = run_entry(Path(tmp))
        text = data.decode("utf-8")
        self.assertEqual(text, main.LINE + "\n")
        self.assertEqual(len(text.strip().splitlines()), 1)
        self.assertLessEqual(len(text.strip()), 160)


if __name__ == "__main__":
    unittest.main()

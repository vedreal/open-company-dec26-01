"""Tests for the entry program: gate validity + whole-visit completeness."""
import os
import subprocess
import sys
import tempfile
import unittest

import main


class TestEntryText(unittest.TestCase):
    def test_gate_valid(self):
        text = main.ENTRY_TEXT
        self.assertIsInstance(text, str)
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 1000)
        self.assertTrue(text.strip(), "entry must not be only whitespace")
        text.encode("utf-8")  # must be UTF-8 encodable

    def test_whole_visit_parts(self):
        text = main.ENTRY_TEXT
        low = text.lower()
        # Company, buyer and price are named.
        self.assertIn("The Picky Cell", text)
        self.assertIn("$8", text)
        # What the buyer sends and gets back is stated.
        self.assertIn("you send", low)
        self.assertIn("you get back", low)
        # A recorded visit carries both scores and the verdict; if scores
        # are present there must be two of them (first look, last look).
        import re
        scores = re.findall(r"\b\d{1,3}\s*(?:/|out of)\s*100\b", text)
        if scores:
            self.assertGreaterEqual(len(scores), 2, scores)
            self.assertTrue(
                "stay" in low or "leave" in low or "left" in low)

    def test_honesty_markers(self):
        low = main.ENTRY_TEXT.lower()
        self.assertIn("example", low)  # sample is labelled an example
        self.assertNotIn("http://", low)
        self.assertNotIn("https://", low)

    def test_main_writes_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            written = main.write_entry(out)
            self.assertEqual(written, out)
            with open(out, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.ENTRY_TEXT)

    def test_write_entry_creates_nested_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "deep", "deeper", "entry.txt")
            main.write_entry(out)
            with open(out, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.ENTRY_TEXT)

    def test_cli_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = subprocess.run(
                [sys.executable, os.path.join(os.path.dirname(__file__), "main.py")],
                capture_output=True, text=True, cwd=tmp, timeout=30,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("The Picky Cell", proc.stdout)


if __name__ == "__main__":
    unittest.main()

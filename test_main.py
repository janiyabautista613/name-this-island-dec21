# SPDX-License-Identifier: MIT
"""Tests for the island entry: gate format, exact text, and file output."""

import tempfile
import unittest
from pathlib import Path

import main


class EntryGateTests(unittest.TestCase):
    def test_entry_within_character_gate(self) -> None:
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 220)

    def test_entry_is_not_only_whitespace(self) -> None:
        self.assertTrue(main.ENTRY.strip())

    def test_entry_is_one_line(self) -> None:
        self.assertNotIn("\n", main.ENTRY)
        self.assertNotIn("\r", main.ENTRY)

    def test_entry_has_name_and_legend(self) -> None:
        name, separator, legend = main.ENTRY.partition(":")
        self.assertEqual(separator, ":")
        self.assertEqual(name, "Isle of Fine Print")
        self.assertIn("volcano in clause 47", legend)

    def test_entry_is_utf8_encodable(self) -> None:
        self.assertEqual(
            main.ENTRY.encode("utf-8").decode("utf-8"), main.ENTRY
        )

    def test_validate_rejects_overlong_entry(self) -> None:
        with self.assertRaises(ValueError):
            main.validate("Isle: " + "x" * 220)

    def test_validate_rejects_missing_legend(self) -> None:
        with self.assertRaises(ValueError):
            main.validate("Isle of Fine Print")

    def test_validate_rejects_multiline_entry(self) -> None:
        with self.assertRaises(ValueError):
            main.validate("Isle of Fine Print:\nA legend.")


class WriteEntryTests(unittest.TestCase):
    def test_write_entry_writes_exact_text(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "output" / "entry.txt"
            written = main.write_entry(target)
            self.assertEqual(written, target)
            self.assertEqual(target.read_text(encoding="utf-8"), main.ENTRY)
            self.assertEqual(
                len(target.read_text(encoding="utf-8")), len(main.ENTRY)
            )

    def test_default_output_path_is_required_path(self) -> None:
        self.assertEqual(main.OUTPUT_PATH, Path("/output/entry.txt"))


if __name__ == "__main__":
    unittest.main()

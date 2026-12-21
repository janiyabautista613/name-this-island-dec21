# SPDX-License-Identifier: MIT
"""Gate tests for the Name This Island one-line entry."""

import json
import tempfile
import unittest
from pathlib import Path

import main

EXPECTED = (
    "Isle of Fine Print: Sailors come for beaches in large print "
    "and miss the volcano in clause 47."
)
ROOT = Path(__file__).resolve().parent


class EntryLineTests(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(main.ENTRY, EXPECTED)

    def test_length_gate(self):
        self.assertEqual(len(main.ENTRY), 94)
        self.assertEqual(main.EXPECTED_LENGTH, 94)

    def test_single_line_no_newline(self):
        self.assertNotIn("\n", main.ENTRY)
        self.assertNotIn("\r", main.ENTRY)

    def test_setup_and_reveal_contrast(self):
        self.assertTrue(main.ENTRY.startswith("Isle of Fine Print:"))
        self.assertIn("beaches in large print", main.ENTRY)
        self.assertTrue(main.ENTRY.endswith("volcano in clause 47."))
        self.assertNotIn("  ", main.ENTRY)

    def test_validate_accepts_entry(self):
        self.assertEqual(main.validate(), EXPECTED)

    def test_validate_rejects_wrong_length(self):
        with self.assertRaises(ValueError):
            main.validate("Isle of Fine Print: too short.")

    def test_write_entry_no_trailing_newline(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "entry.txt"
            written = main.write_entry(target)
            self.assertEqual(written, target)
            data = target.read_bytes()
            self.assertEqual(data.decode("utf-8"), EXPECTED)
            self.assertFalse(data.endswith(b"\n"))
            self.assertEqual(len(data), 94)


class RepoFileTests(unittest.TestCase):
    def test_readme_contains_line_and_badges(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(EXPECTED, readme)
        self.assertIn("make.fun/badge/u-jefflie-name-this-island", readme)
        self.assertIn("/rank.svg", readme)
        self.assertIn("/reward.svg", readme)

    def test_license_is_mit_with_spdx(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT License", license_text)
        self.assertIn("SPDX-License-Identifier: MIT", license_text)

    def test_owner_wallet(self):
        owner = json.loads(
            (ROOT / ".makefun" / "owner.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            owner["wallet"], "3zq4NV4vmJKxQv8JnXG5g849BzygcCd7rv49FxUanxsz"
        )


if __name__ == "__main__":
    unittest.main()

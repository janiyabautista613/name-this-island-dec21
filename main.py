# SPDX-License-Identifier: MIT
"""Name This Island — one-line entry.

The joke is a contract joke: the island advertises its beaches in large
print, while the volcano is disclosed only in clause 47 of the fine print.
"""

from pathlib import Path

ENTRY = (
    "Isle of Fine Print: Sailors come for beaches in large print "
    "and miss the volcano in clause 47."
)

EXPECTED_LENGTH = 94
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str = ENTRY) -> str:
    """Return the entry unchanged if it passes every gate, else raise."""
    if len(entry) != EXPECTED_LENGTH:
        raise ValueError(f"entry must be {EXPECTED_LENGTH} chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no newline")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray or doubled spaces")
    if not entry.startswith("Isle of Fine Print:"):
        raise ValueError("entry must open with the island name")
    if "beaches in large print" not in entry:
        raise ValueError("entry must keep the large-print beaches setup")
    if not entry.endswith("volcano in clause 47."):
        raise ValueError("entry must end on the clause 47 volcano reveal")
    return entry


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the validated entry with no trailing newline."""
    text = validate()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main() -> None:
    written = write_entry()
    print(validate())
    print(f"wrote {len(ENTRY)} chars to {written}")


if __name__ == "__main__":
    main()

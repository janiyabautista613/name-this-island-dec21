# SPDX-License-Identifier: MIT
"""Name This Island: Wit in One Line — entry program.

Writes the single judged text to /output/entry.txt, as RULES.txt requires:
UTF-8, 1 to 220 characters, an island name plus a one-line legend.

Drafting notes (name + legend pairs considered, strongest kept):
  - Saint Maybe: sailors pray only in storms; the saint answers in fog.
  - Isle of Errata: charted in the wrong ocean; kept the correction,
    lost the original.
  - Footnote Island: in no atlas, only a margin: "land here, probably."
  - Isle Pending: named by a committee in 1847, still awaiting approval.
  - Isle of Second Thoughts: every ship sails home to check the door.
  - Isle of Almost: perfect harbor, except whenever a ship arrives.
  - Isle of Unread Messages: its lighthouse leaves every ship on read.
  - Isle of Polite Refusal: captains thank its reef while sinking.
  - Isle of Returned Mail: every bottle washes back "addressee moved."
  - Isle of Fine Print: beaches in large print, volcano in clause 47.

The winner was picked because the name sets up a familiar trap, the
legend springs it in the final two words, and no word can be cut
without losing either the lure (beaches) or the sting (clause 47).
"""

from pathlib import Path

ENTRY = (
    "Isle of Fine Print: Sailors come for beaches in large print "
    "and miss the volcano in clause 47."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 220


def validate(entry: str) -> str:
    """Return the entry if it passes the gate in RULES.txt, else raise."""
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry must be 1 to {MAX_CHARACTERS} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line: name plus one-line legend")
    name, separator, legend = entry.partition(":")
    if not separator or not name.strip() or not legend.strip():
        raise ValueError("entry must contain both an island name and a legend")
    entry.encode("utf-8")  # raises if not encodable as UTF-8 text
    return entry


def write_entry(output_path: Path = OUTPUT_PATH) -> Path:
    """Validate and write the entry exactly, with no trailing newline."""
    text = validate(ENTRY)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
    return output_path


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

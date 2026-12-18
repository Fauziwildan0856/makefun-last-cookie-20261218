"""Last Cookie Excuse: A One-Line Comedy Bout — entry writer.

Writes the one-line excuse to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and verifies the gate:
exact text, 1-120 characters, a single line with no newline.
"""

import os
from pathlib import Path

ENTRY = (
    "Grandma counted 24 cookies at noon, 23 by one. "
    "I ate the discrepancy before it reached item 1 of the family meeting."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the entry exactly"
    assert 1 <= len(written) <= 120, "entry.txt must be 1-120 characters"
    assert "\n" not in written and "\r" not in written, "entry.txt must be one line"
    assert "24" in written and "23" in written, "the cookie tally must survive"


if __name__ == "__main__":
    main()

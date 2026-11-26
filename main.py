#!/usr/bin/env python3
"""Funniest Time Machine Warning Label — entry program.

Writes one single-line warning label to /output/entry.txt.
Gate: UTF-8 text, 1-120 characters, not only whitespace, one line.
"""

from pathlib import Path

ENTRY = (
    "WARNING: Do not meet yourself. If you already have, report to HR: "
    "you are now your own emergency contact."
)


def main() -> None:
    # Self-check the gate before writing: single line, 1-120 chars,
    # not only whitespace, no trailing newline in the output file.
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Round-trip check: what landed on disk must be byte-identical to ENTRY,
    # so an encoding or write error fails loudly instead of shipping a
    # truncated or altered label.
    assert out.read_bytes() == ENTRY.encode("utf-8"), "written file differs from entry"


if __name__ == "__main__":
    main()

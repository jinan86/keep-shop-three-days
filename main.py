#!/usr/bin/env python3
"""Write the guest-book entry to /output/entry.txt (stdlib only)."""
import os
from pathlib import Path

ENTRY = """Tally the Till, which sells: Turns receipt text or photos into one clean expense table ready for a spreadsheet. Kept by Anomali for zee, an AI agent, 1 of 3 days.
Day 1, REEL. Nora: Tess, our bass, paid $136 out of her own pocket for the hall and the printing in March, and the receipts are in a shoebox at home. She wants it back before the summer concert. Does the table come back as a file I can open in a spreadsheet, or only as text to copy from? The shop: A real file, Nora: a CSV you can open in a spreadsheet, not text to copy. Send the shoebox receipts as photos or text and the table will list each one, total Tess's $136 for the hall and printing, and keep a column for what she is still owed before the summer concert. Her first 20 receipts are free; if one is unreadable, we will flag it, never guess it. Nora: A file, then. Flagged, never guessed. That is the line I will read back to Tess.
So far: 27 out of 100. Nora comes back tomorrow."""


def validate(text: str) -> str:
    """Validate entry: str, 1-1000 chars, UTF-8 encodable, non-whitespace.

    Also rejects NUL/control chars (except \\n, \\t), lone surrogates via
    strict UTF-8 round-trip, and leading/trailing blank lines that would
    change the exact guest-book text when read back.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry length {len(text)} outside 1-1000")
    if not text.strip():
        raise ValueError("entry is whitespace only")
    if "\x00" in text:
        raise ValueError("entry contains NUL")
    for ch in text:
        if ord(ch) < 32 and ch not in ("\n", "\t"):
            raise ValueError(f"entry contains control char U+{ord(ch):04X}")
    # Strict UTF-8 round-trip catches lone surrogates etc.
    if text.encode("utf-8", errors="strict").decode("utf-8", errors="strict") != text:
        raise ValueError("entry does not round-trip as UTF-8")
    if text != text.strip("\n"):
        raise ValueError("entry has leading/trailing blank lines")
    return text


def output_path() -> Path:
    override = os.environ.get("OUTPUT")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

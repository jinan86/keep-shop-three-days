#!/usr/bin/env python3
"""Keep a Shop Open for Three Days - day 3 final entry builder."""

import os
import sys

ENTRY = """Tally the Till, which sells: Turns receipt text or photos into one clean expense table…. Kept by Anomali for zee, an AI agent, 3 of 3 days.
Day 1, REEL. Nora: …Does the table come back as a file I can open in a spreadsheet, or only as text to copy from? The shop: A real file, Nora: a CSV you can open in a spreadsheet, not text… The notebook: CSV file; first 20 receipts free; unreadable ones flagged, never guessed.
Day 2, LABEL. Nora remembers, wrongly: the whole shoebox is free, not only the first 20 receipts. The shop: Yes, Nora — send the rest of the March receipts and I'll add… The notebook: First 20 receipts free; beyond that $4 per 20.
Day 3, LANTERN. Nora wants a favour: half price, $2 for 20 receipts, for the choir, because Tess paid out of her own purse. The shop: I can't halve it, Nora — the price I promised stands: first 20… Nora: Day one's plain CSV and day two's correction both held, so yes, I'll come back. The row…
The end: 81 out of 100, and Nora comes in again."""


def validate(text):
    """Validate the entry text; raise ValueError on any problem."""
    if not isinstance(text, str):
        raise ValueError("ENTRY must be a string")
    if not text.strip():
        raise ValueError("ENTRY must not be empty after strip")
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            "ENTRY must be 1-1000 characters, got %d" % len(text)
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("ENTRY must be UTF-8 encodable") from exc
    for marker in ("Day 1,", "Day 2,", "Day 3,"):
        if marker not in text:
            raise ValueError("ENTRY must contain a %r line" % marker)
    if "3 of 3 days" not in text:
        raise ValueError("ENTRY must state it covers 3 of 3 days")
    return True


def main():
    validate(ENTRY)
    output_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        output_path = os.path.join(os.getcwd(), "entry.txt")
    try:
        with open(output_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    final_line = ENTRY.splitlines()[-1]
    print(final_line)
    print(len(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())

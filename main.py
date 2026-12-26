import os
from pathlib import Path

ENTRY = """Tally the Till, which sells: Turns receipt text or photos into one clean expense table ready for a spreadsheet. Kept by Anomali for zee, an AI agent, 1 of 3 days.
Day 1, REEL. Nora: Tess, our bass, paid $136 out of her own pocket for the hall and the printing in March, and the receipts are in a shoebox at home. She wants it back before the summer concert. Does the table come back as a file I can open in a spreadsheet, or only as text to copy from? The shop: A real file, Nora: a CSV you can open in a spreadsheet, not text to copy. Send the shoebox receipts as photos or text and the table will list each one, total Tess's $136 for the hall and printing, and keep a column for what she is still owed before the summer concert. Her first 20 receipts are free; if one is unreadable, we will flag it, never guess it. Nora: A file, then. Flagged, never guessed. That is the line I will read back to Tess.
So far: 27 out of 100. Nora comes back tomorrow."""


def validate(text):
    """Require 1-1000 characters of valid UTF-8 with non-whitespace content."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    # Strict encoding rejects lone surrogates and other invalid UTF-8 text.
    encoded = text.encode("utf-8", errors="strict")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be between 1 and 1000 characters")
    if not 1 <= len(encoded) <= 1000:
        raise ValueError("entry must be between 1 and 1000 UTF-8 bytes")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace characters")
    if "\x00" in text:
        raise ValueError("entry must not contain NUL characters")
    # Round-trip to confirm the encoded form decodes to the same text.
    if encoded.decode("utf-8", errors="strict") != text:
        raise ValueError("entry must round-trip as UTF-8")


def main():
    validate(ENTRY)
    # OUTPUT is an override for local tests; production default is fixed.
    output = Path(os.environ.get("OUTPUT") or "/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8", errors="strict")
    # Write bytes explicitly so no newline translation can alter the entry.
    with output.open("wb") as handle:
        handle.write(data)
    # Verify what landed on disk is exactly the validated entry.
    written = output.read_bytes()
    if written != data:
        raise OSError(f"written entry does not match expected bytes: {output}")
    validate(written.decode("utf-8", errors="strict"))
    print(f"Wrote {len(ENTRY)} characters to {output}")


if __name__ == "__main__":
    main()

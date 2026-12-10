#!/usr/bin/env python3
"""Write the crypto-letter entry to /output/entry.txt.

The entry is one short letter, 1-700 characters. The program normalizes
and validates the text, writes it directly to /output/entry.txt as UTF-8,
forces mode 0644, then reads the file back and asserts byte identity.
"""

import os
import unicodedata

TEXT = (
    "Hey. I know exactly how that feels \u2014 that hollow, slightly sick moment "
    "when the number on the screen is smaller than the number in your head, "
    "and you keep refreshing like the chart owes you an apology. It doesn't, "
    "and neither do you owe anyone an explanation. Here is the one thing worth "
    "keeping: never invest money you need to feel calm about. The market will "
    "still be there tomorrow; your sleep should not be the price of admission. "
    "You did not lose your judgement, you paid tuition for it. Take the lesson, "
    "leave the shame, and we will laugh about this one day \u2014 preferably "
    "after you have made it back. \u2014 Your friend"
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 700


def normalize(text):
    """Normalize to NFC and strip surrounding whitespace."""
    return unicodedata.normalize("NFC", text).strip()


def validate(text):
    """Enforce the bounty gate: a single short letter of 1-700 chars."""
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line of text")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the entry directly (no temp file), chmod 0644, read back and assert."""
    body = validate(normalize(text)) + "\n"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    assert written == body, "entry.txt content mismatch after write"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "entry.txt mode is not 0644"
    return len(body.encode("utf-8"))


def main():
    size = write_entry(TEXT)
    print(f"Wrote {OUTPUT_PATH} ({size} bytes, mode 0644)")


if __name__ == "__main__":
    main()

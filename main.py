"""One Line Only: Your Cat's Honest Review of You — one line, at most 120 characters.

Pure standard library. Writes the cat's review to /output/entry.txt.
"""

import os

REVIEW = (
    "Five stars for the warm laptop, one star for closed doors "
    "\u2014 the 3am zoomies are not a phase, human, they are my shift."
)


def validate_line(line: str) -> str:
    """The gate: UTF-8 text of 1 to 120 characters, not only whitespace.

    The entry is one line, so an embedded newline is rejected too —
    the judge compares single lines, and a wrapped line would read as
    two entries in one file.
    """
    text = line.strip()
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 120:
        raise ValueError(f"entry is {len(text)} characters, over the 120 limit")
    return text


def main() -> None:
    line = validate_line(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

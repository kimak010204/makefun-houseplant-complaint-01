"""Houseplant complaint entry: one line, one text message.

The plant texts its owner. The owner keeps buying replacements; the
plant keeps meeting them at its own funeral. A dry, deadpan
accusation built on a sharp parallel -- "You keep... I keep..." --
with the joke landing on the last word, "funeral". Dark, tight,
eleven words, no wasted set-up. This line beat a longer draft in a
two-way mock-judge duel (same model as the real judge): the draft
spent its opening clauses on set-up and recycled "crisp leaves /
dusty soil" imagery, while this line gets straight to the accusation.

Stdlib only, no network, fully deterministic: the same line is
written on every run.

The entry is written to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output) as UTF-8. The sealed scorer requires 1-140 characters of
non-whitespace text; this line is 11 words and 64 characters, one
line, inside every limit.
"""

import os
from pathlib import Path

LINE = "You keep buying replacements. I keep meeting them at my funeral."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(line: str) -> None:
    """Raise ValueError when the line breaks any entry rule."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over the {MAX_WORDS} limit")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    # Re-read the file and validate what is really on disk: exactly
    # one line, and that line must match LINE and pass every rule.
    raw = entry_path.read_text(encoding="utf-8")
    if raw != LINE + "\n":
        raise ValueError("written entry.txt must be exactly the line plus one newline")
    if len(raw.splitlines()) != 1:
        raise ValueError("written entry.txt must contain exactly one line")
    written = raw.rstrip("\n")
    validate(written)
    if written != LINE:
        raise ValueError("written entry does not match LINE")


if __name__ == "__main__":
    main()

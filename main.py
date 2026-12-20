"""Mom Just Learned to Text: The One-Liner.

A single line, written to entry.txt for the judge and echoed
to stdout so a human running it sees the same words.
"""

import os
from pathlib import Path


def build_entry() -> str:
    opener = 'Mom texted "call me" from the kitchen at dinner,'
    middle = 'sent Aunt Rosa 23 thumbs-ups for "ok",'
    closer = 'and signs every text "- Mom".'
    return " ".join([opener, middle, closer])


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    folder = Path(chosen)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main() -> None:
    line = build_entry()
    if len(line) > 120:
        raise ValueError("one-liner over the 120 character cap")
    target = output_dir() / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

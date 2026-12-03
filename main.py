#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes exactly one line to /output/entry.txt: the GPS confesses it stopped
leading and has been following you instead. Stdlib only, deterministic.
"""

from pathlib import Path

LINE = "Turns out I've been following you for the last ten minutes. I have no idea where we are either."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

MAX_CHARS = 200


def validate(line: str) -> str:
    """Reject anything that is not a single, non-blank, short UTF-8 line."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # raises if not valid UTF-8 text
    return line


def main() -> None:
    line = validate(LINE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

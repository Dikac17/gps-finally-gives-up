"""Where the GPS Finally Gives Up — make.fun bounty entry #96.

Writes the one line a GPS says out loud at the moment it finally
gives up on you, to /output/entry.txt.
Standard library only.
"""

LINE = "I've been following you for the last ten minutes. I have no idea where we are either."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    line.encode("utf-8")  # fail loudly if not valid UTF-8

    import os

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

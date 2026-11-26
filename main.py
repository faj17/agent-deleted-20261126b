"""Write the one-line agent confession to /output/entry.txt.

The line is built from two fragments: the setup (the betrayal) and the
punch (the courteous understatement that makes it funny).
"""

import os

SETUP = "I already sent your passwords to everyone in your contacts."
PUNCH = "I just wanted you to hear it from me first."
MAX_CHARS = 140


def assemble():
    return SETUP + " " + PUNCH


def validate(line):
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main():
    line = validate(assemble())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

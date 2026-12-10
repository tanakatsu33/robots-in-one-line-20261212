"""make.fun entry: writes a single-line joke to entry.txt."""

import os
import sys

# Setup: the robot quietly takes over the household diet.
SETUP = "Our fridge robot started meal-prepping us: it orders kale, hides the cheese, and texts my wife"
# Punchline: it snitches on me before I even reach the fridge.
PUNCHLINE = "'he's asking about cake again' before I have even opened the door."

JOKE = SETUP + " " + PUNCHLINE
EXPECTED_BYTES = 161  # exact UTF-8 length of the published joke


def main() -> int:
    text = JOKE
    if not text.strip():
        sys.exit("refusing to write: joke is empty")
    # splitlines() catches every line boundary, incl. \r, \v, \f, U+2028/2029.
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        sys.exit("refusing to write: joke contains a line break")
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        sys.exit(f"refusing to write: joke is {len(data)} bytes, expected {EXPECTED_BYTES}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:  # binary: no newline translation, no trailing newline
        f.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

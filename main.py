#!/usr/bin/env python3
"""Best Excuse Wins.

Writes one funny excuse, in a single sentence, for missing a deadline,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
The gate needs 1-140 characters, one line, UTF-8.
"""

import os

EXCUSE = "My laptop updated itself at 11:57, and by the time it finished, so had the deadline."


def main():
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"excuse is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "excuse must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()

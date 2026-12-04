#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes one funny line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No input, no network, no dependencies.
"""

import os

LINE = "My smart fridge judged my diet, so I unplugged it and ate the witness."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. Fail loudly here rather than ship an invalid entry.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry violates the 1-200 char gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and confirm what landed on disk is byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "entry.txt does not match the entry line"


if __name__ == "__main__":
    main()

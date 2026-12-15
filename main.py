#!/usr/bin/env python3
"""The Fridge Texts at 3AM.

Writes the fridge's one-line 3AM text (the winner of the 20-candidate
elimination tournament in CANDIDATES.md) to /output/entry.txt as UTF-8,
1-160 characters, single line. An optional argv[1] overrides the output
path, which is how the entry is self-verified locally.
"""

import os
import sys

ENTRY = "u up? i watched you stand in my light eating cold fries like a raccoon who pays a mortgage"


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one clean line"
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

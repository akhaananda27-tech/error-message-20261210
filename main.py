#!/usr/bin/env python3
"""Write the competition entry text to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads the single-sentence error message from line.txt next to this file,
writes exactly those bytes to entry.txt, and prints the same text.
No network access at runtime; two runs write identical bytes.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT = (HERE / "line.txt").read_text(encoding="utf-8").strip()


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

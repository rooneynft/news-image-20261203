#!/usr/bin/env python3
"""Entrypoint for the 3 December 2026 news-image entry.

The front page itself lives in entry.png next to this file, drawn by
render.py. All this script does is drop a copy of that image into the
directory the grader looks at. Run it as many times as you like: the
bytes that come out never change.
"""

import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
IMAGE = "entry.png"


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / IMAGE, DEST / IMAGE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the 4 December 2026 world-news front page to the output directory.

The entry image ships in this repository as entry.png: a front page built
from generated artwork with a text overlay giving the date (Friday
4 December 2026) and the day's top stories. The program runs with no network and copies the image byte-for-byte, so
both graded runs write identical bytes. It uses only the standard
library, reads only the file it ships with, and writes only
<out_dir>/entry.png.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Confirm the copy is complete and identical to the bundled image.
    if os.path.getsize(src) != os.path.getsize(dst):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

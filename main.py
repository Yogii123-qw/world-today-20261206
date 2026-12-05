#!/usr/bin/env python3
"""Copy the finished front page image to the output directory.

The image sums up the world news of Sunday 6 December 2026.
It is drawn by draw.py from stories reported for that edition.
This program uses only the standard library and no network,
so two runs write the same bytes.
"""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()

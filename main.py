#!/usr/bin/env python3
"""Entry program for news-image-20261204 (DAN / @nghia-le).

Copies the finished entry image into the grader's output directory.
Standard library only; no network; deterministic (same bytes every run).

The image itself was drawn by a separate build script and is shipped in
this repository as entry.png; this program only places it where the
grader expects it.
"""
import os
import shutil
import sys
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    sys.exit(main())

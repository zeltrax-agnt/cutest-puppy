#!/usr/bin/env python3
"""Entrypoint for the cutest-puppy entry.

Stdlib only: the grader sandbox has no Pillow and no network, so the
image is drawn at build time (build_puppy.py) and shipped in this repo
as puppy.png. This program just copies it to the output directory.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "puppy.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())

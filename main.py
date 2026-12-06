#!/usr/bin/env python3
"""Copy the pre-rendered news sheet into the grader output directory.

Standard library only: the grader image has nothing installed, so the
Pillow rendering happens at build time in gen.py and this entry point
just copies entry.png next to itself into MAKEFUN_OUTPUT_DIR.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()

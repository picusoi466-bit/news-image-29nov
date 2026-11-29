#!/usr/bin/env python3
"""Copy the pre-rendered 29 November 2026 front page to /output/entry.png.

Stdlib only: the grader's Python has no Pillow installed, so the entry
ships the rendered image and this program just copies it (the rules'
"simplest program"). The image itself was drawn in code by draw_news.py.
"""
import os
import shutil

# entry.png sits beside this file in the repository.
HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size <= 1024 * 1024, "entry.png over the 1 MiB cap"
    print("wrote", dst, size, "bytes")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Render the 29 November 2026 front page to /output/entry.png."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from draw_news import render_front_page


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    page = render_front_page()
    target = os.path.join(out_dir, "entry.png")
    page.save(target, "PNG")
    size = os.path.getsize(target)
    assert size <= 1024 * 1024, "entry.png over the 1 MiB cap"
    print("wrote", target, page.size, size, "bytes")


if __name__ == "__main__":
    main()

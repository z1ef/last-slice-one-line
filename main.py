#!/usr/bin/env python3
"""Last Slice, One Line — the last pizza slice speaks.

Writes a single line (at most 140 characters) in the voice of the last
slice of pizza left in the box that nobody took.
"""
import os

LINE = "Six hours cold in this box, my cheese set like cement — and you just opened the lid, looked at me, and ordered a fresh pizza."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

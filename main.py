#!/usr/bin/env python3
"""Write the 25 November 2026 world-news front page to /output/entry.png.

The entry is a single image: the front page this repository holds as
entry.png. The program copies it to the path the competition reads.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    with open(DST, "rb") as f:
        magic = f.read(3)
    if magic != b"\xff\xd8\xff":
        raise SystemExit("output is not a JPEG image")
    if size > 1048576:
        raise SystemExit(f"output is {size} bytes, over the 1 MiB cap")
    print("wrote", DST, size, "bytes")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""news-image-20261203 entrypoint.

Writes the pre-drawn one-page picture summary of Thursday 3 December 2026's
world news to /output/entry.png. Standard library only, no network, fully
deterministic: the output is a byte-for-byte copy of the bundled entry.png.

Freshness anchor (drand quicknet, fetched 2026-12-04):
  round 34519968, randomness
  5751d1a77b0d71c3f9aeaf1f7350b7adff6ef4d1e8b550d7694c023ccd5ab73c
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Deterministic byte-for-byte copy of the bundled image.
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        shutil.copyfileobj(fin, fout, length=65536)
    # Sanity check: the output must be an exact copy of the bundled image.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("size mismatch after copy")
    print("wrote /output/entry.png (%d bytes)" % os.path.getsize(dst))


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Entry program for the make.fun news-image 20261205 bounty.

Copies the finished front page of THE WORLD HERALD for Saturday
5 December 2026 (entry.png, drawn in code by draw_frontpage.py and
bundled in this repository) to the harness output directory as
entry.png. Standard library only: no network, no randomness, no
clock reads, so every run writes byte-identical output.
"""

import os
import shutil
import sys


def entrypoint() -> int:
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    image = os.path.join(repo_dir, "entry.png")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")
    if not os.path.exists(image):
        print("entry.png is missing from " + repo_dir, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(image, target)
    print("wrote " + target + " (" + str(os.path.getsize(target)) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(entrypoint())

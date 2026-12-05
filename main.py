#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Sum up 5 December's world news in one image".

Copies the bundled entry.png to /output/entry.png.
Stdlib only, no network, no randomness, no clock:
two runs write byte-identical output, as the brief requires.
(The brief explicitly allows "the simplest program copies an image
the repository holds".)
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.png")

os.makedirs(os.path.dirname(DST), exist_ok=True)
shutil.copyfile(SRC, DST)
print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")
sys.exit(0)

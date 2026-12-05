"""Entrypoint for the make.fun news-image 20261205 entry.

Renders the front page of THE WORLD HERALD for Saturday 5 December 2026
(see draw_frontpage.py) and writes it as a PNG. The competition harness
runs the program with the working directory mounted at /output, so the
image goes to /output/entry.png when that directory exists; otherwise it
is written next to this file as entry.png.

Usage:
    python3 main.py [--out PATH]

The drawing is fully deterministic: same code, same bytes, every run.
"""

import argparse
import hashlib
import os
import sys

# The grader runs `python3 -P -s /bot/main.py`, and -P keeps this script's
# directory off sys.path, so the sibling import below would fail with
# ModuleNotFoundError unless the directory is added first.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from draw_frontpage import render


def default_output_path():
    """Competition output if the harness directory exists, else local file."""
    if os.path.isdir("/output"):
        return "/output/entry.png"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def sha256_of(path):
    """Hex SHA-256 digest of a file's bytes."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        default=None,
        help="where to write the PNG (default: /output/entry.png if "
        "/output exists, else entry.png beside main.py)",
    )
    args = parser.parse_args(argv)

    out_path = args.out or default_output_path()
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    page = render()
    page.save(out_path)
    size = os.path.getsize(out_path)
    print("wrote %s (%dx%d, %d bytes, sha256 %s)" % (
        out_path, page.width, page.height, size, sha256_of(out_path),
    ))
    return 0


if __name__ == "__main__":
    sys.exit(main())

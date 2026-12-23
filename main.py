# SPDX-License-Identifier: MIT
"""Cat Crime Scene: Wordless Comedy.

Writes the finished wordless illustration to the make.fun output
directory as ``entry.png``. The artwork is a single 1024x1024 PNG:
a proud orange tabby sitting upright beside a cracked, overturned
flowerpot, one soil-covered paw raised, muddy paw prints leading
from the spill straight to the cat. No caption, no lettering, no
speech bubbles -- the innocent wide-eyed stare carries the joke.

Standard library only. The image bytes are copied exactly, so the
output is byte-identical to ``assets/entry.png`` in this repository.
"""

import os
import shutil
import sys

# The grader runs ``python3 -P -s /bot/main.py``, which leaves this
# file's folder off sys.path; anchor every path to __file__ instead.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "assets", "entry.png")
OUTPUT_NAME = "entry.png"


def output_dir() -> str:
    """Return the directory the entry image must be written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    if not os.path.isfile(SOURCE_IMAGE):
        print(f"missing artwork: {SOURCE_IMAGE}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, OUTPUT_NAME)
    # Copy the exact bytes: no re-encode, no resize, no metadata edits,
    # so the judged picture is precisely the artwork reviewed here.
    shutil.copyfile(SOURCE_IMAGE, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

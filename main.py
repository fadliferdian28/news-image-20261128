"""Morning-edition front page for Saturday 28 November 2026.

Copies the pre-drawn entry image (entry.png, shipped in this repository)
to the output directory. Standard library only; deterministic: the same
bytes are written on every run.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise FileNotFoundError("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    # Direct write only: no temp, staging or dot files inside the output dir.
    shutil.copyfile(source, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())

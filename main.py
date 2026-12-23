#!/usr/bin/env python3
"""Write the entry picture for make.fun's "A Cat Secretly Running a
Christmas Bakery: Picture Contest".

The picture is a warm storybook illustration built for this bounty: a
chubby orange tabby, flour on its whiskers and a too-big chef's hat
sliding over one ear, stands on a stool pulling a tray of gingerbread
men from a glowing oven at midnight, caught mid-glance at the viewer.
Around it: flour paw prints across the floor, mince pies and a yule log
on the counter, garlands and string lights, a snowy moonlit window, a
"CLOSED" sign on the door, and one small mouse customer waiting at the
counter with a single coin.

The program is deterministic and offline: it copies the bundled image
(1024x1024 JPEG, under the 1 MiB gate) to $MAKEFUN_OUTPUT_DIR/entry.png,
defaulting to /output.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat_bakery.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

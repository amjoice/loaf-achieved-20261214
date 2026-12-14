"""Loaf Achieved: a flour-dusted robot's first sourdough.

Writes the entry picture to /output/entry.png. The picture is a
pre-rendered 1024x1024 PNG shipped in this repository: a tiny earnest
kitchen robot, dusted head-to-toe in flour, one glowing eye squinting
with pride, hoisting a board whose lopsided sourdough sags and spills
dough over the edge. Stdlib only, so it runs in the plain grading
sandbox.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")


if __name__ == "__main__":
    main()

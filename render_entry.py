"""Prepare entry.png from the chosen candidate (local tooling only).

Candidate A won the three-way comparison: clearest hopeful face (one
glowing eye squinting with pride, the other wide), flour on face, arms
and apron, and the lopsided loaf sagging dough over the board's edge.
This script only resizes/compresses it to the gate: 1024x1024, <1 MiB.
It is not run by the grader; main.py ships the finished PNG.
"""

from PIL import Image

SRC = (
    "../loaf-achieved-20261214-work/"
    "media-generation-loaf-candidate-a-0-"
    "ab162a63-cef9-4016-937f-1951ddede483.png"
)

img = Image.open(SRC).convert("RGB")
print("source", img.size)
img = img.resize((1024, 1024), Image.LANCZOS)
# Quantize gently to stay well under 1 MiB while keeping the warm look.
img = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
img.save("entry.png", optimize=True)

import os

print("entry.png", os.path.getsize("entry.png"), "bytes")

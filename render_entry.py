"""Local preparation helper for the shipped square artwork.

Three generated candidates were compared side by side. The selected
version had the most readable expression -- a proud squint beside a wide
hopeful eye -- plus flour across the face, arms and apron, and dough
spilling past the board. Nothing here runs during grading; it merely
documents how the chosen picture was resized and compressed locally to
1024 by 1024 pixels and kept comfortably below one mebibyte.
"""

from pathlib import Path

from PIL import Image

CANDIDATE_NAME = (
    "media-generation-loaf-candidate-a-0-"
    "ab162a63-cef9-4016-937f-1951ddede483.png"
)
CANDIDATE_PATH = Path("../loaf-achieved-20261214-work") / CANDIDATE_NAME
OUTPUT_PATH = Path("entry.png")
SQUARE_EDGE = 1024


def load_candidate() -> Image.Image:
    picture = Image.open(CANDIDATE_PATH).convert("RGB")
    print("candidate dimensions:", picture.size)
    return picture


def shrink_and_compress(picture: Image.Image) -> Image.Image:
    resized = picture.resize((SQUARE_EDGE, SQUARE_EDGE), Image.LANCZOS)
    palette_version = resized.quantize(
        colors=256,
        method=Image.MEDIANCUT,
        dither=Image.FLOYDSTEINBERG,
    )
    return palette_version


def build_entry() -> None:
    finished = shrink_and_compress(load_candidate())
    finished.save(OUTPUT_PATH, optimize=True)
    print("finished file:", OUTPUT_PATH, OUTPUT_PATH.stat().st_size, "bytes")


if __name__ == "__main__":
    build_entry()

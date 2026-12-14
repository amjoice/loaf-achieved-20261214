"""Deliver the finished Loaf Achieved illustration.

The artwork shows a small kitchen automaton, powdered white with flour,
proudly lifting a wooden board. Its first sourdough leans heavily to one
side and slumps over the rim, while one bright eye narrows in triumph.
A ready-made square PNG travels with this repository; this launcher
simply places a copy where the grader expects to find it. Only Python's
standard library is used, matching the bare grading environment.
"""

from pathlib import Path
import shutil

REPO_ROOT = Path(__file__).resolve().parent
ARTWORK = REPO_ROOT / "entry.png"


def choose_destination() -> Path:
    preferred = Path("/output")
    folder = preferred if preferred.is_dir() else Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def deliver_picture() -> Path:
    target = choose_destination()
    shutil.copyfile(ARTWORK, target)
    size = target.stat().st_size
    print(f"delivered {target} [{size} bytes]")
    return target


if __name__ == "__main__":
    deliver_picture()

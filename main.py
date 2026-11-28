"""make.fun entry: Sum up 27 November's world news in one image.

The simplest allowed program: copy the image held in this repository
to /output/entry.png. No network, no randomness, deterministic:
running it twice writes the same bytes.
"""
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"
DST = Path("/output/entry.png")


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""make.fun bounty: Sum up 4 December's world news in one image.

Writes the news digest poster (1024x1024 PNG) to /output/entry.png.
The poster lives in this repository as entry.png; this program just copies it.
Fully deterministic: no network access, no randomness, no timestamps.
Running this script twice produces byte-identical output.
"""

import shutil
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_SRC = _HERE / "entry.png"
_DST = Path("/output/entry.png")


def main() -> None:
    _DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(_SRC, _DST)
    print(f"wrote {_DST} ({_DST.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

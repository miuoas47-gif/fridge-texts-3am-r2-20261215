#!/usr/bin/env python3
"""Write the one-line 3am fridge text for the make.fun bounty."""

import os
from pathlib import Path

LINE = "u up? it's 3am and you're eating shredded cheese by the handful in my light, standing up, like a raccoon with a mortgage."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

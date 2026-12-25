"""Broken-resolution confession, delivered as one short line.

The bounty asks for a funny admission naming a New Year's resolution
and the way it collapsed. This program stores that admission below and
saves it as entry.txt inside the folder named by MAKEFUN_OUTPUT_DIR,
falling back to /output when the variable is absent.
"""

import os
from pathlib import Path

CONFESSION = (
    "I resolved: no more lying this year. At 12:02 a.m., my wife asked "
    "if her sister could move in; I said yes, and she texted her "
    "before I could blink: He agreed."
)
# The sealed scorer accepts between 1 and 160 characters.
CHARACTER_CAP = 160


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def run() -> None:
    text = CONFESSION.strip()
    if not 1 <= len(text) <= CHARACTER_CAP:
        raise ValueError("confession must fit the 160-character gate")
    target = destination()
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    run()

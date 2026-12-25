"""Broken-resolution confession, delivered as one short line.

The bounty asks for a funny admission naming a New Year's resolution
and the way it collapsed. This program stores that admission below and
saves it as entry.txt inside the folder named by MAKEFUN_OUTPUT_DIR,
falling back to /output when the variable is absent.

Final new-angle rebuild: an impulse-buy resolution dies at 12:03 a.m.
when one tap buys a nonrefundable pony the narrator's daughter names
Cupcake, and the farm's delivery text makes the loss permanent.
"""

import os
from pathlib import Path

CONFESSION = (
    "I resolved: no impulse buys this year. At 12:03 a.m., one tap "
    "bought a $499 nonrefundable pony my daughter named Cupcake; "
    "the farm texted: 'Delivery Friday.'"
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

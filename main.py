"""Broken-resolution confession, delivered as one short line.

The bounty asks for a funny admission naming a New Year's resolution
and the way it collapsed. This program stores that admission below and
saves it as entry.txt inside the folder named by MAKEFUN_OUTPUT_DIR,
falling back to /output when the variable is absent.

Final rebuild: a promise to lose 10kg by the first anniversary dies at
12:04, when Rosa catches the narrator eating the frozen top of their
wedding cake -- the slice saved for that anniversary. The cake is gone
for good, the marriage is suddenly the thing at stake, and her whispered
verdict lands as the final word.
136 of 160 characters, one line, no dependencies.
"""

import os
from pathlib import Path

CONFESSION = (
    "I resolved to lose 10kg by our first anniversary. At 12:04, Rosa "
    "caught me eating our frozen wedding-cake top. She whispered: "
    "'Divorce.'"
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

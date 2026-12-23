"""The Resolution I Already Broke: one funny line.

Writes a single line (at most 160 characters) confessing the New Year's
resolution already broken and how, to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "I resolved to save money, then bought a $40 planner to track my "
    "spending. Page one: 'planner, $40.' Still my best-documented mistake."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

"""The Resolution I Already Broke: one funny line.

Writes a single line (at most 160 characters) confessing the New Year's
resolution already broken and how, to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Standard library only, deterministic,
no network or model calls.
"""

import os

LINE = (
    "I resolved: no alcohol this year. At 12:04 a.m., I toasted that with "
    "champagne I'd rebranded as sparkling accountability."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

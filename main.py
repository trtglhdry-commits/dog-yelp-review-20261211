"""Your Dog's One-Line Yelp Review of Living With You.

Writes the dog's single Yelp-style review line to /output/entry.txt
(or $OUTPUT_PATH when set), UTF-8, within the 1-199 character gate.
"""

import os
from pathlib import Path

LINE = (
    "3 stars: he hides one pill in cheese and thinks I can't count. "
    "I eat the cheese, park the pill behind the blue sofa, "
    "and collect my apology belly rub."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "review must fit the 1-199 character gate"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

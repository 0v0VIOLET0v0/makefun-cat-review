#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single-line cat review of its human to /output/entry.txt
(or $OUTPUT_DIR/entry.txt). Stdlib only.
"""

import os
from pathlib import Path

REVIEW = (
    "Five stars for the warm laptop bed, zero for the locked bathroom door "
    "\u2014 the 3 a.m. zoomies stay, no refunds."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

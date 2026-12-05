#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR when set): a pick between gold
and Bitcoin as the better store of value a year from today, with the
reason, in the entrant's own words.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin: issuance now trails gold's mine supply while ETF demand "
    "absorbs new coins \u2014 a redemption wave could cut it hard in weeks."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1-140 characters,
    # a single line, not only whitespace. Write the line with no
    # trailing newline so the file's character count is exactly the
    # entry's length.
    if not text or "\n" in text or len(text) > 140:
        raise SystemExit("entry must be one line of 1-140 characters")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

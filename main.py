#!/usr/bin/env python3
"""Write the doomsday prediction entry deterministically."""

import os
from pathlib import Path

ENTRY = (
    "June 30, 2032 at 23:59:60 UTC, during a leap second: "
    "Earth takes one extra second to think, looks at humanity, "
    "and decides not to resume."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1-200 non-whitespace characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

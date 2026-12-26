#!/usr/bin/env python3
"""Write the one line said to the alarm clock to entry.txt."""

import os
from pathlib import Path

LINE = (
    "shh, okay, nine more minutes — i'll skip the shower, "
    "eat toast in the car, tomorrow-me can be mad"
)


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry line must not be only whitespace")
    if LINE != LINE.strip():
        raise SystemExit("entry line must not have leading/trailing whitespace")
    if any(ch in LINE for ch in "\n\r\t"):
        raise SystemExit("entry line must be a single line without tabs")
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"entry line must be 1-160 characters, got {len(LINE)}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()

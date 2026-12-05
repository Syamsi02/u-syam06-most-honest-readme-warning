#!/usr/bin/env python3
"""make.fun entry: The Most Honest README Warning.

Writes one sentence to sit at the very top of a legacy codebase's README:
the warning every maintainer wishes had been there before they opened the
repository. At most 240 characters. Pure Python 3.13 stdlib, no network,
no input files.
"""

from pathlib import Path

ENTRY = (
    "WARNING: This code works, nobody knows why, and the one person who "
    "understood it left in 2019. Touch nothing. Pray often. Good luck."
)

MAX_CHARS = 240


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1 to 240 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()

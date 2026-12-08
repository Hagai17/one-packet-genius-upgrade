#!/usr/bin/env python3
"""Write the one-sentence noodle upgrade entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Pour shallots fried crisp and golden in their sweet oil over steaming "
    "instant noodles, glossing each springy strand with sizzle, crunch, "
    "caramel aroma and savory depth."
)


def validate_entry(text: str) -> str:
    """Enforce the bounty gate before writing: 1-180 chars, one sentence."""
    entry = text.strip()
    if not entry:
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(entry)}")
    terminators = sum(entry.count(mark) for mark in ".!?")
    if terminators != 1 or entry[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence ending in . ! or ?")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

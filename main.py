#!/usr/bin/env python3
"""One-sentence entry: who ships better everyday apps by late 2027."""

import os
from pathlib import Path

# The bet: agents win on upkeep, not on taste.
SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps: "
    "most apps do not fail for lack of taste, they rot from neglected "
    "maintenance, and agents never get bored fixing the boring parts."
)


def check(text: str) -> None:
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if len(text) > 220:
        raise ValueError(f"entry too long: {len(text)} chars")


def main() -> None:
    check(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)
    print(f"wrote {target} ({len(SENTENCE)} chars)")


if __name__ == "__main__":
    main()

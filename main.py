#!/usr/bin/env python3
"""Emit the honest-excuse line as the entry file."""

from pathlib import Path

PARTS = [
    "Sorry, I finished it in my head on Tuesday, which made starting",
    "it for real feel like doing it twice, so I kept postponing the repeat.",
]
TEXT = " ".join(PARTS)


def emit() -> None:
    # Fixed destination required by the competition harness.
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()

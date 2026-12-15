#!/usr/bin/env python3
"""Write one honest excuse for a missed deadline to the output file."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I finished it in my head on Tuesday, which made starting it "
    "for real feel like doing it twice, so I kept postponing the repeat."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

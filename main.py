#!/usr/bin/env python3
"""Donut Duel entry: render the 1 kg high-protein donut recipe to entry.txt.

The recipe lives in recipe.txt next to this file. This program resolves it
relative to its own location (never the working directory), checks it fits
the sealed scorer's gate (UTF-8 text, 1-1000 characters, not blank), and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys
from pathlib import Path


def recipe_path() -> Path:
    return Path(__file__).resolve().parent / "recipe.txt"


def load_recipe() -> str:
    text = recipe_path().read_text(encoding="utf-8")
    if not text.strip():
        raise SystemExit("recipe.txt is blank")
    if len(text) > 1000:
        raise SystemExit(f"recipe is {len(text)} chars, over the 1000-char gate")
    return text


def main() -> int:
    text = load_recipe()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(text, encoding="utf-8")
    print(f"wrote {entry} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

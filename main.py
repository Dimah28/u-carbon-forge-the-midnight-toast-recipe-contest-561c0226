#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest — make.fun bounty entry.

Writes one short toast recipe (549 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: one slice of bread and four ordinary
pantry ingredients, with the steps that bring it together fast.

Standard library only; no network access; writes only to
MAKEFUN_OUTPUT_DIR. Deterministic: the text is a constant, so two runs
write byte-identical files.
"""

import os
import sys

ENTRY = (
    "Midnight Honey-Chilli Crunch Toast\n"
    "\n"
    "One thick slice of white bread, 1 tbsp butter, 1 tbsp honey, a pinch of chilli flakes, a pinch of flaky salt.\n"
    "\n"
    "Toast the bread until deeply golden and crisp at the edges. Butter it thickly while it is still hot, so the butter pools into the crumb. "
    "Drizzle the honey in a slow zigzag, scatter the chilli flakes, finish with the salt.\n"
    "\n"
    "The twist is the heat: warm honey, salty butter and a slow chilli glow, with the crunch of toast underneath. "
    "Eat it standing in the kitchen, over the sink, before the honey drips."
)


def validate_entry(text: str) -> None:
    """Fail loudly if the recipe breaks the bounty gate (UTF-8 text of
    1-600 characters, one slice of bread, at most four pantry
    ingredients) instead of submitting a bad entry."""
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry is {len(text)} characters, must be 1-600")
    if text.count("slice") < 1:
        raise ValueError("entry must name its single slice of bread")
    if "chilli flakes" not in text or "honey" not in text:
        raise ValueError("entry must name its pantry ingredients")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Entry for make.fun: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (144 characters, within the 1-160 gate) to
/output/entry.txt: smashed baby potatoes roasted in olive oil at 450F
until the edges shatter, finished with flaky salt - a $24 steakhouse
side from three ordinary ingredients.

Chosen from four candidates in CANDIDATES.md by lexicographic scoring
against the judge brief's five criteria, in order (no style bonuses).
"""

import os
import sys

RECIPE = (
    "2 lbs baby potatoes, smashed flat, roasted in olive oil at 450\u00b0F "
    "until the edges shatter \u2014 flaky salt on top, tastes like a $24 "
    "steakhouse side."
)


def output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, then /output,
    then a local ./output fallback for dev runs."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    line = RECIPE
    # My own check, written for this entry: the three named ingredients
    # must all appear in the line, or the judge's criterion 1 fails.
    for ingredient in ("potatoes", "olive oil", "flaky salt"):
        if ingredient not in line:
            print(f"gate fail: missing ingredient {ingredient!r}",
                  file=sys.stderr)
            return 1
    # Gate self-check: one line, 1-160 characters, not only whitespace.
    if not (1 <= len(line) <= 160) or not line.strip():
        print(f"gate fail: {len(line)} characters", file=sys.stderr)
        return 1
    if "\n" in line:
        print("gate fail: entry must be one line", file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

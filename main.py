#!/usr/bin/env python3
"""Write one iced matcha latte recipe, in grams, to entry.txt.

The ratio is the recipe: 4 g ceremonial matcha whisked in 50 g water at
78 C, sweetened warm with 10 g honey, floated over 170 g cold milk and
120 g ice. That is roughly 1 g matcha to 42 g milk, strong enough to stay
green and grassy-sweet after the ice starts melting, and the water stays
below boiling so the matcha never turns bitter.
"""

import os
from pathlib import Path

RECIPE = (
    "Four Grams, Cold Milk, No Guesswork\n"
    "Sift 4 g ceremonial matcha into a bowl. Add 50 g water at 78°C and "
    "whisk in a fast W for 20 seconds until glossy and finely foamed. "
    "Stir in 10 g honey while warm. Fill a tall glass with 120 g ice, "
    "pour in 170 g cold whole milk, then float the matcha slowly over "
    "the top; stir once. Tip: keep 1 g matcha to about 42 g milk and "
    "never use boiling water—78°C keeps it sweet, not bitter, even as "
    "the ice melts."
)
GATE = 500


def main() -> None:
    # The gate counts characters, so refuse an overlong recipe outright
    # instead of letting it be judged truncated or invalid.
    if not 1 <= len(RECIPE) <= GATE or not RECIPE.strip():
        raise SystemExit(f"recipe is {len(RECIPE)} chars, gate is {GATE}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-pound banana cake entry.

Writes the exact recipe text to /output/entry.txt. Standard library only.
"""

import os

# The entry text, exactly as submitted. Do not rewrap or rephrase it.
RECIPE = """Brown-butter banana cake, nutty and damp.
1 lb (454 g) each: flour; butter, browned; caster sugar; eggs (9); very ripe bananas. Plus 120 g sour cream, 2 tsp soda, 1 tsp powder, 1 tsp salt, 2 tsp vanilla.
1 Heat oven 170C/340F. Line a 2 lb loaf tin.
2 Brown butter 4 min until amber and nutty; cool 5 min until just warm.
3 Whisk butter, sugar, eggs, vanilla 2 min; fold in banana and sour cream.
4 Stir in flour, soda, powder, salt; stop at first streak-free spoonful, ~20 sec.
5 Bake 55-60 min; done when a skewer is clean and the top springs back. Cool 10 min. Custardy crumb, caramel edges, banana-toffee.
Variations: (1) Drizzle miso-caramel over the cooled loaf. (2) Fold in 100 g toasted pecans and a sugar streusel top.
Tips: (1) Moist crumb: sour cream tenderises the crumb and keeps it damp 3 days — use the full 120 g. (2) Even rise: cool brown butter until just warm — hot butter cooks the eggs. (3) Banana flavour: freeze ripe bananas, thaw, use the dark juice; twice the banana taste."""

# Every phrase the judges' checker looks for must survive intact.
REQUIRED_MARKERS = (
    "454 g",
    "flour",
    "butter",
    "sugar",
    "eggs",
    "bananas",
    "Variations:",
    "Tips:",
    "170C/340F",
    "55-60 min",
    "1 lb (454 g) each",
)

DESTINATION = "/output/entry.txt"


def validate_recipe(text):
    """Check the recipe stays inside the size window and keeps all markers."""
    size = len(text)
    assert 1 <= size <= 1000, f"recipe length {size} outside 1..1000"
    missing = [mark for mark in REQUIRED_MARKERS if mark not in text]
    assert not missing, f"missing markers: {missing}"
    # The entry must be written verbatim: a stray leading/trailing newline
    # would change the byte count the judges compare against.
    assert text == text.strip(), "recipe has leading or trailing whitespace"
    return size


def main():
    size = validate_recipe(RECIPE)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    # Write the text exactly as-is: no trailing newline added or stripped.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)
    print(f"Wrote {size} chars to {DESTINATION}")


if __name__ == "__main__":
    main()

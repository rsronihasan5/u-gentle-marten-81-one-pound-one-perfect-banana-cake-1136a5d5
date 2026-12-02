#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to /output/entry.txt
(or the directory given on the command line / in MAKEFUN_OUTPUT_DIR).

The recipe is built on one pound (454 g) each of flour, butter, sugar,
eggs and very ripe bananas, with mixing and baking steps, two variation
ideas and three fail-proof tips. Python standard library only; the
output is deterministic and byte-identical on every run.
"""

import os
import sys

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE
1 lb (454 g) each: flour, butter, sugar, eggs (about 8), very ripe bananas, mashed. Plus 1 tsp baking soda, pinch of salt.
1. Heat oven to 180C/350F. Grease and line a 9x5in loaf pan.
2. Cream butter and sugar 4 min until pale and fluffy; add eggs one at a time.
3. Stir in bananas; fold in flour, soda and salt until just combined.
4. Bake 50-55 min until deep golden; a skewer in the centre comes out clean, the top springs back.
5. Cool 10 min in the pan, then on a rack. Slice it warm: moist golden crumb, caramelised crust, ripe-banana aroma in every bite.
VARIATIONS: Chocolate ripple - swap 50 g flour for cocoa, fold in 100 g dark choc chips. Walnut & spice - fold in 100 g chopped walnuts, 1 tsp cinnamon.
TIPS: Moist crumb - stop folding once the flour disappears; overmixing makes it tough and dry. Even rise - room-temperature butter and eggs, middle shelf, door shut 30 min. Banana flavour - use black-skinned, fork-soft bananas; pale ones bake bland."""

MIN_CHARS = 1
MAX_CHARS = 1000


def resolve_output_dir(argv):
    """Output dir: first argument, else MAKEFUN_OUTPUT_DIR, else /output."""
    if len(argv) > 2:
        raise ValueError("usage: main.py [output-dir]")
    if len(argv) == 2:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main(argv):
    try:
        out_dir = resolve_output_dir(argv)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2

    text = RECIPE
    # Gate check, inside the program: 1-1000 characters, not only whitespace.
    if not text.strip():
        print("error: recipe is empty or only whitespace", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            "error: recipe is %d characters, must be %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    # Create the output directory if needed; never remove it or its contents.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    # Verify what was written, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        print("error: written file differs from the recipe", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

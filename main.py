#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one complete classic banana cake recipe (995 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the variable is
unset). The text is fixed and deterministic: two runs produce byte-identical
output. No network, no input files, no randomness.
"""

import os
import sys

RECIPE = """ONE-POUND BANANA CAKE \u2014 golden, moist, pure banana.

1 lb (454g) each: flour; butter, soft; sugar; eggs (about 8); very ripe bananas (about 4), mashed. Plus 1 tsp baking soda, 1/2 tsp salt, 1 tsp vanilla.

Oven 350\u00b0F (175\u00b0C); grease a 9x13in pan. Cream butter and sugar till pale and fluffy, 3 min. Beat in eggs one at a time, then vanilla and bananas. Fold in flour, soda and salt till no streaks remain. Bake 40-45 min until a skewer comes out clean and the top springs back. Cool 15 min in the pan.

Variations: (1) Chocolate-walnut \u2014 fold in 100g dark chocolate chips and 75g toasted walnuts. (2) Caramel upside-down \u2014 line the pan with butter, 50g brown sugar and banana slices, pour batter over, invert to serve.

Tips: (1) Moist crumb \u2014 stop the second the flour disappears; overmixing toughens and dries it. (2) Even rise \u2014 room-temperature eggs and butter, middle shelf, don't open the door for 25 min. (3) Banana flavour \u2014 use black-speckled bananas; pale ones taste bland and starchy."""


def main() -> int:
    text = RECIPE
    chars = len(text)
    if not 1 <= chars <= 1000:
        print(f"recipe is {chars} characters, outside the 1-1000 gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Self-check: what landed on disk must be exactly the recipe, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("verification failed: entry.txt differs from the recipe", file=sys.stderr)
        return 1
    print(f"wrote {path} ({chars} characters, {len(text.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

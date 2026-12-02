#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe (986 characters, under the
1000-character cap) to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the
same bytes on every run.
"""
import os
import sys

RECIPE = (
    "Banana Pound Cake\n"
    "\n"
    "Heat oven to 350F (175C). Grease a 13x9 inch pan, line with parchment.\n"
    "\n"
    "Cream 1 lb butter (454g) with 1 lb sugar (454g) 3-4 min until pale and "
    "fluffy. Beat in 9 large eggs (1 lb, 454g) one by one, then 2 tsp "
    "vanilla. Mash 1 lb very ripe bananas (454g, about 4, skins black), "
    "leaving chunks. Whisk 1 lb flour (454g) with 2 tsp baking soda, 1 tsp "
    "baking powder, 1 tsp salt. Fold flour and bananas into the butter in "
    "turns, ending with flour; stop when no flour shows.\n"
    "\n"
    "Bake 55-65 min until a skewer is clean, top springs back, edges pull "
    "away. Cool 15 min in pan, then on a rack. Slice warm: golden "
    "caramel-edged crumb, tender, damp, smelling of banana, brown butter.\n"
    "\n"
    "Variations: fold in 150g dark chocolate chips and 100g toasted "
    "walnuts; or 100g desiccated coconut and zest of 1 lime.\n"
    "\n"
    "Tips: use black-skinned bananas, underripe ones taste flat. Keep "
    "butter and eggs at room temperature for an even rise. Never open the "
    "oven in the first 30 min, or the centre sinks."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    data = RECIPE.encode("utf-8")
    if not 1 <= len(RECIPE) <= 1000:
        print(f"entry must be 1-1000 characters, got {len(RECIPE)}", file=sys.stderr)
        return 1
    if RECIPE != RECIPE.strip():
        print("entry must not start or end with whitespace", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != RECIPE:
        print("verification failed: text mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

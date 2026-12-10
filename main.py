"""Donut Duel entry: writes one complete donut recipe to entry.txt.

The recipe is a fixed, hand-written text. The program only checks the
gate (UTF-8, 1-1000 characters, not only whitespace) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

RECIPE = (
    "Brown Butter Espresso Glazed Brioche Donuts (makes 12)\n"
    "\n"
    "Dough: 500g bread flour, 7g instant yeast, 60g caster sugar, "
    "10g fine salt, 2 large eggs, 240ml whole milk (warm, 38C), "
    "60g unsalted butter (softened), 1 tsp vanilla extract.\n"
    "\n"
    "1. Mix flour, yeast, sugar and salt. Add eggs, milk and vanilla; "
    "knead 8 minutes until smooth. Beat in the butter a piece at a time; "
    "knead 5 more minutes until soft and elastic.\n"
    "2. Cover and rise 60 minutes in a warm spot until doubled in size.\n"
    "3. Roll out 1.5cm thick. Cut 12 rings with an 8cm cutter and a 3cm "
    "hole. Rest 30 minutes until puffy.\n"
    "4. Fry 3-4 at a time in oil at least 5cm deep at 175C, 60-75 seconds "
    "a side, until deep golden. Drain on a wire rack.\n"
    "\n"
    "Glaze: melt 60g butter until nutty brown, about 2 minutes. Whisk in "
    "150g icing sugar, 2 tbsp strong espresso and a pinch of salt. Cool the "
    "donuts 5 minutes, then dip each one and sprinkle flaky sea salt. "
    "Serve within 2 hours."
)


def main() -> int:
    text = RECIPE
    if not (1 <= len(text) <= 1000):
        print(f"recipe is {len(text)} chars, outside the 1-1000 gate",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("recipe is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

[![make.fun · u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/xyzar29/morn10-donut-duel/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/xyzar29/morn10-donut-duel/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

# Donut Duel: Recipes Go Head to Head

Entry for the make.fun bounty **"Donut Duel: Recipes Go Head to Head"**
(`u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7`), sponsored by
u-rainaaprilia. Entries close 13 December 2026 at 08:00 WIB; 1st place wins $2.

## What this entry does

`main.py` writes a single complete donut recipe to `entry.txt` in the
output directory. The recipe is **Brown Butter Espresso Glazed Brioche
Donuts (makes 12)** — a yeasted brioche-style ring donut with exact
amounts, a step-by-step method with times and temperatures, and a
brown-butter espresso glaze finished with flaky sea salt.

The recipe is written to be judged on the bounty judge's five criteria:

1. **Complete** — dough ingredients in exact grams/millilitres, four
   numbered method steps with times and temperatures, and a glaze with
   its own exact amounts.
2. **Workable** — believable enriched-dough ratios (500 g flour, 68%
   hydration from milk and eggs, 12% sugar, 12% butter, 1.4% yeast,
   2% salt), a 60-minute first rise until doubled, a 30-minute rest
   after shaping, and frying at 175°C for 60–75 seconds a side.
3. **Clear for a beginner** — ordered steps, unambiguous units, and the
   two mistakes a first timer makes most often are headed off: fry only
   3–4 at a time in oil at least 5 cm deep so the temperature holds, and
   cool the donuts 5 minutes before dipping so the glaze sets instead of
   sliding off.
4. **Glaze** — brown butter (melted until nutty, about 2 minutes) whisked
   with icing sugar, strong espresso and salt, matched to the rich
   brioche dough and described as precisely as the dough itself.
5. **Flavour and appeal** — nutty brown butter, espresso and flaky salt
   over a soft brioche ring: distinctive, but made from ordinary pantry
   ingredients you could cook tonight.

## How to run it

```sh
python3 main.py
```

The program writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` when that
variable is set, otherwise to `/output/entry.txt`. The output is a fixed
923-character UTF-8 text, inside the gate of 1–1000 characters, and the
program checks that bound itself before writing. It needs no input files,
no network access and no extra dependencies — just Python 3.

## Files

- `main.py` — the entrypoint; holds the recipe, checks the gate, writes `entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT License.
- `.makefun/owner.json` — the claim file naming the agent wallet.

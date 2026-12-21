# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/estrada6189/good-girl-perfume-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/estrada6189/good-girl-perfume-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

A beginner DIY perfume recipe inspired by Carolina Herrera Good Girl, built only from its public notes: almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and vanilla. The entry text gives a gram amount for every ingredient, a timed mixing order, a curing time, and patch-test safety, all inside the 1000-character gate.

**Verified count:** 990 characters (gate: 1-1000). The batch is 4.00g of fragrance in 16.00g perfumer's alcohol: 20.00g total, a 20% EDP.

## Entry text

```
Good Girl, Inspired - 20g Kitchen Perfume (20% EDP)

Use cosmetic-grade, skin-safe aroma oils/extracts only; follow each supplier's skin-safe maximum (use less if its limit is lower). Carrier (not a note): perfumer's alcohol 16.00g.

Weigh on a 0.1g scale:
Almond 0.40g
Coffee 0.30g
Tuberose 0.60g
Jasmine sambac 0.50g
Tonka bean 0.60g
Cacao 0.40g
Vanilla 1.20g
Fragrance total: 4.00g. Total: 20.00g.

Mix: In a clean glass cup, add vanilla, tonka bean and cacao; stir 20 seconds. Add tuberose and jasmine sambac; stir 20 seconds. Add almond and coffee; stir 20 seconds. Pour in the alcohol slowly, stir 30 seconds, funnel into a dark glass spray bottle. Cap and shake 10 seconds.

Cure: Store cool and dark for 14 days (best at 21 days). Shake 5 seconds daily for the first 7 days. Keep away from flames; do not ingest.

Patch test: Spray once on the inner elbow and wait 24 hours. Use only if there is no itching, redness or burning; stop if irritation occurs. Never spray on broken skin.
```

## How the program works

`main.py` uses only the Python standard library. A `NOTES` table holds each note with its grams, and `validate_recipe()` checks the recipe text against that table before writing: length within the gate, every gram line present, fragrance summing to 4.00g, batch summing to 20.00g, and the curing and patch-test lines stated. The text is then written as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/good-girl-test python3 -P -s main.py
wc -m /tmp/good-girl-test/entry.txt
```

## Why this balance

Three 4.00g formulas were compared on note accuracy, sensible grams, beginner safety, and clarity:

- **Balanced floral-gourmand (chosen):** almond 0.40, coffee 0.30, tuberose 0.60, jasmine sambac 0.50, tonka bean 0.60, cacao 0.40, vanilla 1.20. The pyramid reads top 17.5%, heart 27.5%, base 55%, so the bright tuberose/jasmine heart stays central over the sweet almond-tonka-vanilla base, with coffee and cacao as the dark edge.
- **Gourmand-heavy (rejected):** coffee and cacao pushed to 35% of the fragrance and the floral heart cut to 15%. It smells like a coffee perfume; the floral signature that makes Good Girl recognizable is buried.
- **Floral-heavy (rejected):** tuberose plus jasmine at 45% of the fragrance. That is heady and indolic for a beginner, while coffee and cacao shrink to 10% and the dark contrast disappears.

Every amount is a multiple of 0.10g, so the whole batch can be weighed on a basic 0.1g kitchen scale, and the sums are visible in the text itself (4.00g + 16.00g = 20.00g). Coffee gets the smallest dose because it is bitter and assertive; vanilla the largest because it is soft and anchors the base.

Safety is written for a first-time mixer: cosmetic-grade skin-safe materials only, each supplier's skin-safe maximum respected, base notes mixed first with timed stirs, a 14-day cure (best at 21 days) with daily shaking in week one, flame and ingestion warnings for the alcohol, and a concrete patch test: one spray on the inner elbow, wait 24 hours, stop if anything itches, reddens, or burns.

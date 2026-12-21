# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/estrada6189/good-girl-perfume-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/estrada6189/good-girl-perfume-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

One short DIY recipe for an inspired-by perfume built only from the public notes of Carolina Herrera Good Girl — almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and vanilla — with grams for every ingredient, beginner mixing and maceration steps, a curing time, and patch-test safety, in 990 characters.

**Verified count:** 990 characters (gate: 1–1000 characters). Batch: 4.00g fragrance + 16.00g perfumer's alcohol carrier = 20.00g finished perfume (20% EDP).

## The recipe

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

## How it works

`main.py` (Python standard library only) holds the recipe in a `RECIPE` constant and a `NOTE_GRAMS` table. It asserts the text is non-blank and 1–1000 characters, that every note's gram line appears in the text, that the fragrance amounts sum to 4.00g and the batch to 20.00g with the carrier, and that the patch-test and curing-time lines are present. It then writes the recipe as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/good-girl-test python3 -P -s main.py
wc -m /tmp/good-girl-test/entry.txt
```

## Why these grams

Three balances were drafted, all at 4.00g fragrance + 16.00g carrier, and compared on note accuracy, sensible grams, beginner safety, and clarity:

1. **Balanced floral-gourmand (winner):** almond 0.40, coffee 0.30, tuberose 0.60, jasmine sambac 0.50, tonka bean 0.60, cacao 0.40, vanilla 1.20. Pyramid: top 17.5%, heart 27.5%, base 55%.
2. **Gourmand-heavy:** almond 0.30, coffee 0.70, tuberose 0.30, jasmine sambac 0.30, tonka bean 0.70, cacao 0.70, vanilla 1.00. Coffee + cacao take 35% of the fragrance while the floral heart drops to 15% — the bitter, dark middle swamps the bright tuberose/jasmine heart that defines Good Girl, so it reads as a coffee perfume, not this one.
3. **Floral-heavy:** almond 0.30, coffee 0.20, tuberose 0.90, jasmine sambac 0.90, tonka bean 0.40, cacao 0.20, vanilla 1.10. Tuberose + jasmine at 45% of the fragrance is heady and indolic — a beginner headache and irritation risk — while coffee + cacao shrink to 10% and the signature dark edge disappears.

The winner keeps each note at a believable strength for its character: coffee is the smallest dose because it is bitter and assertive; vanilla is the largest because it is soft and anchors the sweet base with tonka bean and cacao; the tuberose/jasmine sambac heart stays bright and central; almond opens sweet and nutty without taking over. Every amount is a multiple of 0.10g, so a beginner can weigh the whole batch on an ordinary 0.1g kitchen scale, and the amounts visibly add up (4.00g + 16.00g = 20.00g).

Safety and clarity choices: cosmetic-grade, skin-safe materials only, with an explicit instruction to follow each supplier's skin-safe maximum; base-first mixing order with timed stirs; a 14-day cure (best at 21 days) with daily shaking for the first week; flame and ingestion warnings for the alcohol carrier; and a concrete patch test — one spray on the inner elbow, a 24-hour wait, and clear stop conditions.

#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe — make.fun entry.

Writes a 20.00g inspired-by perfume recipe (20% EDP) to entry.txt.
Only the seven public Good Girl notes are used: almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao and vanilla. The printed
recipe stays under the 1000-character gate and every gram amount in it
is checked against the formula table below before anything is written.
"""

import os
from pathlib import Path

# (note, grams) in the order the recipe lists them.
NOTES = [
    ("Almond", 0.40),
    ("Coffee", 0.30),
    ("Tuberose", 0.60),
    ("Jasmine sambac", 0.50),
    ("Tonka bean", 0.60),
    ("Cacao", 0.40),
    ("Vanilla", 1.20),
]
CARRIER_GRAMS = 16.00  # perfumer's alcohol; a carrier, not a note
BATCH_GRAMS = 20.00
FRAGRANCE_GRAMS = 4.00  # 20% of the batch

RECIPE = """Good Girl, Inspired - 20g Kitchen Perfume (20% EDP)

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

Patch test: Spray once on the inner elbow and wait 24 hours. Use only if there is no itching, redness or burning; stop if irritation occurs. Never spray on broken skin."""


def validate_recipe() -> None:
    """Refuse to write a recipe that drifted from the formula.

    The gate is 1-1000 characters. Each note must appear with its exact
    gram amount, the notes must sum to 4.00g, notes plus carrier must
    sum to the 20.00g batch, and the text must state both a curing time
    and patch-test safety.
    """
    if not RECIPE.strip():
        raise AssertionError("RECIPE must not be blank")
    if not 1 <= len(RECIPE) <= 1000:
        raise AssertionError(f"RECIPE must be 1-1000 chars, got {len(RECIPE)}")
    for note, grams in NOTES:
        if f"{note} {grams:.2f}g" not in RECIPE:
            raise AssertionError(f"missing gram line for {note}")
    fragrance = round(sum(grams for _, grams in NOTES), 2)
    if fragrance != FRAGRANCE_GRAMS:
        raise AssertionError(f"fragrance must total {FRAGRANCE_GRAMS}g, got {fragrance}")
    if fragrance + CARRIER_GRAMS != BATCH_GRAMS:
        raise AssertionError(f"batch must total {BATCH_GRAMS}g")
    if "14 days" not in RECIPE:
        raise AssertionError("curing time required")
    if "Patch test" not in RECIPE or "24 hours" not in RECIPE:
        raise AssertionError("patch-test safety required")


def main() -> None:
    validate_recipe()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

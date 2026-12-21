#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe — make.fun entry.

Writes one short DIY perfume recipe (1000 characters or fewer), built only
from the public Good Girl notes, to entry.txt.

The recipe is a 20.00g batch at 20% fragrance: 4.00g of notes in
16.00g perfumer's alcohol. Every gram amount in the text is cross-checked
against NOTE_GRAMS below, so the printed recipe can never drift from the
validated formula.
"""

import os
from pathlib import Path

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

# Grams per public note, in recipe order. Carrier is not a note.
NOTE_GRAMS = {
    "Almond": 0.40,
    "Coffee": 0.30,
    "Tuberose": 0.60,
    "Jasmine sambac": 0.50,
    "Tonka bean": 0.60,
    "Cacao": 0.40,
    "Vanilla": 1.20,
}
CARRIER_GRAMS = 16.00  # perfumer's alcohol


def validate_recipe() -> None:
    """Fail loudly if the printed recipe drifts from the formula.

    Checks the gate length, every note's gram line, the 4.00g fragrance
    total (20% of the 20.00g batch), the batch total with carrier, and
    that curing time and patch-test safety are both stated.
    """
    assert RECIPE.strip(), "RECIPE must not be blank"
    assert 1 <= len(RECIPE) <= 1000, f"RECIPE must be 1-1000 chars, got {len(RECIPE)}"
    for note, grams in NOTE_GRAMS.items():
        assert f"{note} {grams:.2f}g" in RECIPE, f"missing gram line for {note}"
    fragrance_total = round(sum(NOTE_GRAMS.values()), 2)
    assert fragrance_total == 4.00, f"fragrance must total 4.00g, got {fragrance_total}"
    batch_total = fragrance_total + CARRIER_GRAMS
    assert batch_total == 20.00, "batch must total 20.00g"
    assert round(fragrance_total / batch_total, 2) == 0.20, "must stay a 20% EDP"
    assert "Patch test" in RECIPE and "24 hours" in RECIPE, "patch-test safety required"
    assert "14 days" in RECIPE, "curing time required"


def main() -> None:
    validate_recipe()

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

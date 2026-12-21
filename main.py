#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe — make.fun entry (v1).

Writes one short DIY perfume recipe (1000 characters or fewer), built only
from the public Good Girl notes, to entry.txt.
"""

import os
from pathlib import Path

RECIPE = """Good Girl, Inspired - 20g Kitchen Perfume (about 20% EDP)

Use cosmetic-grade, skin-safe aroma oils or extracts only. Carrier (not a note): perfumer's alcohol 16.00g.

Weigh on a 0.1g scale:
Almond 0.40g
Coffee 0.30g
Tuberose 0.60g
Jasmine sambac 0.50g
Tonka bean 0.60g
Cacao 0.40g
Vanilla 1.20g
Fragrance total: 4.00g. Finished total: 20.00g.

Mix: In a clean glass cup, add vanilla, tonka bean and cacao; stir 20 seconds. Add tuberose and jasmine sambac; stir 20 seconds. Add almond and coffee; stir 20 seconds. Pour in the alcohol slowly, stir 30 seconds, then funnel into a dark glass spray bottle. Cap and shake 10 seconds.

Cure: Store cool and dark for 14 days (best at 21 days). Shake 5 seconds daily for the first 7 days. Keep away from flames; do not ingest.

Patch test: Spray once on the inner elbow and wait 24 hours. Use only if there is no itching, redness or burning; stop if irritation occurs. Never spray on broken skin."""


def main() -> None:
    assert RECIPE.strip(), "RECIPE must not be blank"
    assert 1 <= len(RECIPE) <= 1000, f"RECIPE must be 1-1000 chars, got {len(RECIPE)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

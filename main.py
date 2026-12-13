"""Lychee Bridge: one short inspired-by perfume recipe to /output/entry.txt.

Base-first layering lets the heavy patchouli dissolve before the volatile
citrus goes in, so a beginner gets a wearable spray the same evening.
"""

import os

ENTRY = (
    "Lychee Bridge: a 10ml Coco Mademoiselle-inspired spray to wear tonight. "
    "Need a 10ml glass spray bottle, dropper, perfumer's alcohol (or 190-proof "
    "vodka) and skin-safe fragrance/essential oils. "
    "1) Base first, so heavy oils dissolve: patchouli 3 drops, vetiver 1, "
    "vanilla 2, white musk 2. "
    "2) Heart: May rose 5, jasmine 4, lychee 3 \u2014 lychee bridges fruit to flowers. "
    "3) Top: Sicilian/sweet orange 6, bergamot FCF 4. "
    "Total 30 drops (~1.5ml); fill with alcohol to 10ml. "
    "4) Cap, shake 30 seconds, rest 2 hours (best tomorrow; no long maceration). "
    "One spray: bright orange-bergamot, then rose-jasmine-lychee, drying to "
    "clean patchouli, vetiver, vanilla, white musk. "
    "Too sharp? +2 orange. Too soft? +1 patchouli. "
    "Patch-test first; keep from flame. Inspired-by, not the proprietary formula."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

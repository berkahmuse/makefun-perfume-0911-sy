#!/usr/bin/env python3
"""Write one short DIY inspired-by solid perfume recipe to /output/entry.txt.

Original two-pour gradient balm built from the fragrance's public notes
only; not the commercial formula and not affiliated with the brand.
Set OUTPUT_DIR to redirect the output folder (used for self-checks).
"""

import os
import sys
from pathlib import Path

ENTRY = """Paris in a Pocket — 15g solid balm (inspired-by Coco Mademoiselle, not affiliated)
Kit: 15g tin, mug, pan, spoon; 7g beeswax (2 tsp), 8g jojoba (1.5 tsp), skin-safe fragrance oils.
1) Melt wax + jojoba in mug set in simmering water; off heat.
2) Stir in BASE + HEART drops: patchouli 2, vetiver 1, vanilla 2, white musk 3, May rose 4, jasmine 3, lychee 2. Pour 2/3 into tin; chill 10 min till just firm.
3) Re-warm rest gently, stir in TOP: Sicilian orange 5, bergamot 4, May rose 1. Pour as thin cap; cool 30 min. Use same day — no maceration.
Warm fingertip on balm, dab wrists/neck: citrus sparkles first, rose-jasmine-lychee blooms, patchouli-vanilla-musk lingers as cap wears to deeper heart.
Tweak: brighter +2 bergamot; softer +1g jojoba. Patch-test; avoid eyes/broken skin.
"""


def check(text):
    """Gate self-check: UTF-8 text, 1-800 characters, not only whitespace."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"length {len(text)} outside 1-800")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY)
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

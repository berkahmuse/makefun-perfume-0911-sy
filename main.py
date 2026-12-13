#!/usr/bin/env python3
"""Write one short DIY inspired-by solid perfume recipe to /output/entry.txt.

Original home blend built from the fragrance's public notes only;
not the commercial formula and not affiliated with the brand.
Set OUTPUT_DIR to redirect the output folder (used for self-checks).
"""

import os
import sys
from pathlib import Path

ENTRY = """Pocket Paris — 15g solid balm tin, no alcohol/spray, leak-free (inspired-by, not affiliated)
You need: 15g tin, heatproof cup, pan of water, spoon; 7g beeswax pellets (2 tsp), 8g jojoba oil (1.5 tsp), cosmetic fragrance oils.
1) Melt wax + jojoba in cup over simmering water (bain-marie). Off heat, stir in drops BASE first: patchouli 3, vetiver 1, vanilla 2, white musk 3. HEART: May rose 5, jasmine 4, lychee 3. TOP: Sicilian orange 6, bergamot 5.
2) Pour into tin, cool 1 hour until set. Lid on, rest 48 hours — no long maceration. Warm fingertip on balm, dab wrists/neck; citrus opens bright, rose-jasmine blooms, warm base lingers.
Tweak: brighter +2 bergamot; sweeter +1 vanilla; softer +1g jojoba next tin.
Safety: patch-test inner arm; avoid eyes/broken skin; keep tin cool/dry.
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

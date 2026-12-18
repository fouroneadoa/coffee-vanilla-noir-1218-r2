#!/usr/bin/env python3
"""Write the Coffee-Vanilla Noir kitchen-perfumery formula to entry.txt.

Stdlib only. Output directory: MAKEFUN_OUTPUT_DIR first, then OUT_DIR,
otherwise the current directory. The output directory is never deleted.
"""

ENTRY = """Coffee-Vanilla Noir, 20.0g
Inspired-by kitchen scent. Oils/absolutes 3.6g = 18% of 20.0g: coffee absolute 1.0g, vanilla absolute 1.0g, jasmine absolute 0.4g, orange blossom absolute 0.3g, pear accord 0.3g, pink pepper essential oil 0.2g, patchouli essential oil 0.2g, cedarwood essential oil 0.2g (1.0+1.0+0.4+0.3+0.3+0.2+0.2+0.2=3.6g; smallest 0.2g, weighable). Perfumer's alcohol/ethanol 16.4g. Total 3.6+16.4=20.0g.
1) Weigh oils into a glass vial, stir to one dark glossy liquid, no beads; stir back rim drops.
2) Add alcohol, shake clear; macerate 14-21 days cool/dark, shake gently daily. Sharpness fades weekly; if cloudy, let sediment settle.
3) Filter if needed, rest/cure 48h, bottle as spray. Check: coffee-vanilla, florals/pear, peppery patchouli-cedar. If coffee/vanilla dominate, swap 0.1g: 0.1g less vanilla, 0.1g more alcohol; total stays 20.0g.
Safety: patch-test inside elbow 24h before use. Flammable, keep from flame/eyes, do not drink, stop if irritation occurs.
"""

import os
from pathlib import Path


def main() -> None:
    oils = [1.0, 1.0, 0.4, 0.3, 0.3, 0.2, 0.2, 0.2]
    assert round(sum(oils), 10) == 3.6
    assert round(sum(oils) + 16.4, 10) == 20.0
    assert min(oils) == 0.2
    assert 1 <= len(ENTRY) <= 1000
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "."
    out_dir = Path(out)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

Call: $48,650 for Friday 18 December 2026.

Reasoning, checked 14 December 2026: U.S. spot bitcoin ETFs took in
$570.9M in the week ended 11 December, snapping a six-week outflow
streak that drained about $7.78B (The Block, from SoSoValue data).
The catch is concentration: Fidelity's FBTC alone drew $606.1M, more
than all twelve funds combined, and flows already flipped negative
again on Friday 11 December with a $197.2M outflow after the Federal
Reserve raised rates a quarter point on 9 December. One fund's buying
plus an early fade caps the relief bounce well under $50,000, so the
call sits about 2% above the roughly $47,700 spot price of 14
December rather than chasing the round number.
"""

import os

LINE = (
    "$48,650 next Friday: the $571M ETF inflow that snapped a six-week "
    "outflow streak was really Fidelity alone at $606M, and Friday "
    "already saw $197M leave."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1 to 160 characters, one line.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

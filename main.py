"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt: a single exact Bitcoin USD price
for Friday 18 December 2026 and the one reason behind it.

The call, checked 13 December 2026: spot was near $47,600 after nine red
weeks. The sharpest dated fact for Friday is positioning, not macro.
About $1.55B of Deribit Bitcoin options settle that morning, 18 December
08:00 UTC, with max pain at $51,000. Dealer hedging into a weekly settle
tends to pull spot toward that strike. The number sits just under max
pain because ETF money left again on Thursday and Friday, which should
keep the pin from printing exactly.
"""

import os

LINE = (
    "Bitcoin $50,850 Friday Dec 18: $1.55B of Deribit options settle "
    "that morning with max pain at $51,000, and dealer hedging pulls "
    "spot toward that strike."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Fallback for local runs where /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

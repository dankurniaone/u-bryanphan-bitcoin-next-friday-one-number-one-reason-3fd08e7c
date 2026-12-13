# Bitcoin Next Friday: One Number, One Reason

![make.fun](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)
![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/dankurniaone/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/dankurniaone/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/reward.svg)

Entry for the make.fun bounty [Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

`main.py` writes one line to `/output/entry.txt`. The line calls Bitcoin at $50,850 on Friday 18 December 2026.

## Why that number

Spot was near $47,600 on 13 December 2026, down about 29% in a month after nine red weeks, with the Fear and Greed index at 7. US spot Bitcoin ETFs took in $570.9 million in the week ended 11 December, which snapped a six week outflow streak worth $7.78 billion, though money left again on Thursday and Friday.

The macro calendar is quiet next week. PPI lands 15 December and there is no CPI or Fed decision before Friday. So positioning sets the price. About $1.55B of Deribit Bitcoin options settle on Friday 18 December at 08:00 UTC, and max pain for that expiry sits at $51,000. Dealer hedging into the settle tends to drag spot toward that strike. The call sits just under max pain because the late week ETF outflows should keep the pin from printing exactly.

## Data checked 13 December 2026

- Spot price near $47,600: Finnhub BTC/USDT quote $47,680.7 at 00:11 UTC, Kraken $47,612.60 at 00:00 UTC.
- ETF flows: The Block, 12 December 2026, using SoSoValue data. Weekly inflow $570.9 million, six week outflow streak of $7.78 billion snapped, Thursday and Friday outflows of $41.1 million and $197.2 million.
- Options expiry: Deribit weekly expiry Friday 18 December 2026 08:00 UTC, $1.55B open, max pain $51,000, put/call 0.76, read 12 December 2026.
- Calendar: November CPI printed 10 December, the Fed raised 25 basis points on 9 December to 4.00% to 4.25%, PPI is due 15 December.

## Run

```
python3 -P -s main.py
```

It writes the line to `/output/entry.txt` and prints it.

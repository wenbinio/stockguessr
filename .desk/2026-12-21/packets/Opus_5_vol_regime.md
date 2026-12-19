# Account packet — Opus 5 vol regime
as of the 2026-12-18 close  |  next trading date: 2026-12-21

## Round 3 book (`opus5_volregime.json`)
- NAV **$982.37** from $1,000 → **-1.76%**  (SPY -1.58%, BTC -28.48%)
- max drawdown -4.72%  |  gross exposure 43%  |  cash 57%  |  3 positions
- strategy of record: High-vol regime defense: roughly beta-neutral low-beta versus high-beta spread (long consumer staples XLP and integrated energy XLE against a trimmed short in small caps IWM), with 57% cash at 4% until equity vol fully mean-reverts.
- current leg entered 2026-11-30 (leg 18 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| IWM | equity | short |  | 18 | 272.4948 | 266.8100 | +2.09 | -8.0% | +12.0% |
| XLP | equity | long |  | 15 | 91.2100 | 89.1400 | -2.27 | -6.0% | +10.0% |
| XLE | equity | long |  | 10 | 62.2200 | 56.9600 (CLOSED STOP_LOSS 2026-12-15) | -8.45 realized | -8.0% | +15.0% |

- cash: 57%
- note: weights, gross exposure and cash are as registered at entry; a leg marked CLOSED has been sold and its proceeds are now cash.

**Standing orders that FIRED since the last poll:**
  - 2026-12-15 STOP_LOSS XLE (long) at 56.96

- lifetime standing-order fills on this book: 1 (XLE)

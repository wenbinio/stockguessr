# Account packet — Haiku deep value
as of the 2026-12-18 close  |  next trading date: 2026-12-21

## Round 2 book (`fleet_haiku_deep_value.json`)
- NAV **$964.62** from $1,000 → **-3.54%**  (SPY -2.55%, BTC -28.35%)
- max drawdown -15.62%  |  gross exposure 83%  |  cash 17%  |  9 positions
- strategy of record: Core value exposure (SPY/VTV) with tactical plays on beaten-down software (ADBE/CRM), defensive dividend anchors (JPM/KO), small tech hedges (SQQQ short), crypto capitulation (BTC spot 4%), tactical GLD short, 17% cash for rebalancing.
- current leg entered 2026-07-16 (leg 1 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| SPY | equity | long |  | 18 | 746.4268 | 727.3900 | -2.55 | — | — |
| VTV | equity | long |  | 15 | 217.8520 | 220.0500 | +1.01 | — | — |
| ADBE | equity | long |  | 12 | 235.3100 | 205.0900 | -12.84 | — | — |
| CRM | equity | long |  | 10 | 171.8929 | 157.6600 | -8.28 | — | — |
| JPM | equity | long |  | 10 | 341.4465 | 304.2300 | -10.90 | — | — |
| KO | equity | long |  | 7 | 83.9499 | 93.3800 | +11.23 | — | — |
| GLD | equity | short |  | 4 | 364.9600 | 333.9900 | +8.49 | — | — |
| SQQQ | equity | short |  | 3 | 40.3173 | 39.4600 | +2.13 | — | — |
| BTC-USD | crypto | long |  | 4 | 63789.2812 | 45702.8281 | -28.35 | — | — |

- cash: 17%

## Round 3 book (`fleet_haiku_deep_value.json`)
- NAV **$989.02** from $1,000 → **-1.10%**  (SPY -1.58%, BTC -28.48%)
- max drawdown -6.06%  |  gross exposure 59%  |  cash 41%  |  4 positions
- strategy of record: Rate-regime rotation: long energy and financials, a small bitcoin spot sleeve, and a short on QQQ as a semiconductor and rate-hike hedge, with 41% cash.
- current leg entered 2026-10-19 (leg 5 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| XLE | equity | long |  | 30 | 67.8000 | 58.8200 (CLOSED STOP_LOSS 2026-12-11) | -13.24 realized | -12.0% | +25.0% |
| XLF | equity | long |  | 15 | 55.0600 | 54.9100 | -0.27 | -10.0% | +18.0% |
| BTC-USD | crypto | long |  | 4 | 81853.5391 | 68249.2734 (CLOSED STOP_LOSS 2026-11-13) | -16.62 realized | -15.0% | +40.0% |
| QQQ | equity | short |  | 10 | 718.3600 | 608.4500 (CLOSED TAKE_PROFIT 2026-11-20) | +15.30 realized | -8.0% | +15.0% |

- cash: 41%
- note: weights, gross exposure and cash are as registered at entry; a leg marked CLOSED has been sold and its proceeds are now cash.

- lifetime standing-order fills on this book: 4 (BTC-USD, QQQ, XLE)

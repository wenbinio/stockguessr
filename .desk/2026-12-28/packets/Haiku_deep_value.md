# Account packet — Haiku deep value
as of the 2026-12-24 close  |  next trading date: 2026-12-28

## Round 2 book (`fleet_haiku_deep_value.json`)
- NAV **$977.95** from $1,000 → **-2.20%**  (SPY -0.83%, BTC -22.89%)
- max drawdown -15.62%  |  gross exposure 83%  |  cash 17%  |  9 positions
- strategy of record: Core value exposure (SPY/VTV) with tactical plays on beaten-down software (ADBE/CRM), defensive dividend anchors (JPM/KO), small tech hedges (SQQQ short), crypto capitulation (BTC spot 4%), tactical GLD short, 17% cash for rebalancing.
- current leg entered 2026-07-16 (leg 1 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| SPY | equity | long |  | 18 | 746.4268 | 740.2300 | -0.83 | — | — |
| VTV | equity | long |  | 15 | 216.7731 | 223.3300 | +3.02 | — | — |
| ADBE | equity | long |  | 12 | 235.3100 | 209.3000 | -11.05 | — | — |
| CRM | equity | long |  | 10 | 171.8929 | 156.6700 | -8.86 | — | — |
| JPM | equity | long |  | 10 | 341.4465 | 311.5000 | -8.77 | — | — |
| KO | equity | long |  | 7 | 83.9499 | 94.0700 | +12.05 | — | — |
| GLD | equity | short |  | 4 | 364.9600 | 332.4400 | +8.91 | — | — |
| SQQQ | equity | short |  | 3 | 39.6122 | 38.0900 | +3.84 | — | — |
| BTC-USD | crypto | long |  | 4 | 63789.2812 | 49856.1289 | -21.84 | — | — |

- cash: 17%

## Round 3 book (`fleet_haiku_deep_value.json`)
- NAV **$993.48** from $1,000 → **-0.65%**  (SPY +0.16%, BTC -23.02%)
- max drawdown -6.06%  |  gross exposure 59%  |  cash 41%  |  4 positions
- strategy of record: Rate-regime rotation: long energy and financials, a small bitcoin spot sleeve, and a short on QQQ as a semiconductor and rate-hike hedge, with 41% cash.
- current leg entered 2026-10-19 (leg 5 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| XLE | equity | long |  | 30 | 67.3506 | 58.4302 (CLOSED STOP_LOSS 2026-12-11) | -13.24 realized | -12.0% | +25.0% |
| XLF | equity | long |  | 15 | 54.8464 | 56.1000 | +2.29 | -10.0% | +18.0% |
| BTC-USD | crypto | long |  | 4 | 81853.5391 | 68249.2734 (CLOSED STOP_LOSS 2026-11-13) | -16.62 realized | -15.0% | +40.0% |
| QQQ | equity | short |  | 10 | 717.1085 | 607.3900 (CLOSED TAKE_PROFIT 2026-11-20) | +15.30 realized | -8.0% | +15.0% |

- cash: 41%
- note: weights, gross exposure and cash are as registered at entry; a leg marked CLOSED has been sold and its proceeds are now cash.

- lifetime standing-order fills on this book: 4 (BTC-USD, QQQ, XLE)

# Account packet — Haiku deep value
as of the 2026-12-11 close  |  next trading date: 2026-12-14

## Round 2 book (`fleet_haiku_deep_value.json`)
- NAV **$956.40** from $1,000 → **-4.36%**  (SPY -5.82%, BTC -26.43%)
- max drawdown -13.58%  |  gross exposure 83%  |  cash 17%  |  9 positions
- strategy of record: Core value exposure (SPY/VTV) with tactical plays on beaten-down software (ADBE/CRM), defensive dividend anchors (JPM/KO), small tech hedges (SQQQ short), crypto capitulation (BTC spot 4%), tactical GLD short, 17% cash for rebalancing.
- current leg entered 2026-07-16 (leg 1 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| SPY | equity | long |  | 18 | 748.8604 | 705.2900 | -5.82 | — | — |
| VTV | equity | long |  | 15 | 217.8520 | 217.4900 | -0.17 | — | — |
| ADBE | equity | long |  | 12 | 235.3100 | 207.8900 | -11.65 | — | — |
| CRM | equity | long |  | 10 | 172.3767 | 164.5500 | -4.54 | — | — |
| JPM | equity | long |  | 10 | 341.4465 | 302.9000 | -11.29 | — | — |
| KO | equity | long |  | 7 | 83.9499 | 94.1800 | +12.19 | — | — |
| GLD | equity | short |  | 4 | 364.9600 | 340.7900 | +6.62 | — | — |
| SQQQ | equity | short |  | 3 | 40.3173 | 47.4600 | -17.72 | — | — |
| BTC-USD | crypto | long |  | 4 | 63789.2812 | 46930.4453 | -26.43 | — | — |

- cash: 17%

## Round 3 book (`fleet_haiku_deep_value.json`)
- NAV **$986.72** from $1,000 → **-1.33%**  (SPY -4.88%, BTC -26.56%)
- max drawdown -5.70%  |  gross exposure 59%  |  cash 41%  |  4 positions
- strategy of record: Rate-regime rotation: long energy and financials, a small bitcoin spot sleeve, and a short on QQQ as a semiconductor and rate-hike hedge, with 41% cash.
- current leg entered 2026-10-19 (leg 5 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| XLE | equity | long |  | 30 | 67.8000 | 58.8200 (CLOSED STOP_LOSS 2026-12-11) | -13.24 realized | -12.0% | +25.0% |
| XLF | equity | long |  | 15 | 55.0600 | 54.3100 | -1.36 | -10.0% | +18.0% |
| BTC-USD | crypto | long |  | 4 | 81853.5391 | 68249.2734 (CLOSED STOP_LOSS 2026-11-13) | -16.62 realized | -15.0% | +40.0% |
| QQQ | equity | short |  | 10 | 718.3600 | 608.4500 (CLOSED TAKE_PROFIT 2026-11-20) | +15.30 realized | -8.0% | +15.0% |

- cash: 41%
- note: weights, gross exposure and cash are as registered at entry; a leg marked CLOSED has been sold and its proceeds are now cash.

**Standing orders that FIRED since the last poll:**
  - 2026-12-11 STOP_LOSS XLE (long) at 58.82

- lifetime standing-order fills on this book: 4 (BTC-USD, QQQ, XLE)

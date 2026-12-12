# Account packet — Opus 5 trend following
as of the 2026-12-11 close  |  next trading date: 2026-12-14

## Round 3 book (`opus5_trend.json`)
- NAV **$958.58** from $1,000 → **-4.14%**  (SPY -4.88%, BTC -26.56%)
- max drawdown -6.56%  |  gross exposure 87.0%  |  cash 13.0%  |  17 positions
- strategy of record: Systematic time-series trend on signals refreshed through the 2026-12-04 close: long where price is above both the 50- and 200-day MAs with positive 3-month momentum (XLV, XLP, UUP, XLU, XLY), short where both are broken with negative 3-month momentum (GLD, SLV, COPX, URA, EEM, XLK, SMH, IWM, DBA, QQQ, FXI, EFA). New entries need a 2% momentum and 1% MA-gap buffer, existing legs exit only when their signal breaks, legs are sized inversely to 20-day realized vol, and the rest sits in cash.
- current leg entered 2026-12-07 (leg 17 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| XLV | equity | long |  | 6.5 | 185.3400 | 179.4600 | -3.17 | -7.0% | — |
| XLP | equity | long |  | 9 | 92.4500 | 89.2800 | -3.43 | -7.0% | — |
| UUP | equity | long |  | 10 | 29.9300 | 30.1700 | +0.80 | -4.0% | — |
| XLU | equity | long |  | 10 | 44.1600 | 41.8100 | -5.32 | -7.0% | — |
| XLY | equity | long |  | 5 | 117.3300 | 115.2700 | -1.76 | -9.0% | — |
| GLD | equity | short |  | 4.5 | 346.3800 | 340.7900 | +1.61 | -10.0% | — |
| SLV | equity | short |  | 2.5 | 40.8900 | 39.3200 | +3.84 | -14.0% | — |
| COPX | equity | short |  | 2.5 | 63.0100 | 60.9900 | +3.21 | -16.0% | — |
| URA | equity | short |  | 2.5 | 29.5800 | 28.6700 | +3.08 | -16.0% | — |
| EEM | equity | short |  | 3 | 58.0300 | 57.3000 | +1.26 | -11.0% | — |
| XLK | equity | short |  | 2.5 | 157.2300 | 156.0700 | +0.74 | -15.0% | — |
| SMH | equity | short |  | 1.5 | 423.3200 | 427.0300 | -0.88 | -20.0% | — |
| IWM | equity | short |  | 5 | 271.4400 | 263.2500 | +3.02 | -9.0% | — |
| DBA | equity | short |  | 6 | 26.4300 | 26.0600 | +1.40 | -8.0% | — |
| QQQ | equity | short |  | 3 | 644.1600 | 640.5700 | +0.56 | -12.0% | — |
| FXI | equity | short |  | 7 | 31.3200 | 31.4600 | -0.45 | -9.0% | — |
| EFA | equity | short |  | 6.5 | 101.5200 | 98.4400 | +3.03 | -8.0% | — |

- cash: 13.0%

# Account packet — Opus 5 trend following
as of the 2026-12-18 close  |  next trading date: 2026-12-21

## Round 3 book (`opus5_trend.json`)
- NAV **$956.55** from $1,000 → **-4.34%**  (SPY -1.58%, BTC -28.48%)
- max drawdown -6.56%  |  gross exposure 87.0%  |  cash 13.0%  |  17 positions
- strategy of record: Systematic time-series trend on signals refreshed through the 2026-12-04 close: long where price is above both the 50- and 200-day MAs with positive 3-month momentum (XLV, XLP, UUP, XLU, XLY), short where both are broken with negative 3-month momentum (GLD, SLV, COPX, URA, EEM, XLK, SMH, IWM, DBA, QQQ, FXI, EFA). New entries need a 2% momentum and 1% MA-gap buffer, existing legs exit only when their signal breaks, legs are sized inversely to 20-day realized vol, and the rest sits in cash.
- current leg entered 2026-12-07 (leg 17 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| XLV | equity | long |  | 6.5 | 185.3400 | 178.0400 | -3.94 | -7.0% | — |
| XLP | equity | long |  | 9 | 92.4500 | 89.1400 | -3.58 | -7.0% | — |
| UUP | equity | long |  | 10 | 29.9300 | 30.4900 | +1.87 | -4.0% | — |
| XLU | equity | long |  | 10 | 44.1600 | 42.9700 | -2.69 | -7.0% | — |
| XLY | equity | long |  | 5 | 117.3300 | 117.6700 | +0.29 | -9.0% | — |
| GLD | equity | short |  | 4.5 | 346.3800 | 333.9900 | +3.58 | -10.0% | — |
| SLV | equity | short |  | 2.5 | 40.8900 | 38.5100 | +5.82 | -14.0% | — |
| COPX | equity | short |  | 2.5 | 63.0100 | 60.9900 | +3.21 | -16.0% | — |
| URA | equity | short |  | 2.5 | 29.5800 | 30.2900 | -2.40 | -16.0% | — |
| EEM | equity | short |  | 3 | 57.2263 | 57.0500 | +0.31 | -11.0% | — |
| XLK | equity | short |  | 2.5 | 157.2300 | 168.2700 | -7.02 | -15.0% | — |
| SMH | equity | short |  | 1.5 | 423.3200 | 470.6100 | -11.17 | -20.0% | — |
| IWM | equity | short |  | 5 | 270.3435 | 266.8100 | +1.31 | -9.0% | — |
| DBA | equity | short |  | 6 | 26.4300 | 26.2400 | +0.72 | -8.0% | — |
| QQQ | equity | short |  | 3 | 644.1600 | 677.9000 | -5.24 | -12.0% | — |
| FXI | equity | short |  | 7 | 30.7372 | 30.6000 | +0.45 | -9.0% | — |
| EFA | equity | short |  | 6.5 | 100.8944 | 97.6600 | +3.21 | -8.0% | — |

- cash: 13.0%

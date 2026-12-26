# Account packet — Opus 5 trend following
as of the 2026-12-24 close  |  next trading date: 2026-12-28

## Round 3 book (`opus5_trend.json`)
- NAV **$951.33** from $1,000 → **-4.87%**  (SPY +0.16%, BTC -23.02%)
- max drawdown -6.56%  |  gross exposure 92.0%  |  cash 8.0%  |  21 positions
- strategy of record: Systematic time-series trend on signals refreshed through the 2026-12-18 close: long where price is above both the 50- and 200-day MAs with positive 3-month momentum (UUP, XLY, XLRE, INDA), short where both are broken with negative 3-month momentum (GLD, SLV, COPX, URA, EEM, XLK, SMH, IWM, DBA, QQQ, FXI, EFA, KRE, DBC, EWJ, EWZ, FXY). New entries need a 2% momentum and 1% MA-gap buffer, existing legs exit only when their signal breaks, legs are sized roughly inversely to 20-day realized vol, and the rest sits in cash.
- current leg entered 2026-12-21 (leg 18 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| UUP | equity | long |  | 10 | 29.6900 | 29.6800 | -0.03 | -4.0% | — |
| XLY | equity | long |  | 5 | 117.5400 | 119.0100 | +1.25 | -9.0% | — |
| GLD | equity | short |  | 4.5 | 331.2900 | 332.4400 | -0.35 | -10.0% | — |
| SLV | equity | short |  | 2.5 | 37.9000 | 38.3000 | -1.06 | -14.0% | — |
| COPX | equity | short |  | 2.5 | 60.8800 | 61.2400 | -0.59 | -16.0% | — |
| URA | equity | short |  | 2.5 | 30.2600 | 30.7100 | -1.49 | -16.0% | — |
| EEM | equity | short |  | 3 | 57.5400 | 57.1100 | +0.75 | -11.0% | — |
| XLK | equity | short |  | 2.5 | 168.5900 | 167.5600 | +0.61 | -15.0% | — |
| SMH | equity | short |  | 1.5 | 465.9300 | 448.6500 | +3.71 | -20.0% | — |
| IWM | equity | short |  | 5 | 267.5900 | 268.0700 | -0.18 | -9.0% | — |
| DBA | equity | short |  | 6 | 25.7800 | 25.7900 | -0.04 | -8.0% | — |
| QQQ | equity | short |  | 3 | 677.9900 | 680.8400 | -0.42 | -12.0% | — |
| FXI | equity | short |  | 7 | 30.8900 | 31.7700 | -2.85 | -9.0% | — |
| EFA | equity | short |  | 6.5 | 98.6300 | 100.6200 | -2.02 | -8.0% | — |
| XLRE | equity | long |  | 7 | 43.9400 | 45.1700 | +2.80 | -6.0% | — |
| INDA | equity | long |  | 6 | 52.6400 | 51.9400 | -1.33 | -7.0% | — |
| KRE | equity | short |  | 4 | 60.7000 | 61.5400 | -1.38 | -9.0% | — |
| DBC | equity | short |  | 3 | 28.4600 | 28.3000 | +0.56 | -8.0% | — |
| EWJ | equity | short |  | 3 | 89.4400 | 89.8700 | -0.48 | -9.0% | — |
| EWZ | equity | short |  | 2.5 | 30.1300 | 30.3200 | -0.63 | -14.0% | — |
| FXY | equity | short |  | 5 | 56.6500 | 56.5900 | +0.11 | -4.0% | — |

- cash: 8.0%

# Account packet — Opus 5 trend following
as of the 2026-12-04 close  |  next trading date: 2026-12-07

## Round 3 book (`opus5_trend.json`)
- NAV **$955.78** from $1,000 → **-4.42%**  (SPY -1.80%, BTC -29.02%)
- max drawdown -6.56%  |  gross exposure 82.0%  |  cash 18%  |  14 positions
- strategy of record: Systematic time-series trend on signals refreshed through the 2026-11-20 close: long where price is above both the 50- and 200-day MAs with positive 3-month momentum (healthcare XLV, staples XLP, dollar UUP), short where both are broken with negative 3-month momentum (XLC, GLD, SLV, COPX, URA, EEM, XLK, SMH, IWM, XLI, DBA), sized inversely to 20-day realized volatility, with the rest in cash.
- current leg entered 2026-11-23 (leg 16 of this book's history)

| symbol | kind | side | lev | wt% | entry fill | mark | leg P&L% | stop | TP |
|---|---|---|---|---|---|---|---|---|---|
| XLV | equity | long |  | 7 | 179.4200 | 185.3800 | +3.32 | -7.0% | — |
| XLP | equity | long |  | 9 | 90.3800 | 92.6200 | +2.48 | -7.0% | — |
| UUP | equity | long |  | 10 | 29.7800 | 30.0100 | +0.77 | -4.0% | — |
| XLC | equity | short |  | 8 | 103.6000 | 108.0300 | -4.28 | -9.0% | — |
| GLD | equity | short |  | 6 | 333.0200 | 346.9100 | -4.17 | -10.0% | — |
| SLV | equity | short |  | 4 | 38.9100 | 41.7200 | -7.22 | -14.0% | — |
| COPX | equity | short |  | 3.5 | 60.1500 | 63.5300 | -5.62 | -16.0% | — |
| URA | equity | short |  | 3.5 | 28.3700 | 30.1300 | -6.20 | -16.0% | — |
| EEM | equity | short |  | 5 | 57.8300 | 59.1300 | -2.25 | -11.0% | — |
| XLK | equity | short |  | 4 | 162.3800 | 160.8100 | +0.97 | -15.0% | — |
| SMH | equity | short |  | 3 | 460.1800 | 440.7900 | +4.21 | -20.0% | — |
| IWM | equity | short |  | 7 | 265.7400 | 275.8000 | -3.79 | -9.0% | — |
| XLI | equity | short |  | 7 | 162.4700 | 170.6500 | -5.03 | -9.0% | — |
| DBA | equity | short |  | 5 | 26.2400 | 26.4800 | -0.91 | -8.0% | — |

- cash: 18%

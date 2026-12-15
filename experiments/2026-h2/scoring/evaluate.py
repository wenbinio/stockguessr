"""Interim score of the 28 H2 order-sheet books vs SPY, 2026-07-15 close -> latest close.

Method follows experiments/2026-h1/evaluate.py:
  * each order sheet's resulting_portfolio is equal-weighted at the 2026-07-15 close
    (the sheets' marks) and held with no rebalancing;
  * gross = paper return on adjusted closes;
  * net (friction) = 10 bps per side on the traded value plus a 15% tax on the
    dividend component (adjusted-close factor / raw-close factor per ticker).

H2 entry cost is charged on actual turnover: moving from the drifted H1 book (as it
stood at the 07-15 close) to the new equal-weight book costs 10 bps x sum|w_new - w_old|.
Both books pay 10 bps on exit.

Counterfactual ("just hold H1"): keep the H1 book with its drifted weights from the
07-15 close, no trades. Value added by the order sheet = H2 net - counterfactual net.

Tickers with no price data (WBA, taken private) are dropped and the rest re-weighted,
the same treatment the H1 scoring gave them. Rows after the last completed session are
excluded so an intraday bar never leaks in.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
H2 = HERE.parent
H1 = H2.parent / "2026-h1"
H1_ENTRY, ENTRY = "2026-01-02", "2026-07-15"
COST_BPS, DIV_TAX, RF_ANNUAL = 10, 0.15, 0.04
sys.path.insert(0, str(HERE))
from fetch_data import normalize  # noqa: E402


def last_complete(idx):
    now = datetime.now(timezone.utc)
    today = now.strftime("%Y-%m-%d")
    # NYSE close is 21:00 UTC (20:00 in EDT); be conservative and require 21:30 UTC.
    keep = [d for d in idx if d.strftime("%Y-%m-%d") < today
            or (d.strftime("%Y-%m-%d") == today and now.hour * 60 + now.minute >= 21 * 60 + 30)]
    return keep[-1]


def run():
    adj = pd.read_csv(HERE / "prices.csv", index_col="date", parse_dates=True).ffill()
    raw = pd.read_csv(HERE / "prices_raw.csv", index_col="date", parse_dates=True).ffill()
    end = last_complete(adj.index)
    adj, raw = adj.loc[:end], raw.loc[:end]
    have = set(adj.columns)

    def index_from(weights: pd.Series) -> pd.Series:
        px = adj[weights.index].loc[ENTRY:]
        v = (px / px.iloc[0] * weights).sum(axis=1)
        return v / v.iloc[0] * 100

    def net_return(weights: pd.Series, entry_cost_frac: float) -> float:
        t = weights.index
        f_adj = adj[t].loc[end] / adj[t].loc[ENTRY]
        f_raw = raw[t].loc[end] / raw[t].loc[ENTRY]
        per = f_raw * (1 + (1 - DIV_TAX) * (f_adj / f_raw - 1))
        gross_net = float((per * weights).sum())
        return ((1 - entry_cost_frac) * gross_net * (1 - COST_BPS / 1e4) - 1) * 100

    def beta_alpha(idx, spy):
        rp, rm = idx.pct_change().dropna(), spy.pct_change().dropna()
        beta = float(rp.cov(rm) / rm.var())
        rf = RF_ANNUAL * (idx.index[-1] - idx.index[0]).days / 365
        a = (idx.iloc[-1] / 100 - 1) - (rf + beta * (spy.iloc[-1] / 100 - 1 - rf))
        return beta, float(a * 100)

    spy_w = pd.Series({"SPY": 1.0})
    spy = index_from(spy_w)
    spy_gross = float(spy.iloc[-1] - 100)
    spy_net = net_return(spy_w, COST_BPS / 1e4)

    h1res = {r["name"]: r for r in json.loads((H1 / "results.json").read_text())["summary"]}
    rows, series = [], {"S&P 500 (SPY)": spy}
    for o in sorted((H2 / "orders").glob("*.json")):
        sheet = json.loads(o.read_text())
        h1 = json.loads((H1 / "portfolios" / o.name).read_text())
        new = [t for t in dict.fromkeys(normalize(x) for x in sheet["resulting_portfolio"]) if t in have]
        old = [t for t in dict.fromkeys(normalize(x) for x in h1["tickers"]) if t in have]
        dropped = sorted({normalize(x) for x in sheet["resulting_portfolio"] + h1["tickers"]} - have)
        w_new = pd.Series(1 / len(new), index=new)
        grow = adj[old].loc[ENTRY] / adj[old].loc[H1_ENTRY]
        w_old = grow / grow.sum()                     # drifted H1 weights at the 07-15 close
        turnover = float(w_new.reindex(w_new.index.union(w_old.index), fill_value=0)
                         .sub(w_old, fill_value=0).abs().sum())
        idx = index_from(w_new)
        cf = index_from(w_old)
        beta, alpha = beta_alpha(idx, spy)
        g, cg = float(idx.iloc[-1] - 100), float(cf.iloc[-1] - 100)
        n = net_return(w_new, turnover * COST_BPS / 1e4)
        cn = net_return(w_old, 0.0)
        h1r = h1res.get(h1["name"], {})
        rows.append({
            "file": o.stem, "name": sheet["name"], "model": sheet["model"], "group": sheet["group"],
            "n_positions": len(new), "names_changed": len(set(new) ^ set(old)) // 2 if len(new) == len(old) else None,
            "turnover_pct": round(turnover * 100, 1),
            "h2_gross_pct": round(g, 2), "h2_net_pct": round(n, 2),
            "h2_vs_spy_net_pp": round(n - spy_net, 2),
            "hold_h1_gross_pct": round(cg, 2), "hold_h1_net_pct": round(cn, 2),
            "value_added_net_pp": round(n - cn, 2),
            "max_drawdown_pct": round(float(((idx / idx.cummax()) - 1).min() * 100), 2),
            "beta": round(beta, 2), "capm_alpha_pct": round(alpha, 2),
            "h1_gross_pct": h1r.get("total_return_pct"), "h1_net_pct": h1r.get("friction_return_pct"),
            "h1_vs_spy_pp": h1r.get("alpha_vs_spy_pct"),
            **({"dropped_tickers": dropped} if dropped else {}),
        })
        series[sheet["name"]] = idx
    rows.sort(key=lambda r: r["h2_net_pct"], reverse=True)
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    h1spy = h1res.get("S&P 500 (SPY)", {})
    out = {
        "kind": "interim", "entry_date": ENTRY, "as_of": end.strftime("%Y-%m-%d"),
        "friction_model": {"cost_bps_per_side": COST_BPS, "dividend_tax": DIV_TAX, "rf_annual": RF_ANNUAL,
                           "h2_entry_cost": "10 bps x turnover from drifted H1 book", "exit_cost_bps": COST_BPS},
        "spy": {"gross_pct": round(spy_gross, 2), "net_pct": round(spy_net, 2),
                "h1_gross_pct": h1spy.get("total_return_pct"), "h1_net_pct": h1spy.get("friction_return_pct")},
        "summary": rows,
        "series": {k: {d.strftime("%Y-%m-%d"): round(float(v), 3) for d, v in s.items()} for k, s in series.items()},
    }
    (HERE / "results.json").write_text(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    o = run()
    s = o["spy"]
    print(f"H2 interim {ENTRY} -> {o['as_of']}; SPY gross {s['gross_pct']:+.2f}% net {s['net_pct']:+.2f}%")
    print(f"{'#':>2} {'book':<44}{'H2net':>7}{'vsSPY':>7}{'holdH1':>8}{'added':>7}{'turn%':>6}{'H1net':>7}")
    for r in o["summary"]:
        print(f"{r['rank']:>2} {r['name'][:43]:<44}{r['h2_net_pct']:>7.2f}{r['h2_vs_spy_net_pp']:>7.2f}"
              f"{r['hold_h1_net_pct']:>8.2f}{r['value_added_net_pp']:>7.2f}{r['turnover_pct']:>6.0f}{(r['h1_net_pct'] or 0):>7.2f}")

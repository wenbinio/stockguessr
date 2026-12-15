"""Fetch daily adjusted + raw closes for the H2 interim scoring run.

Covers every ticker in each H2 order sheet's resulting_portfolio, every ticker in
the matching H1 book (needed for the hold-the-H1-book counterfactual), and SPY,
from 2026-01-01 through the latest close. Same Yahoo source and fetch logic as
experiments/2026-h1/fetch_data.py; unfetchable tickers go to failed_tickers.json.
"""
import json
import sys
import time
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
H2 = HERE.parent
H1 = H2.parent / "2026-h1"
sys.path.insert(0, str(H1))
import fetch_data as h1fetch  # noqa: E402

h1fetch.PERIOD2 = int(time.time()) + 86400
ALIASES = {"FI": "FISV", "SQ": "XYZ"}


def normalize(t: str) -> str:
    t = t.strip().upper().replace(".", "-")
    return ALIASES.get(t, t)


def main() -> int:
    tickers = {"SPY"}
    for o in sorted((H2 / "orders").glob("*.json")):
        tickers.update(normalize(t) for t in json.loads(o.read_text())["resulting_portfolio"])
        h1 = H1 / "portfolios" / o.name
        tickers.update(normalize(t) for t in json.loads(h1.read_text())["tickers"])
    print(f"Fetching {len(tickers)} tickers...")
    adj, raw, failed = [], [], []
    for t in sorted(tickers):
        got = h1fetch.fetch_ticker(t)
        if got is None:
            failed.append(t)
            continue
        adj.append(got[0]); raw.append(got[1])
        time.sleep(0.3)
    for frame, fname in ((adj, "prices.csv"), (raw, "prices_raw.csv")):
        df = pd.concat(frame, axis=1).sort_index()
        df.index.name = "date"
        df.to_csv(HERE / fname)
        print(f"Wrote {fname}: {df.shape[0]} days x {df.shape[1]} tickers")
    (HERE / "failed_tickers.json").write_text(json.dumps(sorted(failed)))
    if failed:
        print("Unfetchable:", ", ".join(failed))
    return 0


if __name__ == "__main__":
    sys.exit(main())

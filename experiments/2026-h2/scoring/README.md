# H2 2026 interim scoring

Scores the 28 pre-registered H2 order sheets (`../orders/*.json`, `resulting_portfolio`)
plus SPY from the 2026-07-15 close (the sheets' marks) to the latest completed close,
reusing the H1 method (`../../2026-h1/evaluate.py`): equal weight, no rebalancing,
10 bps/side costs, 15% tax on the dividend component.

Adds a counterfactual: holding each agent's H1 book (drifted weights at 07-15, no trades).
The order sheet pays 10 bps on its actual turnover from that drifted book.

    python3 fetch_data.py && python3 evaluate.py && python3 make_chart.py

Outputs `results.json` and `chart.html`. This is an interim run; final scoring uses the
2026-12-31 close (run on 2027-01-02).

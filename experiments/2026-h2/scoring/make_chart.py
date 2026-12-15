"""Render chart.html: H2 interim net returns per book vs the hold-H1 counterfactual and SPY."""
import html
import json
from pathlib import Path

HERE = Path(__file__).parent
d = json.loads((HERE / "results.json").read_text())
rows, spy = d["summary"], d["spy"]
vals = [v for r in rows for v in (r["h2_net_pct"], r["hold_h1_net_pct"])] + [spy["net_pct"], 0]
lo, hi = min(vals) - 3, max(vals) + 3
W, LBL, R, ROW, TOP = 900, 290, 30, 24, 40
H = TOP + ROW * len(rows) + 30
x = lambda v: LBL + (v - lo) / (hi - lo) * (W - LBL - R)

svg = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="H2 net return per book versus holding the H1 book">']
t = (int(lo) // 10) * 10
while t <= hi:
    if t >= lo:
        svg.append(f'<line class="grid" x1="{x(t):.1f}" x2="{x(t):.1f}" y1="{TOP-8}" y2="{H-24}"/>'
                   f'<text class="tick" x="{x(t):.1f}" y="{H-8}" text-anchor="middle">{t:+d}%</text>')
    t += 10
svg.append(f'<line class="zero" x1="{x(0):.1f}" x2="{x(0):.1f}" y1="{TOP-8}" y2="{H-24}"/>')
svg.append(f'<line class="spy" x1="{x(spy["net_pct"]):.1f}" x2="{x(spy["net_pct"]):.1f}" y1="{TOP-14}" y2="{H-24}"/>'
           f'<text class="tick" x="{x(spy["net_pct"]) - 4:.1f}" y="{TOP-18}" text-anchor="end">SPY {spy["net_pct"]:+.1f}%</text>')
for i, r in enumerate(rows):
    y = TOP + i * ROW + ROW / 2
    a, b = r["h2_net_pct"], r["hold_h1_net_pct"]
    tip = html.escape(f'{r["name"]} ({r["model"]}) | H2 order sheet {a:+.2f}% | hold H1 book {b:+.2f}% | '
                      f'added {r["value_added_net_pp"]:+.2f}pp | vs SPY {r["h2_vs_spy_net_pp"]:+.2f}pp | '
                      f'turnover {r["turnover_pct"]:.0f}% | H1 {r["h1_net_pct"]:+.2f}%')
    svg.append(f'<g class="row" data-tip="{tip}"><rect class="hit" x="0" y="{y-ROW/2}" width="{W}" height="{ROW}"/>'
               f'<text class="lbl" x="{LBL-10}" y="{y+4}" text-anchor="end">{r["rank"]}. {html.escape(r["name"].replace(" via US-listed ADRs and ETFs", " (ADRs/ETFs)"))}</text>'
               f'<line class="link" x1="{x(a):.1f}" x2="{x(b):.1f}" y1="{y}" y2="{y}"/>'
               f'<circle class="cf" cx="{x(b):.1f}" cy="{y}" r="5"/>'
               f'<circle class="h2" cx="{x(a):.1f}" cy="{y}" r="5.5"/></g>')
svg.append("</svg>")

trs = "".join(
    f'<tr><td>{r["rank"]}</td><td>{html.escape(r["name"])}</td><td>{r["model"]}</td>'
    f'<td>{r["h2_net_pct"]:+.2f}</td><td>{r["h2_vs_spy_net_pp"]:+.2f}</td><td>{r["hold_h1_net_pct"]:+.2f}</td>'
    f'<td>{r["value_added_net_pp"]:+.2f}</td><td>{r["turnover_pct"]:.0f}</td><td>{r["max_drawdown_pct"]:.1f}</td>'
    f'<td>{r["h1_net_pct"]:+.2f}</td></tr>' for r in rows)
added = sum(r["value_added_net_pp"] > 0 for r in rows)
beat = sum(r["h2_vs_spy_net_pp"] > 0 for r in rows)

page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>H2 interim results</title>
<style>
:root{{--surface:#fff;--text:#191919;--text2:#666;--grid:#e6e6e6;--s1:#257de0;--s2:#f47230}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--surface:#191919;--text:#efefef;--text2:#9c9c9c;--grid:#333;--s1:#338ced;--s2:#e76624}}}}
:root[data-theme="dark"]{{--surface:#191919;--text:#efefef;--text2:#9c9c9c;--grid:#333;--s1:#338ced;--s2:#e76624}}
body{{margin:0;background:var(--surface);color:var(--text);font:14px/1.45 system-ui,sans-serif}}
main{{max-width:960px;margin:0 auto;padding:20px 16px}} h1{{font-size:20px;margin:0 0 4px}} p.sub{{color:var(--text2);margin:0 0 14px}}
.legend{{display:flex;gap:18px;color:var(--text2);margin-bottom:6px;flex-wrap:wrap}} .legend i{{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:-1px}}
svg{{width:100%;height:auto;display:block}} .grid{{stroke:var(--grid)}} .zero{{stroke:var(--text2);stroke-width:1}}
.spy{{stroke:var(--text);stroke-dasharray:4 3;stroke-width:1.5}} .tick,.lbl{{fill:var(--text2);font-size:12px}} .lbl{{fill:var(--text)}}
.link{{stroke:var(--text2);stroke-width:2;opacity:.45}} .h2{{fill:var(--s1);stroke:var(--surface);stroke-width:2}}
.cf{{fill:var(--surface);stroke:var(--s2);stroke-width:2.5}} .hit{{fill:transparent}} .row:hover .hit{{fill:var(--grid);opacity:.5}}
#tip{{position:fixed;pointer-events:none;background:var(--text);color:var(--surface);padding:6px 8px;border-radius:6px;font-size:12px;max-width:340px;display:none}}
.wrap{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:12.5px;font-variant-numeric:tabular-nums}}
th,td{{padding:4px 6px;border-bottom:1px solid var(--grid);text-align:right;white-space:nowrap}} th:nth-child(2),td:nth-child(2),th:nth-child(3),td:nth-child(3){{text-align:left}}
details{{margin-top:16px}} .note{{color:var(--text2);font-size:12.5px}}
</style></head><body><main>
<h1>H2 2026 forward test: interim results</h1>
<p class="sub">Entry 2026-07-15 close → {d['as_of']} close. Net of 10 bps/side on traded value and 15% dividend tax. 28 order-sheet books, equal weight, no rebalancing.</p>
<div class="legend"><span><i style="background:var(--s1)"></i>H2 order-sheet book</span><span><i style="border:2.5px solid var(--s2);box-sizing:border-box"></i>Hold the H1 book instead</span><span>┆ SPY {spy['net_pct']:+.2f}%</span></div>
{''.join(svg)}
<p class="note">{beat}/28 books are ahead of SPY. {added}/28 order sheets beat just holding their H1 book.</p>
<details><summary>Table view</summary><div class="wrap"><table><thead><tr><th>#</th><th>Book</th><th>Model</th><th>H2 net %</th><th>vs SPY pp</th><th>Hold H1 %</th><th>Added pp</th><th>Turnover %</th><th>Max DD %</th><th>H1 net %</th></tr></thead><tbody>{trs}</tbody></table></div></details>
<p class="note">Interim, not final scoring. H1 net = the book's 2026-01-02 → 07-15 result. Counterfactual keeps the H1 book's drifted weights from 07-15 and pays only the exit cost. WBA (taken private) has no prices and is dropped from Sonnet contrarian turnarounds, as in H1 scoring.</p>
</main><div id="tip"></div>
<script>const t=document.getElementById('tip');document.querySelectorAll('.row').forEach(g=>{{g.addEventListener('mousemove',e=>{{t.textContent=g.dataset.tip;t.style.display='block';t.style.left=Math.min(e.clientX+12,innerWidth-350)+'px';t.style.top=(e.clientY+12)+'px'}});g.addEventListener('mouseleave',()=>t.style.display='none')}})</script>
</body></html>"""
(HERE / "chart.html").write_text(page)
print("wrote chart.html")

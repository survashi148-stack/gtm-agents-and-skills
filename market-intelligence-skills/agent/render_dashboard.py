#!/usr/bin/env python3
"""Render dashboard.html from a run folder's signals.json (no dependencies, works offline).

Usage: python agent/render_dashboard.py runs/example-sharefile/ANZ/2026-12-24
"""
import collections
import html
import json
import pathlib
import sys

CSS = """
body{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:24px;color:#1b1f24;background:#fafbfc}
h1{font-size:22px;margin:0 0 4px} .sub{color:#57606a;margin-bottom:18px}
.kpis{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:18px}
.kpi{background:#fff;border:1px solid #d0d7de;border-radius:8px;padding:10px 14px;min-width:120px}
.kpi b{display:block;font-size:22px} .kpi span{color:#57606a;font-size:12px}
input,select{padding:6px 8px;border:1px solid #d0d7de;border-radius:6px;margin-right:8px}
table{border-collapse:collapse;width:100%;background:#fff;margin-top:12px;font-size:13px}
th,td{border-bottom:1px solid #eaeef2;padding:8px;text-align:left;vertical-align:top}
th{background:#f6f8fa;cursor:pointer} .tail{color:#1a7f37;font-weight:600} .head{color:#cf222e;font-weight:600}
.pill{display:inline-block;padding:1px 8px;border-radius:10px;background:#eaeef2;font-size:11px}
a{color:#0969da}
"""
JS = """
const q=document.getElementById('q'),c=document.getElementById('cat'),d=document.getElementById('dir');
function f(){const t=q.value.toLowerCase();document.querySelectorAll('tbody tr').forEach(r=>{
 const ok=r.innerText.toLowerCase().includes(t)&&(!c.value||r.dataset.cat===c.value)&&(!d.value||r.dataset.dir===d.value);
 r.style.display=ok?'':'none';});}
[q,c,d].forEach(e=>e.addEventListener('input',f));
"""


def main(run_dir: str) -> None:
    run = pathlib.Path(run_dir)
    signals = json.loads((run / "signals.json").read_text(encoding="utf-8"))
    cats = collections.Counter(s["category"] for s in signals)
    tail = sum(s["direction"] == "tailwind" for s in signals)
    headw = sum(s["direction"] == "headwind" for s in signals)
    top = sum(s.get("priority", 0) >= 4.0 for s in signals)
    region = signals[0].get("region", "") if signals else ""
    rows = []
    for s in signals:
        src = " ".join(f'<a href="{html.escape(x["url"])}" target="_blank" rel="noopener">'
                       f'{html.escape(x.get("tier", "src"))}</a>' for x in s.get("sources", []))
        cls = {"tailwind": "tail", "headwind": "head"}.get(s["direction"], "")
        rows.append(
            f'<tr data-cat="{s["category"]}" data-dir="{s["direction"]}">'
            f'<td><b>{s.get("priority", "")}</b></td><td>{html.escape(s["headline"])}'
            f'<div style="color:#57606a">{html.escape(s["detail"])}</div></td>'
            f'<td><span class="pill">{s["category"]}</span></td><td class="{cls}">{s["direction"]}</td>'
            f'<td>{s["status"]}<br>{html.escape(s["date"])}</td>'
            f'<td>{html.escape(s["implication"])}</td><td>{src}</td></tr>')
    opts = "".join(f'<option value="{k}">{k} ({v})</option>' for k, v in cats.most_common())
    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{region} signal dashboard</title>
<style>{CSS}</style></head><body>
<h1>{html.escape(region)} market signal dashboard</h1>
<div class="sub">From {html.escape(run.name)} · {len(signals)} signals · sorted by priority</div>
<div class="kpis"><div class="kpi"><b>{len(signals)}</b><span>signals</span></div>
<div class="kpi"><b>{top}</b><span>priority 4.0+</span></div>
<div class="kpi"><b class="tail">{tail}</b><span>tailwinds</span></div>
<div class="kpi"><b class="head">{headw}</b><span>headwinds</span></div></div>
<input id="q" placeholder="Search signals"><select id="cat"><option value="">All categories</option>{opts}</select>
<select id="dir"><option value="">All directions</option><option>tailwind</option><option>headwind</option><option>neutral</option></select>
<table><thead><tr><th>Priority</th><th>Signal</th><th>Category</th><th>Direction</th><th>Status</th><th>Implication (hypothesis)</th><th>Sources</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table><script>{JS}</script></body></html>"""
    (run / "dashboard.html").write_text(page, encoding="utf-8")
    print(f"Wrote {run / 'dashboard.html'}")


if __name__ == "__main__":
    main(sys.argv[1])

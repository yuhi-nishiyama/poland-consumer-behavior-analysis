from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parent
def load(name):
    with (ROOT/"data"/name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))
rows=load("retail.csv")
lines=["# Calculated results","","GUS: October 2026 versus October 2025. Online share is nominal; total retail growth is real.","","| Retail group | Online share 2025 | Online share 2026 | Change (pp) | Real sales YoY |","|---|---:|---:|---:|---:|"]
for r in sorted(rows,key=lambda r:float(r["online_2026_pct"]),reverse=True):
    a,b=float(r["online_2025_pct"]),float(r["online_2026_pct"])
    g=float(r["real_sales_index_2026"])-100
    lines.append(f'| {r["group"]} | {a:.1f}% | {b:.1f}% | {b-a:+.1f} | {g:+.1f}% |')
a=load("adoption.csv")
lines.extend(["",f'Online buyers (2024–2025): {float(a[1]["online_buyers_pct_age_16_74"])-float(a[0]["online_buyers_pct_age_16_74"]):+.1f} percentage points.'])
out=ROOT/"results"/"summary.md"
out.parent.mkdir(exist_ok=True)
out.write_text("\n".join(lines)+"\n",encoding="utf-8")
print("\n".join(lines))

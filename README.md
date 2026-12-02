# Poland consumer behaviour & e-commerce marketing

**[Business brief (PDF, one page)](reports/poland-consumer-business-brief.pdf)**

2 December 2026 | Independent research | For retailers and e-commerce teams

## 01 Market demand
In 2025, 69.7% of residents aged 16–74 had ordered or purchased online in the preceding 12 months, versus 67.4% in 2024 (+2.3 percentage points). In October 2026, online sales accounted for 9.6% of retail turnover in the covered enterprises, versus 9.3% a year earlier.

## 02 Which categories deserve attention?
October 2026 versus October 2025, Statistics Poland (GUS).

| Retailer group | Online share 2025 | Online share 2026 | Change (pp) | Real retail sales YoY |
|---|---:|---:|---:|---:|
| Clothing & footwear | 24.9% | 26.4% | +1.5 | +4.0% |
| Books & specialised retail | 20.5% | 23.8% | +3.3 | -4.8% |
| Furniture & electronics | 18.9% | 19.3% | +0.4 | +14.9% |
| Pharma, cosmetics & orthopaedic goods | 6.2% | 8.2% | +2.0 | +6.4% |
| Food, beverages & tobacco | 0.8% | 0.9% | +0.1 | +1.5% |
| Vehicles & parts | 6.4% | 3.2% | -3.2 | +1.1% |
| Other | 12.9% | 15.1% | +2.2 | +11.9% |

## 03 What should retailers test?

| Business | Evidence | Proposed test | KPI |
|---|---|---|---|
| Fashion | 26.4% online share | Improve size guidance and returns experience | Conversion, return-adjusted margin |
| Furniture & electronics | Real retail sales +14.9% | Test comparison guides and product bundles | Incremental gross profit |
| Cosmetics & pharmacy | Online share +2.0 pp | Test repeat-purchase reminders for eligible products | Repeat purchase, customer margin |
| Books & specialised retail | Online share rose while real sales fell | Test retention instead of assuming market growth | Incremental profit, retention |
| Food retail | Online share only 0.9% | Pilot pickup/delivery in a limited area | Contribution margin per order |

## 04 Sources and reproducibility
- [GUS, Information society in Poland 2025](https://stat.gov.pl/en/topics/science-and-technology/information-society/information-society-in-poland-in-2025,2,15.html): online purchasing in previous 12 months.
- [GUS, Internal market, November 2026 release](https://ssgk.stat.gov.pl/11.2026/Rynek_wewnetrzny.html): October 2026, published 25 November. [Current release](https://ssgk.stat.gov.pl/Rynek_wewnetrzny.html).
- [2026 ICT release](https://stat.gov.pl/obszary-tematyczne/nauka-i-technika-spoleczenstwo-informacyjne/spoleczenstwo-informacyjne/spoleczenstwo-informacyjne-w-polsce-w-2026-r-,2,16.html): age-level tables to extract in the next phase.
- [Input data](data/), [Python analysis](analyze.py), [calculated results](results/summary.md).
- Retail data are grouped by the main activity of surveyed enterprises (more than 9 employees); online share is nominal, total retail sales growth is real. These are not product-level online revenue growth or a measure of all sellers. A single month cannot establish seasonality. Tests are hypotheses, not measured impacts. Age-level and EU comparisons remain open.

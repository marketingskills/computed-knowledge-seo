# Semrush snapshot: Bike Insights, SteamDB and Stock Analysis

Ranking snapshot: 2026-12-02; exports received 2026-12-03. Source: owner-provided Semrush Organic Positions CSVs and pasted overview metrics. No raw CSV redistribution in this public repository; aggregate evidence only. Estimates are modeled monthly organic traffic, not measured sessions. Overview country/device not shown in pasted text; export countries follow filenames.

## Overview and coverage

| Domain | Export country | Overview traffic (reported) | Overview keywords | Export rows | Distinct keywords after exact dedup | Distinct ranking URLs | Sum row traffic after exact dedup | Max traffic per keyword sensitivity |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Bike Insights | US | 13,100 | 6,600 | 6,600 | 4,720 | 2,760 | 13,085 | 12,101 |
| SteamDB | UK | 4,500,000 (scope unknown; incompatible with UK denominator) | 707,200 (scope unknown) | 10,000 | 8,248 | 4,551 | 209,214 | 191,826 |
| Stock Analysis | US | 1,300,000 | 590,900 | 10,000 | 8,992 | 4,259 | 1,108,123 | 1,031,415 |

Exact duplicate rows removed: 21, 13 and 2, respectively. Multiple ranking positions, URLs or SERP features per keyword remain; row-sum is descriptive, not guaranteed unique visits. Max-traffic-per-keyword is a sensitivity check, not a deduplicated traffic estimate. Traffic (%) is rounded/truncated: sum after exact dedup = 92.48%, 76.39%, 53.93%, respectively; do not treat sums as reliable coverage estimates. Top five high-share rows imply approximately 13.1k, 210–211k and 1.30m total traffic, respectively. Bike and Stock overview numbers align with this evidence, though scope/device not explicitly recorded. SteamDB overview geography must be confirmed before calculating global coverage. Relative to matching apparent local denominators, raw row sums are approximately 100%, 99%, 85%; keyword-max sensitivity roughly 92%, 91%, 79%. These are diagnostics, not definitive coverage. Bike has 1,244 positive-traffic rows of 6,579; SteamDB 9,987/9,987 and Stock Analysis 9,998/9,998. Do not equate reported ranking keyword count with unique strings in the export.

## Domain/brand strategy

Provisional query classification weighted by exported row traffic after exact-row dedup. Brand matching is heuristic; residual means not detected as brand or deliberately ambiguous, not proven independent demand. Third-party brand queries are not site brand queries.

| Domain | Domain type | Recognized site brand | Ambiguous | Residual |
|---|---|---:|---:|---:|
| Bike Insights | Descriptive brand | 4,581 (35.0%) | Not separated | 8,504 (65.0%) |
| SteamDB | Descriptive brand / platform mark | 95,804 (45.8%) | Not separated | 113,410 (54.2%) |
| Stock Analysis | EMD candidate | 9,798 (0.9%) | 20,432 (1.8%) | 1,077,893 (97.3%) |

Method: Bike matches bike/bicycle insights and obvious joined variants; SteamDB matches steam db/steamdb plus short homepage query variants with normalized string similarity >= .72 (excluding steam, steamdeck, steamid); Stock Analysis matches stockanalysis, domain spellings and explicit brand modifiers login/pro/subscription/pricing/coupon/api; treat other homepage queries and exact stock analysis as ambiguous. Steam platform terms and misspellings outside those rules may remain residual; Stock Analysis residual can also contain undetected branded or generic ambiguous queries. Not a full query-by-query intent audit. For Stock Analysis, the broad generic exact phrase "stock analysis" alone contributes 2,171 row-traffic units across its ranking rows, ~0.20% of export traffic. Historical independent demand and causal EMD effects are unverified.

## Bike Insights: comparison utility plus catalog discovery

| URL family | Export row traffic | Share |
|---|---:|---:|
| Homepage | 6,976 | 53.3% |
| /bikes/ | 1,982 | 15.1% |
| /brands/ | 1,934 | 14.8% |
| /compare/ | 1,597 | 12.2% |
| /cyclopedia/ | 443 | 3.4% |

Representative query patterns: bike geometry comparison, bike frame geometry comparison, compare bike geometry, bike size comparison; model/brand queries and measurement definitions (wheelbase). Homepage wins generic tool-intent queries as well as brand terms. /bikes/ + /brands/ + /compare/ generate 42.1% of exported row traffic. The 777-traffic query "ardently" lands on a bicycle brand page but may include unrelated dictionary intent; do not equate this with qualified cyclist demand. Lesson: a high-value comparison task supports search acquisition with a small normalized catalog, but not every indexable record earns meaningful traffic. Monetization: supporter donations; not established as a commercial success.

## SteamDB: recurring historical observation

| URL family | Export row traffic | Share |
|---|---:|---:|
| /app/ | 91,635 | 43.8% |
| Homepage | 80,863 | 38.7% |
| /charts/ | 9,764 | 4.7% |
| /sales/ | 7,630 | 3.6% |
| /patchnotes/ | 3,833 | 1.8% |
| /upcoming/ | 2,607 | 1.2% |

Within /app/: /charts/ 42,441 (~20.3% of all exported row traffic), app overview 40,126 (~19.2%), /patchnotes/ 5,335. Representative non-site-brand queries: marathon player count, arc raiders player count, destiny 2 player count, euro truck simulator 2 price history, steam player count, next steam sale. Some platform-brand demand is legitimate task demand, not SteamDB brand demand. Lesson: prioritize time-series questions that recur and cannot be answered by current product metadata alone; one ingestion pipeline powers overview, history, charts and changes. Strong brand demand coexists with repeatable generic patterns. Historic supporter funding; standalone current revenue unknown.

Overview as provided (geography unknown): Authority Score 73; referring domains 31k; backlinks 29.4m; paid traffic and paid keywords 0; traffic share 4%; AI Visibility 28, mentions 20.3k, cited pages 28.3k. Platform breakdown as supplied (mentions / cited pages): ChatGPT 5.7k / 17.5k; AI Overview 6.8k / 6.2k; AI Mode 5.1k / 5.6k; Gemini 2.7k / 3.8k. Counts are provider estimates; not observed AI sessions.

## Stock Analysis: scaled entity and attribute query families

| URL family | Export row traffic | Share |
|---|---:|---:|
| /etf/ | 488,108 | 44.0% |
| /stocks/ | 461,014 | 41.6% |
| /quote/ | 46,695 | 4.2% |
| /list/ | 43,060 | 3.9% |
| Homepage | 29,256 | 2.6% |
| /markets/ | 29,057 | 2.6% |

Within stock/ETF families: overview pages 403,332 ETF + 376,774 stock = 70.4% of export traffic; dividend pages 65,660 ETF + 28,871 stock = 8.5%; ETF holdings 11,255; stock market cap 9,521; stock screener 8,899; company 8,219; history 4,889. Representative query patterns: spy stock, voo stock, ticker + stock price, best free stock screeners, ai stocks, covered call etf, trending penny stocks. Entity and facet pages dominate; the EMD phrase itself explains little directly. Lesson: broad query family coverage, normalized time-series data and calculated metrics support acquisition; paid analytics and data access are a separate conversion surface. A simple entity quote may be commodity data: inspect what unique task each page supports before calling every ranking page computed knowledge. Current evidence does not establish that the exact domain causes performance or that each page converts.

Overview as provided: Authority Score 60; referring domains 26.4k; backlinks 2m; paid traffic 484, paid keywords 22; traffic share 9%; AI Visibility 48, mentions 13.8k, cited pages 25.4k. Platform breakdown (mentions / cited pages): ChatGPT 4.5k / 17.4k; AI Overview 5.3k / 7.3k; AI Mode 1.7k / 3.1k; Gemini 2.3k / 6.8k.

## Caveats and next actions

Position Type = AI overview accounts for 238, 16,617, 81,181 estimated row-traffic units (1.8%, 7.9%, 7.3% of export row traffic respectively); this is Semrush's position labeling, not actual traffic from AI or an AI referral conversion measure. Backlink landing-page attribution, actual revenue, subscription conversions, historical domain-query demand, and independent traffic verification remain pending. Compare within matched country/scope, control for niche and site maturity; these three observations cannot identify causality. User supplied Bike traffic cost $44.8k (estimated equivalent advertising cost, not revenue). 

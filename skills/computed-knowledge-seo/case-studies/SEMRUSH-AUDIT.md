# Semrush example-library audit protocol

Export Organic Research Positions sorted by traffic descending (up to 10,000 rows). Capture matching domain overview total estimated monthly organic traffic and keyword count. Record domain scope, country, device if applicable, snapshot date, filters and sort. Prefer US consistently; use UK separately where relevant. Keep worldwide and country data separate.

Fields: keyword, position, volume, URL, traffic/traffic %, intent, KD, CPC, SERP features when available. Optional Pages report and linked pages/referring domains. Total modeled traffic is not actual sessions. Export coverage = estimated traffic from comparable distinct rows / matching overview traffic. Check duplicate keyword/URL/feature rows and rounding. Where percentages demonstrably use the whole domain as denominator, summed traffic shares estimate coverage; if absolute traffic and percentage exist, implied total = sum(traffic)/(sum(share)/100), a rounding-sensitive estimate. Prefer overview totals. Volume alone does not imply traffic. Unknown totals/coverage must stay unknown. Top 10k is traffic-biased, not representative of the long tail.

## Brand and EMD audit

Record normalized stem, candidate query, domain strategy, independent generic demand evidence and its date. Historical keyword volumes or archived SERPs before brand prominence are preferable; current volume and matching text alone do not prove independent demand. Classify each query: strict navigational/brand-qualified, generic exact stem ambiguous, unambiguously nonbrand, other ambiguous. Examples: stockanalysis.com login = brand; stock analysis = ambiguous; how to calculate dividend yield = nonbrand. Report separate shares and bounds rather than forcing ambiguity into either category. Inspect SERP composition and landing page intent. Compare EMD and brand cohorts controlling as far as possible for niche, site age, authority, market and page type; do not infer causal domain advantage.

## Analysis

Report totals, coverage, top page families, intent and query templates, nonbrand traffic and ambiguity, representative live URL audit, data computation, conversion offer, backlinks if available. Separate acquisition pages, original research and product activation. Monetization offers do not imply revenue. Prefer repeatable dated snapshots and note limitations.

## Recurrence audit

Classify leading query families by audience, decision trigger, expected recurrence, active-window duration, freshness requirement and likely monetization fit. Separate individual repeat use from recurring aggregate demand. Record visible return mechanisms (watchlists, saved comparisons, alerts, reports, API) as product evidence, not retention proof. Semrush cannot measure user-level repeat behavior or paid conversion. Use first-party cohort data when available, otherwise mark unknown. See [framework](../references/RECURRING-INFORMATION-NEEDS.md).

## Storage

Public repo: retain dated aggregate Semrush snapshot summaries and methodology, including counts/coverage and derived distributions where license allows. User permits including snapshots; check provider terms before publishing raw licensed keyword-level exports. Store raw data privately if rights are unclear. See the dated snapshots index for received data.

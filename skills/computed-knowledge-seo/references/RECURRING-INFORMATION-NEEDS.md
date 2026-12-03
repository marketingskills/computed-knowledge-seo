# Recurring information needs

A dataset can change frequently without the same user needing to check it frequently. Equally, a stable dataset can support repeated decisions by a professional. Model the **recurrence of the user's decision**, separately from source refresh and aggregate keyword demand.

## Classification

| Need type | Typical trigger | Example | Suitable monetization hypothesis |
|---|---|---|---|
| Continuous monitoring | Material change, daily or intraday decision | Stock prices, game player counts, PV generation | Subscriptions, alerts, API, ads |
| Periodic workflow | Weekly/monthly/quarterly reporting, procurement or analysis | Rental market benchmarking, research intelligence, electricity cost tracking | Subscription, licensing, B2B data |
| Episodic / seasonal | Trip, season, job hunt, property search | Snow forecast during ski season, house shortlist | Seasonal plans, affiliates, marketplace, lead generation |
| Infrequent high-value decision | Product purchase, installation, major life event | Bike fit, solar quote, EV selection | Affiliate, marketplace, paid report, lead generation |
| Reference / ad hoc | A specific calculation or factual lookup | Airport distance, inflation calculation | Ads, licensing, complementary products |

Classes are not mutually exclusive: a homebuyer may search every day for several months, then stop; an estate agent may use the same product indefinitely. Classify **audience × task**, not just domain. Frequency is an ordinal hypothesis until measured; do not infer actual retention or revenue from a site's architecture or Semrush data.

## Opportunity assessment

For each important audience and task record:

- decision and trigger; expected recurrence and active-window duration;
- whether the answer changes enough to change a decision, freshness requirement, achievable refresh cadence and cost;
- cost of missing a change or redoing the task; willingness to pay (hypothesis vs evidence);
- repeat-use surface: watchlist, saved comparison, history, threshold alert, scheduled report, reusable calculator, API or export;
- acquisition surface and return mechanism (direct revisit, saved link, opt-in email, application or API);
- monetization fit and ongoing operating cost; no forced account creation for public search answers;
- measurement plan and evidence status.

Prefer recurring, high-value decision needs when comparing otherwise comparable opportunities for subscriptions. Do not penalize infrequent decisions with strong transaction value or high qualified demand. Fast refresh alone is not a moat; history, trustworthy coverage, proprietary observations and workflow integration may be. Avoid alerts that do not convey material new information; use user-controlled frequency and consent.

## Example evidence

The [December 2026 Semrush comparison](../case-studies/snapshots/2026-12-02-BIKE-STEAMDB-STOCK-ANALYSIS.md) supports three acquisition patterns:

- Stock Analysis: ETF and stock pages contribute 85.6% of exported row traffic; price, dividend and holdings tasks plausibly recur for investors. Paid analytics exist, but actual return frequency and paid conversions are unmeasured.
- SteamDB: game charts contribute 20.3% of exported UK row traffic; player counts, price histories and sale tracking are plausible repeated needs. Current independent monetization and retention are unverified.
- Bike Insights: homepage contributes 53.3% of exported US row traffic; comparison and geometry lookup support an episodic purchase decision for consumers, potentially frequent for professional fitters. Supporter funding is documented; actual engagement and retention are unknown.

Search demand is evidence of acquisition, not repeat behavior. A million searches may be a million distinct one-off visitors. Check first-party cohorts if available: return rate within the relevant decision window, repeat successful task completions, active-window duration, direct revisits, saved-item and opt-in alert usage, renewal/churn, paid conversion, and incremental data/serving costs. Use appropriately consented analytics and label unknown values. For third-party examples, public product features are proxies only; never claim their actual metrics.

## Design pattern

Search answer → useful public tool → saved entity or scenario (optional) → material change / recurring task → fresh computation → useful return visit or report → evidence of value.

Build the smallest repeat-use mechanism that serves the underlying decision. Validate return behavior before scaling paid features or high-cost refresh pipelines.

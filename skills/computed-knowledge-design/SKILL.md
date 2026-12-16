---
name: computed-knowledge-design
description: Design, audit and improve the presentation layer of computed-knowledge SEO pages, data products, entity templates, visualizations and decision tools. Choose the intent-matched centerpiece before components, match visual form to the structure of the data, and validate accuracy, accessibility and indexability. Includes an annotated screenshot gallery of successful third-party data products. Use when selecting a page centerpiece, designing charts or entity templates, comparing SERP page experiences, or reviewing frontend changes on data-led pages.
license: MIT
---

# Computed Knowledge Design

A companion to [Computed Knowledge SEO](../computed-knowledge-seo/SKILL.md) and [Reduce Cost of Retrieval](../reduce-cost-of-retrieval/SKILL.md). The first skill creates facts nobody else has. The second makes each fact cheap for machines to lift. This one makes the facts perceptible and useful to people.

## Mission

Build instruments for understanding reality, not collections of pages. Maximize accurate, actionable understanding per unit of attention, time, interaction and engineering cost. Beauty should come from communicating the truth well. Optimize real user outcomes and revenue per hour of work, not decorative polish, page count or speculative traffic.

Look at the [example gallery](examples/README.md) before designing. It shows 28 third-party data products (plus 6 mobile views) with notes on what to borrow and what to avoid.

Existing safety, data rights, publishing, performance, budget, brand and technical constraints stay in force. Invoking this skill is not a mandate to redesign a whole site, deploy, spend or change automation.

## Fuller-inspired design science

These are operational interpretations inspired by Buckminster Fuller. They are not claims that he wrote web design rules.

1. **Ephemeralization:** give the most understanding for the least cognitive work. Prefer one directly labeled chart with a headline value and trend over several redundant cards. Do not remove essential context in the name of minimalism.
2. **Synergy:** intersect independently sourced, normalized datasets to reveal relationships no single dataset shows. Validate identity, time, units, coverage and comparability before joining. Keep observations distinct from inferences.
3. **Anticipatory design:** answer the user's main question, then anticipate the next consequential decision. Follow intent, not the database schema.
4. **Structural economy:** reusable visual components, computed facts and semantic templates can power canonical pages, comparisons, tools, shareable figures and product features. Reuse computation, not filler or indiscriminate indexable URL combinations.
5. **Structural correspondence:** choose a visual form that mirrors the real structure of the phenomenon. Visual emphasis should reflect decision relevance.
6. **Progressive resolution:** answer first, show the pattern, allow exploration and comparison, then give the evidence and method. Never force interaction to see the primary answer.
7. **Dynamic equilibrium:** design for recomputation, changing conditions, revisions, stale, partial or unknown data, confidence and explicit failure states. Never trade accuracy for coverage or polish.
8. **Generalized principles:** standardize the method, not the look. Keep each site's brand, domain-specific visual grammar and stack.

Fuller (whole-system effectiveness), Edward Tufte (graphical integrity and information economy), Koray Tuğberk Gübür (intent, entities, relationships and visual semantics) and Kaizen (continuous evidence-led improvement) complement each other. Treat SEO mechanism claims as hypotheses, not official ranking factors.

## Execution workflow

1. Establish the page's user job, primary query or market, intent family, canonical entity and decision. Inspect real SERPs and the rendered mobile and desktop pages. Do not pretend a blocked inspection was completed.
2. Inventory data sources, rights, freshness, gaps, sample sizes, measurement method, units and confidence. Identify the differentiated computed insight and the user's next question. If the data is unreliable, fix or flag it first.
3. Choose one intent-matched centerpiece before choosing components. State in one sentence what a user should learn from it. If a number, sentence or compact table is enough, do not add a chart.
4. Select the visual encoding and hierarchy. Use consistent semantic templates across comparable entities without flattening different intents into one identical dashboard.
5. Design the smallest reusable change. Improve a bounded, representative cohort of pages. Keep the core answer accessible and indexable.
6. Validate with real data and with empty, stale and edge states. Check rendered mobile and desktop, accessibility, function, performance and HTML indexability. Capture before and after evidence and record limitations.
7. Measure task success, time to correct answer, qualified actions, revenue and matched search and analytics evidence. Iterate only when justified. Make no ranking guarantees and no causal claims from uncontrolled observations.

## Visual grammar

| Data structure / user task | Preferred representation | Gallery example |
|---|---|---|
| Current value | Compact headline with unit, scope, timestamp and comparison | Wise, Levels.fyi, CoinMarketCap |
| Trend over time | Directly labeled line chart; interval or uncertainty when meaningful | FRED, Our World in Data |
| Recurring hours, days or seasons | Calendar, band chart or heatmap with explicit scale and missing state | WeatherSpark, Time and Date, meteoblue |
| Compare exact magnitudes | Aligned bars, dot plot or sortable table | Numbeo, PVOutput, Can I use |
| Trade-off | Scatter plot, labeled outliers or Pareto frontier if justified | Gapminder |
| Part-to-whole | Treemap or stacked bar with labeled values | Atlas of Economic Complexity |
| Geography | Map when location or spatial relationships matter, plus accessible list or table | FlightConnections, Global Solar Atlas, Ventusky, Windy |
| Relationships / compatibility | Matrix, linked entities or network if genuinely useful | Can I use, FlightConnections |
| Distribution | Histogram, range or quantiles with sample size | Levels.fyi, Population Pyramid, Numbeo ranges |
| Multiple comparable patterns | Small multiples on common scales | Our World in Data, RTINGS |
| Precise values and evidence | Semantic accessible table with units and source links | EV Database, PVOutput, Examine |

Use common scales for comparisons, zero baselines for magnitude bars, truthful units and denominators, perceptually ordered colors, direct labels, clear legends and accessible data or text alternatives. Do not encode missing as zero or uncertainty as certainty. Use color plus labels or patterns, not color alone. Avoid 3D distortion, area and diameter confusion, arbitrary composite scores, decorative charts and ungrounded trend interpolation. Mark synthetic examples unmistakably and never ship them as observed data.

## Scientific editorial aesthetic

Think specialist publication + atlas + professional analytical instrument. Use strong typography and tabular numbers, restrained neutral surfaces where appropriate, meaningful data colors, fine dividers, readable dense tables, whitespace to signal hierarchy, limited shadows and small radii (0–6px as a default, not a rule). Use real photos, diagrams or maps only where they inform. Keep existing design tokens and framework.

Avoid giant promotional heroes on query-led pages, rows of oversized generic KPIs, gradients with no meaning, nested cards, repetitive intros, internal jargon and feature marketing ahead of working utility. Real entity listing cards, relevant commercial calls to action and accessible dark mode are valid when they fit.

## Page architecture

- **Identity and answer:** descriptive H1, scope, date and unit, concise computed finding.
- **Primary evidence:** the centerpiece or signature visualization, or a working tool.
- **Interpretation:** what it means, why it matters, actionable limitations.
- **Comparison and exploration:** related entities, filters, alternate views and decision support.
- **Supporting evidence:** measurements, source and method links, sample coverage, uncertainty, corrections.
- **Next action:** compare, save, calculate, subscribe or a qualified commercial action. No obstructive signup walls, undisclosed incentives or unsupported recommendations.

The order may vary by task. Keep DOM order and visual reading order aligned. Keep the core answer in semantic accessible HTML with keyboard and focus support, contrast, responsive tables and text alternatives. No fake functionality. Structured data must match visible facts.

## Signature visualizations

A strong data product has one recognizable, evidence-backed picture of its central subject. Treat these as hypotheses to test, not mandatory features.

| Domain archetype | Candidate signature | Third-party precedent | Guardrails |
|---|---|---|---|
| Place climate / seasonality | Year-round fingerprint of conditions by day or month | WeatherSpark, meteoblue | State model vs observation, period and station |
| Outdoor activity forecast | Window of suitable conditions with limiting factors and confidence | Windy, Ventusky | Validate forecast inputs; never imply safety guarantees |
| Product testing | Measured performance envelope; claimed vs measured | RTINGS, RunRepeat | Separate manufacturer claims from lab results; never fabricate curves |
| Prices and markets | Normalized price per unit over time with historical range | FRED, CamelCamelCamel, Wise | Enough comparable history; state market, unit, date, taxes and shipping |
| Pay and cost of living | Distribution with percentiles and sample size | Levels.fyi, Numbeo | Normalize location, time and seniority; never invent data |
| Routes and networks | Map of direct connections from an entity | FlightConnections | Schedule date and coverage |
| Population and society | Shape of a distribution and its change over time | Population Pyramid, Gapminder, Our World in Data | Source and projection labels |
| Trade and economy | Part-to-whole composition with drill-down | Atlas of Economic Complexity | Classification system and year |
| Evidence synthesis | Graded evidence per outcome with counts | Examine | Show study counts and grades; no unsupported health claims |
| Compatibility / support | Entity × version matrix | Can I use | Dated support data; partial support marked |
| Energy and resources | Spatial potential map plus a point calculation | Global Solar Atlas, PVOutput | Model assumptions and uncertainty |

Prefer an honest table over a history curve when the data is not yet adequate.

## Review and acceptance

This is a proposed diagnostic rubric, not a validated ranking or business score. Rate each dimension 0–10 with evidence; weighted total = sum(weight × rating / 10).

- **Information gain 25%:** distinctive useful facts grounded in real data.
- **Speed of comprehension 20%:** correct primary answer and interpretation, quickly.
- **Accuracy and transparency 20%:** comparable, fresh, reproducible and honest about uncertainty.
- **Visual semantic alignment 15%:** format and hierarchy fit the job.
- **Information density 10%:** no redundancy, context retained.
- **Exploration and actionability 10%:** answers the next question and enables a meaningful action.

Accuracy, rights, safety, accessibility and existing quality gates are hard gates regardless of score. The suggested 3-second answer, 15-second pattern and 60-second exploration targets are hypotheses to test, not empirical benchmarks. Use real task tests and visual evidence. Inspect accessibility, keyboard use, small-screen layout, performance, canonical and indexable HTML, real controls, stale and missing states, analytics and consent, and commercial integrity. Compare matched 14- or 28-day (or seasonal) search and qualified-action cohorts. Do not claim causation without adequate evidence.

Output for each review: URL and intent, baseline and evidence links, data limitations, proposed centerpiece and reason, before and after changes or blocker, acceptance checks, measured outcomes and the next review date. Track reviews in the project's existing system; do not start a competing queue.

## Reference library

Borrow patterns, not protected designs or claims of ranking causation. The research is qualitative and live interfaces change. See the [annotated gallery](examples/README.md) for screenshots and notes.

- [WeatherSpark](https://weatherspark.com/): annual climate fingerprints and recurring temporal patterns.
- [Stock Analysis](https://stockanalysis.com/stocks/aapl/): consistent entity intelligence, current values, trends and tables.
- [Our World in Data](https://ourworldindata.org/grapher/life-expectancy): reusable chart, map and table system with provenance.
- [RTINGS](https://www.rtings.com/tv/tools/compare): standardized measurements, comparisons and methodology.
- [FlightConnections](https://www.flightconnections.com/): relationships made navigable by geography.
- [Ventusky](https://www.ventusky.com/), [Windy](https://www.windy.com/): spatial fields and temporal change.
- [Electricity Maps](https://app.electricitymaps.com/map): live system state, geographic layers and sources.
- [FRED](https://fred.stlouisfed.org/): one series, one chart, full provenance and download.
- [Information is Beautiful](https://informationisbeautiful.net/), [The Pudding](https://pudding.cool/), [Gapminder](https://www.gapminder.org/tools/), [Atlas of Economic Complexity](https://atlas.hks.harvard.edu/), [Global Solar Atlas](https://globalsolaratlas.info/), [Time and Date](https://www.timeanddate.com/): storytelling, comparable patterns, geospatial and evergreen computation.
- [Datawrapper](https://www.datawrapper.de/), [Edward Tufte](https://www.edwardtufte.com/), [Buckminster Fuller Institute](https://www.bfi.org/): information design and design science.
- [WHO data design principles](https://data.who.int/about/datadot/data-design-principles), [US Web Design System data visualizations](https://designsystem.digital.gov/components/data-visualizations/), [London data visualization foundations](https://apps.london.gov.uk/city-data/design-system/data-visualisation/foundations): accessible, honest, context-sensitive visualization.

Observe reality → discover relationships → make knowledge perceptible → make knowledge discoverable → make knowledge actionable → measure and improve.

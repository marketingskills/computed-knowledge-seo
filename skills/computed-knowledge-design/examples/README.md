# Computed knowledge design gallery

Screenshots of third-party data products that turn computed facts into something people can see and use. Each entry shows the centerpiece, the pattern worth borrowing and what to watch out for. Use the gallery with the [visual grammar](../SKILL.md#visual-grammar) in the skill.

- **Captured:** 2026-12-16 with headless Chromium. Desktop viewport 1440×900, first screen only. Mobile viewport 390×844 (iPhone 14 profile).
- **Consent dialogs:** rejected or closed where possible so the page is visible. Some pages still show a banner or ad, as real users see them.
- **Not captured:** Stock Analysis and SteamDB blocked automated browsers, and the Electricity Maps map needs WebGL. Their links stay in the reference list below.
- **Rights:** the screenshots belong to their owners. They are included for commentary and design criticism, and the repository's MIT license does not cover them. Owners can ask for removal by opening an issue.
- **Claims:** "successful" means a well-known, long-running product in its niche. None of these notes claims traffic, revenue or ranking causes.

Where the main skill has a case study for the same site, the entry links to it.

## Time and seasonality

### WeatherSpark — climate fingerprint
[weatherspark.com](https://weatherspark.com/y/45062/Average-Weather-in-London-United-Kingdom-Year-Round)

![WeatherSpark London climate page](desktop/weatherspark.jpg)

- **Centerpiece:** a one-sentence verdict ("summers are short, comfortable and partly cloudy…"), then a temperature range bar and a year-long band chart of cloud cover and rain.
- **Borrow:** answer in plain words first, then show the pattern. Small "Hottest month / Coldest month / Wettest month" tiles hold computed superlatives, not vanity KPIs.
- **Watch:** dense band charts need a text alternative and clear units (°F by default here).

Mobile: ![WeatherSpark mobile](mobile/weatherspark.jpg)

### Time and Date — sun graph
[timeanddate.com/sun/uk/london](https://www.timeanddate.com/sun/uk/london)

![Time and Date sunrise and sunset page](desktop/timeanddate-sun.jpg)

- **Centerpiece:** today's daylight (08:00–15:51, 7h 51m), then a whole-year sun graph with day, twilight and night bands.
- **Borrow:** current value plus the annual context in one screen. A precise key-value table (direction, altitude, next solstice) sits next to the headline.
- **Watch:** the mobile first screen is all consent dialog and header until it is dismissed.

Mobile: ![Time and Date mobile](mobile/timeanddate-sun.jpg)

### meteoblue — modelled climate
[meteoblue.com](https://www.meteoblue.com/en/weather/historyclimate/climatemodelled/london_united-kingdom_2643743)

![meteoblue simulated climate for London](desktop/meteoblue-climate.jpg)

- **Centerpiece:** a combined temperature line and precipitation bar chart by month.
- **Borrow:** the text says up front that the data is *simulated* from 30 years of hourly model runs at about 30 km resolution. It states the method before the chart.
- **Watch:** an unrelated flight-search widget takes a third of the screen.

## Trends and prices

### FRED — one series, full provenance
[fred.stlouisfed.org/series/UNRATE](https://fred.stlouisfed.org/series/UNRATE)

![FRED unemployment rate](desktop/fred.jpg)

- **Centerpiece:** latest observation (Nov 2026: 4.0), units, frequency and update date, then a long line chart with recessions shaded.
- **Borrow:** each series page is the same entity template with the same metadata block, and download and edit controls sit beside the answer. The source is named under the chart.
- **Watch:** the chart needs explanation for a non-expert; FRED leaves interpretation to the reader.

Mobile: ![FRED mobile](mobile/fred.jpg)

### Wise — currency rate as a working tool
[wise.com currency converter](https://wise.com/gb/currency-converter/gbp-to-usd-rate)

![Wise GBP to USD converter](desktop/wise-currency.jpg)

- **Centerpiece:** a converter already filled in (1,000 GBP → 1,277.85 USD) with the mid-market rate above it.
- **Borrow:** the tool *is* the answer; no input is needed to see a result. History charts and bank comparisons sit below.
- **Watch:** the giant headline pushes the tool down on desktop.

Mobile: ![Wise mobile](mobile/wise-currency.jpg)

### CoinMarketCap — entity price page
[coinmarketcap.com/currencies/bitcoin](https://coinmarketcap.com/currencies/bitcoin/)

![CoinMarketCap Bitcoin page](desktop/coinmarketcap.jpg)

- **Centerpiece:** current price with 24h change, then an interactive chart and a column of key stats (market cap, volume, supply).
- **Borrow:** the stat column defines each metric consistently across thousands of entities.
- **Watch (cautionary):** ads, a social feed and promotions compete with the data. Count how many elements on the first screen are not the answer.

### CamelCamelCamel — current vs average price
[camelcamelcamel.com/popular](https://camelcamelcamel.com/popular)

![CamelCamelCamel popular products](desktop/camelcamelcamel.jpg)

- **Centerpiece:** product cards with the current price, the computed average price and a "Best Price" or "Good Deal" label.
- **Borrow:** a single computed comparison (now vs average) turns a plain listing into a decision.
- **Watch:** the labels need a stated rule; the product page carries the full price history chart.

## Comparison and testing

### RTINGS — standardized comparison
[rtings.com compare tool](https://www.rtings.com/tv/tools/compare) · [case study](../../computed-knowledge-seo/case-studies/RTINGS.md)

![RTINGS TV comparison](desktop/rtings-compare.jpg)

- **Centerpiece:** a side-by-side comparison of two products on the same test methodology (versioned "Methodology v2.4").
- **Borrow:** the methodology version and test date sit next to each product, and the "562 TVs bought and tested" claim of scale is up front.
- **Watch:** the membership pitch and survey pop-up appear before any test result.

### RunRepeat — lab-tested catalog
[runrepeat.com](https://runrepeat.com/catalog/running-shoes) · [case study](../../computed-knowledge-seo/case-studies/RUNREPEAT.md)

![RunRepeat running shoe catalog](desktop/runrepeat.jpg)

- **Centerpiece:** a filterable list of shoes, each with a numeric score, a word grade ("Superb") and the price with discount.
- **Borrow:** the facet counts (Road 504, Trail 181) show coverage before you filter. Affiliate disclosure sits right under the result count.
- **Watch:** a composite score needs a public method; RunRepeat links its lab tests from each shoe page.

### EV Database — spec table entity list
[ev-database.org](https://ev-database.org/) · [case study](../../computed-knowledge-seo/case-studies/EV-DATABASE.md)

![EV Database list](desktop/ev-database.jpg)

- **Centerpiece:** a filterable list where each car shows the same eight specs (range, efficiency, weight, 0–100, charging speed, towing, cargo, price per km).
- **Borrow:** the same fields in the same position for every entity make scanning and comparing fast. Computed fields like "price per km of range" add information gain.
- **Watch:** the first screen spends space on a row of partner links.

### Can I use — compatibility matrix
[caniuse.com/css-grid](https://caniuse.com/css-grid)

![Can I use CSS Grid support table](desktop/caniuse.jpg)

- **Centerpiece:** a browser × version matrix colored by support, with the global usage share (97.36%) as the headline.
- **Borrow:** the headline is computed by joining the support matrix with browser usage data. Color comes with version labels, so it does not rely on color alone.
- **Watch:** the matrix is wide; mobile needs a different layout.

### Examine — graded evidence
[examine.com/supplements/creatine](https://examine.com/supplements/creatine/) · [case study](../../computed-knowledge-seo/case-studies/EXAMINE.md)

![Examine creatine page](desktop/examine.jpg)

- **Centerpiece:** a plain-language summary plus a "Research Snapshot": 181 references, 20,766 participants in 125 trials, and outcomes grouped by evidence grade A–D.
- **Borrow:** the scale of the evidence and its quality are visible before any claim. Named writers and fact-checkers sit next to the summary.
- **Watch:** grades need a definition one click away.

## Distributions and costs

### Levels.fyi — pay distribution
[levels.fyi/t/software-engineer](https://www.levels.fyi/t/software-engineer) · [case study](../../computed-knowledge-seo/case-studies/LEVELS-FYI.md)

![Levels.fyi software engineer salary](desktop/levels-fyi.jpg)

- **Centerpiece:** median total compensation (€179,419) with the 25th, 75th and 90th percentiles.
- **Borrow:** one sentence states the sample ("based on 44,000+ salaries") and the update date. A "How we calculate" link sits under the answer.
- **Watch:** percentiles are hidden behind a sign-in. Gating can work, but the median stays public.

Mobile: ![Levels.fyi mobile](mobile/levels-fyi.jpg)

### Numbeo — cost of living
[numbeo.com/cost-of-living/in/London](https://www.numbeo.com/cost-of-living/in/London)

![Numbeo cost of living in London](desktop/numbeo.jpg)

- **Centerpiece:** a summary of computed totals (family of four: £3,752.9 without rent) and comparisons with New York, then a price table with range bars.
- **Borrow:** every row has a typical value *and* a range, which shows how uncertain the data is. A currency switcher and a city comparison link answer the next question.
- **Watch:** crowd-sourced data needs sample counts and dates per row.

Mobile: ![Numbeo mobile](mobile/numbeo.jpg)

### Population Pyramid — distribution shape
[populationpyramid.net/japan/2024](https://www.populationpyramid.net/japan/2024/) · [case study](../../computed-knowledge-seo/case-studies/POPULATION-PYRAMID.md)

![Population Pyramid Japan 2024](desktop/population-pyramid.jpg)

- **Centerpiece:** an age-by-sex pyramid for one country and year, next to a population line from 1950 to 2100.
- **Borrow:** the chart form *is* the subject's name. Year and country stepping controls (−5, −1, +1, +5) let users see change quickly.
- **Watch:** projections after the current year need to look different from observed data.

### EnergySage — answer-first editorial
[energysage.com solar panel cost](https://www.energysage.com/local-data/solar-panel-cost/) · [case study](../../computed-knowledge-seo/case-studies/ENERGYSAGE.md)

![EnergySage solar panel cost](desktop/energysage.jpg)

- **Centerpiece:** the first sentence answers the query ("about $31,000 on average before incentives"), with named writer and editor and an update date.
- **Borrow:** the answer and accountability sit above the fold; local data pages sit behind the table of contents.
- **Watch (cautionary):** a decorative "HOW MUCH?" image takes the space where a price chart from their own quote data could go.

## Maps and networks

### FlightConnections — route network
[flightconnections.com](https://www.flightconnections.com/flights-from-london-lhr) · [case study](../../computed-knowledge-seo/case-studies/FLIGHTCONNECTIONS.md)

![FlightConnections London Heathrow](desktop/flightconnections.jpg)

- **Centerpiece:** a world map of every non-stop route from one airport, with a text summary (224 destinations in 86 countries).
- **Borrow:** the map is a relationship graph laid on geography. The text summary carries the same facts for search engines and screen readers.
- **Watch:** filters (dates, airlines, alliances) need clear defaults.

### Global Solar Atlas — potential map plus point calculation
[globalsolaratlas.info](https://globalsolaratlas.info/map)

![Global Solar Atlas](desktop/global-solar-atlas.jpg)

- **Centerpiece:** a solar potential heatmap; clicking a point calculates energy output for that site.
- **Borrow:** map for discovery, point calculation for decision. Partners and data providers are credited on the map.
- **Watch:** the first screen asks for a click before showing any number.

### Ventusky — weather field
[ventusky.com](https://www.ventusky.com/)

![Ventusky weather map](desktop/ventusky.jpg)

- **Centerpiece:** an animated temperature and wind field with a time slider and a color scale.
- **Borrow:** layer list (temperature, rain, wind, air quality) plus model selector; the legend is always visible.
- **Watch:** full-screen maps need a text forecast for the searched place.

### Windy — place forecast over the field
[windy.com](https://www.windy.com/)

![Windy forecast map](desktop/windy.jpg)

- **Centerpiece:** a wind map with a strip of the next four days' forecast for the user's location.
- **Borrow:** the forecast strip answers "what about here?" while the map shows why.
- **Watch:** the cookie banner shows a plain-language privacy promise, a small trust signal worth copying.

### PVOutput — public ladder table
[pvoutput.org/ladder.jsp](https://pvoutput.org/ladder.jsp) · [case study](../../computed-knowledge-seo/case-studies/PVOUTPUT.md)

![PVOutput ladder](desktop/pvoutput.jpg)

- **Centerpiece:** a ranked table of solar systems by generation, with efficiency (kWh/kW), average, output count and a health bar.
- **Borrow:** normalizing by system size (kWh/kW) makes systems of any size comparable. "Last seen" shows data freshness per row.
- **Watch:** the plain styling is dated, but the table is fast and dense. Do not lose that density in a redesign.

### Airport Distance Calculator — single computed fact
[airportdistancecalculator.com](https://www.airportdistancecalculator.com/flight-lhr-to-jfk.html) · [case study](../../computed-knowledge-seo/case-studies/AIRPORT-DISTANCE-CALCULATOR.md)

![Airport distance LHR to JFK](desktop/airportdistance.jpg)

- **Centerpiece:** the answer in the first sentence (3,443 miles / 5,540 km), then flight time and time difference.
- **Borrow:** each derived fact states its assumption ("average speed of 500 mph"). One pair of entities per page, all computed.
- **Watch:** no map or route visual, so a chance for a signature picture is missed.

## Exploration and storytelling

### Our World in Data — grapher
[ourworldindata.org/grapher/life-expectancy](https://ourworldindata.org/grapher/life-expectancy) · [case study](../../computed-knowledge-seo/case-studies/OUR-WORLD-IN-DATA.md)

![Our World in Data life expectancy chart](desktop/our-world-in-data.jpg)

- **Centerpiece:** a line chart with direct labels and a country list showing the latest values.
- **Borrow:** Table / Map / Line / Bar tabs reuse one dataset in four views. Sources, license (CC BY), download and share sit under the chart.
- **Watch:** nothing big; this is a reference implementation.

### Gapminder — trade-off scatter
[gapminder.org/tools](https://www.gapminder.org/tools/)

![Gapminder bubbles chart](desktop/gapminder.jpg)

- **Centerpiece:** income vs life expectancy bubbles sized by population, with a play control over time.
- **Borrow:** a large year watermark and income-level bands make the chart readable at a glance. A "Data doubts" link flags uncertainty.
- **Watch:** log scales need a label (they have one).

### Atlas of Economic Complexity — part-to-whole
[atlas.hks.harvard.edu](https://atlas.hks.harvard.edu/explore/treemap)

![Atlas of Economic Complexity treemap](desktop/atlas-economic-complexity.jpg)

- **Centerpiece:** a treemap of one country's exports by product, headed by a question ("What did Saudi Arabia export in 2024?") and a total ($273B).
- **Borrow:** the title is the question the chart answers. The classification (HS92, HS12, SITC) can be switched.
- **Watch:** small tiles are unreadable; a ranked table is needed for the long tail.

### Carbon Intensity (UK) — forecast table
[carbonintensity.org.uk](https://carbonintensity.org.uk/)

![Carbon Intensity forecast](desktop/carbon-intensity-uk.jpg)

- **Centerpiece:** current carbon intensity (133 gCO₂/kWh) and a 2-day forecast table with average, high and low.
- **Borrow:** a simple table is enough when the question is "when is cleanest?". The partners and method are named.
- **Watch:** the long intro text pushes the number down.

### USAFacts — answer below the hero
[usafacts.org](https://usafacts.org/answers/what-is-the-current-inflation-rate/country/united-states/)

![USAFacts inflation answer page](desktop/usafacts.jpg)

- **Centerpiece:** a highlighted answer sentence ("The inflation rate was 3.7%, as of November 2026") with update date and refresh frequency.
- **Borrow:** the answer sentence is written to be quoted, with a date in it.
- **Watch (cautionary):** a decorative purple hero takes most of the first screen, so the answer starts near the bottom.

### The Pudding — visual essays
[pudding.cool](https://pudding.cool/)

![The Pudding home](desktop/the-pudding.jpg)

- **Centerpiece:** numbered stories, each led by its own chart form (letters to Santa, WNBA politics, digits of pi).
- **Borrow:** each one-off analysis invents the visual form that fits its data, instead of reusing a template.
- **Watch:** this mode suits one-off editorial pages, not scaled entity pages.

## Not captured (still worth studying)

- [Stock Analysis](https://stockanalysis.com/stocks/aapl/) ([case study](../../computed-knowledge-seo/case-studies/STOCK-ANALYSIS.md)): one consistent entity template across thousands of securities.
- [SteamDB](https://steamdb.info/) ([case study](../../computed-knowledge-seo/case-studies/STEAMDB.md)): price and player history charts per game.
- [Electricity Maps](https://app.electricitymaps.com/map): live grid carbon by zone with sources per zone.
- [Information is Beautiful](https://informationisbeautiful.net/): visual form chosen for each insight.

## How to use this gallery

1. Find the row in the [visual grammar](../SKILL.md#visual-grammar) that matches your data and user task.
2. Open the matching examples here and note the **centerpiece** and **borrow** lines.
3. Check your draft against the **watch** lines. Most cautionary notes are about decoration, ads or dialogs pushing the answer down.
4. Do not copy layouts, brand styles or copy. Copy the method: answer first, pattern second, evidence third.

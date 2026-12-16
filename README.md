# Computed Knowledge SEO

> Part of [Marketing Skills](https://marketingskills.net/skills/computed-knowledge-seo/) — open-source marketing operators for AI agents.

**Build search visibility by creating facts that did not exist until you computed them.**

## Core principle

> The database ensures factual consistency. The computed knowledge provides originality. The presentation makes the information retrievable and understandable. The product gives users a reason to visit rather than simply read Google's answer.
>
> **Prioritize becoming the original source of a fact over becoming the best-formatted source of an already-known fact.**

The first two layers are this skill. The presentation layer is the companion [Reduce Cost of Retrieval](skills/reduce-cost-of-retrieval/SKILL.md) skill.

Computed Knowledge SEO is an Agent Skill for designing SEO and AEO systems around **novel, defensible knowledge produced from multiple datasets** rather than one-dimensional directories, generic information articles, or LLM-generated filler.

The core idea:

> **Compute, don't summarize. Build a source the LLM needs.**

## Install

Install interactively with the open Agent Skills CLI:

```bash
npx skills add marketingskills/computed-knowledge-seo
```

Install non-interactively:

```bash
npx skills add marketingskills/computed-knowledge-seo --skill computed-knowledge-seo -y
```

Install globally:

```bash
npx skills add marketingskills/computed-knowledge-seo --skill computed-knowledge-seo -g -y
```

List the skill without installing:

```bash
npx skills add marketingskills/computed-knowledge-seo --list
```

The repository follows the open Agent Skills convention, so it can be installed into compatible coding agents supported by the `skills` CLI.

## Companion skill: Keyword-Led Compounding Engineering

Use [keyword-led-compounding-engineering](skills/keyword-led-compounding-engineering/SKILL.md) to apply Computed Knowledge SEO to an existing product: choose one important keyword, benchmark the user task, improve shared systems until the target meets a measurable quality gate, verify spillover across other pages, and automate freshness before advancing.

```bash
npx skills add marketingskills/computed-knowledge-seo --skill keyword-led-compounding-engineering -y
```

## Companion skill: Reduce Cost of Retrieval

Use [reduce-cost-of-retrieval](skills/reduce-cost-of-retrieval/SKILL.md) to make each computed fact cheap for search and answer engines to lift: one fact per sentence, a named subject, one predicate per relationship, answer-first passages and facts that match across pages. The skill is opinionated: it bets that Google extracts facts as subject-predicate-object triples, scores answer passages and checks short answers against other sources, and that this shapes what gets ranked and cited. Some of that rests on strong evidence (Google's 2022 MUM consensus statement, the 2024 Content Warehouse leak, Google patents); the rest is our judgement. Use it if you share the bet. It ships a runnable audit that measures words before the first answer, sentence limits and pronoun openers with the Python standard library, and adds dependency-parse metrics (clean subject-predicate-object triples) with an optional spaCy model.

```bash
npx skills add marketingskills/computed-knowledge-seo --skill reduce-cost-of-retrieval -y
python3 skills/reduce-cost-of-retrieval/scripts/cor_audit.py --base http://localhost:3000 / /pricing/
```

## Companion skill: Computed Knowledge Design

Use [computed-knowledge-design](skills/computed-knowledge-design/SKILL.md) for the visual layer: pick the one centerpiece that answers the user's question, match the chart or tool to the shape of the data, and check accuracy, accessibility and indexability before shipping. It includes an [annotated gallery](skills/computed-knowledge-design/examples/README.md) of 28 third-party data products (WeatherSpark, FRED, Our World in Data, RTINGS, Levels.fyi, FlightConnections and more), with desktop and mobile screenshots and notes on what to borrow and what to avoid.

```bash
npx skills add marketingskills/computed-knowledge-seo --skill computed-knowledge-design -y
```

## What the skill teaches

Computed Knowledge SEO treats SEO/AEO as a **data-product problem**:

```text
Question
  ↓
Independent data sources
  ↓
Entity resolution + normalization
  ↓
Grounded semantic triples
  ↓
Deterministic joins + calculations
  ↓
Derived / inferred knowledge
  ↓
Claim ledger + provenance
  ↓
Pages, tools, APIs, charts and research
```

Key rules:

- **No 1D scaled content.** A different database row is not enough reason for a page to exist.
- **No LLM slop.** LLMs should generally write the code/templates that render scaled pages, not free-write every page.
- **Graph before prose.** Model important knowledge as grounded subject → predicate → object relationships.
- **Claims before paragraphs.** Published factual language should trace to source observations or transparent calculations.
- **Use code for numbers.** SQL/Rust/Python own exact joins, arithmetic and time-series calculations.
- **Use semantic AI for meaning.** Tools such as TypeSafe AI can classify, verify relations, map taxonomies and evaluate bounded semantic judgments.
- **Snapshot over time.** Historical observations can become a proprietary dataset even when the original sources are public.
- **Validate editorial demand.** For bespoke one-off articles, use Google Ads Keyword Planner / Google Ads API data to validate demand and query language.
- **Scale discoveries, not URLs.**

## Intent-led semantic launches and expansion

The [semantic launch and expansion reference](skills/computed-knowledge-seo/references/SEMANTIC-LAUNCH-AND-EXPANSION.md) translates six Koray Tuğberk Gübür case studies into operational gates: validate actual localized search intent, choose a coherent quality-first cohort, match page functionality to the user task, benchmark shared computation, publish complete networks and measure outcomes without extrapolating historical traffic claims. Expand by entities, meaningful attributes and contextual relationships, not URL quotas. The public page should perform the task before asking users to sign up; recurring value must come from real changes and decisions.

## Two publishing modes

### 1. Scaled computed pages

For repeatable entity/location/category pages, the LLM should primarily help build:

- ingestion and normalization code
- semantic extraction/classification
- SQL or application-level aggregations
- rendering templates/components
- schema and internal-linking logic
- claim validation and tests

The live page should then render from validated structured data.

### 2. One-off editorial pages

Bespoke articles can be appropriate when there is real search demand or strategic research value.

Example:

> What are the best times to snorkel?

Use keyword data to validate the opportunity, then answer it from real underlying data such as seasonality, wind, tides, wave exposure, visibility, rainfall/runoff and water temperature rather than generic prose.

## Real-world patterns included

The skill uses positive and cautionary examples including:

- Walk Score
- NeighborhoodScout
- First Street / Flood Factor
- Niche
- CrimeGrade
- GreatSchools
- Zillow Zestimate
- NextBurb
- Graphiq / FindTheBest

They are used as pattern tests rather than copied as templates.

## Repository structure

```text
skills/
  computed-knowledge-seo/
    SKILL.md
    references/
      CASE-STUDIES.md
      GRAPH-AND-GROUNDING.md
      KEYWORD-DEMAND.md
      RECURRING-INFORMATION-NEEDS.md
      SEMANTIC-LAUNCH-AND-EXPANSION.md
      TYPESAFE-AI.md
  computed-knowledge-design/
    SKILL.md
    examples/
      README.md
      desktop/*.jpg
      mobile/*.jpg
  keyword-led-compounding-engineering/
    SKILL.md
  reduce-cost-of-retrieval/
    SKILL.md
    scripts/cor_audit.py
    examples/cor-audit.example.toml
    references/EVIDENCE.md
    tests/test_cor_audit.py
LICENSE
README.md
```

## License

MIT. See [LICENSE](./LICENSE).

---
name: reduce-cost-of-retrieval
description: Rewrite web copy and page templates so search engines and answer engines can lift each fact with little effort, then measure the result with a dependency parser. Covers algorithmic authorship (one fact per sentence, a named subject, a consistent predicate, answer-first passages, no pronoun openers, facts identical across pages) and a runnable audit that reports clean subject-predicate-object triples, pronoun subjects, multi-clause sentences and words before the first answer. Use when improving pages for AI Overviews, featured snippets, answer passages, LLM citation, programmatic SEO templates, or when copy reads well but machines misquote it.
license: MIT
---

# Reduce Cost of Retrieval

A companion to [Computed Knowledge SEO](../computed-knowledge-seo/SKILL.md). That skill creates facts worth retrieving. This one makes each fact cheap to retrieve.

## Principle

**Write every fact so a machine can lift it out alone, correctly, on the first try.**

A search or answer engine that wants to quote your page has to find the passage, parse the sentence, decide what it is about, pull out the value and check it against other sources. Each step costs compute and carries a risk of error. Copy that a person reads easily can still be expensive for a machine. Typical costs are a fact whose subject is "that", two facts in one sentence, an answer buried behind an alias list, and one price stated three ways.

This skill is about the **authorship** side of that cost: how sentences, passages and templates are written. Page weight and server speed matter too (see the end), but they are not the focus here.

## Our position: this skill is opinionated

We believe Google extracts facts from sentences as subject–predicate–object triples, scores answer passages under their headings, and checks short answers against other sources. We believe this shapes what Google ranks, quotes and cites. Using this skill is a bet on that view.

Some of the view rests on strong evidence. The rest is our judgement from Google's patents. If you do not share the view, do not use the skill.

| Mechanism | Evidence | What it means for writing |
|---|---|---|
| Facts stored as **subject–predicate–object triples** | Patent US 9,672,251 extracts (subject, attribute, object) triples from **dependency parses of sentences**. The 2024 Content Warehouse leak has a `KnowledgeGraphTriple` model with subject, predicate and object fields and a negation flag. Google's 2014 Knowledge Vault paper describes web-scale fact extraction. | Write one fact per sentence, with the entity as the subject and the value in the predicate. |
| Short answers **checked against other sources** | Google said in August 2022 that MUM checks featured snippet callouts against other high-quality sources for consensus. Patent US 12,248,529 (granted 2025) scores a candidate short answer against passages from other results. | State each fact precisely, with unit and date, and identically wherever it appears. |
| Facts **corroborated** before they are trusted | Patent US 8,682,913 accepts facts about a subject only when sources corroborate them. | Make your own pages agree with each other. |
| **Answer passages** scored against the question | Patent US 9,940,367. The leak's `QualityPreviewSnippetRadishFeatures` has a passage `answerScore`, and `QualityPreviewSnippetQueryTermCoverageFeatures` measures query-term coverage of snippets and titles. | Put the answer in the passage's first sentence, in the question's own words. |
| Passages scored **in their heading context** | Patent US 9,959,315 (continued as US 11,409,748). The leak's `SdrPageAnchorsSitelink` scores headings and passages with `hpScore`, `geometryScore` and an embedding. | Write headings as the question; answer it directly beneath. |
| **New information** beats repeated consensus | Patent US 11,354,342 scores information gain. Google's May 2026 guide to generative AI features in Search puts non-commodity content first. | Cheap-to-extract facts must also be new. See [Computed Knowledge SEO](../computed-knowledge-seo/SKILL.md). |

Sources, dates and field names are in [references/EVIDENCE.md](references/EVIDENCE.md).

Be the original source of a fact first. Then make that fact the easiest version to retrieve.

"Cost of retrieval" as an SEO idea has been discussed publicly by Koray Tuğberk GÜBÜR, for example in his [Kalicube interview](https://kalicube.com/learning-spaces/knowledge-nuggets/seo/learn-to-balance-the-cost-of-retrieving-pages-versus-not-retrieving-for-google/).

## The authorship rules

Each rule lowers the cost of one step: finding the passage, parsing the sentence, resolving the subject, or confirming the value.

### 1. One fact per sentence

Subject → predicate → value. If a sentence carries two facts joined by *and*, *while*, *which*, a semicolon or a colon, split it.

- Before: *The median is $23.59 per pound against $10.40 for the older gas, so 10 lb costs $235.90 versus $104.*
- After: *R-454B costs $23.59 per pound. R-410A costs $10.40 per pound. A 10 lb charge costs $235.90 in R-454B and $104 in R-410A.*

### 2. Name the subject; never open with a pronoun

A sentence starting with *It*, *That*, *This*, *These* or *They* means nothing when quoted alone. Repeat the entity name, the number or a specific noun.

- Before: *That is the US median for a 25 lb cylinder.*
- After: *$10.40 per pound is the US median for a 25 lb cylinder.*

Shortening long sentences often *creates* pronoun openers. Check for both after every rewrite.

### 3. Make the entity the grammatical subject

Prefer the thing the page is about over a statistic about it. *"R-454B costs $23.59 per pound"* beats *"The R-454B median is $23.59"*. The first maps straight onto (R-454B, cost, $23.59); the second makes the median the subject.

### 4. One predicate per relationship, across the whole site

Pick a verb for each relationship and keep it: for example *costs* for a typical price, *listed it from X to Y* for a seller range, *is N times* for a ratio, *has* for a physical property. A small predicate vocabulary makes your facts look like one consistent dataset. The audit lists the predicates carrying your numeric sentences so drift is visible.

### 5. Declaration first, conditions second

State the fact, then qualify it. Put *if*, *when*, *because*, *excluding* and *since* in the second half or the next sentence. Do not delete caveats; move them.

- Before: *Depending on the seller and whether shipping is included, a 25 lb cylinder can cost around $285.*
- After: *A 25 lb cylinder costs a median $285 across 9 sellers on December 2, 2026. Shipping and tax are extra unless the seller states them.*

### 6. Answer first, under every heading

The first sentence under the H1 and under each H2 answers the question the heading asks, with a value and unit. Anything that is not the answer (aliases, trade names, breadcrumbs, metadata, disclaimers) goes after it. Write headings as the question a searcher asks when the passage answers one.

### 7. Self-contained passages

Each sentence that states a fact should carry enough scope to survive alone: entity, value, unit, date or period, market, and sample size where they matter. A self-contained statement placed identically on every page that uses it is the strongest form.

### 8. Each fact once per page, identically across pages

Do not restate a ratio in three phrasings on one page; replace repeats with a different useful fact. Across pages, render shared facts from one computation so they never disagree. A site-level test that compares the same fact on every page is the cheapest corroboration you control.

### 9. Plain words; exact counts; examples after plurals

Replace analyst jargon (IQR, dispersion, cohort, normalised) with plain words, or define a term once. Give the exact count where one exists, not "several". After a plural noun, name the instances: *"A2L refrigerants such as R-454B and R-32"*.

### 10. Modality that matches the evidence

Present tense for observed data, physical properties and enacted rules. *Can* or *may* for evidence-backed effects. Never *will* for a price or market prediction.

### What not to change

- Quoted third-party text (seller descriptions, agent copy, regulations): attribute it and leave it alone; exclude it from scoring.
- Meaning, caveats or accuracy, to raise a score.
- Labels and data displays (table cells, calculator results, definition lists). They are structured data, not prose, and the audit skips them.

## Workflow

### 1. Configure

Copy [examples/cor-audit.example.toml](examples/cor-audit.example.toml) into the site repo. Set the canonical pages, or sitemap sampling per page family. Give each family an answer pattern, such as a price, a count or a date. Add entity patterns that make good subjects, and classes to skip, such as datelines, breadcrumbs and quoted source text.

### 2. Measure a baseline

Run the site locally or point at staging, then:

```bash
python3 scripts/cor_audit.py --config cor-audit.toml            # no install needed
python3 scripts/cor_audit.py --config cor-audit.toml --model trf --show 10 --json > baseline.json
```

| Tier | Needs | Reports |
|---|---|---|
| default | Python standard library | words before the first answer, sentence length, sentences over the limit, pronoun openers, numeric facts per word |
| `--model sm` | ~15 MB spaCy model | adds parse metrics; fast but misreads some noun/verb ambiguities |
| `--model trf` | ~1–2 GB transformer model on first run | adds parse metrics; the closest local stand-in for a modern search parser |

With `--model`, the script installs spaCy and the model into a throwaway environment through [uv](https://docs.astral.sh/uv/) if they are missing. Check disk space before the first `trf` run.

Parse metrics:

- **clean triples**: share of numeric sentences with one main clause, a named (non-pronoun) subject and the number in the predicate. The headline number.
- **pronoun subject**: share of sentences whose subject is a pronoun.
- **multi-clause**: share carrying two or more main, coordinated or adverbial clauses.
- **entity subject**: share whose subject matches your entity patterns.
- **predicates**: the verbs carrying numeric facts. Few and consistent is good.

### 3. Reduce, in the shared layer

Find where each failing sentence is produced. On data sites most sentences come from a few templates and string generators, so one rewrite fixes every page in the family. Rewrite with the rules above, keeping every fact, caveat and number. Work family by family, not page by page.

### 4. Lock in what passes

Parser scores move with model versions, so do not gate builds on them. Gate on the deterministic checks instead:

```bash
python3 scripts/cor_audit.py --config cor-audit.toml --check   # exit 1 on any limit failure
```

Or reproduce them in the site's own test suite: no prose sentence over 30 words, a median of 16 words or fewer, and no pronoun openers. Keep a list of passing pages, and add pages as they pass so none slips back. Add a test that the same fact renders identically on every page that shows it.

### 5. Re-measure and record

Run the same command, compare with the baseline, and record before/after for clean triples, pronoun subjects, multi-clause share and words before the first answer. Read the remaining misses: some are real, some are parser limits (below).

## Reading the scores honestly

- **The parser is a proxy.** No one outside Google can run Google's parser. A transformer model and a small model can disagree. The small model can read *"R-32 costs 1.14 times …"* as the noun phrase "R-32 costs". The transformer parses it as subject and verb. Report which model produced a number.
- **Known false misses:** a count as the subject (*"2 of 10 sellers did not state…"*), list labels before a sentence (*"Seller: The highest offer…"*), and structured snippets that are labels rather than prose. Do not rewrite good copy to satisfy these.
- **A higher score means fewer places for an extractor to go wrong.** Whether the fact is worth extracting is a separate question.

## Worked example (anonymised)

A pre-launch US price-benchmark site: about 20 canonical pages, 11 of them data pages rendered from shared templates and sentence generators. Measured on a local build in December 2026, parser `en_core_web_trf`.

| Step | Change | Result |
|---|---|---|
| Baseline | Audit every canonical page | 20 of 22 pages failed the sentence limits; one 52-word fact sentence was repeated on every data page |
| 1. One fact per sentence | Split the shared fact sentence into three; rewrote template and per-entity copy without changing any fact | Median sentence 16.5–17.5 → 12–13 words; longest 52–54 → 28; estimated reading grade about 12.6 → 8.5 on the homepage and about 9.5 → 7.5 on data pages |
| 2. Named subjects | Shortening had created "That is…" and "It is…" sentences; replaced every pronoun opener with the entity or the number | Pronoun subjects 10–12% → 2–3% of sentences on data pages |
| 3. Remaining non-triples | Subjectless fragments ("Showing the best offer…"), an imperative ("Charge $X per pound…"), condition-first and two-fact sentences | Clean triples among numeric sentences 72–80% → 92–97% on data pages, 84% → 92% on the homepage |
| 4. Answer first | Moved an "Also searched as…" alias line from between the H1 and the answer to after it | Prose words before the first price 21–36 → 4 |

Lessons:

- One shared generator can fix ten pages at once.
- Shorter sentences can be less self-contained. Measure pronoun subjects after any readability pass.
- Most remaining misses were parser limits, not copy problems.

## Page weight and speed (secondary)

Google's crawl budget documentation says crawl capacity rises when response times and time to first byte stay stable or improve, and falls when the site slows. Add `--fetch` to see HTML and gzip size, time to first byte and the visible-text share of the HTML. Fix these with server rendering, compression and lighter inline assets. They matter for large sites, but for most pages the authorship rules above remove more retrieval cost.

## Checklist

- [ ] Config committed with page families, answer patterns, entity patterns and skips.
- [ ] Baseline recorded with model name and date.
- [ ] First sentence under the H1 and each H2 answers with a value and unit.
- [ ] No prose sentence over 30 words; median 16 or fewer; no pronoun openers.
- [ ] One predicate per relationship; predicate list reviewed.
- [ ] No fact repeated on a page; shared facts identical across pages (tested).
- [ ] Quoted third-party text excluded, not rewritten.
- [ ] Deterministic checks in CI; parser metrics recorded as a diagnostic.
- [ ] Before/after recorded.

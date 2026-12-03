# Evidence: patents and public documentation

The sources behind the skill's position. Patents were checked on Google Patents, leaked field names on the published `google_api_content_warehouse` v0.4.0 docs, and Google statements on Google's own sites, in December 2026. The skill is opinionated: it treats these mechanisms as live. Where the evidence is a patent alone, that is our judgement.

## Google statements and research

**MUM consensus checks on featured snippets (August 2022).** Google said its systems use MUM to check featured snippet callouts against other high-quality sources on the web for a general consensus, even when sources use different words. [Google blog: New ways we're helping you find high-quality information](https://blog.google/products/search/information-literacy/)

**Knowledge Vault (2014).** Dong et al., *Knowledge Vault: A Web-Scale Approach to Probabilistic Knowledge Fusion*, KDD 2014. Google Research extracted facts as (subject, predicate, object) triples from web text, tables, page structure and annotations, and estimated the probability that each triple is true by fusing extractors with prior knowledge. [Google Research](https://research.google/pubs/knowledge-vault-a-web-scale-approach-to-probabilistic-knowledge-fusion/)

**Generative AI features guide (May 2026).** Google's guide to optimizing for generative AI features in Search puts valuable, non-commodity content first: content that offers more than common knowledge anyone could write. [Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)

**AI grounding (2025).** In *United States v. Google*, the September 2025 remedies opinion describes FastSearch, a system that grounds Gemini responses on a smaller set of ranked web results. Answer engines retrieve fewer pages than organic search, so the facts on each retrieved page carry more weight.

## Content Warehouse leak (2024)

Internal Google API documentation published by mistake in 2024, browsable as the Elixir package [google_api_content_warehouse v0.4.0](https://hexdocs.pm/google_api_content_warehouse/0.4.0/). Field names and descriptions below are as documented there.

- **`KnowledgeGraphTriple`**: "a Subject, a Predicate, and an Object", stored as `sub`, `pred` and `obj`. `isNegation` marks "a statement that the fact is false". `qualifierSets` exists but is marked experimental. `provenance` records where the triple came from.
- **`QualityPreviewSnippetRadishFeatures`**: `answerScore` ("Answer score of the passage" for a NavBoost query), `passageCoverage` (token overlap between the passage and the snippet candidate), `similarityScore` (between the NavBoost query and the incoming query), `passageType` and `navboostQuery`.
- **`QualityPreviewSnippetQueryTermCoverageFeatures`**: `snippetQueryTermCoverage`, `titleQueryTermCoverage` and `titleSnippetQueryTermCoverage`.
- **`SdrPageAnchorsSitelink`**: `hpScore` ("heading/passage filtering"), `headingAbbrvScore`, `embedding` ("relevance scoring"), `geometryScore` (from section geometry), `level` and `text` (heading or reformulated text).

## Patents

### Fact extraction

**US 9,672,251 B1 — Extracting facts from documents.** Google LLC. Filed 29 September 2014, granted 6 June 2017. [Google Patents](https://patents.google.com/patent/US9672251B1/en)

Starts from seed facts, generates dependency parses of sentences in the documents, builds dependency patterns from the parses around seed facts, and applies them to extract new facts, each "extracted as a (subject, attribute, object) triple".

*Relevance:* the closest public description of sentence-level fact extraction. A sentence whose dependency structure is one subject, one predicate and one object matches such patterns most directly. This is what the audit's "clean triple" measure approximates.

**US 7,769,579 B2 — Learning facts from semi-structured text.** Google LLC. Filed 31 May 2005, granted 3 August 2010. [Google Patents](https://patents.google.com/patent/US7769579B2/en)

Learns attribute-value pairs for an object from contextual patterns (the visual and HTML structure) around seed facts on a page.

*Relevance:* consistent markup and structure for the same kind of fact across pages (tables, definition lists, repeated templates) makes those facts learnable.

### Corroboration

**US 8,682,913 B1 — Corroborating facts extracted from multiple sources.** Google LLC. Filed 31 March 2005, granted 25 March 2014. [Google Patents](https://patents.google.com/patent/US8682913B1/en)

Groups attribute-value pairs associated with a common subject and checks them against corroboration requirements across documents before accepting them into a fact repository.

*Relevance:* state each fact identically wherever it appears, and make your own pages agree with each other.

**US 12,248,529 B2 — Multi source extraction and scoring of short query answers.** Google LLC. Filed 9 March 2022, granted 11 March 2025. [Google Patents](https://patents.google.com/patent/US12248529B2/en)

Scores a top-ranked candidate answer passage against context passages from other search results to decide whether to show a short answer.

*Relevance:* precise, unit-bearing, dated statements are easier to match against other sources than vague ones.

### Answer passages

**US 9,940,367 B1 — Scoring candidate answer passages.** Google LLC. Priority 13 August 2014, filed 12 August 2015, granted 10 April 2018. [Google Patents](https://patents.google.com/patent/US9940367B1/en)

For a question query, scores candidate answer passages using query-term and answer-term match to produce a query-dependent score, combined with a query-independent score, giving an answer score that measures answer quality. Passage units include complete sentences.

*Relevance:* the answer should sit in the passage's first sentence, in the question's own terms.

**US 9,959,315 B1 — Context scoring adjustments for answer passages.** Google LLC. Filed 31 January 2014, granted 1 May 2018. Continuation: US 11,409,748 B1. [Google Patents](https://patents.google.com/patent/US9959315B1/en)

Computes a heading vector for each candidate passage from its position in the page's heading hierarchy, derives a context score from it, and adjusts the answer score before selecting a passage.

*Relevance:* headings that state the question, with the answer directly beneath, give passages useful context.

### Information gain

**US 11,354,342 B2 — Contextual estimation of link information gain.** Google LLC. Filed 18 October 2018, granted 7 June 2022. [Google Patents](https://patents.google.com/patent/US11354342B2/en)

Uses a machine-learning model to score documents by the additional information they provide beyond what the user has already seen, largely described in an automated-assistant context.

*Relevance:* cheap-to-extract facts still need to be new. Google's May 2026 non-commodity guidance points the same way. See the Computed Knowledge SEO skill.

## Crawl capacity (secondary)

**Google Search Central — Large site owner's guide to managing your crawl budget.** [developers.google.com](https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget)

Crawl capacity limit rises when response times "(including latency and Time-to-First Byte) remain stable or improve", and Google crawls less when the site slows. Crawl demand varies with "a site's size, update frequency, page quality, and relevance". The guide is aimed primarily at large sites, such as those with 1 million+ unique pages whose content changes weekly.

## The term "cost of retrieval"

Discussed publicly by Koray Tuğberk GÜBÜR, for example in a [Kalicube interview](https://kalicube.com/learning-spaces/knowledge-nuggets/seo/learn-to-balance-the-cost-of-retrieving-pages-versus-not-retrieving-for-google/) on balancing the cost of retrieving a page against the cost of not retrieving it.

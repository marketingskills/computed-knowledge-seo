#!/usr/bin/env python3
"""Algorithmic-authorship audit: how cheaply can a machine lift the facts out of a page?

Reads rendered pages and reports, per page:

  find     words a reader or passage ranker passes before the first answer
  extract  sentence length, pronoun openers, and (with a parser model) how many
           numeric sentences parse as one clean subject-predicate-object fact,
           which predicates carry the facts, and why the rest fail
  fetch    (--fetch) HTML and gzip bytes, time to first byte, text share of HTML

Tiers:
  default            Python standard library only (3.9+; TOML config needs 3.11+). Fetch, find and the
                     deterministic extract checks (word limits, pronoun openers).
  --model sm         spaCy en_core_web_sm, ~15 MB. Fast; misreads some noun/verb
                     ambiguities (e.g. "R-32 costs ..." as a noun phrase).
  --model trf        spaCy en_core_web_trf (transformer), ~1-2 GB with PyTorch on
                     first run. Closest local stand-in for a modern search parser.

With --model and spaCy missing, the script re-runs itself through `uv run --with ...`
so nothing is installed globally. Parser scores are a diagnostic, not a Google score.

Usage:
  python3 cor_audit.py --config cor-audit.toml
  python3 cor_audit.py --config cor-audit.toml --model trf --show 10
  python3 cor_audit.py --base http://127.0.0.1:3000 / /pricing/
  python3 cor_audit.py --config cor-audit.toml --json > baseline.json
  python3 cor_audit.py --config cor-audit.toml --check   # exit 1 if limits fail
"""
from __future__ import annotations

import argparse
import gzip
import json
import os
import re
import shutil
import statistics
import sys
import time
import urllib.request
from dataclasses import dataclass, field
from html.parser import HTMLParser

try:  # Python 3.11+
    import tomllib
except ModuleNotFoundError:  # older Pythons: pip install tomli, or run with uv
    try:
        import tomli as tomllib  # type: ignore[no-redef]
    except ModuleNotFoundError:
        tomllib = None

MODELS = {
    "sm": ("en_core_web_sm", "https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl", []),
    "trf": ("en_core_web_trf", "https://github.com/explosion/spacy-models/releases/download/en_core_web_trf-3.8.0/en_core_web_trf-3.8.0-py3-none-any.whl", ["spacy-transformers"]),
}

DEFAULTS = {
    "site": {"base_url": "http://127.0.0.1:3000", "user_agent": "cor-audit/1.0 (+https://github.com/marketingskills/computed-knowledge-seo)"},
    "pages": {"paths": [], "sitemap": "", "groups": []},
    "content": {
        "root_tag": "main",
        "prose_tags": ["p", "li"],
        "heading_tags": ["h1", "h2", "h3"],
        "skip_tags": ["script", "style", "svg", "form", "select", "table", "noscript", "template", "blockquote"],
        "skip_classes": [],
    },
    "entities": {"subject_patterns": []},
    "facts": {
        "numeric_pattern": r"[$£€]\s?\d[\d,]*(?:\.\d+)?|\d[\d,.]*\s?(?:%|lb\b|kg\b|acres?\b|ha\b|miles?\b|km\b|times\b)",
        "answer_pattern": r"[$£€]\s?\d",
    },
    "limits": {
        "max_sentence_words": 30,
        "max_median_words": 16,
        "banned_openers": ["It", "Its", "That", "This", "These", "Those", "They", "Their"],
    },
}

SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[\"“A-Z0-9$£€])")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


# ---------------------------------------------------------------- configuration

def merge(base: dict, over: dict) -> dict:
    out = {k: (dict(v) if isinstance(v, dict) else v) for k, v in base.items()}
    for k, v in over.items():
        out[k] = merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def load_config(path: str | None) -> dict:
    if not path:
        return merge(DEFAULTS, {})
    if tomllib is None:
        sys.exit("Reading a TOML config needs Python 3.11+ (or `pip install tomli`). "
                 "Try `uv run --python 3.12 cor_audit.py ...`.")
    with open(path, "rb") as f:
        return merge(DEFAULTS, tomllib.load(f))


# ---------------------------------------------------------------- HTML extraction

@dataclass
class Block:
    tag: str
    text: str


class Extractor(HTMLParser):
    """Collects prose and heading blocks in reading order inside the root element,
    skipping data and control elements (tables, forms, charts) and configured classes."""

    def __init__(self, content: dict):
        super().__init__(convert_charrefs=True)
        self.root = content["root_tag"]
        self.prose = set(content["prose_tags"])
        self.headings = set(content["heading_tags"])
        self.skip_tags = set(content["skip_tags"])
        self.skip_classes = set(content["skip_classes"])
        self.stack: list[tuple[str, bool]] = []  # (tag, skipping)
        self.in_root = 0 if self.root else 1
        self.saw_root = False
        self.current: list[str] | None = None
        self.current_tag = ""
        self.depth_at_block = 0
        self.blocks: list[Block] = []

    def skipping(self) -> bool:
        return any(s for _, s in self.stack)

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if tag == "br" and self.current is not None:
                self.current.append(" ")
            return
        classes = set((dict(attrs).get("class") or "").split())
        skip = tag in self.skip_tags or bool(classes & self.skip_classes)
        self.stack.append((tag, skip))
        if self.root and tag == self.root and not self.saw_root:
            self.in_root += 1
            self.saw_root = True
        if self.in_root and not self.skipping() and self.current is None and (tag in self.prose or tag in self.headings):
            self.current, self.current_tag, self.depth_at_block = [], tag, len(self.stack)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        # Pop to the matching tag; tolerate unclosed children.
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                # The block element sits at index depth_at_block - 1; closing it (or an
                # ancestor) ends the block.
                if self.current is not None and i <= self.depth_at_block - 1:
                    self.flush()
                del self.stack[i:]
                break
        if self.root and tag == self.root and self.in_root:
            self.in_root -= 1

    def handle_data(self, data):
        if self.current is not None and not self.skipping():
            self.current.append(data)

    def flush(self):
        text = re.sub(r"\s+", " ", "".join(self.current or [])).strip()
        text = re.sub(r" ([.,;:!?)])", r"\1", text).replace("( ", "(")
        if text:
            self.blocks.append(Block(self.current_tag, text))
        self.current = None


def extract_blocks(html: str, content: dict) -> list[Block]:
    p = Extractor(content)
    p.feed(html)
    if p.current is not None:
        p.flush()
    if not p.blocks and content["root_tag"]:  # no <main>: fall back to the whole page
        return extract_blocks(html, {**content, "root_tag": ""})
    return p.blocks


def split_sentences(text: str) -> list[str]:
    return [s for s in SENTENCE_SPLIT.split(text) if len(s.split()) > 3]


# ---------------------------------------------------------------- fetching

@dataclass
class Fetched:
    url: str
    status: int
    html: str
    raw_bytes: int
    gzip_bytes: int
    ttfb_ms: float
    total_ms: float


def fetch(url: str, ua: str) -> Fetched:
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "text/html"})
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=30) as r:
        ttfb = (time.perf_counter() - t0) * 1000
        raw = r.read()
        status = r.status
    total = (time.perf_counter() - t0) * 1000
    return Fetched(url, status, raw.decode("utf-8", "replace"), len(raw), len(gzip.compress(raw)), ttfb, total)


def sitemap_paths(base: str, sitemap: str, ua: str) -> list[str]:
    xml = fetch(base.rstrip("/") + sitemap if sitemap.startswith("/") else sitemap, ua).html
    locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", xml)
    out = []
    for loc in locs:
        if loc.endswith(".xml"):  # sitemap index
            out += sitemap_paths(base, loc, ua)
        else:
            out.append(re.sub(r"^https?://[^/]+", "", loc) or "/")
    return out


def select_pages(cfg: dict, cli_paths: list[str]) -> list[tuple[str, dict]]:
    """Returns (path, group) pairs. Groups set per-family answer patterns and sampling."""
    pages = cfg["pages"]
    groups = pages.get("groups", [])

    def group_for(path: str) -> dict:
        for g in groups:
            if re.search(g.get("match", "$^"), path):
                return g
        return {}

    if cli_paths:
        return [(p, group_for(p)) for p in cli_paths]
    paths = list(pages.get("paths", []))
    if pages.get("sitemap"):
        seen: dict[str, int] = {}
        for p in sitemap_paths(cfg["site"]["base_url"], pages["sitemap"], cfg["site"]["user_agent"]):
            g = group_for(p)
            key = g.get("match", "*")
            cap = g.get("sample", pages.get("sample_per_group", 5))
            if seen.get(key, 0) < cap and p not in paths:
                paths.append(p)
                seen[key] = seen.get(key, 0) + 1
    return [(p, group_for(p)) for p in paths]


# ---------------------------------------------------------------- parser tier

def ensure_spacy(model_key: str):
    try:
        import spacy  # noqa: F401
        name = MODELS[model_key][0]
        __import__(name)
        return
    except ImportError:
        pass
    if os.environ.get("COR_AUDIT_REEXEC"):
        sys.exit(f"spaCy or {MODELS[model_key][0]} could not be loaded after installing it.")
    uv = shutil.which("uv")
    if not uv:
        sys.exit("--model needs spaCy. Install uv (https://docs.astral.sh/uv/) or "
                 f"`pip install spacy {MODELS[model_key][1]}`.")
    name, wheel, extra = MODELS[model_key]
    cmd = [uv, "run", "-q", "--python", "3.12", "--with", "spacy>=3.8,<3.9", "--with", f"{name} @ {wheel}"]
    for e in extra:
        cmd += ["--with", e]
    cmd += ["python", os.path.abspath(__file__), *sys.argv[1:]]
    print(f"Loading {name} through uv (first run downloads it)...", file=sys.stderr)
    os.execve(uv, cmd, {**os.environ, "COR_AUDIT_REEXEC": "1"})


SUBJ = ("nsubj", "nsubjpass", "csubj", "csubjpass")
# Clauses that carry a second fact; relative and complement clauses qualify a word instead.
FACT_CLAUSE_HEADS = ("ROOT", "conj", "advcl", "parataxis")


def parse_sentences(nlp, sentences: list[str], cfg: dict, pronouns: set[str]) -> list[dict]:
    entity_res = [re.compile(p) for p in cfg["entities"]["subject_patterns"]]
    numeric = re.compile(cfg["facts"]["numeric_pattern"])
    rows = []
    for text, doc in zip(sentences, nlp.pipe(sentences)):
        span = doc[:]
        root = span.root
        subjects = [t for t in span if t.dep_ in SUBJ and t.head == root]
        clauses = [t for t in span if t.dep_ in SUBJ and t.head.dep_ in FACT_CLAUSE_HEADS]
        subj = subjects[0] if subjects else None
        subj_text = doc[subj.left_edge.i : subj.right_edge.i + 1].text if subj else ""
        pronoun = bool(subj) and subj.text in pronouns | {p.lower() for p in pronouns}
        explicit = bool(subj) and not pronoun
        after_root = [t for t in root.subtree if t.i > root.i]
        rows.append({
            "text": text,
            "numeric": bool(numeric.search(text)),
            "explicit_subject": explicit,
            "pronoun_subject": pronoun,
            "entity_subject": any(r.search(subj_text) for r in entity_res),
            "multi_clause": len(clauses) >= 2,
            "clean_triple": explicit and len(clauses) == 1 and any(t.like_num or t.text in "$£€" for t in after_root),
            "predicate": root.lemma_ if root.pos_ in ("VERB", "AUX") else f"<{root.pos_.lower()}>",
        })
    return rows


# ---------------------------------------------------------------- audit

@dataclass
class PageResult:
    path: str
    metrics: dict = field(default_factory=dict)
    failures: list[str] = field(default_factory=list)
    misses: list[dict] = field(default_factory=list)


def pct(n: int, d: int) -> float | None:
    return round(100 * n / d, 1) if d else None


def audit_page(path: str, group: dict, cfg: dict, nlp) -> PageResult:
    site, limits = cfg["site"], cfg["limits"]
    f = fetch(site["base_url"].rstrip("/") + path, site["user_agent"])
    blocks = extract_blocks(f.html, cfg["content"])
    prose_tags = set(cfg["content"]["prose_tags"])
    prose = [b.text for b in blocks if b.tag in prose_tags]
    sentences = [s for p in prose for s in split_sentences(p)]
    words = [len(s.split()) for s in sentences]
    reading = " ".join(b.text for b in blocks)
    answer_re = re.compile(group.get("answer_pattern", cfg["facts"]["answer_pattern"]))
    m = answer_re.search(reading)
    numeric = re.compile(cfg["facts"]["numeric_pattern"])
    banned = set(limits["banned_openers"])
    openers = [s for s in sentences if s.split()[0].strip("\"“") in banned]
    visible_chars = sum(len(b.text) for b in blocks)

    r = PageResult(path)
    r.metrics = {
        "status": f.status,
        "html_kb": round(f.raw_bytes / 1024, 1),
        "gzip_kb": round(f.gzip_bytes / 1024, 1),
        "ttfb_ms": round(f.ttfb_ms, 1),
        "total_ms": round(f.total_ms, 1),
        "text_share_pct": round(100 * visible_chars / max(f.raw_bytes, 1), 1),
        "words_to_answer": len(reading[: m.start()].split()) if m else None,
        "sentences": len(sentences),
        "median_words": statistics.median(words) if words else None,
        "max_words": max(words) if words else None,
        "over_limit": sum(w > limits["max_sentence_words"] for w in words),
        "pronoun_openers": len(openers),
        "numeric_facts": len(numeric.findall(" ".join(prose))),
        "words_per_fact": round(sum(words) / max(len(numeric.findall(" ".join(prose))), 1), 1),
    }
    if f.status != 200:
        r.failures.append(f"HTTP {f.status}")
    for s in sentences:
        if len(s.split()) > limits["max_sentence_words"]:
            r.failures.append(f"{len(s.split())} words: {s[:140]}")
    if words and statistics.median(words) > limits["max_median_words"]:
        r.failures.append(f"median sentence {statistics.median(words)} words")
    for s in openers:
        r.failures.append(f"pronoun opener: {s[:140]}")

    if nlp is not None and sentences:
        rows = parse_sentences(nlp, sentences, cfg, banned)
        num = [x for x in rows if x["numeric"]]
        preds: dict[str, int] = {}
        for x in num:
            preds[x["predicate"]] = preds.get(x["predicate"], 0) + 1
        r.metrics.update({
            "explicit_subject_pct": pct(sum(x["explicit_subject"] for x in rows), len(rows)),
            "pronoun_subject_pct": pct(sum(x["pronoun_subject"] for x in rows), len(rows)),
            "entity_subject_pct": pct(sum(x["entity_subject"] for x in rows), len(rows)),
            "multi_clause_pct": pct(sum(x["multi_clause"] for x in rows), len(rows)),
            "numeric_sentences": len(num),
            "clean_triple_pct": pct(sum(x["clean_triple"] for x in num), len(num)),
            "numeric_predicates": dict(sorted(preds.items(), key=lambda kv: -kv[1])),
        })
        for x in num:
            if not x["clean_triple"]:
                why = ("pronoun subject" if x["pronoun_subject"] else "multi-clause" if x["multi_clause"]
                       else "no explicit subject" if not x["explicit_subject"] else "number outside predicate")
                r.misses.append({"reason": why, "text": x["text"]})
    return r


def print_result(r: PageResult, show: int, show_fetch: bool):
    m = r.metrics
    status = "FAIL" if r.failures else "PASS"
    print(f"{status} {r.path}")
    print(f"  find     {m['words_to_answer'] if m['words_to_answer'] is not None else 'no answer found'} words before the first answer")
    print(f"  extract  {m['sentences']} sentences, median {m['median_words']} words, max {m['max_words']}, "
          f"{m['over_limit']} over limit, {m['pronoun_openers']} pronoun openers, "
          f"{m['numeric_facts']} numeric facts ({m['words_per_fact']} words/fact)")
    if "clean_triple_pct" in m:
        top = ", ".join(f"{k} {v}" for k, v in list(m["numeric_predicates"].items())[:5])
        print(f"  parse    clean triples {m['clean_triple_pct']}% of {m['numeric_sentences']} numeric sentences, "
              f"pronoun subj {m['pronoun_subject_pct']}%, multi-clause {m['multi_clause_pct']}%, "
              f"entity subj {m['entity_subject_pct']}% | predicates: {top}")
    if show_fetch:
        print(f"  fetch    {m['html_kb']} kB html, {m['gzip_kb']} kB gzip, ttfb {m['ttfb_ms']} ms, "
              f"text {m['text_share_pct']}% of html")
    for line in r.failures[:show]:
        print(f"    ! {line}")
    for x in r.misses[:show]:
        print(f"    x [{x['reason']}] {x['text'][:150]}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("paths", nargs="*", help="paths to audit (overrides the config page list)")
    ap.add_argument("--config", help="TOML config (see examples/cor-audit.example.toml)")
    ap.add_argument("--base", help="base URL, overrides site.base_url")
    ap.add_argument("--model", choices=sorted(MODELS), help="add dependency-parse metrics")
    ap.add_argument("--show", type=int, default=5, help="list up to N failures and parse misses per page")
    ap.add_argument("--fetch", action="store_true", help="also print page weight and response time")
    ap.add_argument("--json", action="store_true", help="print JSON results (always includes fetch metrics)")
    ap.add_argument("--check", action="store_true", help="exit 1 if any page fails the deterministic limits")
    a = ap.parse_args(argv)

    cfg = load_config(a.config)
    if a.base:
        cfg["site"]["base_url"] = a.base
    nlp = None
    if a.model:
        ensure_spacy(a.model)
        import spacy
        nlp = spacy.load(MODELS[a.model][0])
    pages = select_pages(cfg, a.paths)
    if not pages:
        ap.error("no pages: pass paths or set pages.paths / pages.sitemap in the config")

    results = []
    for path, group in pages:
        try:
            results.append(audit_page(path, group, cfg, nlp))
        except Exception as e:  # one broken page must not hide the rest
            r = PageResult(path)
            r.failures.append(f"error: {e}")
            results.append(r)
    if a.json:
        print(json.dumps([r.__dict__ for r in results], indent=2))
    else:
        for r in results:
            if r.metrics:
                print_result(r, a.show, a.fetch)
            else:
                print(f"FAIL {r.path}\n    ! {r.failures[0]}")
        failed = sum(bool(r.failures) for r in results)
        print(f"\n{len(results) - failed} of {len(results)} pages pass the deterministic limits.")
    return 1 if a.check and any(r.failures for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())

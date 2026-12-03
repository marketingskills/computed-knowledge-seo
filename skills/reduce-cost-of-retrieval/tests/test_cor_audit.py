"""Standard-library tests for cor_audit.py (no parser model needed).

    python3 -m unittest discover -s skills/reduce-cost-of-retrieval/tests
"""
import contextlib
import http.server
import io
import sys
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import cor_audit as A  # noqa: E402

PAGE = """<!doctype html><html><body>
<nav><p>Home / Products / Widget price today and other navigation text</p></nav>
<main>
  <p class="dateline">Observed December 2, 2026 by the market desk</p>
  <h1>Widget price today: $12.50 per unit</h1>
  <p>The standard widget costs a median $12.50 per unit across 9 sellers. Shipping is extra unless a seller states it.</p>
  <p>That is the lowest median this year across all of the tracked sellers in the market.</p>
  <table><tr><td>This cell is data and must not be scored as a sentence at all.</td></tr></table>
  <form><label>Enter your price and we will compare it with the median for you.</label></form>
  <blockquote>A seller says this widget is the finest widget ever made in any country.</blockquote>
  <ul><li>Large widgets cost $20.00 per unit across 4 sellers.</li></ul>
  <p>Depending on the seller, the size, the finish, the warranty terms, the shipping zone and whether tax is included or excluded at checkout, a widget can cost anywhere from about ten to about forty dollars.</p>
</main></body></html>"""


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = PAGE.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class ExtractionTests(unittest.TestCase):
    def setUp(self):
        self.content = A.merge(A.DEFAULTS, {"content": {"skip_classes": ["dateline"]}})["content"]

    def test_reads_main_and_skips_data_controls_quotes_and_classes(self):
        blocks = A.extract_blocks(PAGE, self.content)
        text = " ".join(b.text for b in blocks)
        self.assertIn("Widget price today", text)
        self.assertIn("Large widgets cost $20.00", text)
        for absent in ["navigation text", "Observed December", "This cell is data", "Enter your price", "finest widget"]:
            self.assertNotIn(absent, text)

    def test_headings_and_prose_keep_reading_order(self):
        tags = [b.tag for b in A.extract_blocks(PAGE, self.content)]
        self.assertEqual(tags[0], "h1")
        self.assertIn("li", tags)

    def test_sentence_split(self):
        s = A.split_sentences('One two three four. "Quoted" opener five six. $5 costs more here now. Tiny.')
        self.assertEqual(len(s), 3)


class AuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def cfg(self):
        return A.merge(A.DEFAULTS, {"site": {"base_url": self.base}, "content": {"skip_classes": ["dateline"]}})

    def test_metrics_and_failures(self):
        r = A.audit_page("/", {}, self.cfg(), None)
        m = r.metrics
        self.assertEqual(m["status"], 200)
        self.assertEqual(m["words_to_answer"], 3)  # "Widget price today:" then "$12.50"
        self.assertEqual(m["pronoun_openers"], 1)
        self.assertEqual(m["over_limit"], 1)
        self.assertTrue(any("pronoun opener" in f for f in r.failures))
        self.assertTrue(any(f.startswith("3") and "words:" in f for f in r.failures))

    def test_group_answer_pattern_overrides_default(self):
        r = A.audit_page("/", {"answer_pattern": r"\b9 sellers"}, self.cfg(), None)
        self.assertGreater(r.metrics["words_to_answer"], 3)

    def test_check_exit_code(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(A.main(["--base", self.base, "/", "--check"]), 1)
            self.assertEqual(A.main(["--base", self.base, "/"]), 0)


if __name__ == "__main__":
    unittest.main()

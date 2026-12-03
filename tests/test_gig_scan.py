import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import gig_scan as G  # noqa: E402


def make(title, text="", location=None, kind=None, source="remotive", **extra):
    g = G.gig(source, title, "https://example.com/" + title.replace(" ", "-"), location=location, kind=kind, text=text, extra=extra)
    return G.classify(g)


class ClassifyTests(unittest.TestCase):
    def test_python_ai_contract_scores_high_and_is_unflagged(self):
        g = make("Senior Python AI agent engineer (contract)", "FastAPI, MCP, LangGraph, remote worldwide", location="Worldwide", kind="contract")
        self.assertGreaterEqual(g["score"], 10)
        self.assertEqual(g["flags"], [])

    def test_us_only_location_is_blocked(self):
        for loc in ("US Only", "Latin America Only", "USA"):
            with self.subTest(loc=loc):
                self.assertIn("geo_blocked", make("Python developer", "contract", location=loc, kind="contract")["flags"])

    def test_europe_only_is_not_blocked(self):
        self.assertNotIn("geo_blocked", make("Python developer", "contract", location="Europe only", kind="contract")["flags"])

    def test_full_time_employment_is_not_a_gig(self):
        self.assertIn("not_gig", make("Python developer", "great team", kind="Full-Time", source="weworkremotely")["flags"])

    def test_german_posting_is_flagged_but_english_speaking_is_not(self):
        de = make("Senior AI Engineer (m/w/d)", "Sprache: Deutsch. Erfahrung mit Python und Projekt im Bereich KI", source="freelancermap.de")
        en = make("Agentic Engineer (m/w/d) English speaking", "Language: English. Projekt mit Python", source="freelancermap.de")
        self.assertIn("lang_de", de["flags"])
        self.assertNotIn("lang_de", en["flags"])

    def test_us_time_zone_overlap_is_flagged(self):
        g = make("AI developer", "Must overlap with US Eastern timezone for at least 6 hrs a day. contract")
        self.assertIn("tz_us", g["flags"])

    def test_freelancer_client_country_is_not_a_restriction_but_low_budget_is(self):
        g = make("Python API", "build a python api", location="client in India", source="freelancer.com", bids=5, max_usd=50, hourly=False)
        self.assertNotIn("geo_blocked", g["flags"])
        self.assertIn("low_budget", g["flags"])

    def test_negative_terms_lower_score(self):
        self.assertLess(make("WordPress and PHP developer", "python")["score"], make("Python developer", "python")["score"])


class HelperTests(unittest.TestCase):
    def test_parse_date_formats(self):
        self.assertEqual(G.parse_date("25.11.2026").date().isoformat(), "2026-11-25")
        self.assertEqual(G.parse_date("2026-12-03T10:00:00Z").date().isoformat(), "2026-12-03")
        self.assertEqual(G.parse_date("Tue, 02 Dec 2026 10:00:00 +0000").date().isoformat(), "2026-12-02")
        self.assertIsNone(G.parse_date("not a date"))

    def test_strip_html_decodes_entities_and_drops_scripts(self):
        self.assertEqual(G.strip_html("<p>a &amp; b</p><script>x()</script>"), "a & b")


if __name__ == "__main__":
    unittest.main()

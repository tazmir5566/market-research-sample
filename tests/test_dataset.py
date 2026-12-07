"""Consistency checks for the synthetic market-research sample.

These re-derive every fit assessment from the written criteria in
docs/criteria-and-methodology.md and compare the result with the CSV, then check
that the README and findings.md agree with the data. They check internal
consistency only; the companies are fictional.
"""

import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "company-fit-assessment.csv"

TARGET_SEGMENT = "SMB HR & payroll software"
ADJACENT = {"Workforce scheduling", "Expense management", "Benefits administration"}
IN_SCOPE_COUNTRIES = {"United States", "Canada"}


def rows():
    with open(CSV_PATH, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def bounds(rng):
    lo, hi = (int(x.replace(",", "")) for x in rng.split("-"))
    return lo, hi


def category(n):
    return "Micro" if n < 50 else "Small" if n < 100 else "Mid-size" if n < 500 else "Large"


def derive_fit(r):
    lo, hi = bounds(r["employee_range"])
    size_ok = lo >= 50 and hi <= 499
    geo_ok = r["headquarters_country"] in IN_SCOPE_COUNTRIES
    if r["segment"] == TARGET_SEGMENT:
        segment = "target"
    elif r["segment"] in ADJACENT:
        segment = "adjacent"
    else:
        segment = "unrelated"
    if not (size_ok and geo_ok) or segment == "unrelated":
        return "Not a fit"
    if segment == "target" and r["integration_marketplace"] == "Yes":
        return "Strong fit"
    return "Possible fit"


class DatasetConsistency(unittest.TestCase):
    def setUp(self):
        self.rows = rows()

    def test_shape(self):
        self.assertEqual(len(self.rows), 12)
        self.assertEqual(len({r["company_id"] for r in self.rows}), 12)
        self.assertEqual(len({r["website"] for r in self.rows}), 12)

    def test_every_company_is_marked_synthetic_and_on_a_reserved_domain(self):
        for r in self.rows:
            self.assertTrue(r["website"].endswith(".example"), r["company_id"])
            self.assertTrue(r["research_notes"].startswith("DEMO DATA"), r["company_id"])

    def test_every_assessment_follows_the_written_rules(self):
        for r in self.rows:
            with self.subTest(r["company_id"]):
                self.assertEqual(r["fit_assessment"], derive_fit(r))

    def test_geography_flag_matches_headquarters(self):
        for r in self.rows:
            expected = "Yes" if r["headquarters_country"] in IN_SCOPE_COUNTRIES else "No"
            self.assertEqual(r["geography_in_scope"], expected, r["company_id"])

    def test_size_category_matches_headcount_band(self):
        for r in self.rows:
            lo, hi = bounds(r["employee_range"])
            self.assertEqual(category(lo), category(hi), r["company_id"])
            self.assertEqual(r["size_category"], category(lo), r["company_id"])

    def test_every_row_has_a_reason(self):
        for r in self.rows:
            self.assertGreater(len(r["reason"]), 10, r["company_id"])

    def test_readme_counts_match_data(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        for label in ("Strong fit", "Possible fit", "Not a fit"):
            m = re.search(rf"\|\s*{label}\s*\|\s*(\d+)\s*\|", text)
            self.assertIsNotNone(m, label)
            self.assertEqual(int(m.group(1)), sum(r["fit_assessment"] == label for r in self.rows), label)

    def test_findings_name_the_right_companies(self):
        text = (ROOT / "docs" / "findings.md").read_text(encoding="utf-8")
        for label, heading in (("Strong fit", "strong fits"), ("Possible fit", "possible fits")):
            m = re.search(rf"\*\*(\d+) {heading}:\*\*\s*([^.]*)\.", text)
            self.assertIsNotNone(m, heading)
            names = {n.strip() for n in m.group(2).split(",")}
            expected = {r["company"] for r in self.rows if r["fit_assessment"] == label}
            self.assertEqual(names, expected, heading)
            self.assertEqual(int(m.group(1)), len(expected))
        m = re.search(r"\*\*(\d+) not a fit:\*\*", text)
        self.assertEqual(int(m.group(1)), sum(r["fit_assessment"] == "Not a fit" for r in self.rows))
        for r in self.rows:
            if r["fit_assessment"] == "Not a fit":
                self.assertIn(r["company"], text)


if __name__ == "__main__":
    unittest.main()

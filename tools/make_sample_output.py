"""Regenerates docs/sample-output.svg from this repository's own code and synthetic data (no network, no randomness)."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools.brand_svg import sample_output  # noqa: E402

import collections
import csv


def data():
    with open(ROOT / "data/company-fit-assessment.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    fit = collections.Counter(r["fit_assessment"] for r in rows)
    seg = {r["segment"] for r in rows}
    order = ["Strong fit", "Possible fit", "Not a fit"]
    return dict(title="Fit assessment at a glance", source_note="from data/company-fit-assessment.csv",
                stats=[("Companies assessed", len(rows)), ("Segments", len(seg)), ("Strong fit", fit.get("Strong fit", 0)), ("Not a fit", fit.get("Not a fit", 0))],
                bars=[(k, fit.get(k, 0)) for k in order], bars_title="Companies by fit rating")


def build():
    return sample_output(**data())


if __name__ == "__main__":
    (ROOT / "docs" / "sample-output.svg").write_text(build(), encoding="utf-8")
    print("wrote docs/sample-output.svg")

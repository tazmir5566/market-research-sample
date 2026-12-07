# Market Research Sample

<!-- brand:cover -->
![Cover graphic for Market Research Sample: navy background, the B2B Lead Warriors name in teal and a small network of connected points](docs/cover.svg)
<!-- /brand:cover -->


A demonstration of how a set of companies is organized, compared against clear criteria and sorted into fit groups.

> **Synthetic data notice:** All 12 companies are fictional and use the reserved `.example` domain. The findings describe this demonstration dataset only. They are not real market findings and should not be used for business decisions. This is not paid client work.

## Business question

*A fictional company plans a payroll-integration partner program. Which software vendors in the sample are worth approaching first?*

## Files

| File | What it shows |
| --- | --- |
| [`data/company-fit-assessment.csv`](data/company-fit-assessment.csv) | 12 companies with segment, geography, size, product, fit assessment and reason |
| [`docs/criteria-and-methodology.md`](docs/criteria-and-methodology.md) | The four criteria and how each company was scored |
| [`docs/findings.md`](docs/findings.md) | Short summary of the results |
| [`docs/real-project-schema.md`](docs/real-project-schema.md) | How the columns would gain sources and dates in a real project, with CRM company-record mappings |

## Result at a glance

| Fit | Companies |
| --- | --- |
| Strong fit | 4 |
| Possible fit | 4 |
| Not a fit | 4 |

Each row includes a plain-language reason, so the assessment can be checked and challenged.

## Checks

`python -m unittest discover -s tests -t .` re-derives each fit rating from the written criteria and confirms the README and findings match the CSV. A GitHub Actions workflow runs it on every push.

---

Prepared by [Tazmir Hossain](https://github.com/tazmir5566) · B2B Lead Warriors

<!-- brand:start -->
## Business problem

Market and partner lists are hard to compare, and hard to trust, when the criteria are unwritten and ratings come without reasons.

## Approach

Four written criteria, a rating and a reason for every company, and tests that re-check each rating against the written rules.

## Sample output (demo)

![Demo output chart for Market Research Sample on synthetic data: fit assessment at a glance, with the figures listed in the table below](docs/sample-output.svg)

The same figures as text (demo, synthetic data; produced by this repository's code, from data/company-fit-assessment.csv):

| Measure | Value |
| --- | --- |
| Companies assessed | 12 |
| Segments | 6 |
| Strong fit | 4 |
| Not a fit | 4 |
| Companies by fit rating: Strong fit | 4 |
| Companies by fit rating: Possible fit | 4 |
| Companies by fit rating: Not a fit | 4 |

Regenerate the image with `python -m tools.make_sample_output`; a test fails if the committed image no longer matches what the code produces.

## Features

- 12 fictional companies assessed on four criteria
- A reason recorded for every rating
- Tests that re-derive ratings and README counts from the data
- A schema note for adapting the format to a real project

## Test evidence

- Command: `python -m unittest discover -s tests -t . -v`
- 14 automated tests, all passing in a local run on December 8, 2026. The same command runs in GitHub Actions on every push.
- Included: tests that check the sample-output image is reproducible from the code, the cover is accessible, and the README keeps its business links.
- Limitation: All findings describe the fictional dataset only and are not real market findings.

## Client benefits

- Ratings can be explained and challenged
- Changing a rule shows exactly which companies move
- A clear fit shortlist instead of a raw list

These describe what the method provides on a sample, not results achieved for any client.

## Work with me

Need lead research, data cleaning or CRM-ready enrichment done carefully? [B2B Lead Warriors](https://www.b2bleadwarriors.com/) · [Contact](https://www.b2bleadwarriors.com/contact/) · [Upwork profile](https://www.upwork.com/freelancers/tazmirleadgenerationdatamining)

Upwork figures as of December 8, 2026, from an account screenshot provided by Tazmir Hossain: Top Rated Plus, 99% Job Success, $200K+ earned, 680+ total jobs (all contracts, not only completed ones), 17,500+ hours. This repository is a demonstration on synthetic data, not client work.
<!-- /brand:end -->

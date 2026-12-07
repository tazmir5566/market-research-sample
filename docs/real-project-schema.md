# From sample to real project

This sample is **synthetic**: all 12 companies are fictional, so every detail is marked `DEMO DATA` and nothing has a source. In a real project each fact needs a named source and a date, and the assessment itself needs a date and a reviewer. This page shows how the sample's columns would be extended. It is a design note, not data.

## Companion columns

| Sample column | Real-project companion columns | Why |
| --- | --- | --- |
| `segment`, `example_product` | `segment_source_url`, `segment_source_date` | Segment labels are judgements. Link the page that supports them |
| `headquarters_country` | `hq_source_type`, `hq_source_url`, `hq_source_date` | Headquarters moves. Record when it was seen |
| `employee_range` | `size_source_type`, `size_source_url`, `size_source_date` | Headcount bands differ by source (company page, LinkedIn, data tool). Say which one, and keep the band as found |
| `integration_marketplace` | `marketplace_source_url`, `marketplace_source_date` | "Has a public marketplace" should link to it |
| `fit_assessment`, `reason` | `assessed_on`, `assessed_by`, `criteria_version` | Lets a reviewer see which version of the criteria produced the rating |
| `research_notes` | (unchanged) | Anything that needs confirming before outreach |

Rules that carry over unchanged from [`criteria-and-methodology.md`](criteria-and-methodology.md): missing details stay blank and are never guessed, and every rating has a one-sentence reason.

## CRM mapping (company records)

Assessment and provenance fields have no standard CRM field, so they need custom fields. Standard names below were checked against HubSpot's default company properties and Salesforce's Account object. They were not tested in a live account.

| Column | HubSpot (Company) | Salesforce (Account) |
| --- | --- | --- |
| `company` | Company name | Name |
| `website` | Company domain name | Website |
| `headquarters_country` | Country/Region | BillingCountry |
| `segment` | Industry (only if it matches an allowed value), otherwise a custom property | Industry (picklist), otherwise a custom field |
| `employee_range` | custom text property. "Number of employees" is numeric, so do not paste a band into it | custom text field. `NumberOfEmployees` is a number, so do not paste a band into it |
| `fit_assessment`, `reason`, `assessed_on` | custom properties | custom fields |
| `*_source_url`, `*_source_date` | custom properties | custom fields |

## Checks in this repository

`python -m unittest discover -s tests -t .` re-derives every fit rating from the written criteria and checks that the README and `findings.md` agree with the CSV. This guards against the data and the write-up drifting apart. It does not make any company real.

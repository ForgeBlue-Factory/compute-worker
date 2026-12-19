# World Bank WDI — Candidate Dataset Intake

Status: CANDIDATE SOURCE — NOT APPROVED FOR PUBLIC WORKER DISPATCH
Date: 2026-12-20

## Proposed bounded slice

See `CANDIDATE-SLICE-0.1.0.md` for the proposed indicators, aggregate geography codes, and 2000–2020 analysis window. The slice is not approved and its coverage and licensing remain to be verified.

## Candidate source

World Bank World Development Indicators (WDI):
https://databank.worldbank.org/source/world-development-indicators

Potentially useful dimensions for a general exploratory analysis include population, GDP per capita, life expectancy, CO2 emissions, and unemployment. The exact indicators, country set, years, release, and source files have not been selected.

## Important licensing note

Do not assume every item exposed through the WDI catalog has identical licensing. Confirm the applicable license and attribution for each selected dataset/indicator and identify third-party exceptions. Preserve the exact license evidence and source attribution in the intake record.

## Classification gate

A public-source dataset is expected to be PUBLIC_DERIVED, not PUBLIC_SYNTHETIC. Public-worker dispatch eligibility for PUBLIC_DERIVED data has not been approved for this pilot. This example documents a candidate only; it does not authorize download, processing, or public-worker execution.

## Required intake evidence

See the private Dataset Intake and Licensing Profile. Public-facing evidence must include the exact dataset identity, version/retrieval date, selected indicators, license reference, source attribution, file digest, byte size, and transformation history. Do not commit the downloaded dataset itself unless a separate owner-approved repository/data licensing review authorizes it.

## No execution

No WDI dataset was downloaded, analyzed, or added to this repository as part of this document.


## Revised candidate scope 0.1.1

The owner selected WDI-DATA-001 option B (accept with modifications). See CANDIDATE-SLICE-0.1.1.md for the revised per-indicator source, license, attribution, coverage and privacy gates, plus missing-value preservation/no-imputation requirements. The earlier 0.1.0 remains historical. This remains a candidate only: no data artifact is approved, no data values were retrieved, and public-worker dispatch remains blocked. See docs/pilots/data-analysis/WDI-DATA-001-DECISION-0.1.0.md and memory/AUDITS/2026-12-20-wdi-revised-scope-cross-audit.md (CAR26).

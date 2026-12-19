# World Bank WDI — Candidate Dataset Intake

Status: CANDIDATE SOURCE — NOT APPROVED FOR PUBLIC WORKER DISPATCH
Date: 2026-12-20

## Current candidate scope

The owner selected WDI-DATA-001 option B: ACCEPT WITH MODIFICATIONS. The current proposed scope is CANDIDATE-SLICE-0.1.1.md. It retains five indicator codes, eight World Bank aggregate geography candidates, and 2000–2020 as a query bound, while requiring independent per-indicator source, license, attribution, coverage, privacy and approval gates.

CANDIDATE-SLICE-0.1.0.md is the superseded historical proposal. Use 0.1.1 for current candidate-scope review.

## Candidate source

World Bank World Development Indicators (WDI):
https://databank.worldbank.org/source/world-development-indicators

## Licensing and provenance

Do not assume every item exposed through the WDI catalog has identical licensing. The World Bank's CC BY 4.0 default applies to World Bank-produced open datasets, while third-party indicators may have additional or different terms. All five candidate indicators remain RIGHTS_REVIEW_REQUIRED until exact source-specific rights and attribution evidence is captured.

See the private review only through the private Control Plane repository. Public-facing evidence must not expose private repository paths or internal details.

## Classification and dispatch gate

The candidate remains PUBLIC_DERIVED, not PUBLIC_SYNTHETIC. WDI-ELIG-001 Option B is conditional and not effective. The current workload policy's default-deny behavior remains in force. The manifest must remain CANDIDATE_NOT_APPROVED and public_worker_dispatch_eligible=false until a separately approved policy amendment and dataset-specific approval are effective.

## Data quality constraints

Preserve missing values. No imputation, gap filling, interpolation, carry-forward or silent substitution. Preserve source values, units, footnotes and methodological breaks. Coverage must be measured from a pinned snapshot before any dataset approval.

## Current decision and audit

- Owner decision: docs/pilots/data-analysis/WDI-DATA-001-DECISION-0.1.0.md
- Revised candidate slice: CANDIDATE-SLICE-0.1.1.md
- Cross-review: memory/AUDITS/2026-12-20-wdi-revised-scope-cross-audit.md (CAR26)

## No execution

No WDI dataset values or bulk file were downloaded, no coverage analysis was run, and no artifact or digest was created. This candidate does not register an executable task or authorize data retrieval, processing, runtime, workflow, runner, dispatch, or infrastructure.

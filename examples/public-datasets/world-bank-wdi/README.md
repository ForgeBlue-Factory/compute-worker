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

Do not assume every item exposed through the WDI catalog has identical licensing. The current WDI metadata source map lists four candidate indicators as CC BY 4.0 and EN.ATM.CO2E.PC as CC BY-NC 4.0. This is compatible at the metadata level with the owner's personal non-commercial test scope if attribution and the CO2 non-commercial restriction are respected. Dataset/artifact approval remains pending until an exact snapshot, source bytes, attribution package and digest are captured. Public/third-party worker transfer remains unauthorized.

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


## Exact WDI metadata source mapping and personal-use scope (CAR28)

Official WDI DataBank metadata has now been mapped for all five candidate indicators. The metadata pages displayed a WDI update date of 2026-12-16. Four indicators list CC BY 4.0; `EN.ATM.CO2E.PC` lists CC BY-NC 4.0. The latter aligns with the owner's stated personal non-commercial internal test intent only while that use remains non-commercial and attribution is retained. No publication, sale, sublicensing or redistribution of CO2 data/derived artifacts is allowed under this scope. The intended execution boundary is the owner's controlled machines; public/third-party worker transfer remains unauthorized.

See `docs/pilots/data-analysis/WDI-INDICATOR-METADATA-SOURCE-MAP-0.1.0.md` and `docs/pilots/data-analysis/WDI-PERSONAL-TEST-USE-SCOPE-0.1.0.md`. Metadata reference periods encompass 2000-2020, but actual coverage/missingness across the candidate 5 × 8 × 21 cells has not been measured. ILO modeled unemployment contains imputed observations with high uncertainty; WPP life expectancy is interpolated from five-year periods. CAR28: PASS WITH OPEN GATES for document consistency only. No data values, bulk files, snapshot, coverage analysis, artifact/digest, execution or dispatch. Manifest remains blocked and dispatch_eligible=false.

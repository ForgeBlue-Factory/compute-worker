# WDI Metadata Source-Mapping Cross-Audit — CAR28

- ID: CWP-CAR28-2026-12-20-001
- Date: 2026-12-20
- Result: PASS WITH OPEN GATES
- Scope: Public-safe review of the metadata source map and personal non-commercial use notice.

## Reviewed artifacts
- `docs/pilots/data-analysis/WDI-INDICATOR-METADATA-SOURCE-MAP-0.1.0.md` (CWP-WDI-SM-0.1.0).
- `docs/pilots/data-analysis/WDI-PERSONAL-TEST-USE-SCOPE-0.1.0.md` (CWP-WDI-USE-0.1.0).
- Candidate slice 0.1.1 and WDI manifest.

## Checks
- All five candidate indicators have official WDI metadata source references.
- Four indicators are listed as CC BY 4.0; CO2 per capita is listed as CC BY-NC 4.0.
- Personal non-commercial test scope is stated without implying commercial or redistribution permission.
- CO2 attribution/non-commercial restrictions remain visible.
- Transfer to a public/third-party worker remains unauthorized.
- ILO modeled-imputation and WPP interpolation caveats are retained.
- No dataset approval or dispatch eligibility is implied.

## Open gates
- CAR28-001 HIGH: exact WDI snapshot/artifact digest absent.
- CAR28-002 HIGH: coverage/missingness for proposed geography/year cells not measured.
- CAR28-003 HIGH: external/public-worker transfer not authorized.
- CAR28-004 MEDIUM: attribution and retrieval-time license evidence must be retained.
- CAR28-005 MEDIUM: aggregate definitions and comparability need validation.
- CAR28-006 MEDIUM: source methodology caveats must remain attached to analysis.

## Disposition
PASS WITH OPEN GATES for document consistency only. No data values or bulk files retrieved; no coverage analysis, artifact, digest, execution or dispatch. Manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false. WDI-ELIG-001 remains conditional and ineffective; default-deny remains active. CPR Lease A/B remains independently OPEN.

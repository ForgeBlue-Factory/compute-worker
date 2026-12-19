# WDI Source-Rights Review Cross-Audit — CAR27

- ID: CWP-CAR27-2026-12-20-001
- Date: 2026-12-20
- Result: PASS WITH OPEN GATES
- Scope: Public-safe document review and published-source terms screening.

## Reviewed artifacts
- `docs/pilots/data-analysis/WDI-SOURCE-RIGHTS-REVIEW-0.1.0.md` (CWP-WDI-RR-0.1.0).
- Candidate slice `examples/public-datasets/world-bank-wdi/CANDIDATE-SLICE-0.1.1.md`.
- Candidate manifest `examples/public-datasets/world-bank-wdi/manifest.json`.

## Checks
- All five candidate indicators remain individually marked RIGHTS_REVIEW_REQUIRED.
- Public summary correctly states that World Bank default terms do not override third-party source restrictions.
- UN/WPP, Eurostat, ILO/ILOSTAT and WRI/Climate Watch exceptions are represented.
- No dataset, indicator, license, or dispatch eligibility is approved.
- No private repository path or confidential implementation detail is exposed in the public notice.

## Open findings
- CAR27-001 HIGH: exact WDI source mapping by indicator, geography and year is not pinned.
- CAR27-002 HIGH: complete upstream third-party rights chain remains unverified.
- CAR27-003 HIGH: Eurostat exceptions need exact source and geography mapping.
- CAR27-004 HIGH: Climate Watch underlying source licenses are not established.
- CAR27-005 MEDIUM: license versions, attribution and retrieval evidence are not bound to a snapshot.
- CAR27-006 MEDIUM: regional aggregates require independent source-composition review.

## Disposition and limitations
PASS WITH OPEN GATES for documentation consistency only. This is not independent legal review or legal clearance. No data values/API series/bulk files were retrieved, no coverage analysis or artifact digest exists, and no dataset is approved. Manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / public_worker_dispatch_eligible=false. WDI-ELIG-001 remains conditional and ineffective; default-deny remains active. CPR Lease A/B remains independently OPEN.

No policy activation, task registration, runtime, workflow, runner, credentials, dispatch, infrastructure, production, main change, or merge occurred.

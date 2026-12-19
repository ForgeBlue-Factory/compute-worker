# CAR30 — Personal Test Slice and Owner Scope Cross-Audit

- Audit ID: CWP-CAR30-2026-12-20-001
- Date: 2026-12-20
- Result: PASS WITH OPEN GATES
- Scope: public-safe notice consistency, owner-scope recording, indicator identity and governance boundary.
- Method: author cross-review; not independent assurance.

## 1. Confirmed owner decisions

- MNA scope is accepted with the official World Bank definition: Middle East, North Africa, Afghanistan & Pakistan (excluding high income).
- The personal test may use a broader selection of useful data types; this does not change the original WDI candidate or grant public-worker eligibility.

## 2. Supplemental series review

The notice identifies `EN.GHG.CO2.PC.CE.AR5` as a separate supplemental CO2 series, with unit t CO2e/capita, WDI source ID 2, 168/168 non-null aggregate/year observations, and series metadata license CC BY 4.0. The source chain is EDGAR/JRC/IEA (2024).

The notice correctly distinguishes this series from the legacy `EN.ATM.CO2E.PC` series. The legacy route remains unresolved and is not silently substituted.

## 3. Public/private boundary

The raw test artifact and detailed manifest remain in the private Control Plane repository. No raw dataset, private path, or private digest is copied into this public Worker repository. The public notice contains no private identifiers or credentials.

## 4. Governance invariants checked

- Public WDI manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false and was not changed by this stage.
- WDI-ELIG-001 Option B remains conditional and ineffective; default-deny remains active.
- DATASET_EDA_V1 remains proposed/unregistered.
- No policy activation, task registration, protocol/schema change, Worker runtime, workflow, runner, credentials, infrastructure, dispatch, production, main-branch change, or merge occurred.

## 5. Open gates

1. Independent source/methodology and legal review.
2. Deterministic local EDA profile and reproducibility criteria.
3. Local independent digest verification.
4. Legacy `EN.ATM.CO2E.PC` archive route remains unresolved.
5. Public-derived policy exception remains ineffective; public dispatch remains prohibited.
6. No Worker runtime or local EDA execution was performed.

## 6. Disposition

PASS WITH OPEN GATES for documentation consistency only. This is not independent legal, privacy, security, statistical, or runtime assurance and does not approve the dataset for public-worker execution.

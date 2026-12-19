# CAR29 — WDI Coverage and Missingness Cross-Audit

- ID: CWP-CAR29-2026-12-20-001
- Date: 2026-12-20
- Status: PASS WITH OPEN GATES
- Scope: cross-repository document and API-evidence consistency review
- Evidence: CWP-WDI-COV-0.1.0 / CWP-WDI-COV-0.1.0

## Findings

1. Four source-2 indicators each return 168/168 non-null aggregate/year observations across WLD, EAS, ECS, LCN, MNA, NAC, SAS and SSF for 2000–2020. Combined total: 672.
2. EN.ATM.CO2E.PC metadata identifies archived source 57. The tested Indicators API data request returns error 175 (indicator not found / may have been deleted or archived). Coverage is unknown, not zero.
3. Live World Bank metadata defines MNA as “Middle East, North Africa, Afghanistan & Pakistan (excluding high income)”. Existing short label “Middle East & North Africa” is incomplete and potentially misleading.
4. The coverage assessment correctly distinguishes non-null API observations from underlying country-level completeness, direct measurement, and methodological quality.
5. The public and private documents preserve the blocked state and do not imply dataset approval or dispatch eligibility.

## Open gates

- Owner confirmation of the intended MNA geography semantics.
- Locate and verify a valid official retrieval route for archived CO2 observations, or obtain a separate owner decision to replace/remove the indicator.
- Pin exact snapshot/retrieval metadata and preserve raw bytes before artifact-level approval.
- Review observation footnotes, methodological changes and aggregate computation details.
- Dataset-specific privacy/classification and approval gates remain open.
- WDI-ELIG-001 Option B remains conditional and ineffective; current workload policy/default-deny unchanged.

## Non-actions

No bulk download, local dataset file, statistical analysis, artifact/digest, policy activation, task registration, schema/protocol change, tests, runtime, workflow, runner, dispatch, credentials, infrastructure, production change, main-branch change or merge.

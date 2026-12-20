# Personal Test Data Slice — Public Notice 0.1.0

- Document ID: CWP-WDI-PTSN-0.1.0
- Date: 2026-12-20
- Status: DOCUMENTATION NOTICE — NO PUBLIC DATA ARTIFACT — NO DISPATCH

## Owner scope confirmation

The owner confirmed that the World Bank MNA aggregate is intended with its full official definition: “Middle East, North Africa, Afghanistan & Pakistan (excluding high income)”. The owner also confirmed that a broader mix of data types is acceptable for personal machine testing.

## Supplemental CO2 series

The current World Bank Indicators API returned 168/168 non-null observations for each of the eight selected aggregate geographies across 2000–2020 for the supplemental indicator:

- Code: `EN.GHG.CO2.PC.CE.AR5`
- Name: Carbon dioxide (CO2) emissions excluding LULUCF per capita
- Unit: t CO2e/capita
- WDI source: 2
- WDI source update reported by API: 2026-12-16
- Series metadata license: CC BY 4.0
- Underlying source chain: EDGAR Community GHG Database, Joint Research Centre (European Commission), and IEA (2024).

This series is not equivalent to the older `EN.ATM.CO2E.PC` series. The latter remains unresolved through the tested current Indicators API route and is not silently replaced or removed. The supplemental series is recorded as a separate test candidate.

## Test-only boundary

A private, owner-controlled personal test artifact was recorded separately. No raw dataset artifact is added to this public repository. This notice does not grant public-worker transfer or dispatch permission.

The original WDI manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / `public_worker_dispatch_eligible=false`. The conditional PUBLIC_DERIVED exception pathway is not effective. The effective workload-classification policy is unchanged.

No task type registration, protocol/schema change, Worker runtime, workflow, runner, credential, infrastructure, dispatch, production operation, main-branch change, or merge is authorized.

## Analytical limitations

The observations are aggregate/model-based series. The geographies overlap and are not independent samples. Annual life-expectancy estimates, modeled unemployment, and EDGAR CO2 estimates carry methodology limitations. Empty API observation-status fields do not establish direct measurement. These data are suitable for bounded EDA/reproducibility exercises, not causal inference or claims of statistical significance.

## Next stage

A deterministic local EDA rehearsal may be specified against the private fixed-digest artifact. Execution on a Worker or transfer to the public worker remains separately unauthorized.

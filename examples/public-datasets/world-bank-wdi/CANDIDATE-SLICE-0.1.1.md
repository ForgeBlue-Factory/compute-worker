# WDI Candidate Slice — Revised Scope 0.1.1

Document ID: CWP-WDI-SLICE-0.1.1
Supersedes: CWP-WDI-SLICE-0.1.0
Status: PROPOSED — NOT APPROVED FOR EXECUTION
Owner disposition: WDI-DATA-001 = ACCEPT WITH MODIFICATIONS
Date: 2026-12-20

## 1. Purpose and decision meaning

This revision records the owner's choice to retain the WDI candidate while modifying its intake and eligibility boundaries. It does not approve any dataset, indicator, license, artifact, or dispatch. The five indicators remain a candidate universe, not a pre-approved bundle.

The governing rule is per-indicator, per-source and per-artifact approval. A series that fails or lacks evidence is excluded from any later approved slice; its absence must not be silently imputed or substituted.

## 2. Source and metadata evidence

A read-only WDI DataBank metadata source map is now available at `docs/pilots/data-analysis/WDI-INDICATOR-METADATA-SOURCE-MAP-0.1.0.md`. It records the current source organization, reference period, periodicity, aggregation method and metadata license for each candidate indicator. Four indicators list CC BY 4.0; `EN.ATM.CO2E.PC` lists CC BY-NC 4.0. The owner clarified that the intended use is personal, non-commercial testing on owner-controlled machines only. Attribution remains required; CO2 data/derived artifacts must not be published, sold, sublicensed or redistributed. Transfer to public/third-party workers is not authorized. The owner-use boundary is recorded in `docs/pilots/data-analysis/WDI-PERSONAL-TEST-USE-SCOPE-0.1.0.md`.



Candidate source: World Bank World Development Indicators (WDI).

The World Bank's general dataset guidance describes CC BY 4.0 as the default for datasets produced by the World Bank, while warning that third-party datasets/indicators may have different terms. WDI presence alone is not proof that every source component is covered by the same license.

Metadata review identifies the following source provenance:

| Indicator | Code | Metadata source / organization | Intake treatment |
|---|---|---|---|
| Population, total | SP.POP.TOTL | UN Population Division / World Population Prospects; national statistical offices; Eurostat | Separate source-rights and attribution review required |
| GDP per capita, constant 2015 US$ | NY.GDP.PCAP.KD | Country official statistics, NSOs/central banks, OECD, World Bank staff estimates | Confirm exact WDI metadata license and source-component conditions |
| Life expectancy at birth | SP.DYN.LE00.IN | UN Population Division and national statistical / Eurostat sources | Separate source-rights and attribution review required |
| Unemployment, modeled ILO estimate | SL.UEM.TOTL.ZS | ILO Modelled Estimates database (ILOEST), ILO | Confirm ILO source terms, attribution and reuse/redistribution conditions |
| CO2 emissions per capita | EN.ATM.CO2E.PC | Climate Watch Historical GHG Emissions, World Resources Institute | Confirm WRI/Climate Watch license and attribution; metadata indicates 1990–2020 source period |

This is metadata provenance and a metadata-level license observation, not a blanket legal opinion. The WDI metadata lists four indicators as CC BY 4.0 and EN.ATM.CO2E.PC as CC BY-NC 4.0. Under the owner's stated personal non-commercial internal-test scope, these metadata licenses are compatible at the metadata level if attribution and the CO2 non-commercial restriction are respected. Dataset/artifact approval remains pending because no exact snapshot, source bytes, attribution package or artifact digest is pinned. Public/third-party worker transfer is not authorized.

## 3. Revised bounded candidate scope

### 3.1 Geography

Retain the proposed World Bank aggregate codes as candidates:

- WLD — World
- EAS — East Asia & Pacific
- ECS — Europe & Central Asia
- LCN — Latin America & Caribbean
- MNA — Middle East, North Africa, Afghanistan & Pakistan (excluding high income)
- NAC — North America
- SAS — South Asia
- SSF — Sub-Saharan Africa

The slice is aggregate-only at this stage; do not silently add country-level observations. Confirm each code's current API metadata and aggregate definition at the selected WDI snapshot. Treat aggregates as World Bank-defined series, not as mutually exclusive country partitions unless metadata supports that interpretation.

### 3.2 Period

Retain 2000–2020 inclusive as the candidate analysis window. This is a query bound, not a completeness assertion. The CO2 metadata source period is reported as 1990–2020; this makes the proposed window plausible for that series but does not prove complete coverage for every geography/year. Coverage must be measured from a pinned snapshot before approval.

### 3.3 Indicator inclusion

Keep the five codes as independent candidates. Each must independently pass:
1. exact metadata/source-note capture;
2. source-specific license and third-party rights review;
3. attribution and redistribution/processing review;
4. geography/year coverage verification;
5. privacy and classification review;
6. exact artifact/slice digest and owner approval.

Only passing series may enter a later approved artifact. No series inherits another series' license or approval. If no series passes, the executable slice is empty and remains blocked.

## 4. Data quality and transformation constraints

- Preserve raw missing values; no imputation, gap filling, interpolation, or silent carry-forward.
- Preserve source values and units; any conversion must be explicit, deterministic, versioned and recorded.
- Do not combine or average overlapping aggregates without a separately specified analytical rationale.
- Record indicator metadata, source organization, source update/retrieval timestamps, footnotes, and any methodological breaks.
- Distinguish zero from missing, not applicable, suppressed, and unavailable.
- Do not infer cross-series comparability from common annual frequency alone.
- Coverage and missingness are descriptive findings, not reasons to mutate the input.

## 5. Retrieval and reproducibility profile

The World Bank Indicators API v2 supports date ranges, JSON output, multiple indicator codes, paging and metadata access; API authentication is not generally required. These capabilities are retrieval options only, not permission to download or execute this candidate.

For a future approved retrieval:
- pin the exact API request parameters, source/database ID, retrieval time and response metadata;
- preserve raw response bytes separately from normalized analysis tables;
- record API endpoint/version, page/per_page and response update metadata;
- compute SHA-256 over the exact retained artifact bytes;
- keep source metadata and license evidence alongside the artifact manifest.

No API data request, bulk download or artifact creation was performed for this revision.

## 6. Licensing and classification gates

The WDI catalog's general CC BY 4.0 guidance cannot be treated as a blanket license for all underlying source material. For each indicator, record the exact license evidence and any third-party restrictions. Where rights are unclear, conflicting or unavailable, exclude the series and fail closed.

The resulting data remains PUBLIC_DERIVED. The conditional WDI-ELIG-001 Option B decision only supports drafting a narrow exception pathway; it does not activate that pathway. The current workload policy and default-deny behavior remain effective. No public-worker dispatch is allowed.

## 7. Owner decision record

WDI-DATA-001: ACCEPT WITH MODIFICATIONS.
Accepted modification: preserve the five indicator codes, eight aggregate geography candidates and 2000–2020 candidate period, but replace bundle-level assumptions with independent per-indicator source, rights, attribution, coverage and approval gates; add explicit no-imputation and provenance requirements.
Dataset approval: NOT GRANTED.
Dispatch eligibility: false.
License status: UNVERIFIED pending series-level evidence.

## 8. Required next evidence

1. Confirm exact WDI database snapshot/release and retrieval method.
2. Capture current indicator and geography metadata for the exact snapshot.
3. Obtain and review source-specific license/terms for each indicator and underlying provider.
4. Verify coverage and missingness across the proposed 5 × 8 × 21 candidate cells, without treating missingness as an error by itself.
5. Review aggregate definitions, methodological breaks, units and footnotes.
6. Complete privacy and deterministic classification review.
7. Only then propose a digest-pinned artifact and seek separate dataset approval.

## 9. Explicit non-actions

No WDI dataset was downloaded, no data values were queried, no coverage analysis was run, no artifact or digest was created, and no dataset was approved. No policy activation, task registration, schema/protocol change, tests, runtime, workflow, runner, dispatch, credentials, infrastructure, production change, main-branch change or merge is authorized by this document.


## 10. Coverage assessment addendum — 2026-12-20

Read-only World Bank Indicators API v2 coverage check is recorded in `docs/pilots/data-analysis/WDI-COVERAGE-AND-MISSINGNESS-ASSESSMENT-0.1.0.md` (CWP-WDI-COV-0.1.0).

Four source-2 indicators each returned 168/168 non-null annual observations for the eight aggregate codes and 2000–2020 window (672 rows total). `EN.ATM.CO2E.PC` is listed under archived source 57; the tested data endpoint returned API error 175 (indicator not found / may have been deleted or archived), so its coverage is unresolved. Do not silently drop or replace it.

The official API defines MNA as “Middle East, North Africa, Afghanistan & Pakistan (excluding high income)”. The code has not changed; owner confirmation of this geographic meaning remains open.

The four-series result does not prove country-level completeness or direct measurement. The full five-indicator candidate is not coverage-complete. Dataset approval and dispatch remain false. No bulk download, artifact, digest, local analysis, Worker execution or dispatch occurred.

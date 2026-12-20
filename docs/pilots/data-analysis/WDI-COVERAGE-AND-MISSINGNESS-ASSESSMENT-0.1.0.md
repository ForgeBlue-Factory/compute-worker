# WDI Coverage and Missingness Assessment — 0.1.0

- ID: CWP-WDI-COV-0.1.0
- Date: 2026-12-20
- Status: READ-ONLY API COVERAGE CHECK; CANDIDATE NOT APPROVED
- Source: World Bank Indicators API v2
- Database update reported by API: 2026-12-16
- Query window: 2000–2020 inclusive
- Geography codes: WLD, EAS, ECS, LCN, MNA, NAC, SAS, SSF

## 1. Scope and method

This assessment queried annual observations (not a bulk file download) from the World Bank Indicators API v2 for the eight selected aggregate codes and five candidate indicators. The four active WDI source-2 indicators were queried together and then individually for count reconciliation. The CO2 indicator was queried separately because its metadata identifies source 57 (WDI Database Archives), not current source 2.

The API supports date-range filtering, JSON output, multiple indicators and paging. Official API documentation:
- https://datahelpdesk.worldbank.org/knowledgebase/articles/898581-api-basic-call-structures
- https://datahelpdesk.worldbank.org/knowledgebase/articles/898599-indicator-api-queries
- https://datahelpdesk.worldbank.org/knowledgebase/articles/1886674-new-features-and-enhancements-in-the-v2-api

Exact source-2 query pattern:
`/v2/country/WLD;EAS;ECS;LCN;MNA;NAC;SAS;SSF/indicator/{indicator}?source=2&date=2000:2020&format=json&per_page=2000`

The API response reported `lastupdated=2026-12-16`. The query was read-only. No bulk download, local file, normalized dataset, artifact or digest was created.

## 2. Results

The expected cell count per indicator is 8 geographies × 21 years = 168 observations.

| Indicator | WDI source | API response rows | Non-null | Null | Coverage | Result |
|---|---:|---:|---:|---:|---:|---|
| SP.POP.TOTL | 2 | 168 | 168 | 0 | 100% | Available |
| NY.GDP.PCAP.KD | 2 | 168 | 168 | 0 | 100% | Available |
| SP.DYN.LE00.IN | 2 | 168 | 168 | 0 | 100% | Available |
| SL.UEM.TOTL.ZS | 2 | 168 | 168 | 0 | 100% | Available |
| EN.ATM.CO2E.PC | 57 (archive) | Not returned | Unknown | Unknown | Not measurable | API reports indicator not found / deleted or archived |

For each of the four source-2 indicators, all eight requested aggregate codes returned 21 distinct annual rows, covering 2000 through 2020, with no null values. The combined result contained 672 rows (4 × 8 × 21). The API response's observation-status field was empty for these rows.

The CO2 query returned API error id 175, key `Invalid format`, message: `The indicator was not found. It may have been deleted or archived.` The indicator metadata endpoint still identifies the code as source 57, WDI Database Archives, whose source record reports lastupdated 2025-10-29 and dataavailability Y. These facts do not prove the historical series is unavailable from every archive interface; they establish only that the tested current Indicators API endpoint did not return the requested observations.

## 3. Geography definition correction — MNA

The live World Bank country/region metadata endpoint defines MNA as:

`Middle East, North Africa, Afghanistan & Pakistan (excluding high income)`

It is not simply “Middle East & North Africa”. The current candidate manifest's short label is therefore inaccurate. The code itself has not been changed. Before dataset approval, the owner must confirm whether this broader World Bank aggregate is intended, or whether the desired geography should be represented by a different explicit set of countries/regions.

Official endpoint:
https://api.worldbank.org/v2/country/MNA?format=json

## 4. Interpretation and quality caveats

- A non-null aggregate observation establishes API availability for that aggregate/year, not the completeness of its underlying country-level components.
- Aggregate values may be modelled, weighted, interpolated or revised. Coverage is not a validation of methodological quality.
- SP.DYN.LE00.IN metadata notes interpolation from five-year WPP periods; annual observations must not be interpreted as independent annual direct measurements.
- SL.UEM.TOTL.ZS is a modeled ILO estimate; metadata warns that imputed observations have high uncertainty and should not be used for country comparisons or rankings. This assessment is about aggregate series availability, not whether values are imputed.
- NY.GDP.PCAP.KD has a mixed source chain (national statistics, OECD and World Bank staff estimates).
- Population aggregates are World Bank-defined sums; other aggregate methods differ by indicator. Do not combine or recompute them without a separate method.
- Empty `obs_status` fields do not establish that observations are non-estimated or directly measured.

## 5. Disposition

The proposed 5 × 8 × 21 slice is NOT fully available through the tested WDI API route:
- Four indicators are complete for the 168 requested aggregate/year cells each.
- CO2 per capita remains unresolved because the current API endpoint did not return the archived indicator.
- MNA's actual definition is broader than the shorthand label previously used and requires owner confirmation.

Do not silently remove CO2, substitute another series, or change MNA semantics. Keep the candidate manifest blocked until the owner decides the MNA scope and a valid source route or replacement decision is documented for CO2.

## 6. Explicit non-actions

No bulk dataset or file was downloaded. No local analysis, statistical analysis, transformation, imputation, artifact creation, digest calculation, Worker execution, dispatch, task registration, policy activation, workflow, runner, credential, infrastructure or production operation occurred. No main branch was changed and no PR was merged.

# WDI Source-Rights Review Notice 0.1.0

- ID: CWP-WDI-RR-0.1.0
- Status: PUBLIC-SAFE SUMMARY — NOT RIGHTS CLEARANCE
- Date: 2026-12-20

## Outcome

A public-source review of the published reuse policies relevant to the five candidate WDI indicators has been recorded. No indicator is cleared. All five remain `RIGHTS_REVIEW_REQUIRED`; the candidate dataset remains unapproved and ineligible for public-worker dispatch.

World Bank default dataset terms allow broad reuse of World Bank-produced open data with attribution, including commercial use, but explicitly preserve different terms and restrictions for third-party indicators and datasets. The upstream provider's terms and the exact WDI series/version must therefore be checked independently.

## Indicator-level status

| Indicator | Source lead(s) requiring verification | Main rights issue | Status |
|---|---|---|---|
| `SP.POP.TOTL` | UN DESA Population Division / WPP; national statistical offices and other contributors | WPP 2024 materials identify CC BY 3.0 IGO, but exact WDI source mapping and any additional contributors are not pinned. | RIGHTS_REVIEW_REQUIRED |
| `SP.DYN.LE00.IN` | UN DESA Population Division; national statistical offices; possible Eurostat contributions | Eurostat allows commercial reuse subject to exceptions, including some third-party and non-EU/EFTA/candidate-country data. | RIGHTS_REVIEW_REQUIRED |
| `SL.UEM.TOTL.ZS` | ILO modelled estimates / ILOSTAT | ILO's CC BY 4.0 policy applies to covered materials made available from 2023-05-03, with exceptions; exact vintage and source chain are not verified. | RIGHTS_REVIEW_REQUIRED |
| `NY.GDP.PCAP.KD` | National statistical offices, central banks, OECD and World Bank staff estimates may contribute | Mixed source chain prevents a single license conclusion without exact metadata and source mapping. | RIGHTS_REVIEW_REQUIRED |
| `EN.ATM.CO2E.PC` | Climate Watch / WRI and underlying source organizations | Climate Watch CC BY 4.0 does not automatically clear third-party datasets displayed or linked by the platform. | RIGHTS_REVIEW_REQUIRED |

## Required evidence before any approval

- Exact WDI snapshot, retrieval parameters, timestamp and artifact digest.
- Exact source/release/table identity and source-to-indicator mapping.
- Terms and license evidence for each upstream source, including third-party exceptions.
- Commercial reuse, adaptation, redistribution and attribution requirements.
- Geography/year-specific restrictions, especially for aggregate regions and non-EU observations.
- Documented review and explicit owner disposition bound to the exact artifact digest.

## Public references

- World Bank dataset terms: https://www.worldbank.org/ext/en/legal/terms-conditions/datasets
- World Bank licensing: https://datacatalog.worldbank.org/public-licenses
- UNdata conditions of use: https://data.un.org/Host.aspx?Content=UNdataUse
- UN WPP 2024: https://www.un.org/development/desa/pd/content/world-population-prospects-2024
- Eurostat reuse policy: https://ec.europa.eu/eurostat/help/copyright-notice
- ILO rights and permissions: https://www.ilo.org/rights-and-permissions
- ILOSTAT citation guidance: https://ilostat.ilo.org/about/dissemination-and-analysis/
- WRI permissions: https://www.wri.org/research/permissions-licensing
- Climate Watch data explorer: https://www.climatewatchdata.org/data-explorer

## Boundary

This is a documentation-level public-source review, not legal advice or legal clearance. No dataset values, API series, bulk files, or source data were downloaded; no coverage analysis or artifact digest exists. No dataset or indicator is approved. The manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / public_worker_dispatch_eligible=false. WDI-ELIG-001 remains conditional and ineffective; default-deny remains active. No task registration, policy activation, runtime, workflow, runner, dispatch, credentials, infrastructure, production, main change, or merge.

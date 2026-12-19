# WDI Indicator Metadata Source Map — 0.1.0

- ID: CWP-WDI-SM-0.1.0
- Date: 2026-12-20
- Status: METADATA REVIEW COMPLETE; DATASET NOT APPROVED

## Intended use

The owner has clarified that the proposed test is personal, non-commercial and internal to the owner's own machines. Outputs are not intended for publication, resale, client work or business decisions.

This narrows the relevant use case but does not authorize transfer to an externally operated/public worker. The intended execution boundary is owner-controlled machines. No dataset retrieval, execution or dispatch is authorized by this notice.

## Metadata source map

The official World Bank WDI DataBank metadata pages currently show:

| Indicator | Source organization(s) | Reference period | Periodicity | Aggregation | Metadata license |
|---|---|---:|---|---|---|
| `SP.POP.TOTL` | UN Population Division/WPP; national statistical offices; Eurostat; UN Statistics Division | 1960–2025 | Annual | Sum | CC BY 4.0 |
| `SP.DYN.LE00.IN` | UN Population Division/WPP; national statistical offices; Eurostat | 1960–2024 | Annual | Weighted average | CC BY 4.0 |
| `SL.UEM.TOTL.ZS` | ILO Modelled Estimates database (ILOEST), ILO/ILOSTAT | 1991–2025 | Annual | Weighted average | CC BY 4.0 |
| `NY.GDP.PCAP.KD` | National statistical offices/central banks; OECD; World Bank staff estimates | 1960–2025 | Annual | Weighted average | CC BY 4.0 |
| `EN.ATM.CO2E.PC` | Climate Watch Historical GHG Emissions (1990–2020), 2023, WRI | 1990–2020 | Annual | Weighted average | CC BY-NC 4.0 |

The WDI DataBank pages displayed a database update date of 2026-12-16 during this review. These are metadata reference periods, not verified coverage counts for every geography/year cell.

## Important methodology notes

- Population is a midyear de facto estimate; aggregate method is Sum.
- Life expectancy annual values from WPP are interpolated from five-year period data.
- The modeled ILO unemployment series includes imputed observations; WDI metadata warns that imputed observations have high uncertainty and should not be used for country comparisons or rankings.
- GDP per capita uses a mixed source chain (national statistics, OECD and World Bank staff estimates).
- CO2 per capita is sourced from Climate Watch/WRI, uses a weighted-average aggregation method, and excludes land-use emissions.

## Personal-use and license note

The four indicators whose WDI metadata lists CC BY 4.0 are compatible at the metadata level with the stated non-commercial test purpose, subject to attribution and applicable source conditions. The CO2 indicator is listed as CC BY-NC 4.0; this is consistent with personal non-commercial testing if attribution is retained and the use remains non-commercial. Do not publish, sell, sublicense or redistribute CO2 data or derived CO2 artifacts under this scope.

Any commercial, client, public, shared-worker or redistribution use requires a new review. This metadata review is not a legal opinion and does not establish that every underlying source component or later snapshot has identical terms.

## Official metadata pages

- Population: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SP.POP.TOTL
- Life expectancy: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SP.DYN.LE00.IN
- Modeled unemployment: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SL.UEM.TOTL.ZS
- GDP per capita: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/NY.GDP.PCAP.KD
- CO2 per capita: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/EN.ATM.CO2E.PC

## Disposition

Metadata source mapping is complete for all five candidates. Actual coverage/missingness has not been measured; no data values or bulk files were retrieved; no artifact/digest exists. The manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false. No public-worker transfer, task registration, policy activation, runtime, workflow, runner, dispatch, credentials, infrastructure, production, main change or merge is authorized.

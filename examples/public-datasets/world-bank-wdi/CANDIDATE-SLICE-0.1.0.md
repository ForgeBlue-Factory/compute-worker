# WDI Candidate Slice — Public Worker Pilot 0.1.0

Document ID: CWP-WDI-SLICE-0.1.0
Status: PROPOSED — NOT APPROVED FOR EXECUTION
Date: 2026-12-20

## Purpose

Record a bounded, reproducible candidate dataset scope for the GENERAL / PUBLIC / STANDARD Data Analysis Pilot. This is a public-facing data-contract note, not a dataset approval or dispatch authorization.

## Candidate source

World Bank World Development Indicators:
https://datatopics.worldbank.org/world-development-indicators/

World Bank public license guidance describes CC BY 4.0 as the default for World Bank-produced open datasets, but explicitly notes that some datasets use other licenses and third-party indicators may have different terms. Every selected indicator therefore requires metadata-level rights review and attribution.

## Proposed slice

Geographies (World Bank aggregate codes):
- WLD — World
- EAS — East Asia & Pacific
- ECS — Europe & Central Asia
- LCN — Latin America & Caribbean
- MNA — Middle East & North Africa
- NAC — North America
- SAS — South Asia
- SSF — Sub-Saharan Africa

Years: 2000–2020 inclusive. This is a proposed common analysis window, not a claim that every indicator has complete coverage.

Indicators:
| Dimension | Code | Unit |
|---|---|---|
| Population | SP.POP.TOTL | persons |
| GDP per capita | NY.GDP.PCAP.KD | constant 2015 US$ per person |
| Life expectancy at birth, total | SP.DYN.LE00.IN | years |
| Unemployment, total (modeled ILO estimate) | SL.UEM.TOTL.ZS | percent of total labor force |
| CO2 emissions per capita | EN.ATM.CO2E.PC | metric tons per person |

## Third-party source review

The selected WDI series metadata identifies external source providers for at least some measures. In particular:
- life expectancy metadata references UN Population Division and national statistical sources;
- unemployment metadata references the ILO modeled estimates database;
- CO2 per-capita metadata references Climate Watch / World Resources Institute.

Do not assume the WDI catalog's default CC BY 4.0 description overrides source-specific terms. Exact metadata, third-party rights, attribution, and redistribution permissions must be recorded before approval.

## Classification and dispatch gate

This source-derived dataset is expected to be PUBLIC_DERIVED, not PUBLIC_SYNTHETIC. Public-worker dispatch eligibility for PUBLIC_DERIVED has not been approved for this Pilot. Do not relabel the dataset or dispatch it until an explicit project-level policy decision and dataset-specific approval exist.

## Required pre-execution evidence

Exact source release/retrieval time; metadata and source notes per indicator; geography/year coverage; license and attribution evidence; privacy review; actual missingness/coverage profile; immutable artifact digest and size; accountable approval and policy version.

## No execution

No dataset has been downloaded, analyzed, or added to this repository. This document does not register an executable task or authorize runtime, workflow, runner, dispatch, or infrastructure.

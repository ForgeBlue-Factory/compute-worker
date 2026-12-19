# DATA_ANALYSIS_RESULT_V1 Result Profile 0.1.0

Document ID: CWP-DARV1-0.1.0
Status: PROPOSED — NOT FROZEN
Date: 2026-12-20

## Purpose

Define the semantic output profile for DATASET_EDA_V1. The shared canonical Result Manifest remains authoritative; this document does not replace or modify its schema.

## Required artifacts

| Artifact | Required content |
|---|---|
| analysis_report.md | Scope, source attribution, dataset digest, findings, methods, limitations, and chart references |
| summary.json | Dimensions, finite numeric summaries, categorical summaries, group/time coverage |
| data_profile.json | Column types, units if known, missingness, cardinality, ranges, parse failures, candidate keys |
| quality_report.json | Missing, duplicate, invalid, inconsistent, anomaly counts and documented methods |
| provenance.json | Input digest, source/license references, intake ID, profile/tool versions, transformations, exclusions, deterministic settings |
| result-manifest.json | Canonical task/attempt binding and artifact path/size/media-type/digest entries |
| charts/ | Bounded PNG charts; SVG only after a separate sanitization decision |

## Semantic rules

- NaN and Infinity are forbidden in JSON; use null when a statistic is undefined.
- Distinguish source-provided metadata from inferred metadata.
- Report denominators, coverage, missingness, and sample counts.
- Correlation must not be described as causation.
- Anomaly flags are review signals, not confirmed errors.
- No silent imputation, row deletion, normalization, or transformation.
- No raw personal/free-text records in reports or charts.
- Worker provenance is self-reported and untrusted until independently corroborated.

## Safety and validation

Use relative paths only; reject traversal, absolute paths, symlinks, device files, executable artifacts, and undeclared outputs. Enforce artifact count/size ceilings independently. The controller recomputes every digest and validates all identifiers, schema constraints, input binding, and policy conditions.

## Reproducibility

Pin the analysis profile, tool/library versions, locale, timezone, sort order, rounding, and random seeds if any. Require semantic reproducibility; byte-identical chart rendering is not assumed unless separately tested.

## Status

No result has been produced under this profile. No code, runtime, or execution authority is provided by this document.

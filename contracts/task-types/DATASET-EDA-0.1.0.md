# DATASET_EDA_V1 Task Type 0.1.0

Document ID: CWP-DTV1-0.1.0
Status: PROPOSED — NOT REGISTERED — NOT FROZEN
Date: 2026-12-20

## Purpose

Define a bounded standard exploratory-data-analysis task for one fixed dataset artifact. This is a task-type proposal only; it is not an executable registry entry or authorization.

## Inputs

1. Exactly one primary data artifact, supplied by the controller as a fixed file.
2. Dataset-intake metadata: source identity, release, license reference, classification decision, digest, byte size, media type, and data dictionary when available.
3. Versioned analysis profile specifying permitted columns, methods, missing-value handling (default: no imputation), chart limits, and output bounds.

No URL, credential, remote reference, shell command, executable notebook, or arbitrary plugin is accepted as task input.

## Preconditions

- Controller must verify source/license/privacy review and bind approval to the exact input digest. PUBLIC_DERIVED is not approved for public-worker dispatch in this pilot unless an explicit, attributable project-level eligibility decision is recorded. The task type does not itself grant eligibility.
- Task envelope and attempt-scoped grant are independently authenticated and verified by the controller/worker boundary as eventually specified by the canonical protocol.
- Input and profile are within approved resource ceilings.
- Worker runtime has no network egress.

## Allowed operations

- Structural and type profiling.
- Missingness, duplicate, parse-error, and range checks.
- Descriptive statistics.
- Distribution summaries.
- Pairwise correlation with method and sample-size disclosure.
- Time trend and group summaries where coverage is sufficient.
- Conservative anomaly flags labeled as review signals.
- Bounded chart and report generation.

## Prohibited operations

Causal claims, unapproved statistical inference, forecasting, imputation/deletion without explicit profile instructions, external fetches, arbitrary code execution, data export beyond declared artifacts, network access, and side effects.

## Resource proposal

Planning-only ceilings: 1 vCPU equivalent, 1 GiB memory, 120 seconds wall time, 25 MiB input, 20 MiB output, 20 artifacts, 5 MiB per artifact. These are not frozen or enforceable until a runtime profile is separately approved and independently tested.

## Failure behavior

Fail closed on unsupported input/profile, license or classification uncertainty, digest mismatch, malformed data, exceeded limits, unsafe paths, or output-contract violation. The controller decides ACCEPTED, QUARANTINED, or REJECTED; worker output cannot set its own authoritative disposition.

## Compatibility

This task type supplements the existing Task Envelope, Execution Grant, Result Manifest, and protocol contracts. It does not alter canonical schemas, claim semantics, grant cryptography, lease behavior, or result wire fields.

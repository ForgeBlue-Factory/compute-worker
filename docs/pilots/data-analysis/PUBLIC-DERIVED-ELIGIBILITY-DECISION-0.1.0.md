# Public-Derived Dataset Eligibility — Owner Decision Notice 0.1.0

Decision ID: CWP-WDI-ELIG-001-ODR-0.1.0
Decision date: 2026-12-20
Disposition: OPTION B SELECTED — CONDITIONAL
Status: GOVERNANCE DIRECTION ONLY — NOT DISPATCH-ELIGIBLE

## Decision

The project owner selected a narrowly scoped exception pathway for a reviewed PUBLIC_DERIVED dataset, bound to its exact immutable digest and an explicitly approved task.

This is not blanket eligibility for PUBLIC_DERIVED data and does not approve the current WDI candidate for execution.

## Mandatory conditions for any future exception

- exact source, release, dataset slice, retrieval time, digest, and byte size;
- per-indicator license and third-party rights review, including attribution;
- privacy, re-identification, and sensitive-data review;
- deterministic classification and attributable human approval;
- approval bound to exact digest, task type, policy version, worker audience, and expiry;
- no-egress, credential-free, isolated execution with approved resource limits;
- output scanning, independent validation, and quarantine controls;
- revocation and re-review after digest or material metadata changes;
- reviewed policy text and approval evidence before dispatch eligibility can change.

## Current effective state

The existing default-deny policy remains in effect until a separately reviewed policy amendment is made effective.

The WDI candidate remains:
- classification: PUBLIC_DERIVED;
- status: CANDIDATE_NOT_APPROVED;
- public_worker_dispatch_eligible: false.

No task is registered or authorized by this notice.

## Non-effects

No data download, analysis, runtime, dispatch, workflow, runner, credential, infrastructure, schema, protocol, or production change is authorized. This notice does not approve the proposed WDI slice or its licensing.

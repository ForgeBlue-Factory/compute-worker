# Local EDA Rehearsal Profile — Public Notice 0.1.0

- Document ID: CWP-LERP-0.1.0
- Status: DESIGN NOTICE — NOT EXECUTED
- Scope: local, owner-controlled analytical rehearsal only

## Purpose

This notice records the proposed baseline for a deterministic local exploratory-data-analysis rehearsal. It is not a Worker implementation, registered task type, runtime profile, grant, or dispatch authorization.

## Data boundary

The private test artifact contains 840 aggregate observations for five separately identified indicator series, eight World Bank aggregate geographies, and 2000–2020. The raw artifact and its digest-bound private manifest remain in the private Control Plane repository and are not copied into this public Worker repository.

The supplemental CO2 indicator `EN.GHG.CO2.PC.CE.AR5` is distinct from the unresolved legacy `EN.ATM.CO2E.PC`; it is not a silent replacement. MNA uses the official World Bank definition “Middle East, North Africa, Afghanistan & Pakistan (excluding high income)”.

## Proposed local baseline

- Python standard library only; no dependency installation.
- Fixed input bytes verified by SHA-256 before parsing.
- Strict CSV schema, row-count, domain, finite-number, and composite-key checks.
- Deterministic descriptive summaries and quality profile.
- No imputation, interpolation, normalization, filtering, or causal/statistical-significance claims.
- Charts excluded from baseline 0.1.0 to avoid unreviewed dependencies and rendering/sanitization surface.
- Two clean runs must produce byte-identical deterministic artifacts.
- A separate verifier recomputes output hashes and checks paths, sizes, and schemas.
- Proposed resource targets: 1 GiB address-space ceiling where enforceable, 120 seconds CPU time, 120 seconds wall time, 20 MiB total output, 20 artifacts maximum, 5 MiB per artifact.
- Network access, credentials, subprocesses, and arbitrary code supplied in task input are prohibited.

Resource controls must be distinguished as enforced, measured-only, unsupported, or not tested. Local rehearsal evidence cannot establish public Worker sandbox enforcement.

## Governance

All local acceptance criteria remain OPEN / NOT RUN. The proposed DATASET_EDA_V1 task type remains unregistered. The effective workload policy remains unchanged; PUBLIC_DERIVED eligibility is not activated. No public dataset artifact, private input bytes, credentials, or execution authority is added here.

No Worker runtime, workflow, runner, dispatch, policy activation, schema/protocol freeze, infrastructure, production change, main-branch change, or merge is authorized.


## GitHub-first operating-model amendment — CAR34

The earlier local rehearsal description is retained as historical design context only. GitHub-first repository development and laptop-minimal operation are now the preferred project direction. The private local harness is not part of this public repository and is not an activated Worker implementation.

Any future public project checks must use only intentionally public/cleared source and synthetic fixtures, be bounded to development/testing of this repository, and comply with current GitHub terms and public-runner usage limits. A public repository is not an unlimited/general-purpose compute service. No workflow or Worker execution is active or authorized.

Private or personal pilot data is not included here and must not be transferred to a public/third-party executor without a separate exact-input rights and owner approval decision. See docs/architecture/GITHUB-FIRST-WORKER-EXECUTION-MODEL-0.1.0.md (CWP-GFWEM-0.1.0).

# Public Worker Work Log

## 2026-12-19

- Confirmed public repository ForgeBlue-Factory/compute-worker; created minimal README bootstrap commit on main under explicit approval and working branch docs/public-worker-foundation.
- Added public-safe architecture boundary, security baseline, task/result requirements, synthetic-example guidance, and repository-local memory.
- Completed initial public contract compatibility audit; findings remain OPEN.
- Added proposed PDR-001; W-005 remains PROPOSED. Added draft Task, Execution Grant, and Result JSON Schemas plus synthetic contract vectors.
- Parsed JSON syntax successfully in the prior stage; no JSON Schema validator or runtime test was run.
- Performed adversarial second-pass author review and recorded nine OPEN findings in memory/AUDITS/2026-12-19-adversarial-contract-review.md (CWP-AR2-2026-12-19-001). This is not independent third-party assurance.
- Findings cover URI reference resolution, JWS transport/payload ambiguity, PDR/schema field drift, resource limits, timestamps, digest preimages, task/input identity, result/artifact invariants, and non-executable vectors.
- Added `contracts/protocol/PROTOCOL-CANONICAL-SPECIFICATION-0.1.0.md` (CWP-CPS-0.1.0), PROPOSED — NOT FROZEN. It defines the public shared field dictionary, claims/JWS separation, digest preimages, local schema references, UTC/time semantics, resource model, task registry, lease/result/artifact requirements, layered machine-readable vectors, and compatibility boundaries.
- JOSE profile, numeric limits, TTL/skew, schema namespace, state machine, and artifact specifics remain open. No schema, vector, or PDR was changed; no runtime or validator test was run.
- No worker runtime, workflow, runner, dispatch, secret, Vault, relay, or infrastructure was created.

- Completed cross-audit of public/private canonical protocol proposals and current public draft contracts; report: `memory/AUDITS/2026-12-19-canonical-protocol-cross-audit.md` (CWP-CAR3-2026-12-19-001).
- Recorded six additional OPEN findings (4 HIGH, 2 MEDIUM): shared-contract parity, expiry/result-delivery timing, digest JSON shape, resource unit/name migration and destination set semantics, result-status/artifact parity, and proposal-to-current-schema mismatch.
- Cross-checked RFC 7515, JSON Schema 2020-12 format vocabulary, and RFC 3339. No schema validator or runtime tests were run.
- No PDR, schema, vector, worker, workflow, or infrastructure changes. Prior nine second-pass findings remain OPEN.

- Added proposed public Canonical Worker Protocol Resolution 0.1.1 at contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.1.md (CWP-CPR-0.1.1), including parity matrix, illustrative wire JSON, digest objects, resource migration/set semantics, time deadlines, worker-visible lease/result tables, artifact preflight, and coordinated migration.
- Added CWP-CAR4-2026-12-19-001 author audit. Four findings remain OPEN (2 HIGH, 2 MEDIUM); proposal does not close CAR3/AR2 findings.
- Updated public-safe repository memory, handoff, audit register, and Draft PR description. Existing PDR/schema/vector files unchanged; no executable validation or runtime test performed.

- Added proposed public Canonical Protocol Resolution 0.1.2 (CWP-CPR-0.1.2), resolving CAR4 at proposal level with mandatory signed deadlines; SHA-256/lowercase-hex digest profile and deterministic input ordering; explicit resource applicability and canonical TCP endpoint tuples; Result status truth table and separate controller disposition.
- Added CWP-CAR5-2026-12-19-001 public-safe author adversarial review. CAR4 is resolved at proposal level only; five new validation/design findings remain OPEN. No schema/PDR/vector changes or executable tests.


- Added proposed public Canonical Protocol Resolution 0.1.3 (CWP-CPR-0.1.3): fixed whole-second UTC lexical timestamps; bound Grant interpretation to immutable registry snapshot and entry digests; selected NETWORK_NONE_V1 as the initial fail-closed profile; separated PROCESS_V1 and NON_PROCESS_V1 outcome contracts; and specified authenticated attempt-bound Lease terminalization.
- Added CWP-CAR6-2026-12-19-001 public-safe author adversarial review. One HIGH and four MEDIUM findings remain OPEN: trusted-clock uncertainty, registry package framing, revocation freshness, atomic idempotent Lease transition/quarantine, and closed outcome-adapter contract.
- CAR5-002 is conservatively addressed for the initial no-egress profile; CAR5-001 remains partially open; CAR5-004 remains subject to owner acceptance. No PDR/schema/vector changes or executable validation. No runtime, workflow, runner, dispatch, key, secret, Vault, relay, infrastructure, production, or merge operation.


- Added proposed public Canonical Protocol Resolution 0.1.4 (CWP-CPR-0.1.4): JCS canonical registry packaging and digest preimages; controller-authoritative online activation/revocation; durable idempotent Lease submission and quarantine/outbox recovery; closed declarative outcome adapter.
- Added CWP-CAR7-2026-12-19-001 public-safe author adversarial review. Four CAR6 design gaps are addressed at proposal level. Two gates remain OPEN: HIGH trusted-controller-clock assurance and MEDIUM owner selection of Lease terminalization Option A or B.
- No JCS vectors, clock tests, state-machine/DB/object-store tests, adapter tests, schema/PDR/vector changes, or independent review. No runtime/workflow/runner/dispatch/credential/key/Vault/relay/infra/production/settings/merge work.


## Controller time assurance profile 0.1.0 — 2026-12-19

- Added `contracts/protocol/CONTROLLER-TIME-ASSURANCE-PROFILE-0.1.0.md` (CWP-TAP-0.1.0), PROPOSED — NOT FROZEN. It decomposes the trusted-controller-clock gate into source independence, authenticated synchronization, uncertainty budgeting, UTC/monotonic correlation, conservative deadline intervals, discontinuity handling, monitoring, recovery, and deployment evidence requirements.
- Added `memory/AUDITS/2026-12-19-controller-time-assurance-profile-review.md` (CWP-CAR8-2026-12-19-001), an author adversarial review. Five findings remain OPEN: source independence/selection (HIGH), measured uncertainty budget (HIGH), executable UTC/monotonic recovery (MEDIUM), coordinated adoption of interval deadline semantics (MEDIUM), and time degradation during ACTIVE attempts (MEDIUM).
- This is requirements decomposition only. No time source, NTS client, clock, monitoring, infrastructure, or runtime was configured or tested. No numeric uncertainty, source count, polling interval, holdover duration, or provider was selected.
- CPR 0.1.4, PDR, schemas, and vectors remain unchanged. Trusted-time deployment gate remains OPEN; NO-GO for protocol freeze and time-sensitive execution. Lease terminalization Option A/B remains a separate explicit owner decision.


## 2026-12-19 — Controller time assurance cross-audit

Created `memory/AUDITS/2026-12-19-controller-time-assurance-cross-audit.md` (CWP-CAR9-2026-12-19-001). Compared private/public time profiles; 148 lines each and zero substantive text differences after identifier/scope normalization. Public text scan returned no private/confidential/internal markers. Added CAR9-002 (MEDIUM: ingress-vs-transaction receipt instant), CAR9-003 (HIGH: time-unsafe submission vs Lease terminalization), and CAR9-004 (MEDIUM: ACTIVE attempt degradation behavior), all OPEN. CAR9-001 parity check PASS. No implementation, runtime, clock, NTS client, or tests.


## 2026-12-19 — Result receipt boundary proposal

Created the proposed Result Receipt Boundary Specification 0.1.0 and CAR10 cross-audit in this repository's working branch. It keeps both receipt-boundary models unselected, does not choose TIME_UNSAFE Lease semantics or ACTIVE-attempt behavior, and preserves CPR Lease Option A/B as an owner gate. No schemas, vectors, runtime, workflow, credentials, infrastructure, or main changes.


## 2026-12-19 — Receipt boundary owner decision brief

Created CWP-ODR-0.1.0 and CWP-CAR11-2026-12-19-001 on the public working branch. Six decisions remain OPEN; recommendations are advisory only. Lease A/B remains separate. No protocol, schema, vector, worker/runtime, workflow, credential, infrastructure, production, settings, or main change.


## ODR-001 owner decision — 2026-12-19

- Owner selected Model A: durable authenticated-ingress receipt ledger, conditionally.
- Append-before-ack durability, authenticated-byte binding, unique receipt identity, failover, crash recovery, and idempotent Lease/outbox reconciliation remain proof gates; no ledger or runtime is implemented.
- ODR-002..006 remain OPEN. CPR Lease terminalization A/B remains separate and undecided.
- No PDR/CPR/TAP/schema/vector/runtime/workflow/credential/infrastructure/production/main changes; no merge or implementation authorization.

- ODR-002 TIME_UNSAFE decision analysis added in `contracts/protocol/ODR-002-TIME-UNSAFE-SUBMISSION-DECISION-ANALYSIS-0.1.0.md`; cross-audit FBC-CAR13 recorded. Three alternatives, invariants, recovery matrix, replay reservation distinction, worker-visible response categories, and test scenarios documented. Owner choice intentionally remains OPEN; no normative or executable changes and no tests run.


## ODR-002 owner decision — 2026-12-19 (decision supersedes prior OPEN handoff)

Owner explicitly selected Alternative A conditionally: durably preserve authenticated TIME_UNSAFE ingress evidence, quarantine the submitted bytes, and defer deadline classification/final disposition until time recovery. Reconciliation must use the original durable receipt and original clock-health evidence, never recovery time. No Lease terminalization occurs at unsafe-time ingress; replay reservation remains distinct from Lease consumption. CPR Lease terminalization Option A/B remains independently OPEN and unselected. Recorded in CWP-ODR-0.1.0, CWP-ODR2-DA-0.1.0, and CWP-CAR14-2026-12-19-001. Durability, idempotency, crash recovery, revocation/deadline precedence, retention, and worker-visible response semantics remain proof/specification gates. No implementation/tests or runtime authorization.


## ODR-002 Requirements & Acceptance Criteria — 2026-12-19

Created `contracts/protocol/ODR-002-REQUIREMENTS-AND-ACCEPTANCE-CRITERIA-0.1.0.md` and CAR15 cross-audit. The proposal defines 20 functional requirements, 11 non-functional/security requirements, 22 acceptance criteria, and 20 proposed test scenarios. Private/public documents each contain 243 lines; normalized text parity verified. No tests were run. No normative protocol/schema/vector or executable changes; ODR-002 remains conditional and CPR Lease A/B remains open.


## 2026-12-19 — Durable Receipt Ledger Design 0.1.0 / CAR16

Created `contracts/protocol/DURABLE-RECEIPT-LEDGER-DESIGN-0.1.0.md` and `memory/AUDITS/2026-12-19-durable-receipt-ledger-design-cross-audit.md` on the private working branch. The proposal covers receipt durability/ACK semantics, exact-byte binding, idempotency, topology alternatives, failover/fencing, cross-store recovery, failure matrix, security, operations, backup, retention, and open design decisions. CAR16 result PASS WITH OPEN GATES; author documentation review only. No topology or numeric durability guarantee selected. No tests, fault injection, runtime, workflow, credentials, infrastructure, production, main changes, or merge.


## 2026-12-19 — Durable Receipt Ledger Decision Record 0.1.0 / CAR17

Created `contracts/protocol/DURABLE-RECEIPT-LEDGER-DECISION-RECORD-0.1.0.md` and `memory/AUDITS/2026-12-19-durable-receipt-ledger-decision-record-cross-audit.md` on the private working branch. The 376-line record decomposes all 12 DRL decisions into candidates, criteria, risks, evidence, dependencies, and owner disposition rules. CAR17 PASS WITH OPEN GATES; author cross-review only. All decisions remain OPEN and no technology or policy selected. No tests, runtime, workflow, credentials, infrastructure, production, main changes, or merge.


## Failure Model & Durability Requirements 0.1.0 / CAR18 — 2026-12-19

- Added `contracts/protocol/FAILURE-MODEL-AND-DURABILITY-REQUIREMENTS-0.1.0.md` (CWP-FMD-0.1.0), a 216-line architecture-neutral proposal covering data classes R1–R7, failure domains F1–F8 (process, host, disk/device, network partition, Availability Zone, regional disaster, operator/configuration, logical/application), ACK/durability boundaries, owner-selected RPO/RTO, recovery/idempotency, degraded modes, backup/restore, security/privacy, and an evidence package.
- Added `memory/AUDITS/2026-12-19-failure-model-durability-cross-audit.md` (CWP-CAR18-2026-12-19-001). CAR18: PASS WITH OPEN GATES; documentation-level author cross-audit only, not independent assurance or proof of failure tolerance.
- Public/private documents are 216 lines each; normalized text parity verified. No failure tolerance, numeric RPO/RTO/SLO, ACK contract, storage/replication topology, quorum, backup policy, or provider selected. All owner parameters remain OPEN.
- ODR-001 Model A and ODR-002 Alternative A remain OWNER-SELECTED — CONDITIONAL; DRL-DEC-001..012 remain OPEN; CPR Lease terminalization A/B remains independently OPEN. No tests, fault injection, restore rehearsal, runtime, workflow, credentials, infrastructure, production, main changes, or merge.


## Durability Acceptance Matrix 0.1.0 / CAR19 — 2026-12-19

- Added `contracts/protocol/DURABILITY-ACCEPTANCE-MATRIX-0.1.0.md` (CWP-DAM-0.1.0), a 220-line proposal with a 7×8 matrix: 7 data classes × 8 failure domains = 56 owner acceptance cells, all OPEN. Includes 26 proposed acceptance criteria, per-failure-domain evidence plan, traceability, evidence-record template, and separate owner/architecture/test/evidence/protocol/implementation gates.
- Added `memory/AUDITS/2026-12-19-durability-acceptance-matrix-cross-audit.md` (CWP-CAR19-2026-12-19-001): PASS WITH OPEN GATES. Author documentation cross-audit only; not independent assurance or proof of durability.
- Public/private matrices are 220 lines each and normalized substantive text parity is verified; audits are 45 lines each and parity is verified. Public document text scan and repository-wide secret scan are distinct; this stage performed document-level review only.
- No owner disposition was selected for any cell. No RPO/RTO, loss allowance, ACK contract, degraded-mode policy, storage/replication topology, quorum, backup policy, or provider selected. ODR-001/002 remain OWNER-SELECTED — CONDITIONAL; DRL-DEC-001..012 and CPR Lease A/B remain OPEN.
- No tests, fault injection, benchmark, restore rehearsal, runtime, workflow, credentials, infrastructure, production change, main-branch change, or merge. Documentation-only; Draft PR retained.

## Durability Test Specification 0.1.0 / CWP-CAR20-2026-12-19-001

Added the proposed CWP-DTS-0.1.0 in the protocol documentation path and the cross-audit `memory/AUDITS/2026-12-19-durability-test-specification-cross-audit.md` (CWP-CAR20-2026-12-19-001). The specification contains 26 future test designs (DTS-001..026), mapped one-to-one to DAM-AC-001..026, with preconditions, fault procedures, expected before/after states, PASS/FAIL/INCONCLUSIVE criteria, evidence requirements, false-positive controls, and R×F cell traceability. Both copies are 395 lines / 38,843 characters and identical after normalizing only the repository-specific Document ID.

CWP-CAR20-2026-12-19-001 is PASS WITH OPEN GATES for documentation completeness/traceability only. No tests or fault injection were run; no durability claim is proven. All 56 DAM cells remain OPEN / FC; ODR-001 and ODR-002 remain conditional; DRL-DEC-001..012 and CPR Lease A/B remain open. No upstream protocol/schema/owner decision was frozen or amended. No runtime, workflow, runner, dispatch, credentials, keys, Vault, relay, infrastructure, production change, main-branch change, or merge. Documentation-only; Draft PR retained.

## Durability Readiness Assessment 0.1.0 / CWP-CAR21-2026-12-20-001

Added the proposed CWP-DRA-0.1.0 in the protocol documentation path and the cross-audit `memory/AUDITS/2026-12-20-durability-readiness-assessment-cross-audit.md` (CWP-CAR21-2026-12-20-001). The 403-line assessment maps all DTS-001..026 to readiness tiers, local feasibility, blockers and minimum future environment/tooling. It defines L0 static, L1 deterministic local, L2 local integration/multi-process, L3 distributed failure-domain and G governance/independent-review tiers. Both copies are 403 lines / 29,541 characters and identical after normalizing only the repository-specific Document ID.

CWP-CAR21-2026-12-20-001: PASS WITH OPEN GATES for documentation completeness, traceability and environment classification only. Project remains NOT READY for durability acceptance or implementation. L0/L1 preparation can be local; L2 local simulations cannot prove L3 host/device/network/zone/region tolerance. All 56 DAM cells remain OPEN / FC; ODR-001/002 remain conditional; DRL-DEC-001..012 and CPR Lease A/B remain open. No harness/code/service/database/container/cloud resource was created; no tests, fault injection, benchmark, restore rehearsal or runtime was executed. No credentials, workflow, runner, dispatch, infrastructure, production change, main-branch change or merge. This document grants no execution or provisioning authority.


## 2026-12-20 — Data Analysis Pilot 0.1.0



## Data Analysis Pilot 0.1.0 — 2026-12-20

Added public-safe proposed Pilot materials: `docs/pilots/data-analysis/README.md` (CWP-DAP-0.1.0), `contracts/task-types/DATASET-EDA-0.1.0.md` (CWP-DTV1-0.1.0), `contracts/result-types/DATA-ANALYSIS-RESULT-0.1.0.md` (CWP-DARV1-0.1.0), and candidate WDI intake README/manifest. Added `memory/AUDITS/2026-12-20-data-analysis-pilot-cross-audit.md` (CWP-CAR22-2026-12-20-001): PASS WITH OPEN GATES, scoped document-level review.

Pilot selection: GENERAL / PUBLIC / STANDARD. WDI is a candidate only; dataset-specific licensing, privacy and approval remain open. PUBLIC_DERIVED eligibility has not been granted for public-worker dispatch; public availability is not authorization. Task/result profiles supplement but do not modify canonical schemas or protocol semantics. No dataset was downloaded, no analysis/tests/runtime were run, and no workflow/runner/dispatch/credentials/infrastructure/merge/main change was made.

## WDI candidate slice — 2026-12-20

Added `examples/public-datasets/world-bank-wdi/CANDIDATE-SLICE-0.1.0.md` (CWP-WDI-SLICE-0.1.0), updated the candidate README and manifest with proposed geography/indicator/year scope, and recorded CAR23 at `memory/AUDITS/2026-12-20-wdi-candidate-and-eligibility-cross-audit.md` (CWP-CAR23-2026-12-20-001). The manifest remains CANDIDATE_NOT_APPROVED, PUBLIC_DERIVED, dispatch_eligible=false, with no artifact digest. Third-party rights and coverage are unverified. No data download, analysis, tests, runtime, workflow, runner, dispatch, infrastructure, main change, or merge.

## PUBLIC_DERIVED owner decision — 2026-12-20

Owner selected a narrow exact-digest-bound exception pathway in principle. Public notice: `docs/pilots/data-analysis/PUBLIC-DERIVED-ELIGIBILITY-DECISION-0.1.0.md` (CWP-WDI-ELIG-001-ODR-0.1.0). This is conditional and not effective for dispatch; default-deny remains active. WDI manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false. CAR24: CWP-CAR24-2026-12-20-001, scoped document review with open gates. No data download/analysis or execution actions.


## WDI-DATA-001 owner decision / revised candidate scope — 2026-12-20

Owner selected B: ACCEPT WITH MODIFICATIONS. Added public notice CWP-WDI-DATA-001-ODR-0.1.0 and revised candidate slice CWP-WDI-SLICE-0.1.1. Five indicators, eight aggregate geography candidates and 2000–2020 remain a candidate universe only. Each indicator requires independent source/license/attribution/coverage/privacy review; missingness must be preserved and no imputation/silent substitution is allowed. All five remain RIGHTS_REVIEW_REQUIRED. CAR26: CWP-CAR26-2026-12-20-001, PASS WITH OPEN GATES for document review only. No dataset values/API data were queried or downloaded; no coverage analysis, artifact/digest, policy activation, task registration, tests, runtime, workflow, runner, credentials, infrastructure, dispatch, main change or merge. Manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false.


## WDI per-indicator source-rights review / CAR27 — 2026-12-20

Added public-safe source-rights notice `docs/pilots/data-analysis/WDI-SOURCE-RIGHTS-REVIEW-0.1.0.md` (CWP-WDI-RR-0.1.0) and CAR27. Published terms screening covered World Bank third-party exceptions, UN/WPP, Eurostat, ILO/ILOSTAT and WRI/Climate Watch. All five indicators remain RIGHTS_REVIEW_REQUIRED; no source or dataset is cleared. Exact source mapping, release, third-party rights, geography exceptions, attribution and artifact-bound terms remain open. CAR27: PASS WITH OPEN GATES for document consistency only, not legal clearance. No dataset values/API series/bulk files downloaded; no coverage analysis/artifact/digest; manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false. No policy activation, task registration, runtime, workflow, runner, credentials, dispatch, infrastructure, production, main change or merge.


## WDI metadata source map / owner personal-test scope / CAR28 — 2026-12-20

Official WDI metadata has been mapped for all five candidate indicators. Four list CC BY 4.0; `EN.ATM.CO2E.PC` lists CC BY-NC 4.0. Owner intent is PERSONAL_NONCOMMERCIAL_INTERNAL_TEST_ONLY on owner-controlled machines; CO2 attribution and non-commercial conditions remain, with no publication, sale, sublicensing or redistribution. Public/third-party worker transfer is not authorized. Metadata periods encompass 2000-2020, but actual 5×8×21 coverage has not been measured. ILO modeled unemployment includes imputed observations with high uncertainty; WPP life expectancy is interpolated from five-year periods. CAR28 PASS WITH OPEN GATES for document consistency only. No data values/bulk files/snapshot/analysis/artifact/digest/execution/dispatch. Manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false; WDI-ELIG-001 remains conditional/ineffective.


## Personal test slice intake notice / CAR30 — 2026-12-20

Owner confirmed the official MNA definition (“Middle East, North Africa, Afghanistan & Pakistan (excluding high income)”) and allowed a broader mix of data types for personal machine testing. Added public-safe notice `docs/pilots/data-analysis/PERSONAL-TEST-SLICE-NOTICE-0.1.0.md`. A separate supplemental WDI CO2 series `EN.GHG.CO2.PC.CE.AR5` returned 168/168 non-null observations for eight aggregates × 21 years and is identified as distinct from the unresolved legacy `EN.ATM.CO2E.PC`; no silent substitution occurred.

CAR30: CWP-CAR30-2026-12-20-001, PASS WITH OPEN GATES for public notice consistency only. The raw data and detailed manifest remain private and are not present in this public repository. The public WDI manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false. WDI-ELIG-001 Option B remains conditional/ineffective; default-deny remains active. No task registration, policy activation, Worker runtime, workflow, runner, dispatch, credentials, infrastructure, production change, main change, or merge occurred. Next: define deterministic local EDA rehearsal; public Worker execution remains unauthorized.


## Local EDA rehearsal design / CAR31 — 2026-12-20

Added public-safe design notice `docs/pilots/data-analysis/LOCAL-EDA-REHEARSAL-PROFILE-0.1.0.md` (CWP-LERP-0.1.0). It specifies a local owner-controlled, standard-library-only baseline, fixed-input digest verification without exposing the private digest, deterministic outputs, separate verification, resource targets, and no-network/no-credentials boundary. Raw dataset bytes and private manifest remain only in the private Control Plane repository. CAR31: CWP-CAR31-2026-12-20-001, PASS WITH OPEN GATES for document consistency only. All execution criteria remain open; no harness, code, local execution, Worker runtime, workflow, runner, dispatch, policy activation, credentials, infrastructure, production change, main change, or merge occurred. DATASET_EDA_V1 remains unregistered; effective workload policy unchanged and PUBLIC_DERIVED dispatch remains blocked.


## GitHub-first Worker execution model / CAR34 — 2026-12-20

Added `docs/architecture/GITHUB-FIRST-WORKER-EXECUTION-MODEL-0.1.0.md` (CWP-GFWEM-0.1.0) and `memory/AUDITS/2026-12-20-github-first-architecture-cross-review.md` (CWP-CAR34-2026-12-20-001). The notice distinguishes a public source repository from an operational compute executor. It proposes only bounded project-specific public CI as a future candidate, subject to current GitHub terms and usage limits; public Actions is not described as unlimited or general-purpose free compute.

Only intentionally public and cleared inputs may enter a public lane. Synthetic fixtures are preferred. Private Control Plane data, credentials, policies, and personal/restricted pilot inputs remain excluded. No workflow, runner, Worker runtime, dispatch, policy activation, credential, infrastructure, or production resource was created or activated. CAR34 is PASS WITH OPEN GATES for public document consistency only.


## Synthetic EDA fixture and public test matrix / CAR35 — 2026-12-20

Added `tests/fixtures/synthetic/eda-smoke-v1.csv` (CWP-SYN-EDA-001), its provenance/expected-summary README, `docs/testing/PUBLIC-WORKER-TEST-MATRIX-0.1.0.md` (CWP-PWTM-0.1.0), and `memory/AUDITS/2026-12-20-synthetic-fixture-test-matrix-review.md` (CWP-CAR35-2026-12-20-001). The 12-row fixture is manually authored synthetic data and is not copied from real-world or private observations. Public tests are limited to repository-owned parsing, schema, deterministic summary, serialization and negative-input behavior. Private Control Plane security and private data remain excluded. All test cases are NOT RUN; no workflow, runner, runtime, dispatch, credential, infrastructure or local execution was created or activated. CAR35 is PASS WITH OPEN GATES for static fixture/document review only.


## CAR36 — Fixture-level reference test source (2026-12-20)

Added standard-library-only public test support:
- `tests/fixture_contract.py`
- `tests/test_synthetic_fixture_contract.py`
- `tests/README.md`

The 19 test methods cover the canonical public synthetic fixture, strict byte/CSV constraints, finite numeric values, duplicate composite keys, expected per-entity arithmetic, deterministic reference JSON, and in-memory negative cases. The public repository has no production parser, EDA engine, Worker entry point, or result serializer; these are fixture-level reference tests only, not production implementation tests. CAR36 is PASS WITH OPEN GATES for static source/document review only. All 19 tests remain NOT RUN. No compile, Python execution, workflow, Actions run, runner, runtime, dispatch, local write, laptop write, private-data transfer, policy activation, or task registration occurred.


## CAR37 — Public Worker architecture review, Stage 01 (2026-12-20)

Added `memory/AUDITS/2026-12-20-factory-architecture-review-stage-01.md` (CWP-CAR37-2026-12-20-001). Static review confirms this repository is a public-safe contract/reference-test foundation, not a production Worker or compute service. Findings: no production Worker parser/Grant verifier/entry point/EDA engine/result serializer; public Actions remains repository-project CI only, not arbitrary compute; result manifest contract has no operational transfer protocol; worker identity/provenance remain claims without executor assurance; 19 fixture-reference tests are NOT RUN and are not production tests; reference summary `first/last/change` depends on input order because periods are validated for membership but rows are neither required to be chronological nor sorted. PASS WITH OPEN GATES applies only to static review. No tests/workflows/runners/runtime/dispatch/credentials/infrastructure/main change/merge.

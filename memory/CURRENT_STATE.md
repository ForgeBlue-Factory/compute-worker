# Current State — Compute Worker

Last updated: 2026-12-19

## Verified repository state

- Repository: ForgeBlue-Factory/compute-worker (public).
- Bootstrap commit on main: f06d86e775557d07648dca68e1a65c56ff5d65ac.
- Working branch: docs/public-worker-foundation.
- Draft PR: https://github.com/ForgeBlue-Factory/compute-worker/pull/1
- Initial public contract audit: memory/AUDITS/2026-12-19-contract-compatibility-audit.md.
- Adversarial second-pass review: memory/AUDITS/2026-12-19-adversarial-contract-review.md (CWP-AR2-2026-12-19-001).
- Proposed PDR-001; W-005 remains PROPOSED.
- Draft task, grant, and result schemas: contracts/schemas/; synthetic draft vectors: contracts/test-vectors/.

## Scope and security posture

Public worker interface, documentation, synthetic examples, versioned task/result contract design, and public-safe audit evidence. Worker is not a policy authority. Inputs and outputs are untrusted. No secrets, private data, private-storage access, private endpoints, or internal operational evidence belong here. Unknown task types must be rejected. Task envelopes are descriptive, not authorization proofs. A separately verifiable least-privilege grant and one-attempt lease are required before runtime implementation. Worker identity/provenance remains a claim absent an independent trust root.

No Draft 2020-12 validator, cryptographic verifier, replay-state service, sandbox, or artifact-transfer test has been executed. Synthetic vectors include a deliberately invalid cryptographic placeholder and are not security tests.

## Current audit disposition

Nine CWP-AR2 findings remain OPEN: schema reference resolution, JWS transport/payload ambiguity, PDR/schema field drift, incomplete resource ceilings, UTC/time validation, digest preimage/canonicalization, task/input identity, result/artifact invariants, and non-executable vectors. The review is adversarial author review, not independent assurance. No schema or protocol decision is approved.

## Canonical public protocol proposal — 2026-12-19

- Added `contracts/protocol/PROTOCOL-CANONICAL-SPECIFICATION-0.1.0.md` (CWP-CPS-0.1.0), PROPOSED — NOT FROZEN.
- The public-safe proposal aligns shared field names and semantics; separates claims from JWS transport; defines proposed digest preimages, local schema resolution, strict UTC/time rules, resource dimensions, task registry, one-attempt semantics, result/artifact validation, layered machine-readable vectors, and public/private compatibility boundaries.
- JOSE profile, numeric ceilings, TTL/skew, schema namespace, lease state machine, and artifact policy remain undecided. Existing schemas, vectors, and PDR remain unchanged. All nine CWP-AR2 findings remain OPEN.

## Non-implementation boundary

No executable worker, workflow, runner, dispatch endpoint, secret, Vault integration, relay, or infrastructure is provisioned. Security requirements are not runtime-enforced or independently tested. Separate authorization is required for implementation.


## Canonical protocol cross-audit — 2026-12-19

- Added `memory/AUDITS/2026-12-19-canonical-protocol-cross-audit.md` (CWP-CAR3-2026-12-19-001).
- Six additional findings: 4 HIGH, 2 MEDIUM. Main issues: shared public/private contract parity; expiry versus delayed result delivery; exact digest JSON shapes; resource field/unit migration and destination set semantics; result-status/artifact decision table; and mismatch between proposed claims/JWS transport and current public schemas.
- These findings do not close the nine CWP-AR2 findings. CWP-CPS-0.1.0 remains PROPOSED — NOT FROZEN; PDR, schemas, and vectors remain drafts.
- No schema, PDR, vector, or runtime changes were made. NO-GO for schema freeze and implementation.

## Public canonical protocol resolution proposal — 0.1.1

- Added contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.1.md (CWP-CPR-0.1.1), PROPOSED — NOT FROZEN.
- The public resolution adds shared/private/worker parity boundaries; illustrative Task, claims-only Grant, JWS transport, digest and Result shapes; resource migration and destination-set subset semantics; separate start, execution, expiry and result-receipt deadlines; worker-visible lease/result behavior; artifact preflight; and coordinated migration requirements.
- Added memory/AUDITS/2026-12-19-canonical-protocol-resolution-audit.md (CWP-CAR4-2026-12-19-001). Four findings remain OPEN: deadline source/binding (HIGH), digest encoding/order (HIGH), resource applicability/destination identity (MEDIUM), and status-dependent result constraints (MEDIUM).
- CAR3 and AR2 findings remain open. Existing PDR, schemas, and vectors are unchanged. No validator, crypto, replay, resource, artifact, or runtime tests were run.
- NO-GO for protocol acceptance, schema freeze, worker implementation, or execution. No workflow, runner, dispatch, credential, secret, key, Vault, relay, infrastructure, settings change, or merge.

## Verification after 0.1.1 resolution stage

- Public Draft PR #1 remains open, draft, unmerged, and mergeable. Latest verified head before this memory-only update: 31e01755d5c0aee88f80eed0be57fd985ff85f59.
- Public main remains f06d86e775557d07648dca68e1a65c56ff5d65ac.
- Resolution and CAR4 audit files were fetched successfully from the working branch.


## Canonical protocol resolution 0.1.2 — 2026-12-19

- Added `contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.2.md` (CWP-CPR-0.1.2), PROPOSED — NOT FROZEN.
- Proposed explicit resolution of CAR4: mandatory signed deadlines with exclusive boundaries; protocol 0.1 SHA-256/lowercase-hex digest profile and deterministic ASCII input ordering; explicit resource applicability and canonical TCP destination tuples; Result status truth table separated from controller disposition.
- Added public-safe author adversarial review `memory/AUDITS/2026-12-19-canonical-protocol-resolution-0.1.2-review.md` (CWP-CAR5-2026-12-19-001). CAR4 is resolved at proposal level only. Five new validation/design findings remain OPEN: timestamp parser/skew, network enforcement, immutable registry binding, lease-consumption availability trade-off, and task-runtime exit semantics.
- Existing PDR, schemas, and vectors remain unchanged. No validator, crypto, cross-language digest, clock, network, replay, resource, artifact, or runtime tests were run. CAR3/AR2 remain open.
- NO-GO for protocol acceptance, schema freeze, worker implementation, or execution. No workflow, runner, dispatch, credential, secret, key, Vault, relay, infrastructure, settings change, or merge.


## Canonical protocol resolution 0.1.3 — 2026-12-19

- Added `contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.3.md` (CWP-CPR-0.1.3), PROPOSED — NOT FROZEN.
- The proposal fixes UTC whole-second timestamp syntax while leaving trusted-clock uncertainty/skew unresolved; binds registry ID/version/snapshot and entry digests; makes NETWORK_NONE_V1 the initial no-egress profile; separates PROCESS_V1 and NON_PROCESS_V1 through immutable outcome adapters; and specifies authenticated attempt-bound Lease terminalization.
- Added `memory/AUDITS/2026-12-19-canonical-protocol-resolution-0.1.3-review.md` (CWP-CAR6-2026-12-19-001). One HIGH and four MEDIUM findings remain OPEN: trusted-clock uncertainty, registry package framing, revocation freshness, atomic idempotency/quarantine, and closed outcome-adapter contract.
- Existing PDR, schemas, and vectors remain unchanged. No executable validation, clock, registry, revocation, lease, artifact, network, or runtime tests were run. CAR3/AR2 remain open; CAR5-001 partially open and CAR5-004 subject to owner acceptance.
- NO-GO for protocol acceptance, schema freeze, worker implementation, or execution. No workflow, runner, dispatch, credential, secret, key, Vault, relay, infrastructure, settings change, or merge.


## Canonical protocol resolution 0.1.4 — 2026-12-19

- Added `contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.4.md` (CWP-CPR-0.1.4), PROPOSED — NOT FROZEN.
- Added `memory/AUDITS/2026-12-19-canonical-protocol-resolution-0.1.4-review.md` (CWP-CAR7-2026-12-19-001): four CAR6 design gaps addressed at proposal level; two gates remain OPEN (HIGH trusted-clock assurance; MEDIUM owner Lease terminalization choice).
- JCS registry format, online activation/revocation, atomic submission/outbox/quarantine, and declarative adapter are specified but not implemented or executable-tested. Existing PDR/schemas/vectors unchanged.
- NO-GO for protocol acceptance, schema freeze, and worker implementation. No runtime/workflow/runner/dispatch/credential/key/Vault/relay/infra/production/settings/merge work.


## Controller time assurance profile 0.1.0 — 2026-12-19

- Added `contracts/protocol/CONTROLLER-TIME-ASSURANCE-PROFILE-0.1.0.md` (CWP-TAP-0.1.0), PROPOSED — NOT FROZEN. It decomposes the trusted-controller-clock gate into source independence, authenticated synchronization, uncertainty budgeting, UTC/monotonic correlation, conservative deadline intervals, discontinuity handling, monitoring, recovery, and deployment evidence requirements.
- Added `memory/AUDITS/2026-12-19-controller-time-assurance-profile-review.md` (CWP-CAR8-2026-12-19-001), an author adversarial review. Five findings remain OPEN: source independence/selection (HIGH), measured uncertainty budget (HIGH), executable UTC/monotonic recovery (MEDIUM), coordinated adoption of interval deadline semantics (MEDIUM), and time degradation during ACTIVE attempts (MEDIUM).
- This is requirements decomposition only. No time source, NTS client, clock, monitoring, infrastructure, or runtime was configured or tested. No numeric uncertainty, source count, polling interval, holdover duration, or provider was selected.
- CPR 0.1.4, PDR, schemas, and vectors remain unchanged. Trusted-time deployment gate remains OPEN; NO-GO for protocol freeze and time-sensitive execution. Lease terminalization Option A/B remains a separate explicit owner decision.


## Controller time assurance cross-audit — 2026-12-19

- Added `memory/AUDITS/2026-12-19-controller-time-assurance-cross-audit.md` (CWP-CAR9-2026-12-19-001). Private/public time-assurance profiles were compared across 148 lines after normalizing repository-specific IDs and scope header: zero substantive text differences. Public profile text scan found no private identifiers or obvious confidential/internal markers.
- CAR9-002 MEDIUM OPEN: authoritative result-receipt timestamp capture point is ambiguous (ingress versus durable transaction).
- CAR9-003 HIGH OPEN: time-unsafe authenticated result submission and Lease terminalization must be resolved atomically; do not infer Lease Option A/B.
- CAR9-004 MEDIUM OPEN: behavior of ACTIVE attempts during time degradation remains unspecified.
- CAR9-001 is PASS at document parity level only. CAR8-001 through CAR8-005 remain OPEN. No clock/NTS/runtime/infrastructure or tests were configured/executed; CPR, PDR, schemas, and vectors unchanged.


## Result receipt boundary specification 0.1.0 — 2026-12-19

- Added `contracts/protocol/RESULT-RECEIPT-BOUNDARY-SPECIFICATION-0.1.0.md` (CWP-RRB-0.1.0), PROPOSED — NOT FROZEN.
- Added `memory/AUDITS/2026-12-19-result-receipt-boundary-cross-audit.md` (CWP-CAR10-2026-12-19-001).
- The proposal decomposes CAR9-002/003/004 into RRB-001..006. It presents durable authenticated-ingress receipt ledger (Model A, preferred candidate but NOT SELECTED) versus database transaction timestamp (Model B, NOT SELECTED); defines candidate trusted-time interval classifications; and specifies requirements for idempotency, crash recovery, quarantine/outbox reconciliation, TIME_UNSAFE submissions, and ACTIVE attempts.
- No authoritative receipt model, interval-straddling policy, TIME_UNSAFE Lease behavior, or ACTIVE-attempt policy was selected. CPR 0.1.4 Lease Option A/B remains an explicit owner decision. CAR8-001..005 and CAR9-002..004 remain OPEN; proposal creation does not close findings.
- PDR, CPR, TAP, schemas, vectors, runtime, workflows, credentials, infrastructure, and main were not changed. No executable tests or runtime operations were performed.


## Result receipt owner decision brief 0.1.0 — 2026-12-19

- Added `contracts/protocol/RESULT-RECEIPT-BOUNDARY-OWNER-DECISION-BRIEF-0.1.0.md` (CWP-ODR-0.1.0), FOR OWNER REVIEW — NO DECISIONS ACCEPTED.
- Added `memory/AUDITS/2026-12-19-result-receipt-owner-decision-brief-review.md` (CWP-CAR11-2026-12-19-001).
- The brief presents ODR-001..006 with advisory recommendations and explicit OPEN state. CPR Lease terminalization Option A/B remains a separate owner decision. No recommendation is an accepted decision; silence or further documentation is not approval.
- No PDR/CPR/TAP/schema/vector/worker/runtime/workflow/credential/infrastructure/production/settings/main changes. No tests or implementation authorization.


## ODR-001 owner decision — 2026-12-19

- Owner selected Model A: durable authenticated-ingress receipt ledger, conditionally.
- Append-before-ack durability, authenticated-byte binding, unique receipt identity, failover, crash recovery, and idempotent Lease/outbox reconciliation remain proof gates; no ledger or runtime is implemented.
- ODR-002..006 remain OPEN. CPR Lease terminalization A/B remains separate and undecided.
- No PDR/CPR/TAP/schema/vector/runtime/workflow/credential/infrastructure/production/main changes; no merge or implementation authorization.


## ODR-002 decision analysis — 2026-12-19

- Added `contracts/protocol/ODR-002-TIME-UNSAFE-SUBMISSION-DECISION-ANALYSIS-0.1.0.md` (CWP-ODR2-DA-0.1.0), decision-support only; no owner option selected.
- Added cross-audit `memory/AUDITS/2026-12-19-odr-002-decision-analysis-cross-audit.md` (CWP-CAR13-2026-12-19-001).
- Analysis separates authentication, durable receipt, time classification, result disposition, Lease terminalization, and artifact promotion. It compares three alternatives and details recovery, replay/conflict, revocation, deadline-expiry, and worker-visible response questions.
- ODR-002 remains OPEN. ODR-001 remains OWNER-SELECTED — CONDITIONAL; ODR-003..006 remain OPEN; CPR Lease terminalization A/B remains undecided.
- No normative protocol, PDR, schema, vector, runtime, workflow, credential, infrastructure, production, settings, or main changes. No tests or execution; no merge or implementation authorization.


## ODR-002 owner decision — 2026-12-19

- Owner selected Alternative A: durable authenticated evidence + quarantine + deferred disposition for TIME_UNSAFE ingress, conditionally.
- Do not classify deadline timeliness or terminalize the Lease at unsafe-time ingress. Reconcile after recovery using the original durable receipt and original clock-health evidence, not recovery time.
- Replay/conflict reservation, if specified, is distinct from Lease consumption. CPR Lease terminalization Option A/B remains OPEN and unselected.
- Durability-before-ack, unique receipt identity, authenticated-byte/fingerprint binding, idempotency, crash recovery, revocation/deadline reconciliation, retention, and worker-visible response semantics remain proof/specification gates.
- No ledger, quarantine runtime, replay reservation, recovery implementation, schema/vector/PDR/CPR/TAP/RRB change, workflow, credential, infrastructure, production, or main change. No tests, merge, or implementation authorization.


## ODR-002 Requirements & Acceptance Criteria — 2026-12-19

- Added `contracts/protocol/ODR-002-REQUIREMENTS-AND-ACCEPTANCE-CRITERIA-0.1.0.md`.
- Proposal decomposes owner-selected ODR-002 Alternative A into 20 functional requirements, 11 non-functional/security requirements, 22 acceptance criteria, and 20 proposed test scenarios.
- Core invariants: durable authenticated receipt before acknowledgement; quarantine; no deadline classification and no Lease terminalization during TIME_UNSAFE; recovery uses original receipt/time evidence; replay reservation remains separate from Lease; no promotion before accepted disposition and validation.
- Private/public documents are 243 lines each and normalized text parity verified. Status PROPOSED — NOT FROZEN; criteria and tests are not executed.
- CPR Lease terminalization Option A/B remains OPEN. No protocol/schema/vector/PDR/CPR/TAP/RRB/runtime/workflow/credential/infrastructure/production/main changes; no tests or merge.


## Durable Receipt Ledger Design 0.1.0 — 2026-12-19

- Added `contracts/protocol/DURABLE-RECEIPT-LEDGER-DESIGN-0.1.0.md` (CWP-DRLD-0.1.0), a 276-line architecture-neutral proposal covering append-before-ACK, exact-byte binding, receipt identity/idempotency, ACK semantics, topology candidates, split-brain/failover, cross-store recovery, a 22-row failure matrix, security, operations, backup/retention, and proof gates.
- Added CAR16 cross-audit at `memory/AUDITS/2026-12-19-durable-receipt-ledger-design-cross-audit.md` (CWP-CAR16-2026-12-19-001). Result: PASS WITH OPEN GATES; author text review only, not independent assurance.
- Private/public design documents each contain 276 lines; normalized text parity verified (repository-specific ID/scope normalized). No storage engine/topology/quorum/RPO/ACK wire contract selected.
- ODR-001 Model A and ODR-002 Alternative A remain OWNER-SELECTED — CONDITIONAL. CPR Lease terminalization A/B remains independently OPEN. No protocol/schema/vector/runtime/workflow/credential/infrastructure/production/main changes; no tests, merge, or implementation authorization.


## Durable Receipt Ledger Decision Record 0.1.0 / CAR17 — 2026-12-19

- Added `contracts/protocol/DURABLE-RECEIPT-LEDGER-DECISION-RECORD-0.1.0.md` (CWP-DRL-DR-0.1.0), a 376-line decision register covering DRL-DEC-001..012. It defines candidate options, criteria, trade-offs, required evidence, dependencies, and owner disposition process.
- Added `memory/AUDITS/2026-12-19-durable-receipt-ledger-decision-record-cross-audit.md` (CWP-CAR17-2026-12-19-001). Result PASS WITH OPEN GATES; author documentation cross-review only.
- Public/private decision records each contain 376 lines; normalized text parity verified. All 12 decisions remain OPEN; no topology, RPO, replication mode, identity/fingerprint scheme, ACK contract, or retention policy selected.
- ODR-001 Model A and ODR-002 Alternative A remain OWNER-SELECTED — CONDITIONAL. CPR Lease terminalization A/B remains independently OPEN. No tests, runtime, workflow, credentials, infrastructure, production, main changes, or merge.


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
## Data Analysis Pilot 0.1.0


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

Official WDI metadata has been mapped for all five candidate indicators. Four list CC BY 4.0; `EN.ATM.CO2E.PC` lists CC BY-NC 4.0. Owner intent is PERSONAL_NONCOMMERCIAL_INTERNAL_TEST_ONLY on owner-controlled machines; CO2 attribution and non-commercial conditions remain, with no publication, sale, sublicensing or redistribution. Public/third-party worker transfer is not authorized. Metadata periods encompass 2000-2020, but actual 5×8×21 coverage has not been measured. ILO modeled unemployment includes imputed observations with high uncertainty; WPP life expectancy is interpolated from five-year periods. CAR28 PASS WITH OPEN GATES for document consistency only. No data values/bulk files/snapshot/analysis/artifact/digest/execution/dispatch. Manifest remains blocked; WDI-ELIG-001 remains conditional/ineffective.


## WDI coverage and missingness assessment / CAR29 — 2026-12-20

Added `docs/pilots/data-analysis/WDI-COVERAGE-AND-MISSINGNESS-ASSESSMENT-0.1.0.md` (CWP-WDI-COV-0.1.0) and CAR29. Read-only World Bank Indicators API v2 queries returned 168/168 non-null annual aggregate observations for each of four source-2 indicators across eight geographies and 2000–2020 (672 rows total). `EN.ATM.CO2E.PC` is listed under archived source 57; the tested API data endpoint returned error 175 (indicator not found / may have been deleted or archived), so coverage remains unresolved. Live metadata defines MNA as “Middle East, North Africa, Afghanistan & Pakistan (excluding high income)”; the candidate's former shorthand label was corrected, but owner confirmation remains open. CAR29: PASS WITH OPEN GATES, document/API-evidence consistency only. Full five-indicator coverage is not established; no bulk download, artifact/digest, local analysis, execution, policy activation or dispatch. Manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false.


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

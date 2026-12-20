# Public Worker Handoff

## Current workstream

Public documentation and contract foundation on branch docs/public-worker-foundation.
Draft PR: https://github.com/ForgeBlue-Factory/compute-worker/pull/1

## Completed

1. Public worker architecture and security baseline.
2. Task-envelope and result-manifest contract drafts.
3. Public-safe project memory and initial audit.
4. Proposed PDR-001, draft Task/Execution Grant/Result schemas, and synthetic vectors.
5. Adversarial second-pass review: memory/AUDITS/2026-12-19-adversarial-contract-review.md.
6. Public canonical protocol proposal: contracts/protocol/PROTOCOL-CANONICAL-SPECIFICATION-0.1.0.md (CWP-CPS-0.1.0).

## Current gate

**NO-GO for runtime implementation or production execution.** Nine second-pass findings remain OPEN. CWP-CPS-0.1.0 is a proposal, not acceptance. It aligns shared field vocabulary and proposes claims/JWS separation, digest rules, schema resolution, UTC/time rules, resource ceilings, task registry, lease/result/artifact semantics, and machine-readable vectors.

The review was adversarial author review, not independent third-party assurance. No Draft 2020-12 validator, cryptographic verification, runtime, replay-state, sandbox, or artifact-transfer test has been executed. PDR-001, W-005, and CWP-CPS-0.1.0 remain PROPOSED; schemas/vectors remain DRAFT / NOT FROZEN.

## Next actions

1. Review the shared field dictionary and proposed transport model.
2. Decide JOSE profile, digest preimages, schema resource strategy, time parser profile, resource maxima, task registry, lease state machine, and artifact policy.
3. Only after accepted coordinated revision, update PDR, schemas, contract docs, and vectors together.
4. Obtain independent review and separate authorization before runtime work.

## Constraints

No worker runtime, Actions workflow, runner, dispatch, credential, Vault, relay, or infrastructure. No private control-plane internals or confidential operational evidence in this public repository. Runtime/infrastructure work requires separate explicit authorization.


## Latest audit: canonical protocol cross-audit

Report: `memory/AUDITS/2026-12-19-canonical-protocol-cross-audit.md` (CWP-CAR3-2026-12-19-001). Six additional findings (4 HIGH, 2 MEDIUM) remain OPEN. They cover public/private contract parity, expiry versus delayed result receipt, exact digest JSON shapes, resource field/unit migration, result-status/artifact parity, and the still-unresolved mismatch between proposed claims/JWS transport and current public schemas.

The audit cross-checked RFC 7515, JSON Schema 2020-12 format behavior, and RFC 3339. It was an adversarial author review, not independent assurance. No schema/PDR/vector changes or runtime tests were performed. The prior nine CWP-AR2 findings remain OPEN. NO-GO for schema freeze and implementation.

Next step: resolve the shared parity matrix, exact digest/resource JSON shapes, expiry-versus-result-delivery rules, and status/artifact decision table. Then prepare one coordinated versioned protocol/PDR/schema/vector revision for explicit review. Independent review and separate implementation authorization remain required.

## Latest stage: public canonical protocol resolution 0.1.1

Resolution: contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.1.md (CWP-CPR-0.1.1), PROPOSED — NOT FROZEN.
Audit: memory/AUDITS/2026-12-19-canonical-protocol-resolution-audit.md (CWP-CAR4-2026-12-19-001).

The resolution adds public/shared parity boundaries, illustrative wire shapes, digest objects, resource migration and destination-set semantics, separate start/execution/expiry/result-receipt deadlines, worker-visible lease/result behavior, artifact preflight, and coordinated migration. Four CAR4 findings remain OPEN (2 HIGH, 2 MEDIUM). CAR3 and AR2 findings remain open.

Next: resolve deadline source/binding, digest encoding/order, resource applicability/destination identity, and status-dependent result field constraints. Then prepare a coordinated PDR/schema/docs/vector migration proposal for explicit review. No schema freeze or worker implementation.


## Latest stage: public canonical protocol resolution 0.1.2

Resolution: `contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.2.md` (CWP-CPR-0.1.2), PROPOSED — NOT FROZEN.
Audit: `memory/AUDITS/2026-12-19-canonical-protocol-resolution-0.1.2-review.md` (CWP-CAR5-2026-12-19-001).

The public proposal resolves CAR4 at design-document level: mandatory signed deadlines; SHA-256/lowercase-hex digest profile and deterministic input ordering; explicit resource applicability and canonical TCP endpoint tuples; Result status truth table and separate controller disposition. CAR4 is not independently validated or formally closed. CAR5 records five open gates: timestamp parser/skew, network enforcement, immutable task-registry binding, lease-consumption availability trade-off, and task-runtime exit semantics.

Next: review CAR5 and resolve those validation/design gates before coordinated PDR/schema/vector migration. Existing PDR/schemas/vectors remain unchanged. No runtime, workflow, runner, dispatch, key, secret, Vault, relay, infrastructure, main change, or merge.


## Latest stage: public canonical protocol resolution 0.1.3

Resolution: `contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.3.md` (CWP-CPR-0.1.3), PROPOSED — NOT FROZEN.
Audit: `memory/AUDITS/2026-12-19-canonical-protocol-resolution-0.1.3-review.md` (CWP-CAR6-2026-12-19-001).

The proposal fixes UTC whole-second timestamp syntax (but not the trusted-clock/skew deployment profile); binds registry ID/version/snapshot digest/entry digest; sets NETWORK_NONE_V1 as the initial no-egress profile; separates PROCESS_V1 from NON_PROCESS_V1 via immutable outcome adapters; and defines authenticated attempt-bound submission terminalization versus unbound submissions.

CAR6 records one HIGH and four MEDIUM OPEN findings: trusted-clock uncertainty, registry package framing, revocation freshness, atomic idempotency/quarantine, and closed outcome-adapter contract. The initial no-egress profile is a design constraint, not tested enforcement. Lease terminalization remains an owner-acceptance gate. Existing PDR/schemas/vectors remain unchanged. NO-GO for protocol acceptance, schema freeze, and worker implementation.

Next: resolve the CAR6 gates with a deterministic registry package format, trusted-time contract, revocation freshness model, atomic state/outbox design, and declarative outcome adapter schema; then cross-audit public/private parity before proposing coordinated PDR/schema/vector migration.


## Latest stage: public canonical protocol resolution 0.1.4

Resolution: `contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.4.md` (CWP-CPR-0.1.4), PROPOSED — NOT FROZEN.
Audit: `memory/AUDITS/2026-12-19-canonical-protocol-resolution-0.1.4-review.md` (CWP-CAR7-2026-12-19-001).

CAR6-002 through CAR6-005 are addressed at proposal level: RFC 8785 JCS registry package and exact digest rules; controller-authoritative online activation/revocation; linearizable idempotent Lease submission with quarantine-first artifact staging and durable outbox; closed declarative outcome adapters. CAR6-001 remains partially open: trusted controller clock assurance. Lease terminalization Option A versus B remains an owner acceptance gate.

Existing PDR/schemas/vectors are unchanged. No executable JCS, clock, activation, revocation, transaction, artifact, or adapter tests. NO-GO for protocol acceptance/schema freeze/worker implementation.

Next: obtain explicit owner decision on Lease terminalization; specify and independently review trusted-clock deployment assurance; then create executable cross-language vectors and validators. Only after that, cross-audit public/private parity and prepare coordinated PDR/schema/vector migration for separate approval.


## Controller time assurance profile 0.1.0 — 2026-12-19

- Added `contracts/protocol/CONTROLLER-TIME-ASSURANCE-PROFILE-0.1.0.md` (CWP-TAP-0.1.0), PROPOSED — NOT FROZEN. It decomposes the trusted-controller-clock gate into source independence, authenticated synchronization, uncertainty budgeting, UTC/monotonic correlation, conservative deadline intervals, discontinuity handling, monitoring, recovery, and deployment evidence requirements.
- Added `memory/AUDITS/2026-12-19-controller-time-assurance-profile-review.md` (CWP-CAR8-2026-12-19-001), an author adversarial review. Five findings remain OPEN: source independence/selection (HIGH), measured uncertainty budget (HIGH), executable UTC/monotonic recovery (MEDIUM), coordinated adoption of interval deadline semantics (MEDIUM), and time degradation during ACTIVE attempts (MEDIUM).
- This is requirements decomposition only. No time source, NTS client, clock, monitoring, infrastructure, or runtime was configured or tested. No numeric uncertainty, source count, polling interval, holdover duration, or provider was selected.
- CPR 0.1.4, PDR, schemas, and vectors remain unchanged. Trusted-time deployment gate remains OPEN; NO-GO for protocol freeze and time-sensitive execution. Lease terminalization Option A/B remains a separate explicit owner decision.


## Next handoff — controller time assurance cross-audit

Latest stage: CAR9 cross-audit completed on the two working branches. Profile parity is verified at text level (148 lines; no substantive diffs after ID/header normalization); public profile scan found no obvious private markers.

New open gates: (1) define exact authoritative result-receipt timestamp capture point and queue/transaction deadline race; (2) define atomic time-unsafe submission disposition without assuming Lease terminalization Option A/B; (3) define worker-visible behavior for ACTIVE attempts during time degradation. CAR8-001..005 remain open. No schema/PDR/vector changes or runtime tests. Continue only with documentation-level analysis until owner choices and evidence gates are satisfied.


## Latest handoff — result receipt boundary proposal

Specification: `contracts/protocol/RESULT-RECEIPT-BOUNDARY-SPECIFICATION-0.1.0.md`.
Audit: `memory/AUDITS/2026-12-19-result-receipt-boundary-cross-audit.md`.

Next: verify committed private/public parity and public-safety; obtain explicit owner decisions for RRB-001 (Model A/B), RRB-002 (TIME_UNSAFE receipt/Lease disposition), RRB-003 (uncertainty interval straddling), RRB-004 (ACTIVE attempt behavior), RRB-005 (recovery/atomicity), and RRB-006 (retention/audit access). Keep Lease A/B as a separate explicit decision. Only after owner review should a coordinated normative protocol/PDR/schema/vector revision be prepared. No implementation authorization is implied.


## Latest handoff — receipt boundary owner decisions

Decision brief: `contracts/protocol/RESULT-RECEIPT-BOUNDARY-OWNER-DECISION-BRIEF-0.1.0.md`.
Review: `memory/AUDITS/2026-12-19-result-receipt-owner-decision-brief-review.md`.

Owner must explicitly ACCEPT, SELECT another option, DEFER pending named evidence, or REJECT each ODR-001..006. CPR Lease terminalization A/B remains a separate explicit choice. No protocol option has been accepted. After owner decisions, prepare coordinated normative revisions and executable vectors; worker implementation still requires separate authorization.


## ODR-001 owner decision — 2026-12-19

- Owner selected Model A: durable authenticated-ingress receipt ledger, conditionally.
- Append-before-ack durability, authenticated-byte binding, unique receipt identity, failover, crash recovery, and idempotent Lease/outbox reconciliation remain proof gates; no ledger or runtime is implemented.
- ODR-002..006 remain OPEN. CPR Lease terminalization A/B remains separate and undecided.
- No PDR/CPR/TAP/schema/vector/runtime/workflow/credential/infrastructure/production/main changes; no merge or implementation authorization.


## Latest handoff — ODR-002 TIME_UNSAFE decision analysis

- Decision-support document: `contracts/protocol/ODR-002-TIME-UNSAFE-SUBMISSION-DECISION-ANALYSIS-0.1.0.md`.
- Cross-audit: `memory/AUDITS/2026-12-19-odr-002-decision-analysis-cross-audit.md` (CWP-CAR13-2026-12-19-001).
- The analysis compares durable receipt + quarantine + deferred disposition; quarantine without authoritative receipt-time status; and explicit conservative terminalization. It distinguishes replay reservation from Lease consumption and enumerates recovery, expiry, revocation, crash, duplicate/conflict, artifact, and response semantics.
- No option is selected. ODR-002 remains OPEN. Obtain explicit owner choice or DEFER with named evidence. ODR-003..006 and Lease A/B remain open. No normative protocol or implementation changes.


## Latest owner decision — ODR-002 Alternative A (2026-12-19)

- Selected conditionally: durable receipt evidence + quarantine + deferred disposition for TIME_UNSAFE submissions.
- Do not classify timeliness or mutate/terminalize Lease at unsafe-time ingress. Preserve original clock evidence and reconcile after recovery using that evidence, not recovery time.
- Replay reservation is separate from Lease consumption. CPR Lease terminalization Option A/B remains independently OPEN.
- Review: `memory/AUDITS/2026-12-19-odr-002-owner-decision-recording-review.md` (CAR14). Durability, recovery, idempotency, revocation/deadline precedence, retention, and response semantics remain gates. No implementation/tests or runtime authorization.


## Next handoff — ODR-002 requirements and acceptance (2026-12-19)

- Read `contracts/protocol/ODR-002-REQUIREMENTS-AND-ACCEPTANCE-CRITERIA-0.1.0.md` and CAR15 audit at `memory/AUDITS/2026-12-19-odr-002-requirements-acceptance-cross-audit.md`.
- Document contains FR-001..020, NFR/SEC requirements, AC-001..022, and a proposed 20-case test catalogue. All are proposed; no tests executed.
- Review unresolved durability boundary, receipt identity/byte binding, replay reservation lifecycle, time evidence/interval semantics, recovery precedence, outbox atomicity, response contract, retention, quotas, and operator adjudication.
- ODR-002 Alternative A remains OWNER-SELECTED — CONDITIONAL. CPR Lease terminalization Option A/B remains independently OPEN. Do not infer either option or authorize runtime from this document.


## Latest handoff — Durable Receipt Ledger Design 0.1.0

- Read `contracts/protocol/DURABLE-RECEIPT-LEDGER-DESIGN-0.1.0.md` and CAR16 at `memory/AUDITS/2026-12-19-durable-receipt-ledger-design-cross-audit.md`.
- Proposal is architecture-neutral: it compares single-node durable commit, synchronous replication, asynchronous replication, append-log plus payload store, and transactional database patterns without selecting one. It defines append-before-ACK, exact-byte/idempotency, fail-closed, fencing, recovery, ACK semantics, and a failure matrix.
- Public counterpart: `contracts/protocol/DURABLE-RECEIPT-LEDGER-DESIGN-0.1.0.md`; paired text parity verified after normalization.
- CAR16 is a documentation-level author cross-review only. No fault injection, restore rehearsal, independent security review, or runtime test was performed.
- ODR-001 Model A and ODR-002 Alternative A remain conditional. CPR Lease terminalization A/B remains separately OPEN. Next step: resolve DRL-DEC-001..012 with explicit evidence/owner choices before normative protocol or implementation planning. Do not select storage topology or authorize runtime by inference.


## Latest handoff — Durable Receipt Ledger Decision Record 0.1.0

- Read `contracts/protocol/DURABLE-RECEIPT-LEDGER-DECISION-RECORD-0.1.0.md` and CAR17 at `memory/AUDITS/2026-12-19-durable-receipt-ledger-decision-record-cross-audit.md`.
- The record decomposes DRL-DEC-001..012 into options, evaluation criteria, risks, proof requirements, dependencies, and explicit owner disposition. Every decision remains OPEN; all recommendations are non-binding.
- Public counterpart: `contracts/protocol/DURABLE-RECEIPT-LEDGER-DECISION-RECORD-0.1.0.md`; paired documents are 376 lines each with normalized text parity verified.
- CAR17 is author documentation review, not independent assurance. No tests, provider validation, legal review, fault injection, or implementation occurred.
- ODR-001/002 remain conditional; CPR Lease A/B remains independently OPEN. Next evidence should prioritize dependency roots DEC-001..003 and DEC-008. Do not select architecture or authorize runtime by inference.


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


## Current workstream — Data Analysis Pilot 0.1.0

Public worker contract and examples are recorded on the existing documentation branch. The Pilot is GENERAL / PUBLIC / STANDARD. WDI remains a candidate only. Do not dispatch PUBLIC_DERIVED data until dataset-specific legal/privacy review and an explicit owner-approved eligibility policy decision exist. All Pilot documents are proposed and not frozen; no execution is authorized.

Next: owner review the public-derived eligibility gate and exact dataset/indicator selection; then cross-review the task/result profile and acceptance criteria. Any local prototype or public execution requires separate explicit authorization.

## WDI candidate slice — 2026-12-20

Added `examples/public-datasets/world-bank-wdi/CANDIDATE-SLICE-0.1.0.md` (CWP-WDI-SLICE-0.1.0), updated the candidate README and manifest with proposed geography/indicator/year scope, and recorded CAR23 at `memory/AUDITS/2026-12-20-wdi-candidate-and-eligibility-cross-audit.md` (CWP-CAR23-2026-12-20-001). The manifest remains CANDIDATE_NOT_APPROVED, PUBLIC_DERIVED, dispatch_eligible=false, with no artifact digest. Third-party rights and coverage are unverified. No data download, analysis, tests, runtime, workflow, runner, dispatch, infrastructure, main change, or merge.

Next required owner input: decide WDI-ELIG-001 and WDI-DATA-001 independently. No policy change or execution is implied. After owner disposition, update the relevant policy/specification only with explicit authorization, complete per-series license/privacy/coverage evidence, and keep public dispatch blocked until all gates close.

## PUBLIC_DERIVED owner decision — 2026-12-20

Owner selected a narrow exact-digest-bound exception pathway in principle. Public notice: `docs/pilots/data-analysis/PUBLIC-DERIVED-ELIGIBILITY-DECISION-0.1.0.md` (CWP-WDI-ELIG-001-ODR-0.1.0). This is conditional and not effective for dispatch; default-deny remains active. WDI manifest remains CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / dispatch_eligible=false. CAR24: CWP-CAR24-2026-12-20-001, scoped document review with open gates. No data download/analysis or execution actions.

Next: draft a narrow policy amendment proposal and approval-record semantics for owner review; separately obtain WDI-DATA-001 disposition. Do not update the effective policy or dispatch until that review and explicit effectiveness authorization are complete.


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

Next: continue only with public-safe design and documentation. Any local execution belongs to the owner-controlled private environment and requires separate explicit authorization. Public Worker runtime/dispatch remains unauthorized.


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

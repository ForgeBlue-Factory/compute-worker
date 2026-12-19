# Result Receipt Boundary — Owner Decision Brief 0.1.0

- Decision brief: CWP-ODR-0.1.0
- Status: ODR-001 OWNER-SELECTED — CONDITIONAL; ODR-002 OWNER-SELECTED — CONDITIONAL; ODR-003..006 OPEN
- Date: 2026-12-19
- Scope: Public worker shared-contract decision brief
- Inputs: Result Receipt Boundary Specification 0.1.0; CPR 0.1.4; Controller Time Assurance Profile 0.1.0; CAR8; CAR9; CAR10

## 1. Purpose

Present the remaining receipt-boundary choices in a compact, decision-oriented format. This brief is not an approval, protocol amendment, or implementation authorization. All recommendations are advisory. The owner must explicitly accept, reject, or defer each item.

## 2. Decision register

| Decision | Options | Advisory recommendation | State |
|---|---|---|---|
| ODR-001 / RRB-001: authoritative receipt boundary | A durable authenticated-ingress ledger; B transaction timestamp | A, conditional on demonstrated append-before-ack durability and recovery | OWNER-SELECTED — CONDITIONAL |
| ODR-002 / RRB-002: TIME_UNSAFE submission | A durable evidence + quarantine + deferred disposition; B quarantine without authoritative receipt-time status; C conservative terminalization | Alternative A selected conditionally; preserve original receipt evidence, defer classification/disposition, and do not terminalize Lease at ingress | OWNER-SELECTED — CONDITIONAL |
| ODR-003 / RRB-003: uncertainty interval straddles deadline | treat late; defer/ambiguous; conservative acceptance | Defer as AMBIGUOUS and fail closed for acceptance/promotion; do not label it definitely late or timely | OPEN |
| ODR-004 / RRB-004: ACTIVE attempt during time degradation | pause; continue bounded; cancel | Block new activations; preserve existing attempt under an explicitly bounded safe policy only if local limits remain enforceable, otherwise cancel; requires operational threat analysis | OPEN |
| ODR-005 / RRB-005: recovery model | single-store transaction; durable ledger + reconciliation; other | Prefer single transactional authority where feasible; if stores differ, require idempotent reconciliation/outbox with explicit crash matrix and no false atomicity claims | OPEN |
| ODR-006 / RRB-006: retention/audit | bounded metadata and artifact retention; indefinite; policy tiers | Separate receipt metadata from artifact bytes; define purpose-based retention, access control, deletion, and legal hold before implementation | OPEN |

Recommendations do not select options. ODR-001 is selected only by the explicit owner decision recorded below; all other items remain open.

## 3. Decision detail and consequences

### ODR-001 — receipt boundary

**A: durable authenticated-ingress ledger**
- Preserves the earliest authenticated Controller receipt event across queue and transaction delays.
- Requires durable append before acknowledgement, unique receipt IDs, exact-byte binding, failover semantics, ledger retention, and reconciliation with Lease/outbox.
- A volatile in-memory timestamp is not sufficient.

**B: database transaction timestamp**
- Simplifies a single-store atomic decision path.
- Makes queue/lock delay part of the effective receipt boundary and may classify an earlier network arrival as late.
- Requires exact database timestamp semantics and clock assurance.

**Owner decision (2026-12-19): Model A selected conditionally.** The selection does not waive the requirement to demonstrate durability-before-ack and crash recovery before implementation or protocol freeze. If those properties cannot be demonstrated, stop and return to the owner rather than silently substituting Model B.

### ODR-002 — TIME_UNSAFE submission

A conservative proposal is to durably preserve authenticated evidence and quarantine bytes, but defer deadline and Lease disposition until trusted time recovers. This avoids silently consuming a Lease because the Controller clock is unsafe. It introduces unresolved replay, deadline-expiry-during-recovery, revocation, and duplicate-submission questions.

This recommendation is not equivalent to CPR Lease Option A or B. The owner must separately decide whether a later semantic rejection consumes the Lease.

### ODR-003 — interval crossing the exclusive deadline

If the receipt uncertainty interval overlaps the deadline, the system cannot truthfully prove either timely or late receipt. The advisory default is a distinct AMBIGUOUS state, no result acceptance or artifact promotion, and explicit reconciliation/escalation. Do not silently convert ambiguity into a timestamp point estimate.

### ODR-004 — ACTIVE attempt during TIME_UNSAFE

New activations should remain blocked while time assurance is unsafe. Existing active work requires a separate safety analysis: pause/cancel may disrupt work; continue may violate deadlines or resource ceilings if enforcement depends on Controller time. Any continue policy must rely on independently enforceable bounded resource controls and must not authorize new work.

### ODR-005 — atomicity and recovery

Prefer one transactional authority for receipt disposition, Lease transition, and outbox intent where feasible. If receipt ledger and Lease database are separate, use explicit idempotent reconciliation with durable sequence IDs and a crash-recovery matrix. Never describe a multi-store workflow as atomic without a demonstrated protocol.

### ODR-006 — retention

Receipt metadata and submitted artifact bytes have different purposes and risk profiles. Define separate retention schedules, access roles, deletion semantics, auditability, and legal-hold behavior. Do not turn the receipt ledger into an indefinite artifact repository.

## 4. Explicit independent decision: CPR Lease terminalization A/B

This is not subsumed by ODR-002:
- **Option A:** consume on first authenticated attempt-bound submission; stronger anti-replacement semantics, higher availability/DoS risk.
- **Option B:** consume only after bounded pre-validation; lower accidental consumption risk, greater parser/race complexity.

**Owner choice: NOT MADE.** No option is implied by any recommendation in this brief.

## 5. Required owner response format

For each ODR item, the owner should state one of:
- ACCEPT the advisory recommendation;
- SELECT a different listed option (identify it);
- DEFER pending named evidence;
- REJECT with rationale.

Also record the decision date, rationale, risk acceptance, and any conditions. Silence or continuation of work is not approval.

## 6. Evidence required before implementation

- Durable receipt semantics and failure-before-ack proof for Model A, or explicit transaction-boundary semantics for Model B.
- Trusted-time uncertainty budget, source independence, holdover, and TIME_UNSAFE transition/recovery evidence.
- Executable tests for deadline interval boundaries, duplicates, concurrent submissions, crash points, revocation races, and recovery.
- Lease A/B decision and abuse/availability analysis.
- ACTIVE-attempt cancellation/pause/continue semantics and worker-visible contract.
- Retention, privacy, access-control, and artifact quarantine/promotion rules.
- Independent security review and separate authorization for runtime/infrastructure work.

## 7. No-change boundary

This brief does not change PDR-001, CPR 0.1.4, TAP 0.1.0, schemas, vectors, runtime, workflows, credentials, infrastructure, production, repository settings, or main. It does not close CAR8/CAR9/CAR10 findings and does not authorize implementation or merge.


## Owner decision record — ODR-001 (2026-12-19)

- **Owner selection: Model A — durable authenticated-ingress receipt ledger.** This is an explicit selection of the receipt-boundary model, not proof that its implementation prerequisites have been met.
- **Condition precedent:** before any implementation or protocol freeze, demonstrate durable append-before-ack semantics, unique receipt identity, exact authenticated-byte binding, failover behavior, crash recovery, idempotent reconciliation with Lease/outbox state, and retention/access controls. A volatile in-memory timestamp is insufficient.
- **Operational consequence:** the authoritative receipt event is the durable authenticated-ingress ledger record, not later queue dequeue or database transaction time. The exact timestamp/uncertainty semantics and atomic relationship to Lease disposition still require specification and evidence.
- **Status:** OWNER-SELECTED — CONDITIONAL; implementation gate remains OPEN. This selection does not accept ODR-002..006, CPR Lease terminalization Option A/B, or any runtime/implementation authorization.
- **Decision basis:** preserve authenticated ingress ordering across queue/transaction delay, subject to proving durability and recovery rather than assuming them.


## Owner decision record — ODR-002 (2026-12-19)

- **Owner selection: Alternative A — durable evidence, quarantine, and deferred disposition.** Authenticated ingress observed while Controller time health is TIME_UNSAFE is durably recorded with its original time-health/clock evidence; payload bytes remain quarantined; deadline classification and final result disposition are deferred until trusted-time recovery and reconciliation.
- **No Lease terminalization at TIME_UNSAFE ingress.** This decision does not consume, terminalize, or otherwise decide the attempt Lease. Any replay/conflict reservation is a distinct mechanism and must not be represented as Lease consumption.
- **Recovery condition:** reconciliation must use the original durable receipt and original clock evidence, never recovery time as a substitute for receipt time. If the original evidence remains unbounded or unclassifiable, no timely claim or artifact promotion may be inferred; a separately specified fail-closed escalation/disposition remains required.
- **Additional proof gates:** append-before-ack durability; unique receipt identity; authenticated-byte/fingerprint binding; idempotent exact retry and conflicting-fingerprint handling; crash-safe replay reservation; deterministic recovery across deadline expiry, revocation, grant expiry, and outbox failures; bounded retention; accurate worker-visible receipt-pending semantics.
- **Status:** OWNER-SELECTED — CONDITIONAL. This is a policy selection, not evidence that the ledger, quarantine, reconciliation, or runtime exists or works.
- **Decision basis:** preserve authenticated ingress evidence without making an unsupported deadline assertion or silently accepting the availability/DoS risk of Lease consumption during time failure.
- **Explicit independence:** CPR Lease terminalization Option A/B remains OPEN and unselected. ODR-001 Model A remains independently OWNER-SELECTED — CONDITIONAL.

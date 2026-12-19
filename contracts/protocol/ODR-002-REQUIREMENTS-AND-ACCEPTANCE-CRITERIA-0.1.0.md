# ODR-002 Requirements and Acceptance Criteria — TIME_UNSAFE Submission 0.1.0

- Status: PROPOSED — NOT FROZEN
- Decision basis: ODR-002 Alternative A — OWNER-SELECTED — CONDITIONAL
- Date: 2026-12-19
- Scope: Public Worker Shared Contract
- Related: ODR-001 Model A; ODR-002 Decision Analysis 0.1.0; RRB 0.1.0; Controller Time Assurance Profile 0.1.0; CPR 0.1.4; PDR-001
- Document ID: CWP-ODR2-RAC-0.1.0

## 1. Purpose

This document decomposes the owner's conditional selection of ODR-002 Alternative A into reviewable requirements, acceptance criteria, evidence expectations, and a proposed test catalogue. It does not amend the wire protocol, JSON schemas, PDR-001, CPR 0.1.4, receipt-boundary semantics, or any executable implementation.

The selected policy is: preserve authenticated ingress evidence durably, quarantine the submitted result, and defer deadline classification and final disposition while Controller time is TIME_UNSAFE. Once time assurance recovers, reconciliation must use the original durable receipt and original clock-health evidence; recovery time must never be substituted for receipt time.

## 2. Decision invariants

1. **Authentication is not acceptance.** Successful authentication establishes who submitted a byte sequence under a credential/grant context; it does not establish deadline timeliness, semantic validity, Lease consumption, or artifact acceptance.
2. **Durable receipt is not result acceptance.** A durable receipt acknowledges preservation of evidence only. It must not be presented as accepted, timely, successful, or promoted.
3. **TIME_UNSAFE causes deferral, not inference.** No timely/late classification may be derived from an untrusted wall clock, recovery timestamp, queue arrival estimate, or worker assertion.
4. **No Lease terminalization at unsafe-time ingress.** The selected ODR-002 policy does not consume, terminalize, or otherwise decide the attempt Lease at ingress.
5. **Replay reservation is separate.** A bounded reservation may protect receipt idempotency/replay handling, but must have a distinct identity and lifecycle and must not mutate or impersonate Lease state.
6. **Original evidence governs recovery.** Recovery evaluates the preserved receipt evidence and its uncertainty bounds. It cannot replace missing or unbounded original evidence with the time at which recovery runs.
7. **Quarantine is the default custody state.** Unvalidated artifacts remain inaccessible to trusted consumers and cannot be promoted merely because time becomes safe.
8. **Fail closed on unresolved evidence.** If the system cannot establish a defensible receipt interval or reconcile a conflict, it must retain a non-accepted state and avoid promotion.
9. **Idempotency is byte-bound.** An exact retry is distinguishable from a conflicting submission for the same logical attempt; identity alone is insufficient without binding the authenticated content/fingerprint.
10. **Owner decisions remain separated.** ODR-001 Model A remains conditionally selected. CPR Lease terminalization Option A/B remains OPEN and unselected. No requirement here chooses either Lease option.

## 3. Terminology and conceptual states

The following are conceptual states for requirements analysis, not wire values or a normative state machine:

- AUTHENTICATED_INGRESS: authentication and grant/attempt binding checks passed.
- DURABLE_RECEIPT_PENDING: receipt evidence has been committed to the authoritative durable receipt store; time classification is deferred.
- QUARANTINED: submitted bytes are held outside trusted artifact namespaces pending reconciliation and validation.
- RECONCILIATION_PENDING: time assurance has recovered, but evidence and policy checks are not complete.
- TIME_CLASSIFIED: a defensible classification was derived from the original receipt interval and applicable deadline.
- DISPOSITION_PENDING: classification exists but revocation, grant, Lease, semantic validation, or other policy checks remain.
- ACCEPTED / REJECTED / AMBIGUOUS: conceptual final result dispositions; exact protocol vocabulary remains subject to coordinated specification.
- PROMOTED: artifact bytes passed all required validation and were atomically made available through an authorized promotion path.

No state name in this section is authorized as a schema enum, HTTP status, response field, database column, or public API value.

## 4. Functional requirements

### FR-001 — Authenticate before durable receipt

The ingress boundary MUST authenticate the submitting principal and verify the binding to the expected task, attempt, grant, audience, and relevant digest context before creating an authoritative authenticated receipt. Failed authentication MUST NOT create an authenticated receipt. Security telemetry for rejected traffic must remain distinguishable from accepted receipt evidence.

### FR-002 — Append-before-ack durability

The system MUST NOT return a durable-receipt acknowledgement until the receipt record and its required integrity metadata have crossed the declared durability boundary. The durability boundary, storage fault model, replication/flush semantics, and acknowledgement point must be documented and demonstrated under crash/failover tests.

### FR-003 — Unique receipt identity

Every accepted ingress receipt MUST receive a globally unique, immutable receipt identity within the defined retention and recovery domain. Uniqueness must survive process restart, replica failover, restore, and retry. Identity generation must not depend solely on an untrusted wall clock.

### FR-004 — Bind receipt to authenticated bytes

The receipt MUST bind the exact authenticated submission bytes or an explicitly specified cryptographic fingerprint of those bytes, together with the relevant task/attempt/grant/lease identifiers and protocol version context. The byte-to-fingerprint procedure, length framing, algorithm, and canonicalization rules must be unambiguous. No normalization or reserialization may silently change the submitted-byte identity.

### FR-005 — Preserve original time-health evidence

The receipt MUST preserve the Controller time-assurance evidence needed to reconstruct the ingress-time uncertainty interval and TIME_SAFE/TIME_UNSAFE determination. Evidence must identify the applicable time-assurance profile/version, source/measurement context, uncertainty bounds, and health state. A later healthy timestamp cannot overwrite the original observation.

### FR-006 — No deadline classification during TIME_UNSAFE

For an ingress classified TIME_UNSAFE, the system MUST defer timely/late/ambiguous deadline classification. It MUST NOT infer timeliness from worker timestamps, client clocks, queue timestamps, recovery time, or an untrusted Controller wall clock.

### FR-007 — Quarantine custody

All submitted artifacts associated with a TIME_UNSAFE receipt MUST remain quarantined. Quarantine MUST enforce access separation from trusted artifact consumers and prevent promotion, execution, indexing, publication, or downstream use before acceptance and validation.

### FR-008 — Lease non-mutation at ingress

The TIME_UNSAFE receipt path MUST NOT consume or terminalize the attempt Lease. It MUST NOT silently invoke CPR Lease Terminalization Option A or B. Any state mutation required to reserve a receipt identity or prevent duplicate processing must be modeled separately and proven not to imply Lease consumption.

### FR-009 — Exact retry idempotency

A retry carrying the same logical receipt identity and exactly matching authenticated-byte binding MUST resolve to the original durable receipt without creating a second independent receipt or changing its original time evidence. The response must accurately distinguish an exact retry from a new receipt.

### FR-010 — Conflicting retry containment

A submission that collides on logical identity but differs in authenticated-byte binding MUST be treated as a conflict. The system MUST preserve evidence of the conflict, MUST NOT overwrite the original receipt, and MUST NOT promote either conflicting payload solely on the basis of retry order. Conflict resolution requires an explicit policy and auditable disposition.

### FR-011 — Replay reservation separation

If a replay reservation is used, it MUST have its own identifier, scope, state transitions, expiry/retention rules, and audit events. It MUST be independently idempotent and recoverable. It MUST NOT be represented as Lease terminalization, successful result acceptance, or artifact promotion.

### FR-012 — Recovery uses original receipt evidence

After time assurance returns to TIME_SAFE, reconciliation MUST evaluate the original receipt record and original time-health evidence. It MUST NOT substitute recovery time for ingress time. If the original uncertainty interval cannot support a defensible classification, the result remains AMBIGUOUS or another explicitly approved non-accepted disposition.

### FR-013 — Deadline interval handling

For a deadline D and preserved receipt interval [t_low, t_high], the proposed conservative rule is:
- definitely timely only when t_high < D;
- definitely late when t_low >= D;
- ambiguous when t_low < D <= t_high.

The interval convention, exclusive/inclusive boundary, clock uncertainty derivation, and deadline source must be coordinated with the adopted time profile and protocol. This rule remains proposed until that coordination is approved.

### FR-014 — Recovery policy rechecks

Before final disposition, reconciliation MUST re-evaluate applicable grant validity, revocation state, task/attempt binding, cancellation precedence, registry/policy version constraints, and any relevant result acceptance conditions. The precedence of events that occurred after receipt but before recovery must be explicit, auditable, and deterministic.

### FR-015 — Crash-safe reconciliation

Reconciliation MUST be idempotent across retries and crashes. Receipt state, disposition decision, Lease interaction (if later authorized by the separate Lease decision), quarantine metadata, and artifact outbox/promotion effects must not diverge silently. If multiple stores are used, a durable outbox or equivalent reconciliation mechanism and repair procedure must be specified.

### FR-016 — Worker-visible response semantics

The worker-facing response MUST distinguish at least:
- authentication failure;
- receipt not durably recorded;
- durable receipt recorded but disposition deferred due to TIME_UNSAFE;
- exact retry of an existing receipt;
- conflicting retry;
- final disposition after reconciliation.

A durable receipt response MUST NOT imply that the result is timely, accepted, or that the Lease has been consumed. Exact status codes and response fields are out of scope until protocol adoption.

### FR-017 — Artifact promotion gate

Artifact promotion MUST require a final accepted disposition, successful content/integrity validation, policy and revocation checks, and an auditable promotion transaction. Quarantined artifacts MUST remain non-consumable if any gate is pending, failed, or ambiguous.

### FR-018 — Auditability

Every state transition and decision MUST record actor/component identity, receipt identity, attempt/grant binding, event type, policy/profile version, causal reference, and integrity-protected evidence sufficient for reconstruction. Audit records must not leak secrets or unnecessary payload content.

### FR-019 — Retention and deletion controls

Receipt metadata, time evidence, security audit records, and artifact bytes MUST have separately specified retention and deletion policies. Retention must cover the maximum retry/recovery/revocation dispute window and must address legal hold, access control, privacy, and secure deletion. Numeric retention periods remain OPEN pending owner and legal/security review.

### FR-020 — Bounded resource use

The receipt and quarantine paths MUST enforce bounded payload sizes, per-principal and per-attempt quotas, pending-receipt limits, retry rates, and storage backpressure. Capacity exhaustion MUST fail safely without falsely acknowledging durable receipt or consuming the Lease.

## 5. Non-functional and security requirements

- **NFR-001 Durability:** demonstrate acknowledged receipt survival under the declared crash and failover model.
- **NFR-002 Consistency:** enforce a single authoritative receipt identity and deterministic idempotency outcome across concurrent ingress replicas.
- **NFR-003 Availability safety:** do not let unbounded TIME_UNSAFE pending state grow without quotas, expiry/retention policy, and operator visibility.
- **NFR-004 Integrity:** detect receipt-record tampering, byte/fingerprint mismatch, truncation, duplication, and out-of-order reconciliation.
- **NFR-005 Least privilege:** ingress, reconciliation, quarantine storage, audit, and promotion components receive only the permissions required for their separate roles.
- **SEC-001 Replay resistance:** exact retries are idempotent; conflicting or replayed attempts cannot overwrite evidence or bypass policy.
- **SEC-002 No confused deputy:** worker-provided timestamps, claims, artifact paths, and provenance are untrusted inputs; they do not authorize classification or promotion.
- **SEC-003 Quarantine isolation:** untrusted artifacts cannot be executed or consumed by privileged components before promotion.
- **SEC-004 Clock degradation:** transitions into/out of TIME_UNSAFE and clock discontinuities are recorded; a return to TIME_SAFE does not retroactively erase uncertainty.
- **SEC-005 DoS containment:** unauthenticated traffic, repeated conflicts, large payloads, and pending-receipt exhaustion cannot force Lease consumption or unbounded resource allocation.
- **SEC-006 Operator controls:** manual adjudication, if ever permitted, requires explicit role authorization, reason, evidence reference, dual control where warranted, and immutable audit trail.

## 6. Acceptance criteria

Acceptance is evidence-based. A criterion is not PASS merely because a document or test exists; the required observable result and retained evidence must be produced.

| ID | Acceptance criterion | Required evidence |
|---|---|---|
| AC-001 | An unauthenticated or incorrectly bound submission creates no authenticated receipt and receives no durable-receipt acknowledgement. | Negative tests, ingress audit trace, storage inspection. |
| AC-002 | A valid authenticated TIME_UNSAFE submission is durably recorded before the worker receives a durable-receipt acknowledgement. | Fault-injection trace proving commit/flush/replication boundary precedes ACK. |
| AC-003 | An acknowledged receipt survives process crash and declared storage-node/failover failures without loss or identity change. | Repeatable crash/failover test report and recovery ledger comparison. |
| AC-004 | Each receipt has a unique immutable identity across concurrent ingress replicas, restart, failover, and restore. | Concurrency and restore tests; uniqueness constraint/evidence. |
| AC-005 | Receipt integrity binds the exact authenticated bytes and the relevant task/attempt/grant context. | Independent test vectors covering length, mutation, truncation, framing, and context substitution. |
| AC-006 | Original clock-health state and uncertainty evidence remain retrievable and unchanged after recovery. | Before/after evidence comparison and tamper-detection test. |
| AC-007 | TIME_UNSAFE ingress produces no timely/late classification, no Lease terminalization, and no artifact promotion. | State-transition trace and Lease/artifact-store before/after snapshots. |
| AC-008 | Submitted artifacts remain inaccessible to trusted consumers while quarantined. | Negative access-control tests across every declared consumer path. |
| AC-009 | Exact retries return the same receipt identity and do not duplicate or rewrite evidence. | Concurrent duplicate submission test and ledger diff. |
| AC-010 | Conflicting retries cannot overwrite the original receipt or cause promotion. | Conflict injection, immutable evidence, quarantine inspection. |
| AC-011 | Replay reservation, if implemented, is separately identifiable and never changes Lease state. | State model, database/transaction trace, negative Lease assertions. |
| AC-012 | Recovery uses the original receipt interval; recovery execution time cannot make an otherwise ambiguous receipt timely. | Clock-shift and delayed-recovery tests with controlled original intervals. |
| AC-013 | Deadline boundary cases are classified according to the adopted interval rule, including exact boundary and interval-straddling cases. | Table-driven vectors tied to approved time profile and deadline semantics. |
| AC-014 | Revocation, grant expiry, cancellation, and deadline expiry during the recovery gap produce deterministic, documented outcomes. | Event-order permutation tests and signed-off precedence matrix. |
| AC-015 | A crash at every reconciliation/outbox boundary is recoverable without double disposition or premature promotion. | Crash matrix, replayable recovery tests, outbox reconciliation evidence. |
| AC-016 | Worker responses distinguish durable receipt from acceptance and Lease consumption. | Contract tests and captured response examples for each response category. |
| AC-017 | No artifact is promoted before accepted disposition and all validation gates pass. | Negative/positive promotion tests and promotion audit record. |
| AC-018 | Retention, deletion, access, and legal-hold behavior are defined and tested without deleting evidence still within the approved dispute/recovery window. | Approved retention schedule, access audit, deletion/hold tests. |
| AC-019 | Payload, retry, pending-receipt, and quarantine quotas prevent unbounded resource growth and never falsely acknowledge receipt. | Load/abuse tests, metrics, and backpressure traces. |
| AC-020 | Every state transition can be reconstructed from integrity-protected audit evidence without exposing credentials or secrets. | End-to-end forensic reconstruction exercise and secret-leak scan. |
| AC-021 | Concurrent receipt, duplicate retry, revocation, and recovery races yield one deterministic outcome and no split-brain receipt state. | Multi-replica race tests and consistency proof/evidence. |
| AC-022 | Manual adjudication, if enabled, is least-privileged, reason-coded, reviewable, and auditable; otherwise the path is demonstrably unavailable. | Authorization tests and audit samples, or disabled-path evidence. |

## 7. Proposed test catalogue — not executed

1. Authentication failure before receipt creation.
2. Grant/attempt/audience binding mismatch.
3. Crash immediately before durable append.
4. Crash after append but before acknowledgement.
5. Crash after acknowledgement and before queue publication.
6. Replica failover during append and during exact retry.
7. Concurrent exact duplicate submissions.
8. Same logical receipt identity with changed bytes.
9. Payload truncation, length-framing mutation, and fingerprint substitution.
10. TIME_UNSAFE clock rollback, jump, source loss, and uncertainty-bound expansion.
11. Recovery after deadline expiry.
12. Recovery after grant expiry or revocation.
13. Original interval definitely timely, definitely late, and straddling deadline.
14. Conflicting cancellation/revocation/recovery event orderings.
15. Crash before and after outbox commit and artifact promotion.
16. Quarantine access attempts from every trusted consumer class.
17. Pending receipt quota exhaustion and storage backpressure.
18. Retention expiry, legal hold, and deletion race.
19. Replay reservation expiry/restart, if that mechanism is adopted.
20. Audit reconstruction after multi-component failure.

These are proposed test cases only. No test harness, runtime, or test execution is authorized by this document.

## 8. Open design decisions and dependencies

- Receipt record fields, encoding, and immutable identity construction.
- Exact authenticated-byte binding and relationship to the existing result-submission fingerprint.
- Durability boundary: local fsync, replicated quorum, transactional log, or another explicitly justified design.
- Receipt-store consistency model and failover/restore guarantees.
- Replay reservation existence, scope, TTL, and conflict policy.
- Worker-visible status codes and retry/backoff semantics.
- Clock evidence format, uncertainty derivation, profile versioning, and trusted source requirements.
- Deadline source and interval boundary adoption.
- Revocation/cancellation precedence during the recovery gap.
- Atomicity boundary among receipt ledger, Lease store, quarantine, outbox, and artifact promotion.
- Retention periods, privacy/legal requirements, operator adjudication policy, and resource quotas.
- CPR Lease terminalization Option A/B remains a separate OPEN owner decision; this document must not pre-empt it.

## 9. Explicit exclusions

This proposal does not:
- select CPR Lease terminalization Option A or B;
- change ODR-001 Model A;
- freeze or amend CPR 0.1.4, PDR-001, TAP 0.1.0, or RRB 0.1.0;
- define a final wire schema, HTTP status, database schema, cryptographic profile, or normative state machine;
- implement a receipt ledger, replay reservation, quarantine, reconciliation worker, outbox, or artifact promotion path;
- authorize workflows, runners, dispatch, credentials, keys, Vault, relay, infrastructure, production execution, tests, or merge.

## 10. Change control and adoption gates

This document is PROPOSED — NOT FROZEN. Adoption requires:
1. owner review of the open design decisions that affect policy or availability;
2. coordinated private/public contract review and parity verification;
3. independent security review of trust boundaries, durability, replay, and recovery;
4. normative specification and schema changes through a separately approved change;
5. executable vectors and test harness design with explicit authorization;
6. implementation authorization scoped separately from documentation approval.

A documentation PASS does not close the conditional selection gates and does not establish runtime readiness.

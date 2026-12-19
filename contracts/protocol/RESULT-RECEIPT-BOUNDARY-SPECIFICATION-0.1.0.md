# Result Receipt Boundary Specification 0.1.0

- Document ID: CWP-RRB-0.1.0
- Status: PROPOSED — NOT FROZEN
- Scope: Public worker shared-contract specification
- Date: 2026-12-19
- Related: CPR 0.1.4; Controller Time Assurance Profile 0.1.0; PDR-001; CAR9

## 1. Purpose

Define the protocol boundary at which a Result submission is considered received for deadline evaluation, deduplication, recovery, and subsequent Lease/result disposition. This document addresses CAR9-002 and supplies requirements for CAR9-003/004. It is a design proposal only.

## 2. Non-goals and authority

This document does not:
- select Lease terminalization Option A or B from CPR 0.1.4;
- decide whether a submission received while controller time is TIME_UNSAFE consumes a Lease;
- authorize schema, PDR, vector, runtime, workflow, database, clock, or infrastructure changes;
- make a Worker timestamp, client timestamp, queue timestamp, or claimed provenance authoritative;
- define a new cryptographic algorithm or replace the CPR 0.1.4 submission fingerprint.

The Controller is the sole authority for receipt-time and disposition. Worker-provided timestamps are untrusted metadata and MUST NOT determine timeliness.

## 3. Terms

- **Authenticated ingress**: the Controller boundary after bounded framing, identity/authentication, and binding to the expected task/attempt/lease/grant context have succeeded.
- **Receipt candidate**: a submission that passed authenticated-ingress checks and has a locally captured receipt event, but whose durable receipt record may not yet be committed.
- **Durable receipt record**: an append-only, crash-recoverable record binding the receipt event to the exact submitted bytes and protocol identities.
- **Receipt event time**: the Controller-observed UTC time associated with the selected authoritative receipt boundary.
- **TIME_SAFE / TIME_UNSAFE**: the time-health states defined by the Controller Time Assurance Profile; uncertainty is not silently treated as zero.
- **Submission fingerprint**: the CPR 0.1.4 fingerprint over exact envelope and manifest bytes. It is the idempotency key for an exact submission, not a substitute for authorization.

## 4. Candidate boundary models — owner decision OPEN

### Model A — durable authenticated-ingress receipt ledger (preferred candidate; NOT SELECTED)

1. Complete bounded framing and authentication at the trusted ingress.
2. Bind the request to the exact envelope bytes, manifest bytes, submission fingerprint, and task/attempt/lease/grant identifiers.
3. Capture a trusted-time interval at this boundary, before asynchronous queueing.
4. Persist an append-only receipt record durably before acknowledging receipt to the sender or treating the submission as accepted for deadline processing.
5. Process the durable record asynchronously; later database contention does not rewrite the ingress receipt time.
6. If durable persistence fails, do not acknowledge receipt and do not claim a durable receipt. A volatile timestamp alone is insufficient after a crash.

Advantages: queue and transaction delay do not turn an already durably recorded timely arrival into a late submission; a durable event can be replayed after process restart. Costs: requires a durable ingress ledger, ordering/retention design, and reconciliation with Lease/outbox state.

### Model B — authoritative database transaction timestamp (NOT SELECTED)

1. Authenticate and validate bounded framing.
2. Enter the transaction that performs idempotency, deadline evaluation, disposition, Lease transition, and outbox write.
3. Capture the authoritative time at a precisely specified point inside the transaction.
4. Commit the receipt/disposition atomically.

Advantages: simpler single-store atomicity and fewer cross-store reconciliation concerns. Costs: queueing, lock waits, and transaction contention can make a network arrival that reached the service earlier appear late; database timestamp semantics and clock assurance must be explicit.

Neither model is adopted by this proposal. A later owner decision must select one and specify exact capture semantics, durability, failover, and recovery.

## 5. Required receipt record

Whichever model is selected, the durable evidence MUST bind at least:
- protocol/version identifier and policy/profile version;
- task_id, attempt_id, lease_id, grant_id, and applicable registry identity;
- authenticated sender/workload identity and authentication key identifier;
- exact envelope and manifest byte lengths and their cryptographic digests;
- CPR 0.1.4 submission fingerprint;
- receipt event identifier and idempotency key;
- receipt UTC interval (lower and upper bounds), time-health state, clock-assurance profile/version, and time-source/measurement evidence reference;
- ingress or transaction boundary identifier, service instance identity, and monotonic correlation metadata where available;
- durable append/commit sequence or transaction identifier;
- resulting processing state and links to quarantine/outbox records.

Do not expose secrets, private key material, or sensitive internal topology in the public Worker contract. The public contract needs only the worker-visible response semantics and opaque receipt correlation identifier, if any.

## 6. Deadline evaluation

1. Use only Controller time evidence from the selected authoritative boundary.
2. Preserve the uncertainty interval. Do not collapse it to a point estimate.
3. For an exclusive deadline D and receipt interval [t_low, t_high]:
   - definitely timely only when t_high < D;
   - definitely late when t_low >= D;
   - boundary-ambiguous when t_low < D <= t_high.
4. The disposition of boundary-ambiguous submissions is an explicit policy gate; fail-closed behavior must be specified without inventing precision.
5. The selected event must be immutable. Queue dequeue, worker response, database retry, or later processing time MUST NOT replace it.
6. If time health is TIME_UNSAFE, ordinary deadline comparison is not sufficient. Route to the explicit TIME_UNSAFE policy in section 8; do not assume the event is timely or late.

These interval rules are proposed for coordination with the Controller Time Assurance Profile and CPR; they are not yet adopted protocol semantics.

## 7. Idempotency, concurrency, and atomicity

- Exact retries with the same submission fingerprint MUST resolve to one logical receipt and one stable disposition; they MUST NOT create multiple Lease transitions or duplicate accepted outbox effects.
- A different fingerprint for the same attempt/lease is a distinct conflicting submission, not an overwrite of the first receipt.
- Concurrent submissions must be serialized by a linearizable uniqueness/transaction boundary or an equivalent proven mechanism.
- Receipt evidence, disposition, Lease transition (if any), and outbox intent must have a recoverable consistency model. If the chosen receipt ledger and Lease database are separate stores, define an explicit reconciliation protocol; do not claim cross-store atomicity without evidence.
- Artifact bytes remain quarantined until Controller validation and the accepted outbox/promotion gate defined by CPR 0.1.4. Receipt is not acceptance, validation, or promotion.
- Crash recovery must distinguish: no durable receipt; durable receipt with no disposition; disposition committed with outbox pending; outbox delivered; and quarantined/validated artifact states.

## 8. TIME_UNSAFE submission handling — owner decision OPEN

A submission authenticated during TIME_UNSAFE must not be silently treated as an ordinary timely result. The design must choose and document one coherent disposition model, including the Lease consequence:
- **Quarantine without Lease mutation**: retain durable evidence and bytes, mark disposition pending, and reconcile after time assurance recovers. Specify replay prevention and whether the same attempt may resubmit.
- **Durable receipt, deferred Lease decision**: record the event and evidence but defer deadline/terminalization until a trusted-time decision is possible. Specify how the original event is evaluated and how duplicate/replay submissions are blocked.
- **Consume/terminalize under a conservative rule**: only if the owner explicitly accepts the availability/DoS trade-off and defines the rule; this MUST NOT be inferred from CPR Option A or B.

The options above are design alternatives, not selected behavior. A later decision must address process crash, recovery, revocation during the unsafe interval, deadline expiry during recovery, duplicate submission, and artifact quarantine. No Worker claim can override Controller time health.

## 9. ACTIVE attempt behavior during time degradation

The protocol must distinguish:
- an attempt that is already ACTIVE when the Controller enters TIME_UNSAFE;
- a new activation request while TIME_UNSAFE;
- cancellation/revocation received during TIME_UNSAFE;
- a result submission received during TIME_UNSAFE;
- recovery to TIME_SAFE.

The existing CPR 0.1.4 proposal requires online activation and blocks new activations when revoked; this document does not alter it. The owner must specify whether an ACTIVE attempt is paused, allowed to continue under bounded policy, or cancelled, and how the Worker learns the decision. Cancellation precedence, result quarantine, and recovery reconciliation must be deterministic and auditable. Do not invent a worker-visible status code in this document.

## 10. Recovery and retention requirements

- Durable receipt evidence must survive process restart and be replayable without changing the original event time.
- Recovery must be idempotent and safe under repeated restarts.
- Unresolved receipt records must be discoverable and reconciled against Lease state, revocation state, quarantine, and outbox state.
- Retention, privacy, deletion, and audit-access controls must be specified before implementation.
- A receipt record must not become an indefinite artifact store; payload bytes and evidence metadata need separately defined retention policies.

## 11. Proposed acceptance criteria (documentation-level)

- [ ] Owner selects Model A or Model B and approves exact capture semantics.
- [ ] Receipt evidence schema and canonical byte/digest binding are coordinated with CPR/PDR and both repositories.
- [ ] Trusted-time interval and TIME_UNSAFE semantics are adopted consistently.
- [ ] Boundary-ambiguous deadline behavior is explicit.
- [ ] Lease A/B decision remains explicit and is not inferred from receipt model.
- [ ] TIME_UNSAFE submission/ACTIVE-attempt behavior is deterministic.
- [ ] Idempotency, concurrency, crash recovery, outbox, and quarantine transitions have executable test vectors.
- [ ] Public/private parity and public-safety review pass.
- [ ] Independent security review and separate implementation authorization are obtained.

## 12. Test scenarios to formalize later

1. Authenticated ingress just before deadline; delayed queue processing after deadline.
2. Ingress after deadline; fast database commit.
3. Receipt uncertainty interval wholly before, wholly after, and straddling exclusive deadline.
4. Ledger/transaction persistence failure before acknowledgement.
5. Crash after durable receipt but before Lease disposition.
6. Crash after disposition commit but before outbox delivery.
7. Same fingerprint retried concurrently and after restart.
8. Different fingerprint submitted for the same attempt.
9. TIME_UNSAFE at ingress; recovery before and after deadline.
10. TIME_UNSAFE begins while an attempt is ACTIVE; cancellation and result race.
11. Revocation occurs between receipt and final disposition.
12. Artifact remains quarantined through all unresolved/error paths.

These are scenario requirements only; no executable vectors or tests are claimed.

## 13. Open decisions and disposition

| ID | Severity | Decision / finding | State |
|---|---|---|---|
| RRB-001 | HIGH | Select authoritative receipt boundary (Model A or B) | OPEN |
| RRB-002 | HIGH | Define TIME_UNSAFE receipt and Lease disposition | OPEN |
| RRB-003 | MEDIUM | Define interval-straddling deadline policy | OPEN |
| RRB-004 | MEDIUM | Define ACTIVE-attempt behavior during time degradation | OPEN |
| RRB-005 | MEDIUM | Define durable recovery/reconciliation across receipt, Lease, quarantine, and outbox | OPEN |
| RRB-006 | MEDIUM | Define retention and audit-access requirements | OPEN |

CAR9-002 maps to RRB-001; CAR9-003 maps to RRB-002 and RRB-005; CAR9-004 maps to RRB-004. CAR8-001..005 remain open. No prior finding is closed solely by authoring this proposal.

## 14. Change control

This document is PROPOSED — NOT FROZEN. Any adoption requires explicit owner review and coordinated updates to the private control-plane and public-worker contract. PDR-001, CPR 0.1.4, schemas, vectors, runtime, and infrastructure remain unchanged by this specification.

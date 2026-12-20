# Durable Receipt Ledger Design 0.1.0

- Document ID: CWP-DRLD-0.1.0
- Status: PROPOSED — NOT FROZEN
- Scope: public Worker contract-alignment design proposal; documentation only
- Date: 2026-12-19
- Related decisions: ODR-001 Model A (OWNER-SELECTED — CONDITIONAL); ODR-002 Alternative A (OWNER-SELECTED — CONDITIONAL)
- Related requirements: ODR-002-REQUIREMENTS-AND-ACCEPTANCE-CRITERIA-0.1.0
- This document does not select a storage engine, replication topology, quorum, cloud provider, retention period, or Lease terminalization option.

## 1. Purpose and decision boundary

Specify the design obligations for a durable authenticated-ingress receipt ledger that can preserve exact submission evidence before acknowledgement, survive the failures in scope, and support deterministic deferred reconciliation when Controller time is unsafe.

This proposal operationalizes neither the ledger nor any protocol. It does not amend PDR-001, CPR 0.1.4, TAP, RRB, schemas, wire contracts, or executable test vectors.

Owner-selected conditional decisions:
- ODR-001 Model A: durable authenticated-ingress receipt ledger.
- ODR-002 Alternative A: preserve authenticated TIME_UNSAFE ingress evidence, quarantine bytes, defer deadline classification and final disposition; reconcile using original evidence after recovery.
- CPR Lease terminalization Option A/B remains a separate OPEN owner decision. Receipt persistence or replay reservation MUST NOT silently choose it.

## 2. Terms and distinct state domains

- Submission: the exact received envelope and manifest byte sequences plus transport/authentication context.
- Receipt: a durable ledger record proving that a specific authenticated submission was accepted by the receipt boundary.
- Receipt identity: unique identifier for one ledgered ingress event; not interchangeable with task_id, attempt_id, lease_id, grant_id, or result ID.
- Fingerprint: cryptographic digest over the exact authenticated bytes and the explicitly specified framing/context. Exact algorithm and preimage remain to be coordinated with the protocol.
- Replay reservation: idempotency/conflict control associated with a receipt/fingerprint. It is not Lease consumption.
- Quarantine: isolated storage/state for received bytes and derived artifacts pending authoritative disposition.
- Disposition: later Controller decision about acceptance, rejection, or continued deferral.
- Promotion: controlled release of validated artifacts from quarantine.
- ACK: worker-visible response that means only what the selected receipt boundary contract explicitly guarantees.

The following are independent facts and MUST NOT be collapsed into one status: authentication succeeded; receipt durably committed; replay key reserved; deadline classified; result accepted; Lease terminalized; artifacts validated; artifacts promoted.

## 3. Design invariants

DRL-I01 — Append-before-ACK: a success/receipt ACK is forbidden until the receipt and all evidence required to recover it have crossed the chosen durability boundary.

DRL-I02 — Exact-byte binding: receipt identity and fingerprint bind the exact authenticated submission bytes. Parsing and re-serialization MUST NOT replace the received-byte evidence.

DRL-I03 — Unique identity: every accepted ingress event has a collision-resistant or transactionally unique receipt identity, with uniqueness enforced by the authoritative store.

DRL-I04 — Idempotent retry: retry of the same authenticated bytes under the same idempotency scope resolves to the same receipt outcome; conflicting bytes under that scope are detected and never overwrite the original.

DRL-I05 — TIME_UNSAFE deferral: receipt persistence may proceed only if the durability boundary is healthy; no deadline classification, Lease terminalization, or artifact promotion occurs at TIME_UNSAFE ingress.

DRL-I06 — Original evidence: reconciliation uses the original receipt evidence and clock-health evidence. Recovery time MUST NOT substitute for ingress time.

DRL-I07 — Fail closed: uncertain durability, split-brain, missing evidence, unverifiable byte binding, or ambiguous time evidence prevents success acknowledgement, acceptance, and promotion as applicable.

DRL-I08 — Separation of concerns: receipt commit, replay reservation, Lease transition, disposition, and artifact promotion have distinct state and auditable transitions.

DRL-I09 — No trust by assertion: worker-supplied receipt IDs, timestamps, provenance, or durability claims are untrusted inputs; only Controller-authenticated ledger evidence is authoritative.

DRL-I10 — Boundedness: payload sizes, pending receipts, retries, deduplication records, quarantine bytes, and reconciliation work require explicit quotas and back-pressure.

DRL-I11 — Least privilege: receipt writer, reader, reconciler, quarantine store, and artifact promoter receive only the permissions needed for their role. Public Worker has no direct ledger or private storage authority.

DRL-I12 — Auditability: every state transition and administrative intervention is attributable, ordered, and retained according to an approved policy without logging secrets or unnecessary payload content.

## 4. Logical record model (proposal)

A receipt record should minimally identify:
- schema/version and record type;
- receipt_id and idempotency scope/key;
- task_id, attempt_id, lease_id, grant_id where authenticated and available;
- authenticated principal/key identity and verification result reference;
- exact-byte lengths and cryptographic fingerprints for each bound component;
- immutable reference(s) to quarantined bytes, with integrity verification metadata;
- ingress boundary identifier and a monotonic ledger sequence/commit position;
- receipt-time evidence: UTC estimate/interval, clock-health profile/version, uncertainty and health state; do not claim a precise instant when only an interval is supported;
- durable commit evidence and storage durability class actually achieved;
- initial processing state and append-only transition references;
- correlation IDs for outbox/reconciliation events.

Do not store private signing keys, bearer credentials, reusable secrets, or unrestricted worker-provided claims in the receipt record. Avoid duplicating large payloads in the ledger; store them in quarantine under an immutable content-addressed or otherwise integrity-checked reference, but only if the receipt and payload durability relationship is proven.

The canonical record encoding, field names, digest preimage, identity generation, retention fields, and schema versioning are OPEN design items. This model is not a wire schema.

## 5. Logical lifecycle

1. Receive bounded request bytes; enforce transport limits before expensive parsing.
2. Authenticate the submission and bind the authenticated identity to the exact received bytes.
3. Derive a stable idempotency scope and fingerprint from a specified, versioned algorithm.
4. Atomically detect an existing same-key/same-fingerprint receipt, an existing same-key/different-fingerprint conflict, or a new ingress.
5. For a new ingress, durably persist the receipt and the referenced quarantined bytes (or a recoverable durable staging record) before issuing a receipt ACK.
6. If time is TIME_UNSAFE, mark disposition deferred; do not classify deadline timeliness or mutate/terminalize the Lease.
7. Emit an idempotent reconciliation/outbox signal. The signal is not the source of truth; the ledger is.
8. When dependencies recover, reconcile using original receipt evidence, current revocation/grant/cancellation facts, and explicit precedence rules.
9. Record disposition and any Lease transition through the separately approved state machine and atomicity/reconciliation design.
10. Validate artifacts in quarantine. Promotion occurs only after accepted disposition and successful independent validation.
11. Retain/delete receipt metadata and payload bytes under separate, approved policies; preserve audit evidence required for dispute and legal hold.

Any failure before step 5's durability boundary MUST NOT produce a success ACK. A response indicating pending/unknown must not imply durable receipt unless that guarantee has been met.

## 6. Durability boundary and topology candidates

No topology is selected. Evaluate at least these candidates against the same failure model:

A. Single-node durable commit
- Possible meaning: local storage commit with documented fsync/journal and device guarantees.
- Strength: simpler ordering and operational model.
- Risks: host/device loss, zone loss, failover availability, backup/restore point-in-time gap.
- Not sufficient for a claimed host-loss or zone-loss guarantee unless independent durable copies exist.

B. Synchronous replicated commit
- Possible meaning: ACK only after the configured replica set/quorum confirms durable commit.
- Strength: can reduce acknowledged-write loss under a stated replica failure model.
- Risks: availability/latency trade-offs, correlated failures, quorum misconfiguration, split-brain, false assumptions about what replica ACK means.
- Requires documented quorum, failure-domain independence, fencing, consistency, and recovery evidence.

C. Asynchronous replication
- Possible meaning: local commit ACK followed by replication.
- Strength: potentially better latency/availability.
- Risk: acknowledged receipts can be lost on primary failure before replication catches up.
- Cannot satisfy zero acknowledged-write-loss across primary failover unless ACK semantics explicitly disclose the RPO and owner accepts it. It is not automatically compatible with ODR-001's proof gate.

D. Durable append log plus separate payload/quarantine store
- Strength: explicit append ordering and replayable transition history.
- Risks: cross-store atomicity, orphaned payloads, dangling references, compaction, backup consistency, and replay correctness.
- Requires a proven protocol for staging, commit markers, recovery scans, and orphan cleanup.

E. Transactional database with payload stored inline or in an integrated object store
- Strength: possible atomic metadata/state transitions; operationally familiar.
- Risks: external object storage is not transactionally atomic with database commits; large payload handling and retention may complicate transactions.
- Requires an explicit outbox/inbox or staging protocol where atomicity is not native.

A topology is acceptable only after its durability semantics, acknowledged-write loss bound, failure domains, consistency guarantees, failover fencing, restore behavior, and evidence are stated precisely. “Highly available”, “replicated”, “persistent”, and “durable” are not acceptance evidence.

## 7. ACK contract candidates

ACK semantics are OPEN and must be explicit in a future wire contract:
- RECEIPT_DURABLE: ledger and recoverable payload evidence committed to the selected durability boundary; does not mean accepted, timely, Lease-consumed, or promoted.
- RECEIPT_PENDING: request is still processing or durability is not yet proven; client must not treat it as durable.
- RETRY_SAME_REQUEST: no authoritative receipt was committed; retry must preserve the exact idempotency scope and bytes.
- CONFLICT: same idempotency scope is already bound to different authenticated bytes; never overwrite.
- REJECTED_AUTHENTICATION: authentication failed; no authenticated receipt is created.
- UNAVAILABLE: service cannot determine or guarantee receipt outcome; client retries with the same idempotency scope and exact bytes.

A timeout after commit but before ACK is resolved by retry lookup, not by creating a second logical receipt. Do not expose a worker-visible “accepted” status merely because a receipt exists.

## 8. Idempotency, concurrency, and split-brain

- Enforce a unique constraint over the selected idempotency scope/key at the authoritative consistency boundary.
- Compare the complete fingerprint and relevant authenticated identity on duplicate lookup.
- Same key + same fingerprint: return the original receipt outcome; do not append a second logical receipt.
- Same key + different fingerprint: record/return conflict; preserve the first receipt unchanged.
- Concurrent duplicate requests must serialize at the authoritative uniqueness boundary.
- A failover leader must be fenced from writing after losing authority. Epoch/term/leader-generation design is OPEN.
- A stale replica must never independently ACK a receipt as durable.
- If the system cannot establish a single authoritative writer or linearizable uniqueness, stop ACKing and quarantine/hold for reconciliation.
- Do not let replay-reservation expiry permit a second receipt while an earlier receipt can still be reconciled or disputed.

## 9. Cross-store atomicity and recovery

The ledger is the source of truth. Outbox events, queues, indexes, caches, and worker notifications are derived and rebuildable.

If receipt metadata and payload bytes are in separate stores, define a crash-safe sequence such as:
- durable payload staging with immutable ID and integrity digest;
- ledger append that references the staged payload;
- durable commit marker/transaction linking the receipt and payload;
- ACK only after the agreed commit boundary;
- recovery scanner that detects incomplete stages, missing payloads, dangling references, and orphaned bytes;
- idempotent completion or quarantine of incomplete records;
- deletion only after proving no live receipt, reconciliation, audit, or legal-hold reference remains.

This is an illustrative pattern, not a mandated implementation. The exact sequence must be proven for the chosen stores.

## 10. Failure matrix

| Failure | Required behavior before ACK | Required behavior after ACK | Evidence / acceptance gate |
|---|---|---|---|
| Process crash before durable commit | No durable-success ACK | Retry may create one receipt | AC: no phantom receipt |
| Crash after commit, before ACK | ACK may be lost; retry lookup returns same receipt | Never create duplicate logical receipt | AC: exact idempotency |
| Host loss before replication | Depends on declared durability class; do not claim stronger RPO | Recover or explicitly expose accepted-write loss bound | AC: host-loss test |
| Replica/quorum unavailable | Do not ACK if selected boundary cannot be met | Preserve prior committed receipts; back-pressure new ingress | AC: quorum loss |
| Network partition | Only authoritative side may commit/ACK; fence other side | Reconcile without split-brain or duplicate identity | AC: partition/fencing |
| Stale leader resumes | Reject writes/ACKs from stale epoch | Preserve single-writer history | AC: stale-writer rejection |
| Duplicate same bytes concurrently | One logical receipt; all retries resolve consistently | Same receipt/fingerprint outcome | AC: concurrency/idempotency |
| Same key, different bytes | No overwrite; return conflict | Preserve original evidence and audit conflict | AC: conflict immutability |
| Payload store succeeds, ledger fails | No durable-success ACK; stage is recoverable/orphan-cleanable | Recovery safely completes or quarantines | AC: cross-store crash |
| Ledger succeeds, payload reference missing | Do not ACK unless payload recoverability is proven | Quarantine record; block disposition/promotion | AC: referential integrity |
| Outbox publish fails | Receipt remains authoritative; ACK only if ledger+payload boundary met | Rebuild/retry outbox idempotently | AC: outbox replay |
| Reconciler crashes mid-transition | No duplicate irreversible transition | Resume from ledger and idempotency key | AC: crash matrix |
| TIME_UNSAFE at ingress | Persist evidence if boundary healthy; no time decision/Lease mutation | Deferred reconciliation using original evidence | ODR-002 ACs |
| Clock evidence absent/corrupt | Do not claim timely/late; hold/quarantine | Owner-defined adjudication; no inferred recovery timestamp | AC: evidence fail-closed |
| Revocation races with receipt/recovery | Preserve receipt; do not decide from arrival order alone | Apply explicitly versioned precedence/linearization rule | AC: revocation race |
| Deadline expires during outage | Preserve original receipt evidence | Classify only after evidence and approved interval rules are available | AC: deadline recovery |
| Backup restore rolls back ledger | No ACK on unverified restored authority | Detect rollback/sequence regression; reconcile from independent evidence | AC: restore/rollback |
| Storage corruption detected | Stop success ACKs and promotion for affected scope | Isolate, restore, verify fingerprints, audit loss | AC: corruption recovery |
| Retention job races with reconciliation | Protect live references and legal holds | Delete only under approved coordinated policy | AC: retention race |
| Quota exhaustion / overload | Back-pressure or reject before claiming durable receipt | Preserve already acknowledged receipts; bound queue growth | AC: bounded resources |
| Credential/key rotation | Verify against valid historical key metadata | Preserve verifiability without retaining private keys | AC: key lifecycle |
| Operator manual repair | No silent mutation | Dual-control or approved attributable repair; append audit record | AC: operator audit |

## 11. Security and abuse considerations

- Receipt endpoint is a resource-exhaustion target; bound body size, concurrent authentication, hash cost, pending work, per-principal rate, and quarantine capacity.
- Authenticate before allocating expensive durable payload resources where protocol permits, but preserve exact bytes and avoid parser differentials.
- Do not trust worker timestamps, claimed receipt IDs, or claimed storage confirmations.
- Protect against duplicate storms, conflicting-key attacks, oversized payloads, decompression bombs, path traversal in artifact names, and malicious content in quarantine.
- Separate service identities and credentials by component; public Worker receives no ledger write credential.
- Encrypt data at rest and in transit where applicable; key custody/rotation are separate security decisions.
- Audit metadata access and administrative actions; do not place secrets or full sensitive payloads in general logs.
- Define tenant isolation and prevent receipt ID enumeration or cross-tenant idempotency collisions.
- Treat backup, replication, metrics, traces, and dead-letter queues as data stores with the same classification/retention obligations.

## 12. Operational requirements and metrics

Before any deployment design is approved, define:
- durability class and acknowledged-write RPO for each failure domain;
- receipt commit latency and ACK latency percentiles;
- pending/quarantined receipt count and oldest age;
- payload-to-ledger reference integrity failures;
- duplicate and conflict rates;
- replication lag, quorum health, leader epoch/fencing events;
- reconciliation backlog, retry count, and oldest unresolved receipt;
- storage utilization, quota pressure, retention backlog;
- backup age, restore test results, sequence/rollback alarms;
- clock-health evidence availability and TIME_UNSAFE duration.

Metrics must avoid exposing payloads, secrets, or high-cardinality unbounded identifiers. Alerts and SLO thresholds are OPEN; no numeric values are invented here.

## 13. Backup, restore, retention, and deletion

- Backup must preserve a consistent recoverable relationship among ledger records, quarantined bytes, integrity metadata, and required outbox/transition state.
- Restore must detect stale snapshots, sequence regression, missing payload objects, and duplicated receipt IDs before resuming ACKs.
- A restore rehearsal must prove recovery point/time claims and replay safety.
- Receipt metadata and payload bytes may have different retention schedules, but metadata needed to prove an acknowledged receipt cannot be deleted while the receipt remains operationally or legally relevant.
- Deletion must be reference-aware and auditable; legal hold and incident preservation override routine deletion only under approved policy.
- Retention periods, jurisdiction, deletion guarantees, backup expiry, and legal-hold authority remain OPEN.

## 14. Required proof package before design approval

1. Chosen topology and explicit failure model.
2. Definition of “durable commit” at every storage layer.
3. Append-before-ACK sequence and proof that ACK follows the boundary.
4. Unique receipt identity and idempotency concurrency proof.
5. Exact-byte fingerprint specification and test vectors.
6. Split-brain prevention, leader fencing, and failover evidence.
7. Cross-store atomicity/recovery design, if applicable.
8. Crash matrix with fault-injection tests at every persistence boundary.
9. Backup/restore, rollback, corruption, and disaster-recovery evidence.
10. Quota, back-pressure, retention, deletion, and access-control policy.
11. Worker-visible response contract and retry rules.
12. Independent security review and public/private contract parity review.

## 15. Open owner/system decisions

- DRL-DEC-001: storage/topology candidate and failure domains.
- DRL-DEC-002: durability boundary and acknowledged-write RPO.
- DRL-DEC-003: synchronous vs asynchronous replication and quorum semantics.
- DRL-DEC-004: receipt identity and idempotency scope.
- DRL-DEC-005: exact-byte fingerprint preimage and algorithm coordination.
- DRL-DEC-006: ledger/payload co-location vs separate stores.
- DRL-DEC-007: ACK contract and timeout/retry behavior.
- DRL-DEC-008: leader fencing and failover authority.
- DRL-DEC-009: outbox and reconciliation atomicity.
- DRL-DEC-010: backup, restore, retention, deletion, and legal hold.
- DRL-DEC-011: quotas, back-pressure, per-principal limits, and operator controls.
- DRL-DEC-012: evidence required to close ODR-001 and ODR-002 conditional gates.

No candidate is selected by this document. Do not infer a choice from examples or recommendations.

## 16. Explicit non-goals and status

- No database, log, object store, cloud, region, provider, replication factor, quorum, or numeric SLO selected.
- No normative protocol or wire status chosen.
- No schema, PDR, CPR, TAP, RRB, or test-vector changes.
- No CPR Lease terminalization Option A/B selection.
- No runtime, workflow, runner, credential, Vault, relay, infrastructure, production, dispatch, or data collection.
- No tests or fault injection executed.
- No merge, main-branch change, or freeze.
- Status remains PROPOSED — NOT FROZEN.

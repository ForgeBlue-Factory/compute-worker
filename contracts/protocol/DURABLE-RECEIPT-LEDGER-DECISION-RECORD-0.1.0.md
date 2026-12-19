# Durable Receipt Ledger Decision Record 0.1.0

- Document ID: CWP-DRL-DR-0.1.0
- Status: PROPOSED — OWNER DECISIONS OPEN — NOT FROZEN
- Scope: public Worker contract-alignment decision register; documentation only
- Date: 2026-12-19
- Parent design: `specs/protocol/DURABLE-RECEIPT-LEDGER-DESIGN-0.1.0.md`
- Related decisions: ODR-001 Model A and ODR-002 Alternative A, both OWNER-SELECTED — CONDITIONAL
- Independent decision: CPR Lease terminalization Option A/B remains OPEN and is not affected here.

## 1. Purpose

This record converts the twelve open design decisions in DRLD 0.1.0 into explicit decision items. Each item lists candidate options, evaluation criteria, material trade-offs, required evidence, and a non-binding engineering assessment.

This document is not a decision by the owner. Every DRL-DEC item remains OPEN until an authorized owner explicitly selects an option, defers it with named evidence, or rejects the decision scope. No recommendation in this document constitutes approval.

## 2. Decision protocol

For each item, record:
- decision ID and exact scope;
- options considered, including “defer / insufficient evidence”;
- constraints and acceptance criteria;
- operational and security trade-offs;
- evidence required before selection;
- selected option, rationale, approver, date, and conditions (only after explicit owner action).

Allowed owner dispositions:
- SELECT option X, with rationale and any conditions;
- DEFER, naming the evidence or dependency and its owner;
- REJECT, with rationale and replacement scope.

Silence, implementation convenience, a prototype, or a recommendation is not approval. A decision may not silently change ODR-001, ODR-002, CPR 0.1.4, PDR-001, or Lease terminalization semantics.

## 3. Global constraints

1. A success receipt ACK must not precede the selected durability boundary.
2. Receipt persistence is not result acceptance, deadline classification, Lease terminalization, or artifact promotion.
3. TIME_UNSAFE ingress follows ODR-002 Alternative A: preserve authenticated evidence and quarantine; defer classification/disposition; no Lease terminalization at ingress.
4. Reconciliation uses original receipt and clock-health evidence, never recovery time as a substitute.
5. Exact authenticated bytes must remain bound to the receipt; parsing/re-serialization cannot replace byte evidence.
6. Same idempotency scope and same bytes resolve to one logical receipt; conflicting bytes cannot overwrite it.
7. Public Worker has no direct access to private ledger or quarantine storage.
8. Fail closed on uncertain durability, split-brain, missing/corrupt evidence, or unresolved time classification.
9. Quotas and back-pressure must protect availability without silently deleting acknowledged receipts.
10. CPR Lease terminalization Option A/B remains an independent owner decision.
11. No provider, database, replication factor, quorum, numeric RPO/RTO, SLO, retention period, or legal policy is selected by this record.

## 4. Decision summary

| Decision | Scope | Candidate space | Status |
|---|---|---|---|
| DRL-DEC-001 | Storage topology | Single-node, sync replicated, async replicated, append log + payload store, transactional store, defer | OPEN |
| DRL-DEC-002 | Durability boundary / acknowledged-write loss | Local durable commit, quorum commit, explicitly bounded RPO, defer | OPEN |
| DRL-DEC-003 | Replication and quorum semantics | None, synchronous quorum, asynchronous, hybrid, defer | OPEN |
| DRL-DEC-004 | Receipt identity and idempotency scope | Server-generated ID + scoped key, client key with server binding, compound identity, defer | OPEN |
| DRL-DEC-005 | Exact-byte fingerprint | Hash/framing profile and authenticated context binding | OPEN |
| DRL-DEC-006 | Payload placement | Inline, same transactional domain, separate quarantine store, staged dual-store | OPEN |
| DRL-DEC-007 | ACK and retry contract | Durable ACK, pending/unknown, retry/conflict/unavailable semantics | OPEN |
| DRL-DEC-008 | Leader authority and fencing | Single writer, epoch/fencing token, consensus-backed authority, defer | OPEN |
| DRL-DEC-009 | Outbox and reconciliation atomicity | Transactional outbox, append-log replay, idempotent reconciliation, defer | OPEN |
| DRL-DEC-010 | Backup, restore, retention, deletion | Consistent snapshots, coordinated backup, purpose-based retention, defer | OPEN |
| DRL-DEC-011 | Quotas and back-pressure | Per-principal and global quotas, reserved capacity, overload response | OPEN |
| DRL-DEC-012 | Proof package and conditional-gate closure | Verification evidence required for ODR-001/002 | OPEN |

## 5. Detailed decision records

### DRL-DEC-001 — Storage topology

**Question:** What logical storage topology is authoritative for the receipt ledger and the evidence required to recover a receipt?

**Options**
- A. Single-node durable store. Simplest consistency model; acknowledged-write survival is limited by the node/device failure model unless independent copies are synchronously established.
- B. Synchronously replicated store. A receipt is ACK-eligible only after the selected replica/quorum durability condition is met.
- C. Asynchronously replicated store. May improve latency/availability, but acknowledged-write loss is possible within the replication lag unless the ACK boundary waits for replication.
- D. Append-only ledger plus separate quarantine/payload store. Strong event-history model, but requires a proven cross-store commit/recovery protocol.
- E. Transactional database with payload inline or in an integrated transactional domain. Potentially simpler metadata atomicity; large payload and external object-store boundaries still require analysis.
- F. Defer pending workload, failure-domain, provider, and cost evidence.

**Evaluation criteria:** failure domains, acknowledged-write loss bound, linearizable uniqueness, failover fencing, cross-store consistency, restore behavior, throughput/latency, operator complexity, data residency, cost, portability, least privilege.

**Trade-offs / risks:** “replicated” is not equivalent to durable; asynchronous replication can lose acknowledged writes; a single node can be adequate only for an explicitly narrow failure model; separate payload stores introduce dangling-reference and orphan-cleanup failure modes.

**Evidence required:** architecture diagram; failure model; write/ACK sequence; documented commit semantics; concurrency and partition proof; backup/restore test; cost and operational burden estimate; independent review.

**Non-binding assessment:** Do not choose topology before DRL-DEC-002 defines the required acknowledged-write loss bound and DRL-DEC-008 defines authority/fencing.

**Status:** OPEN. No topology selected.

### DRL-DEC-002 — Durability boundary and acknowledged-write loss

**Question:** What exact event allows the Controller to claim that a receipt is durable and return a durable receipt ACK?

**Options**
- A. Local durable commit, with the claim limited to the documented local device/host failure model.
- B. Synchronous replica/quorum durable commit, with the claim limited to the explicitly defined independent failure domains.
- C. Bounded acknowledged-write loss (non-zero RPO), explicitly disclosed and accepted by the owner. This may conflict with the desired semantics of ODR-001 and requires explicit reconsideration rather than assumption.
- D. No durable ACK until evidence is sufficient; return pending/unavailable and retry safely.
- E. Defer until workload and service objectives are known.

**Evaluation criteria:** zero-loss or bounded-loss requirement; durability semantics of storage API; fsync/journal/device cache behavior; replica independence; ACK ordering; crash/power-loss semantics; recovery point; restore rollback detection.

**Trade-offs / risks:** Stronger durability generally costs latency and availability. A promise of zero acknowledged-write loss cannot be made from an API label or replication setting alone.

**Evidence required:** precise commit boundary; storage vendor/product guarantees; fault-injection at each boundary; abrupt power/process/host failure tests; failover and restore evidence; explicit RPO statement.

**Non-binding assessment:** Until selected, system must not claim stronger durability than it can demonstrate. If the boundary cannot be proven, do not issue a success receipt ACK.

**Status:** OPEN. No RPO/RPO=0 commitment selected.

### DRL-DEC-003 — Replication and quorum semantics

**Question:** If replication is used, what consistency and acknowledgement rule governs receipt durability?

**Options**
- A. No replication; rely on a narrowly documented local failure model and separate backup.
- B. Synchronous replication with a defined quorum and independent failure domains.
- C. Asynchronous replication with explicitly accepted lag/loss semantics and no stronger ACK claim.
- D. Hybrid: synchronous commit across a minimum safety set, asynchronous additional copies for disaster recovery.
- E. Defer pending topology and failure-domain analysis.

**Evaluation criteria:** quorum intersection; correlated failure; network partition; replica lag; write availability; fencing; membership change; reconfiguration safety; restore consistency; operator complexity.

**Trade-offs / risks:** Quorum can reduce write availability during partitions. “Two replicas” does not prove independence. Async replicas do not protect acknowledged writes not yet copied.

**Evidence required:** quorum protocol and configuration; failure-domain map; partition and stale-member tests; reconfiguration/failover procedure; measured replication lag; restore rehearsal.

**Non-binding assessment:** Avoid choosing a replica count before failure domains and ACK boundary are defined.

**Status:** OPEN. No quorum or replication mode selected.

### DRL-DEC-004 — Receipt identity and idempotency scope

**Question:** Which values uniquely identify an ingress receipt and determine whether a retry is the same logical submission?

**Options**
- A. Controller-generated receipt ID plus an idempotency key scoped to authenticated principal and task attempt.
- B. Client-provided idempotency key, cryptographically/transactionally bound to authenticated principal, task/attempt/grant, and exact-byte fingerprint.
- C. Compound deterministic identity derived from authenticated context and exact bytes, with collision handling and privacy review.
- D. Hybrid: server-generated receipt ID as primary identity and scoped client key/fingerprint as retry lookup key.
- E. Defer pending threat model and API contract.

**Evaluation criteria:** collision resistance; cross-tenant isolation; replay semantics; key entropy; retention; privacy; lookup consistency; key rotation; duplicate concurrency; conflicting payload detection.

**Trade-offs / risks:** Client keys can be reused or guessed; pure content-derived identity can leak equality and may conflate distinct intentional submissions; server IDs alone do not provide retry idempotency.

**Evidence required:** exact uniqueness constraints; threat analysis; concurrent duplicate/conflict tests; key scope and lifetime policy; enumeration/privacy assessment.

**Non-binding assessment:** Keep receipt ID distinct from task_id, attempt_id, lease_id, grant_id, and result ID. A server-generated primary receipt ID plus separately scoped idempotency binding is a plausible candidate, not selected.

**Status:** OPEN.

### DRL-DEC-005 — Exact-byte fingerprint and authenticated context

**Question:** What versioned fingerprint construction binds the receipt to exact envelope/manifest bytes and the authenticated context?

**Options**
- A. Separate SHA-256 digests for each exact byte component plus a versioned framed aggregate digest.
- B. One digest over a length-delimited concatenation of all exact bytes and explicitly named context fields.
- C. A standard canonical representation digest, only if the protocol explicitly chooses semantic rather than original-byte identity. This is not equivalent to exact-byte binding and must not be substituted silently.
- D. Defer until the wire/authentication contract and cryptographic review are complete.

**Evaluation criteria:** exact byte preservation; unambiguous framing; domain separation; algorithm agility; collision resistance; parser independence; authenticated identity binding; compatibility with existing CPR digest proposals.

**Trade-offs / risks:** Ambiguous concatenation creates collisions at the framing level even when the hash is sound. Canonicalization can erase byte-level distinctions and must not replace original-byte evidence.

**Evidence required:** normative preimage specification; byte-level test vectors; cross-language implementations; malformed/duplicate-field cases; cryptographic review; compatibility mapping to CPR 0.1.4 digest proposals.

**Non-binding assessment:** Preserve exact raw bytes and version the fingerprint format. Do not select or redefine the canonical preimage in this record.

**Status:** OPEN.

### DRL-DEC-006 — Payload and quarantine placement

**Question:** Where are exact submission bytes and artifacts stored relative to ledger metadata?

**Options**
- A. Inline in the same transactional record/store.
- B. Same database/storage transaction domain with documented atomicity.
- C. Separate quarantine/object store with immutable IDs and integrity digests.
- D. Staged dual-store protocol with durable staging, ledger reference, commit marker, recovery scanner, and orphan cleanup.
- E. Defer pending payload size, sensitivity, and transaction capability evidence.

**Evaluation criteria:** atomicity; payload size; transaction limits; durability alignment; encryption; access control; content-addressing privacy; retention; deletion; orphan recovery; cost.

**Trade-offs / risks:** Inline payload increases transaction and database pressure. Separate stores introduce cross-store atomicity and dangling references. Content-addressed naming may reveal equality unless scoped/protected.

**Evidence required:** maximum payload profile; storage transaction guarantees; staging/crash matrix; access-control matrix; restore consistency test; retention/deletion proof.

**Non-binding assessment:** No receipt ACK until both ledger and referenced bytes are recoverable under the chosen durability boundary. Do not assume database commit makes an external object durable.

**Status:** OPEN.

### DRL-DEC-007 — ACK, pending, timeout, and retry contract

**Question:** What worker-visible response semantics distinguish durable receipt from pending or unknown outcome?

**Options**
- A. Explicit durable receipt ACK only after commit; separate pending, conflict, authentication rejection, and unavailable outcomes.
- B. Asynchronous receipt token: immediate pending response, later query for durable status; only the later status may assert durability.
- C. Synchronous ACK with bounded timeout and same-key retry lookup; unknown outcome remains unknown until authoritative lookup.
- D. Defer wire-level response names/status codes while preserving the semantic distinction.

**Evaluation criteria:** no false durability claim; retry safety; client simplicity; timeout ambiguity; information leakage; status endpoint abuse; backwards compatibility.

**Trade-offs / risks:** A synchronous API may hold connections during replication. An asynchronous API requires status polling and token protection. A timeout does not prove that commit failed.

**Evidence required:** state machine; wire examples; timeout-after-commit tests; duplicate retry tests; authentication/privacy review; worker client behavior.

**Non-binding assessment:** Semantics must distinguish RECEIPT_DURABLE from ACCEPTED. A timeout after commit must resolve through same-key lookup, not a second receipt.

**Status:** OPEN. No wire status code or endpoint selected.

### DRL-DEC-008 — Leader authority, split-brain, and fencing

**Question:** How does the system ensure only one authoritative writer can commit and ACK receipts?

**Options**
- A. Single writer with infrastructure-enforced failover exclusion.
- B. Epoch/term-based leader with monotonically increasing fencing tokens checked by every write path.
- C. Consensus-backed authority/membership with fencing at the storage boundary.
- D. Managed database/service guarantees, but only if their single-writer and failover semantics are documented and independently verified.
- E. Defer until topology is selected.

**Evaluation criteria:** stale leader exclusion; partition behavior; clock independence; token monotonicity; storage enforcement; failover automation; operator recovery; rollback resistance.

**Trade-offs / risks:** Application-only leader flags are insufficient if stale processes can still write. Consensus does not automatically fence external payload stores.

**Evidence required:** formal state/sequence model; partition and stale-leader fault tests; fencing-token enforcement evidence; failover and operator runbook; independent review.

**Non-binding assessment:** Every storage write path, including quarantine reference commit, must reject stale authority. Stop ACKs if authority cannot be proven.

**Status:** OPEN. No leader protocol selected.

### DRL-DEC-009 — Outbox, replay reservation, and reconciliation atomicity

**Question:** How are receipt commits linked to asynchronous reconciliation without losing or duplicating transitions?

**Options**
- A. Transactional outbox in the same transaction as the receipt.
- B. Append-only receipt log as source of truth; rebuildable consumer offsets and idempotent reconciliation.
- C. Explicit inbox/outbox with idempotent transition keys across separate stores.
- D. Single transactional authority for receipt, replay reservation, and disposition metadata where feasible.
- E. Defer pending selected store capabilities.

**Evaluation criteria:** crash recovery; exactly-once effect vs at-least-once delivery; replay reservation lifecycle; transition ordering; revocation/deadline races; observability; operational repair.

**Trade-offs / risks:** “Exactly once” transport is not assumed; design for at-least-once delivery plus idempotent effects. Separate stores increase reconciliation complexity. Replay reservation is never Lease consumption.

**Evidence required:** transition state machine; transaction boundaries; crash/replay tests; duplicate/out-of-order event tests; revocation/deadline race tests; repair audit.

**Non-binding assessment:** Ledger is source of truth; queues/events are rebuildable. Never infer Lease terminalization from receipt or replay reservation.

**Status:** OPEN.

### DRL-DEC-010 — Backup, restore, retention, deletion, and legal hold

**Question:** What policies preserve proof of acknowledged receipt while limiting data retention and exposure?

**Options**
- A. Coordinated backups of ledger, payloads, and required transition/outbox state with tested consistent restore.
- B. Ledger backup plus separately versioned payload backup, joined by immutable references and integrity verification.
- C. Replication plus point-in-time recovery and immutable audit export; replication is not a backup substitute.
- D. Purpose-based metadata/payload retention with separate schedules and legal-hold controls.
- E. Defer until data classification, jurisdiction, and legal requirements are known.

**Evaluation criteria:** recovery point/time; deletion guarantees; privacy; data residency; audit needs; legal hold; cost; backup encryption/key lifecycle; restore rollback detection.

**Trade-offs / risks:** Long retention increases exposure and cost; short retention can destroy evidence needed to prove an ACK. Replicas may reproduce deletion/corruption and are not sufficient as backups.

**Evidence required:** data inventory/classification; retention schedule; legal/privacy review; backup consistency proof; restore rehearsal; deletion and legal-hold tests.

**Non-binding assessment:** Separate metadata from payload retention only if referential integrity and proof obligations remain satisfied. No retention period is proposed here.

**Status:** OPEN.

### DRL-DEC-011 — Quotas, back-pressure, and overload behavior

**Question:** How are bounded storage and compute resources protected under normal load and abuse?

**Options**
- A. Per-principal quotas plus global hard limits and explicit retryable overload response.
- B. Per-tenant quotas, global capacity reserve for recovery/administration, and staged admission control.
- C. Queue-based admission with bounded pending receipts and back-pressure before durable acceptance.
- D. Hybrid controls: request/body limits, concurrency limits, storage quotas, rate limits, quarantine caps, and reconciliation budgets.
- E. Defer numeric values pending workload and threat data.

**Evaluation criteria:** fairness; abuse resistance; recovery headroom; acknowledged receipt preservation; noisy-neighbor isolation; overload visibility; cost; false rejection.

**Trade-offs / risks:** A global cap alone enables one tenant to exhaust capacity. Aggressive per-principal limits can reject legitimate bursts. Never evict acknowledged receipts to make room.

**Evidence required:** workload envelope; abuse model; capacity model; load tests; overload behavior tests; quota bypass review; operator override audit.

**Non-binding assessment:** Adopt layered quota categories as a requirement, but defer numeric thresholds and specific policy.

**Status:** OPEN.

### DRL-DEC-012 — Proof package and closure of ODR conditional gates

**Question:** What evidence is sufficient to move ODR-001 and ODR-002 from conditional owner selections toward protocol approval?

**Options**
- A. Evidence-first gate: no normative protocol update until all critical proof items pass independent review.
- B. Staged gate: approve a limited protocol profile with explicit residual risks and prohibited failure claims; implementation remains blocked.
- C. Defer until independent reviewer, threat model, and target deployment constraints are identified.

**Minimum proof package**
1. Append-before-ACK proof at the selected durability boundary.
2. Unique receipt identity and same-key/same-bytes idempotency proof.
3. Same-key/different-bytes conflict immutability.
4. Exact-byte fingerprint preimage and cross-language test vectors.
5. Host/process/power failure tests before and after commit and before/after ACK.
6. Replication partition, stale leader, failover fencing, and restore/rollback tests.
7. Payload/ledger cross-store crash and orphan recovery tests, if separate.
8. TIME_UNSAFE ingress preservation and original clock-evidence reconciliation.
9. Revocation, grant expiry, cancellation, deadline, and outbox race tests.
10. Worker-visible durable/pending/unknown/retry/conflict contract tests.
11. Quota exhaustion, retention, deletion, and legal-hold tests.
12. Independent security and operational review, plus public/private contract parity.

**Trade-offs / risks:** A staged approval can normalize unresolved risks unless limitations are explicit and machine-enforced. A full gate delays implementation but protects the receipt guarantee.

**Non-binding assessment:** Evidence-first is the safer default for a system whose core promise depends on durable receipt proof. The owner must explicitly accept any staged residual-risk path.

**Status:** OPEN. No closure criterion has been formally approved.

## 6. Cross-decision dependencies

- DEC-001 depends on DEC-002 and DEC-008.
- DEC-002 depends on DEC-001 and DEC-003.
- DEC-003 depends on DEC-001, DEC-002, and failure-domain mapping.
- DEC-004 and DEC-005 must be coordinated; the fingerprint must not be used as an unscoped identity.
- DEC-006 depends on DEC-001, DEC-002, and DEC-009.
- DEC-007 depends on DEC-002, DEC-004, and DEC-006.
- DEC-008 depends on DEC-001 and DEC-003.
- DEC-009 depends on DEC-001, DEC-004, DEC-006, and the separately approved Lease semantics.
- DEC-010 depends on DEC-001, DEC-006, data classification, and legal/privacy review.
- DEC-011 depends on workload envelope, abuse model, and recovery reserve.
- DEC-012 depends on all prior decisions and independent evidence.

Recommended sequencing is a dependency order, not an implied selection: define failure model and durability claim first; then topology/authority; then identity/fingerprint/payload; then ACK/reconciliation; then operational controls and proof closure.

## 7. Decision status register

| ID | Current status | Owner selection | Required next evidence |
|---|---|---|---|
| DRL-DEC-001 | OPEN | None | Failure model, topology comparison, cost/operations |
| DRL-DEC-002 | OPEN | None | Exact durability boundary and acknowledged-write RPO |
| DRL-DEC-003 | OPEN | None | Quorum/replication semantics and failure-domain evidence |
| DRL-DEC-004 | OPEN | None | Identity scope, uniqueness and replay threat analysis |
| DRL-DEC-005 | OPEN | None | Exact preimage, algorithm, test vectors and crypto review |
| DRL-DEC-006 | OPEN | None | Payload size, transaction guarantees and cross-store recovery |
| DRL-DEC-007 | OPEN | None | ACK state machine and retry/timeout tests |
| DRL-DEC-008 | OPEN | None | Single-writer authority and fencing evidence |
| DRL-DEC-009 | OPEN | None | Outbox/reconciliation atomicity and race tests |
| DRL-DEC-010 | OPEN | None | Data classification, legal review, backup/restore evidence |
| DRL-DEC-011 | OPEN | None | Workload envelope, quotas and overload tests |
| DRL-DEC-012 | OPEN | None | Independent proof package and gate acceptance |

## 8. Explicit separation from existing owner decisions

- ODR-001 Model A remains OWNER-SELECTED — CONDITIONAL.
- ODR-002 Alternative A remains OWNER-SELECTED — CONDITIONAL.
- This record does not reverse, broaden, or make unconditional either selection.
- CPR Lease terminalization Option A/B remains independently OPEN. Receipt commit and replay reservation are not Lease terminalization.
- No changes to PDR-001, CPR 0.1.4, TAP, RRB, ODR decision brief, schemas, wire contract, or test vectors are authorized by this document.

## 9. Scope and implementation boundary

- Documentation and decision analysis only.
- No storage product, cloud provider, database, replication mode, quorum, numeric RPO/RTO/SLO, retention duration, or legal policy selected.
- No cryptographic profile, fingerprint preimage, schema, wire status, or protocol behavior frozen.
- No runtime, workflow, runner, dispatch, credential, key, Vault, relay, infrastructure, production, or data collection.
- No tests or fault injection executed.
- No main-branch change, merge, or freeze.
- Status remains PROPOSED — OWNER DECISIONS OPEN — NOT FROZEN.

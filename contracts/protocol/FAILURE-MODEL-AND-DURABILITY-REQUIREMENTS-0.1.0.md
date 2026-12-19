# Failure Model & Durability Requirements 0.1.0

Document ID: CWP-FMD-0.1.0

Status: PROPOSED — OWNER PARAMETERS OPEN — NOT FROZEN
Class: Architecture-neutral requirements proposal
Scope: Durable authenticated-ingress receipt ledger and its evidence/reconciliation path
Related decisions: ODR-001 Model A (OWNER-SELECTED — CONDITIONAL); ODR-002 Alternative A (OWNER-SELECTED — CONDITIONAL); DRL-DEC-001..012 (OPEN); CPR Lease terminalization Option A/B (OPEN)

## 1. Purpose

This document defines the failure domains, data classes, durability questions, acknowledgement constraints, recovery expectations, and evidence needed before the proposed Durable Receipt Ledger can be accepted. It is a requirements decomposition, not a storage design or deployment decision.

The governing intent is to preserve authenticated-ingress evidence before acknowledging receipt, quarantine submitted content, and defer final disposition when controller time is unsafe. Recovery must use the original durable receipt and original clock-health evidence. Authentication, durable receipt, deadline classification, result acceptance, Lease terminalization, and artifact promotion remain distinct events.

## 2. Normative posture and terminology

The terms MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY express proposed requirement strength for review; they do not make this document an accepted normative protocol.

- **Acknowledged receipt**: the Controller has returned a positive receipt acknowledgement under a future, explicitly selected ACK contract.
- **Durable**: survives the failure domain(s) explicitly named by the owner-approved durability profile; the word alone does not imply host, disk, zone, or regional survival.
- **Receipt evidence**: authenticated request bytes or their securely bound representation, unique receipt identity, fingerprint, ingress/authentication facts, and clock-health evidence.
- **Quarantine**: non-promoted storage/state for content awaiting disposition.
- **RPO**: maximum tolerable loss window for a defined data class and failure scope.
- **RTO**: maximum tolerable recovery time for a defined service and failure scope.
- **Fencing**: a mechanism preventing a former or partitioned authority from continuing to commit authoritative state.
- **Unknown outcome**: the caller cannot determine whether a request was durably committed, acknowledged, or lost; retries must be safe and idempotent.

A durability claim MUST name the data class, failure scope, acknowledgement point, and recovery evidence. “Highly available”, “persistent”, “replicated”, or “zero loss” without those qualifiers is insufficient.

## 3. In-scope data classes

| Data class | Examples | Principal integrity concern |
|---|---|---|
| R1 — Receipt identity and decision metadata | receipt ID, task/attempt/grant binding, fingerprint, authenticated principal, ingress evidence reference | uniqueness, authenticity, ordering, non-equivocation |
| R2 — Original time evidence | clock-health state, uncertainty bounds, source/measurement references, capture metadata | provenance, immutability, conservative interpretation |
| R3 — Quarantined payload | exact authenticated request bytes or recoverable immutable payload reference | byte integrity, confidentiality, retention |
| R4 — Replay/conflict reservation | idempotency key, fingerprint, reservation state | duplicate suppression, conflict detection, fencing |
| R5 — Reconciliation/outbox state | pending disposition, retry cursor, durable event identity | no lost transition, idempotent replay |
| R6 — Accepted-result and artifact promotion metadata | acceptance decision, validation evidence, promotion reference | no premature promotion, auditability |
| R7 — Audit and operational evidence | operator action, recovery event, integrity check, backup/restore result | completeness, tamper evidence, privacy |

The owner must decide whether each class is stored together or separately. A payload reference is not durable merely because its metadata is durable. Cross-store references require integrity binding, lifecycle coordination, and recovery proof.

## 4. Failure domains and proposed treatment

The table is a decision framework, not a promise that every failure must be tolerated. The owner must explicitly select the tolerated scope for each data class.

| Failure domain | Representative failure | Questions that must be resolved | Minimum evidence before claiming tolerance |
|---|---|---|---|
| F1 Process | crash, kill, panic, OOM, restart between append and ACK | Which writes survive? Can a retry discover the committed receipt? | deterministic crash-point tests around every state transition |
| F2 Host | host loss, kernel failure, power loss, inaccessible local volume | Is local durable commit sufficient? Which data classes may be lost? | host-loss simulation or documented platform evidence; recovery and integrity verification |
| F3 Disk/device | media error, controller cache loss, filesystem corruption, volume detach | What does “fsync/commit” guarantee on the selected platform? | device/volume failure evidence, checksums, backup restore, corruption detection |
| F4 Network partition | client/controller split, replica partition, delayed/duplicated messages | Which node may ACK or commit? What happens to uncertain writes? | partition tests, fencing proof, retry/idempotency and split-brain tests |
| F5 Availability Zone | zone outage, zone isolation, control-plane dependency outage | Must receipts survive zone loss? Is service continuity required or only data recovery? | zone-failure evidence, failover exercise, RPO/RTO measurements |
| F6 Regional disaster | region unavailable or data-plane destruction | Is cross-region survival required? Which records/payloads replicate and how? | restore/failover rehearsal, integrity reconciliation, documented recovery objectives |
| F7 Operator/configuration | accidental deletion, bad migration, credential or policy error | Can destructive changes be detected/reversed? Who may restore or purge? | access review, immutable audit, restore rehearsal, separation of duties |
| F8 Logical/application | bug, malformed state transition, compromised service, bad deployment | Can replication faithfully copy corruption? Can invalid transitions be contained? | invariant checks, independent validation, rollback/replay plan, adversarial tests |

Process survival does not imply host survival; host survival does not imply device survival; replication does not by itself prove consistency or recoverability. Disaster recovery and high availability are separate objectives.

## 5. Acknowledgement and durability boundary

The owner-selected ODR-001 Model A requires a durable authenticated-ingress receipt ledger, conditionally. Therefore a future positive ACK MUST NOT be sent before the owner-approved durability boundary has been crossed for all data necessary to reconstruct the receipt decision.

At minimum, the ACK contract must specify:
1. whether R1 and R2 are durably committed before ACK;
2. whether R3 bytes or an immutable, verified payload reference are durable before ACK;
3. whether the receipt fingerprint binds the exact authenticated bytes;
4. whether the receipt identity is unique and retry-safe;
5. what failure scopes the commit survives;
6. how the caller distinguishes committed, rejected, and unknown outcomes;
7. what happens if the commit succeeds but the ACK is lost;
8. whether the durability guarantee changes during degraded replication or failover.

A local process buffer, userspace queue, unflushed file, volatile cache, or unconfirmed asynchronous replica MUST NOT be described as durable unless the owner explicitly accepts the corresponding loss window. An ACK-after-local-commit design may be valid only if the owner accepts and documents the host/device failure exposure. A quorum ACK may improve failure tolerance but requires a defined quorum, membership, commit index, fencing, and degraded-mode policy.

No ACK semantics, status code, timeout, retry count, storage engine, replication topology, or quorum size is selected here.

## 6. Proposed data-loss and recovery objectives

For each R1–R7 data class and each F1–F8 failure domain, the owner must record:
- tolerated failure(s);
- maximum accepted loss (RPO), including whether zero loss is required;
- maximum restoration/recovery time (RTO);
- whether service must remain available or may fail closed;
- whether acknowledged records may ever be lost;
- whether unacknowledged/unknown-outcome records may be lost;
- integrity and completeness checks required after recovery;
- dependencies and evidence source.

RPO and RTO are owner policy parameters, not inferred defaults. A zero-RPO claim requires a precise acknowledgement boundary and evidence that every acknowledged record survives the named failure scope. A zero-RTO claim is not assumed. If the owner has not selected an objective, the corresponding claim remains unverified and the system must not silently advertise a stronger guarantee.

## 7. Recovery and consistency requirements

The following are proposed requirements for review:

- REC-001: Recovery MUST reconstruct receipt identity, authenticated-byte binding, original time evidence, quarantine reference, and reconciliation state without substituting recovery-time facts for ingress-time facts.
- REC-002: Recovery MUST be idempotent. Replaying a recovery action must not create a second logical receipt or contradictory terminal disposition.
- REC-003: A crash between durable append and ACK MUST yield a discoverable committed receipt or a safely retryable unknown outcome; it MUST NOT create an untraceable acknowledged receipt.
- REC-004: A lost ACK after successful commit MUST be handled by the same receipt identity/fingerprint rules as an ordinary retry.
- REC-005: Conflicting bytes presented under an existing idempotency identity MUST be detected and quarantined as a conflict; they MUST NOT overwrite the original receipt.
- REC-006: Split-brain prevention MUST ensure at most one authoritative writer for each consistency domain, or provide an equivalent linearizable conflict-resolution proof.
- REC-007: Failover MUST fence the old authority before the new authority accepts writes or ACKs.
- REC-008: Outbox/reconciliation recovery MUST not lose a committed state transition between stores. If atomic transactions are unavailable, durable intent, idempotent consumers, and reconciliation evidence are required.
- REC-009: Payload and metadata restore MUST verify reference integrity, exact-byte fingerprint, and retention/deletion consistency.
- REC-010: Recovery MUST preserve audit evidence of the failure, selected recovery path, operator intervention, integrity checks, and unresolved ambiguity.
- REC-011: If original time evidence is missing, corrupt, or outside the approved assurance bounds, the system MUST fail closed and retain the item in quarantine for explicit adjudication; it MUST NOT infer timeliness.
- REC-012: Recovery MUST define how revocation, grant expiry, cancellation, deadline expiry, and outbox replay interact without changing the owner-selected ODR-002 semantics.

## 8. Degraded-mode policy

The design must distinguish at least:
- normal operation;
- reduced redundancy but still within approved durability guarantees;
- no quorum / loss of authoritative writer;
- uncertain commit outcome;
- time assurance unsafe;
- payload store unavailable;
- metadata store unavailable;
- backup/replica lag beyond approved bounds;
- recovery or restore in progress.

For every mode, specify whether new ingress is accepted, whether a positive ACK is permitted, whether existing receipts can be read, whether reconciliation may proceed, and what the caller sees. Fail closed where the approved guarantee cannot be maintained. No implicit “best effort” ACK is permitted.

ODR-002 Alternative A remains in force as a conditional owner selection: TIME_UNSAFE ingress is durably evidenced and quarantined, with final disposition deferred. This document does not redefine that decision. CPR Lease terminalization Option A/B remains a separate OPEN decision.

## 9. Backup, restore, retention, and deletion

A backup is not a recovery capability until restoration has been rehearsed and verified. The owner must decide backup frequency, immutability, encryption/key custody, geographic separation, retention, legal hold, deletion propagation, and restoration authority.

Required evidence should include:
- backup inventory and coverage for R1–R7;
- point-in-time consistency or a documented cross-store reconciliation method;
- restore tests for metadata and payload together;
- fingerprint and reference-integrity verification;
- replay/outbox reconstruction checks;
- deletion and legal-hold behavior;
- access logs and separation of duties;
- measured restore duration and data-loss window.

Replication is not a substitute for backup: logical deletion or corruption may replicate. Backup is not a substitute for high availability: restore may exceed the service interruption objective.

## 10. Security and privacy constraints

- Durability MUST NOT weaken authentication, authorization, least privilege, or tenant/workload isolation.
- Quarantined bytes remain untrusted and MUST NOT be executable or promoted by virtue of being stored durably.
- Encryption at rest/in transit, key custody, rotation, revocation, and backup-key recovery require explicit design and evidence; no algorithm or provider is selected here.
- Replicas, backups, logs, and support tooling inherit the data classification and access restrictions of the source data.
- Retention and deletion must account for copies, replicas, backups, legal holds, and audit metadata without silently breaking receipt integrity.
- Public worker components receive no private ledger or Vault access under this proposal.
- Operational recovery actions require attributable authorization and tamper-evident audit.

## 11. Acceptance evidence package

Before any durability claim or implementation approval, assemble an evidence package containing:
1. owner-approved failure-scope matrix for R1–R7 × F1–F8;
2. explicit RPO/RTO and availability objectives, with rationale;
3. ACK boundary and unknown-outcome contract;
4. storage/replication consistency model and fencing design;
5. crash-point and retry/idempotency test results;
6. process, host, device, partition, zone, and disaster recovery evidence for every claimed scope;
7. backup/restore rehearsal results and integrity checks;
8. cross-store/outbox reconciliation and split-brain test results;
9. security, privacy, retention, access-control, and key-recovery review;
10. monitoring, alerting, operator runbooks, and degraded-mode behavior;
11. independent review and traceability from each requirement to evidence.

Documentation-only review is not evidence that these tests passed. A vendor/platform statement is supporting evidence, not a substitute for testing the actual configuration and data path.

## 12. Open owner decisions

The following remain OPEN and require explicit owner disposition:
- which of F1–F8 must be tolerated for each R1–R7 data class;
- whether acknowledged receipts may ever be lost under any named failure;
- RPO/RTO and availability objectives by data class and failure scope;
- whether a positive ACK requires local durable commit, synchronous quorum, or another boundary;
- whether reduced redundancy permits ingress/ACK or requires fail-closed behavior;
- required zone and regional disaster tolerance;
- backup frequency, retention, legal hold, deletion and restore objectives;
- consistency and fencing model, including partition behavior;
- what unknown-outcome response and retry contract is acceptable;
- acceptable evidence standard and independent reviewer.

No values or options above are selected by this document. The owner may ACCEPT a proposed requirement, SELECT an alternative, DEFER pending named evidence, or REJECT with rationale. Silence is not approval.

## 13. Relationship to existing decisions and exclusions

- ODR-001 Model A remains OWNER-SELECTED — CONDITIONAL.
- ODR-002 Alternative A remains OWNER-SELECTED — CONDITIONAL.
- DRL-DEC-001..012 remain OPEN; this document supplies failure/durability inputs and does not resolve them.
- CPR Lease terminalization Option A/B remains independently OPEN.
- This document does not freeze or amend CPR, PDR-001, TAP, RRB, ODR, schemas, wire contracts, or test vectors.
- No database, cloud, storage provider, topology, quorum, replication mode, numeric RPO/RTO/SLO, retention period, cryptographic profile, ACK status, or operational policy is selected.
- No executable tests, fault injection, benchmark, restore rehearsal, runtime, workflow, runner, credential, Vault, relay, infrastructure, production change, or merge is authorized or performed.
- No main branch is modified. Public content must remain free of private endpoints, secrets, internal identifiers, and confidential operational details.

## 14. Review checklist

- [ ] Every data class has an explicit loss/tolerance policy.
- [ ] Every failure domain has a named recovery and evidence requirement.
- [ ] ACK is tied to a defined durability boundary.
- [ ] Unknown outcomes and retries are safe and idempotent.
- [ ] Split-brain and failover fencing are specified.
- [ ] RPO/RTO are owner-selected, not inferred.
- [ ] Backup and restore are independently verified.
- [ ] Degraded-mode behavior is fail-closed where guarantees cannot be met.
- [ ] ODR-001 and ODR-002 conditional decisions are preserved.
- [ ] CPR Lease A/B remains independent and OPEN.
- [ ] Public/private parity and public-safety review are complete.
- [ ] Independent assurance and executable evidence are obtained before implementation.

## 15. Change control

Any future change that selects an owner parameter, changes ACK semantics, claims a new failure tolerance, or alters receipt/recovery behavior requires a separately recorded decision, impact analysis, cross-repository parity review, and explicit authorization. This proposal itself grants no implementation authority.

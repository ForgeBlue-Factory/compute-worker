# Durability Acceptance Matrix 0.1.0

Document ID: CWP-DAM-0.1.0

Status: PROPOSED — OWNER ACCEPTANCE OPEN — NOT FROZEN
Class: Requirements traceability and acceptance-evidence matrix
Scope: Durable authenticated-ingress receipt ledger, quarantine, and recovery path

## 1. Purpose

This matrix converts Failure Model & Durability Requirements 0.1.0 into explicit owner decisions and verifiable acceptance evidence. It is a planning and traceability artifact only. It does not claim that any failure is currently tolerated or that any test has passed.

The matrix covers seven data classes (R1–R7) against eight failure domains (F1–F8), yielding 56 owner acceptance cells. Every cell remains OPEN until the owner selects the required tolerance and an evidence-backed acceptance disposition.

## 2. Governing rules

1. **No inferred durability:** a data class is not considered protected against a failure domain merely because it is replicated, backed up, or described as durable.
2. **ACK gate:** no positive receipt ACK may precede the owner-approved durability boundary for all evidence needed to reconstruct the receipt. The boundary and its failure scope are still undecided.
3. **Acknowledged-data invariant:** once an ACK has been issued, the system must meet the owner-approved survival guarantee for that ACK class and failure scope. If it cannot prove that guarantee, it must not issue new positive ACKs.
4. **Fail-closed interim posture:** while a cell is OPEN, do not claim tolerance. If the system cannot prove the required boundary, block new ingress acknowledgement and preserve any recoverable evidence for adjudication. This is a conservative design constraint, not an owner selection of a permanent availability policy.
5. **Unknown outcome:** a timeout or lost ACK does not prove that the receipt was not committed. Retries must use the same identity/fingerprint rules and must not overwrite conflicting bytes.
6. **No time substitution:** TIME_UNSAFE receipt handling follows ODR-002 Alternative A conditionally. Recovery-time facts must not replace original ingress-time evidence.
7. **Separation:** receipt persistence, replay reservation, deadline classification, result acceptance, Lease terminalization, and artifact promotion are separate states.
8. **Evidence before claim:** acceptance requires reproducible test artifacts, configuration identity, observed results, integrity checks, and independent review appropriate to the claimed failure scope.

## 3. Data-class and failure-domain keys

### Data classes

| Key | Data class | Minimum integrity property |
|---|---|---|
| R1 | Receipt identity and decision metadata | Unique, authenticated, immutable binding to task/attempt/grant and fingerprint |
| R2 | Original time and clock-health evidence | Authentic provenance, immutable capture, conservative interpretation |
| R3 | Quarantined request payload | Exact-byte integrity, confidentiality, recoverable reference |
| R4 | Replay/conflict reservation | No duplicate logical receipt; conflicting bytes cannot overwrite |
| R5 | Reconciliation/outbox state | No lost committed transition; idempotent replay |
| R6 | Acceptance and artifact-promotion metadata | No premature acceptance/promotion; traceable validation |
| R7 | Audit and operational evidence | Attributable, tamper-evident, sufficiently complete records |

### Failure domains

| Key | Failure domain | Representative acceptance challenge |
|---|---|---|
| F1 | Process | Crash, kill, OOM, restart at every commit/ACK/state boundary |
| F2 | Host | Host loss, kernel panic, power loss, inaccessible local volume |
| F3 | Disk/device | Media failure, cache loss, corruption, detach, filesystem failure |
| F4 | Network partition | Client/replica partition, delayed/duplicated messages, split brain |
| F5 | Availability Zone | Zone loss or isolation and dependent-service outage |
| F6 | Regional disaster | Region loss, destruction, or prolonged unavailability |
| F7 | Operator/configuration | Accidental deletion, bad configuration/migration, unauthorized action |
| F8 | Logical/application | Software defect, invalid transition, compromised service, replicated corruption |

## 4. 7 × 8 owner acceptance matrix

Legend:
- **OPEN** = owner must explicitly decide whether this data class must survive this failure domain and under what conditions.
- **FC** = interim fail-closed posture applies while the cell is OPEN; this is not a permanent availability decision.
- No cell is PASS, ACCEPTED, or IMPLEMENTED.

| Data class | F1 Process | F2 Host | F3 Device | F4 Partition | F5 Zone | F6 Region | F7 Operator | F8 Logical |
|---|---|---|---|---|---|---|---|---|
| R1 Receipt identity/metadata | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC |
| R2 Original time evidence | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC |
| R3 Quarantined payload | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC |
| R4 Replay/conflict reservation | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC |
| R5 Reconciliation/outbox | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC |
| R6 Acceptance/promotion metadata | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC |
| R7 Audit/operational evidence | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC | OPEN / FC |

### Required disposition for each of the 56 cells

For each R×F cell, the owner must record:
- tolerance: REQUIRED / NOT REQUIRED / CONDITIONAL / DEFERRED;
- permitted loss: none, bounded loss, or explicitly accepted loss window;
- whether acknowledged records must survive;
- whether unacknowledged/unknown-outcome records may be lost;
- recovery mode: automatic, operator-assisted, restore, or fail closed;
- integrity/reconciliation checks;
- target RPO and RTO, or explicit statement that no objective is set;
- evidence reference and reviewer;
- final disposition: ACCEPT / SELECT ALTERNATIVE / DEFER WITH EVIDENCE / REJECT WITH RATIONALE.

No default tolerance is implied by the matrix.

## 5. Acceptance criteria

All criteria below are proposed. They are not yet executed or accepted.

### Matrix completeness and ownership

- DAM-AC-001: All seven data classes and eight failure domains are represented; exactly 56 distinct R×F cells are tracked.
- DAM-AC-002: Every cell has an explicit owner disposition; blank, inferred, or inherited dispositions are rejected.
- DAM-AC-003: Every REQUIRED or CONDITIONAL cell names the survival guarantee and the exact failure scope.
- DAM-AC-004: Every DEFERRED cell names the missing evidence, accountable owner, and review trigger.
- DAM-AC-005: Every NOT REQUIRED cell records the accepted loss/exposure and its rationale.
- DAM-AC-006: No documentation or dashboard describes an OPEN cell as protected, tested, or accepted.

### ACK and receipt integrity

- DAM-AC-007: Positive ACK is impossible before the selected durable boundary is satisfied for R1, R2, and the R3 bytes or an immutable integrity-verified payload reference.
- DAM-AC-008: A crash at every append/commit/ACK boundary yields a discoverable committed receipt or a safely retryable unknown outcome.
- DAM-AC-009: Loss of ACK after commit followed by exact retry returns a consistent outcome without creating a second logical receipt.
- DAM-AC-010: Conflicting bytes under an existing idempotency identity cannot overwrite the original receipt and are recorded as conflict evidence.
- DAM-AC-011: An acknowledged receipt survives every failure scope explicitly accepted for its data class.
- DAM-AC-012: The system blocks positive ACK when the configured durability guarantee is degraded or cannot be proven.

### Time evidence, replay, and reconciliation

- DAM-AC-013: R2 survives every owner-required failure scope with provenance and integrity verifiable after recovery.
- DAM-AC-014: TIME_UNSAFE ingress remains durably evidenced and quarantined; no deadline classification or Lease terminalization is inferred at ingress.
- DAM-AC-015: Recovery uses the original receipt and clock-health evidence, never recovery-time substitution.
- DAM-AC-016: Replay/conflict reservation remains distinct from Lease terminalization and is idempotent across retries and failover.
- DAM-AC-017: Outbox/reconciliation replay cannot lose or duplicate a committed logical transition.
- DAM-AC-018: Revocation, grant expiry, cancellation, deadline expiry, and recovery races have deterministic, auditable outcomes consistent with accepted protocol decisions.

### Failover, restore, and audit

- DAM-AC-019: Partition/failover tests prove a single authoritative writer or equivalent linearizable behavior, with old authority fenced before new writes/ACKs.
- DAM-AC-020: Backup/restore recovers all owner-required data classes and verifies cross-store references, fingerprints, and state consistency.
- DAM-AC-021: Restore tests cover corruption and logical deletion scenarios; replication alone is not accepted as backup evidence.
- DAM-AC-022: Operator actions, recovery decisions, and integrity checks are attributable and tamper-evident.
- DAM-AC-023: RPO/RTO measurements are recorded per accepted data class/failure scope and do not exceed owner-approved objectives.
- DAM-AC-024: Degraded-mode tests verify that ingress, ACK, read, reconciliation, and promotion behavior match the approved mode policy.
- DAM-AC-025: Public/private contract and matrix parity is verified, and the public copy contains no private endpoints, credentials, or confidential evidence.
- DAM-AC-026: Independent reviewer sign-off is recorded for each HIGH-risk durability claim before protocol freeze or implementation approval.

## 6. Failure-domain evidence plan

| Failure domain | Proposed test/evidence family | Minimum evidence artifact |
|---|---|---|
| F1 | Crash injection before/after append, durable commit, ACK, outbox, and promotion | Fault-point inventory, reproducible test logs, recovered state and fingerprints |
| F2 | Host termination/loss and restart on a replacement host | Host-loss record, recovery timeline, data-class integrity report |
| F3 | Volume detach/corruption/cache-loss simulation and restore | Device/volume test record, checksum report, verified restore output |
| F4 | Network partition, delay, duplication, asymmetric reachability, leader isolation | Partition schedule, fencing/term evidence, no-double-ACK/no-split-brain result |
| F5 | Zone isolation/outage with dependent-service failure | Zone exercise record, measured recovery, RPO/RTO and integrity report |
| F6 | Regional unavailability and disaster restore/failover | Disaster exercise report, backup provenance, recovered completeness and timing |
| F7 | Unauthorized/destructive operation, accidental deletion, bad configuration | Access-control evidence, audit trail, rollback/restore result, separation-of-duties review |
| F8 | Invalid transition, corrupt state, defective release, compromised component simulation | Invariant/property test output, quarantine behavior, rollback and reconciliation evidence |

Test environments must be isolated and synthetic. No production fault injection is implied or authorized by this document.

## 7. Traceability to existing requirements and decisions

| Matrix area | Source requirement / decision |
|---|---|
| R1–R7 and F1–F8 | Failure Model & Durability Requirements 0.1.0, sections 3–4 |
| ACK and acknowledged-data guarantees | FMD sections 5–6; ODR-001 Model A |
| TIME_UNSAFE and original evidence | ODR-002 Alternative A; FMD sections 7–8 |
| Replay/conflict and Lease separation | ODR-002; DRL design and decision record |
| Fencing, outbox, restore | FMD sections 7–11; DRL-DEC-001..012 |
| Owner dispositions and proof gates | DRL Decision Record 0.1.0 |
| Time evidence quality | Controller Time Assurance Profile 0.1.0 |
| Receipt durability boundary | Result Receipt Boundary Specification 0.1.0 |

This matrix does not resolve any upstream open decision. In particular:
- ODR-001 Model A remains OWNER-SELECTED — CONDITIONAL.
- ODR-002 Alternative A remains OWNER-SELECTED — CONDITIONAL.
- DRL-DEC-001..012 remain OPEN.
- CPR Lease terminalization Option A/B remains independently OPEN.

## 8. Required evidence record template

For each matrix cell, a future evidence record should include:

| Field | Required content |
|---|---|
| Cell ID | R1-F1 through R7-F8 |
| Owner disposition | REQUIRED / NOT REQUIRED / CONDITIONAL / DEFERRED |
| Failure scope | Exact event and boundary |
| ACK class | Whether positive ACK is allowed before/after the boundary |
| Loss allowance | Explicit maximum loss or none |
| RPO/RTO | Owner-approved value or NOT SET |
| Test identifier | Reproducible test case and version |
| Configuration | Immutable build/configuration identity |
| Result | PASS / FAIL / INCONCLUSIVE / NOT RUN |
| Integrity evidence | Hashes, counts, references, reconciliation output |
| Reviewer | Named accountable owner and independent reviewer |
| Decision record | Link/ID for approval, exception, or deferral |

A PASS result without the exact configuration, test procedure, failure injection evidence, and recovered-state verification is insufficient.

## 9. Implementation and acceptance gates

The following gates must remain separate:
1. **Owner policy gate:** dispositions for all 56 cells, plus RPO/RTO, ACK boundary, and degraded-mode policy.
2. **Architecture gate:** storage, replication, fencing, backup, cross-store atomicity, and key custody design.
3. **Testability gate:** deterministic failure injection and repeatable recovery harness.
4. **Evidence gate:** all required test results, restore rehearsals, integrity checks, and independent review.
5. **Protocol gate:** explicit resolution of upstream decisions and compatibility impact.
6. **Implementation authorization gate:** separate user authorization for code, runtime, workflows, credentials, infrastructure, or production.

Passing a documentation gate does not imply passing any later gate.

## 10. Explicit exclusions

- No owner disposition is selected for any of the 56 cells.
- No RPO/RTO/SLO, loss window, availability target, ACK wire behavior, or degraded-mode policy is selected.
- No storage engine, provider, replication topology, quorum, fencing technology, backup frequency, retention period, or key-management system is selected.
- No schema, protocol, PDR, CPR, TAP, RRB, ODR, or DRL decision is frozen or amended.
- No tests, fault injection, benchmark, restore rehearsal, runtime, workflow, runner, credential, Vault, relay, infrastructure, production change, or merge is performed or authorized.
- No main branch is modified.
- Public copy must not contain private endpoints, secrets, private identifiers, or confidential operational evidence.

## 11. Review checklist

- [ ] 56 owner cells have explicit dispositions.
- [ ] No OPEN cell is represented as accepted or protected.
- [ ] ACK boundary is tied to durable evidence.
- [ ] Every claimed failure tolerance has reproducible evidence.
- [ ] TIME_UNSAFE recovery preserves original evidence.
- [ ] Replay reservation and Lease terminalization remain separate.
- [ ] Split-brain/fencing and cross-store reconciliation are tested.
- [ ] Backup/restore is proven independently from replication.
- [ ] RPO/RTO are measured against owner-approved objectives.
- [ ] Independent review and authorization gates are complete.

## 12. Change control

Changes to owner dispositions, ACK semantics, failure-tolerance claims, RPO/RTO, or evidence status require an explicit decision record, impact analysis, reproducible evidence, public/private parity review, and separate authorization where implementation is involved. This matrix grants no implementation authority.

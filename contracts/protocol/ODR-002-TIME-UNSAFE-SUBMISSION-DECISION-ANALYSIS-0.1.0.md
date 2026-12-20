# ODR-002 Decision Analysis — TIME_UNSAFE Result Submission 0.1.0

- Document ID: CWP-ODR2-DA-0.1.0
- Status: OWNER-SELECTED — CONDITIONAL (ALTERNATIVE A); DECISION SUPPORT DOCUMENT
- Date: 2026-12-19
- Scope: Public worker shared-contract decision support
- Related: ODR-001 / Model A; RRB-002; CPR 0.1.4; TAP 0.1.0; PDR-001

## 1. Purpose and decision boundary

This analysis decomposes ODR-002 so the owner can make an explicit decision about a Result authenticated while Controller time health is TIME_UNSAFE. It is advisory decision support, not a normative protocol amendment, implementation plan, or authorization.

ODR-001 selected Model A conditionally: the intended receipt boundary is a durable authenticated-ingress ledger. That selection does not determine whether a TIME_UNSAFE submission is timely, accepted, rejected, or Lease-consuming. It also does not select CPR Lease terminalization Option A or B.

## 2. Problem statement

When authenticated ingress occurs while time assurance is TIME_UNSAFE, the Controller may preserve the fact and order of receipt, but it cannot safely assert ordinary deadline timeliness from an untrusted, stale, or unbounded clock estimate.

The system must keep these concepts separate:
1. Authentication: who submitted the bytes and whether the request is bound to the expected protocol identities.
2. Durable receipt: whether the Controller durably recorded the authenticated submission.
3. Time classification: whether the receipt can be proven before, after, or ambiguous against the deadline.
4. Result disposition: whether the submission is eligible for acceptance or rejection.
5. Lease terminalization: whether the attempt's Lease is consumed.
6. Artifact handling: whether bytes remain quarantined or can be promoted.

A positive answer to one item does not imply a positive answer to another.

## 3. Preconditions and invariants

Any selected policy should preserve these invariants:

- Worker/client timestamps never determine timeliness.
- TIME_UNSAFE is not silently converted to TIME_SAFE, zero uncertainty, or a point timestamp.
- A durable receipt event must preserve exact authenticated bytes or a cryptographically bound representation, the CPR submission fingerprint, protocol IDs, ingress identity, time-health state, and available clock evidence.
- Under Model A, acknowledgement that implies durable receipt must occur only after the required durable append succeeds. If append fails, no durable receipt may be claimed.
- Exact retries with the same fingerprint must be idempotent; they must not create duplicate logical receipts or duplicate outbox effects.
- A different fingerprint for the same attempt/lease is a conflict, not an overwrite.
- Artifact bytes remain quarantined until the normal validation and promotion gates pass.
- Revocation, expiry, recovery, and Lease decisions must be reconciled deterministically and audited.
- No policy may infer CPR Lease Option A or B.
- The system must not claim cross-store atomicity unless a concrete transaction or reconciliation protocol proves it.

## 4. Decision alternatives

### Alternative A — Durable evidence, quarantine, and deferred disposition

At authenticated ingress during TIME_UNSAFE:
1. Perform bounded framing, authentication, and identity binding.
2. Persist a durable receipt record marked TIME_UNSAFE / disposition-pending, including the original clock-health evidence and uncertainty status.
3. Keep the submitted payload quarantined.
4. Return only a response that accurately distinguishes durable receipt from acceptance.
5. Do not make a deadline classification or terminalize the Lease at ingress.
6. After time assurance recovers, reconcile the original receipt using the original evidence; do not substitute recovery time for receipt time.

Benefits:
- Preserves evidence and ingress ordering.
- Avoids an unsupported timely/late claim.
- Avoids an implicit Lease-consumption choice during time failure.

Costs and risks:
- Requires durable receipt storage and a pending-work recovery mechanism.
- Recovery may occur after the task deadline or after revocation.
- A separate replay/conflict reservation is needed to prevent duplicate processing without silently consuming the Lease.
- The owner must decide what happens if original receipt time remains unclassifiable after recovery.

### Alternative B — Quarantine with no receipt-time authority and no Lease mutation

At TIME_UNSAFE ingress, retain the authenticated bytes in a restricted quarantine area but do not create an authoritative receipt event for deadline purposes. The sender may need to retry after TIME_SAFE returns.

Benefits:
- Avoids treating an event observed under unsafe time as a deadline-authoritative receipt.
- Can reduce complexity in deadline adjudication if the protocol explicitly treats the submission as unreceived.

Costs and risks:
- Risks losing the distinction between an original pre-deadline network arrival and a later retry.
- A retry after recovery may be late even if the original transmission reached the service earlier.
- Requires strict limits and retention for unauthoritative quarantine.
- Must define what response is sent and whether the sender may safely retry.

### Alternative C — Conservative terminalization/consumption during TIME_UNSAFE

Record the submission and apply an explicitly conservative Lease rule despite unsafe time, such as consuming the attempt or rejecting it.

Benefits:
- Can simplify duplicate/replacement handling and bound pending state.
- May reduce ambiguity about which submission owns the attempt.

Costs and risks:
- Can consume a Lease for a result that might otherwise have been timely.
- Creates availability and denial-of-service exposure if a malicious or faulty sender can trigger authenticated submissions during a time outage.
- Risks conflating receipt evidence with result acceptance.
- Requires explicit owner risk acceptance and a precise relationship to CPR Lease A/B; it cannot be inferred.

The owner selected Alternative A on 2026-12-19. See the owner decision record below. The selection remains conditional on the proof gates; this document remains non-normative.

## 5. Critical distinction: replay reservation is not Lease consumption

If Alternative A is chosen, a replay lock or unique receipt reservation may be required while the Lease remains undecided. The protocol must define this as a separate state from Lease terminalization.

At minimum:
- The reservation is keyed by attempt/lease and submission fingerprint.
- Repeating the same fingerprint resolves to the same receipt record.
- A different fingerprint is recorded as a conflict and cannot replace the first.
- Reservation expiry or release must be explicit and crash-safe.
- Reservation must not silently count as CPR Lease Option A or B.
- Concurrent requests must have one linearizable winner or a deterministic conflict outcome.

## 6. Recovery decision matrix that must be resolved

| Condition discovered during recovery | Required question |
|---|---|
| Time becomes SAFE and original evidence is still bounded | Can original interval be classified against the signed deadline? |
| Original time evidence remains unknown/unbounded | Is the result permanently ambiguous, rejected, or escalated? |
| Deadline expired during TIME_UNSAFE | Is original ingress evidence sufficient to preserve possible timeliness? |
| Grant/attempt was revoked before recovery | Does revocation block acceptance, while preserving receipt evidence? |
| Same fingerprint arrives again | Return stable receipt status without duplicate side effects? |
| Different fingerprint arrives for same attempt | Conflict/quarantine; what is the owner-approved disposition? |
| Crash after durable append but before response | How does retry discover the existing receipt? |
| Crash after disposition but before outbox delivery | How is outbox delivery reconciled idempotently? |
| Artifact validation fails | Keep quarantined and preserve receipt evidence independently? |

## 7. Recommended decision criteria (not a recommendation to select an option)

The owner should evaluate each alternative against:
- Truthfulness of deadline claims under uncertain time.
- Durability and recoverability of evidence.
- Availability and denial-of-service exposure.
- Replay and conflicting-submission resistance.
- Revocation precedence.
- Complexity of cross-store reconciliation.
- Worker-visible response clarity.
- Retention and privacy impact.
- Compatibility with CPR 0.1.4 and the separate Lease A/B choice.

A policy that preserves evidence while deferring irreversible disposition is generally easier to audit, but it carries pending-state and recovery complexity. A policy that terminalizes immediately reduces ambiguity but accepts a material availability/DoS trade-off. This analysis does not decide which trade-off the owner should accept.

## 8. Required worker-visible response semantics

Before adoption, define distinct outcomes for at least:
- Durable receipt recorded; disposition pending due to TIME_UNSAFE.
- No durable receipt recorded; retry may be required.
- Exact duplicate of an existing pending receipt.
- Conflicting submission for the same attempt.
- Final disposition after recovery.
- Permanent ambiguity or operator escalation, if allowed.

Do not reuse “accepted” to mean merely authenticated or durably received. Do not invent status codes until the owner selects the policy and the public/private contract is revised together.

## 9. Minimum test scenarios after owner selection

1. TIME_UNSAFE before ingress; authenticated request; durable append succeeds.
2. TIME_UNSAFE before ingress; durable append fails; no durable-receipt acknowledgement.
3. Crash after append and before response; exact retry returns same receipt.
4. Concurrent exact retries; one logical receipt and no duplicate side effects.
5. Concurrent different fingerprints for one attempt; deterministic conflict.
6. Recovery before deadline with a bounded original interval.
7. Recovery after deadline with a bounded original interval.
8. Recovery with unknown/unbounded original time evidence.
9. Revocation between receipt and recovery.
10. Grant expiry between receipt and recovery.
11. Crash during Lease/outbox reconciliation.
12. Artifact validation failure while receipt remains durable.
13. TIME_UNSAFE persists beyond configured operational retention.
14. Attempt cancellation races with receipt and recovery.

These are proposed test cases, not executed tests.

## 10. Explicit owner response required

The owner selected Alternative A. Its policy intent is recorded below; detailed worker response, recovery precedence, reservation lifecycle, and retention remain specification/evidence gates.

## 11. No-change boundary

This analysis does not modify PDR-001, CPR 0.1.4, TAP 0.1.0, RRB 0.1.0, schemas, vectors, runtime, workflows, credentials, infrastructure, production, repository settings, or main. It does not close CAR8/CAR9/CAR10/CAR13 findings or authorize implementation or merge.


## Owner decision record — ODR-002 (2026-12-19)

- **Owner selection: Alternative A — durable evidence, quarantine, and deferred disposition.** Authenticated ingress observed while Controller time health is TIME_UNSAFE is durably recorded with its original time-health/clock evidence; payload bytes remain quarantined; deadline classification and final result disposition are deferred until trusted-time recovery and reconciliation.
- **No Lease terminalization at TIME_UNSAFE ingress.** This decision does not consume, terminalize, or otherwise decide the attempt Lease. Any replay/conflict reservation is a distinct mechanism and must not be represented as Lease consumption.
- **Recovery condition:** reconciliation must use the original durable receipt and original clock evidence, never recovery time as a substitute for receipt time. If the original evidence remains unbounded or unclassifiable, no timely claim or artifact promotion may be inferred; a separately specified fail-closed escalation/disposition remains required.
- **Additional proof gates:** append-before-ack durability; unique receipt identity; authenticated-byte/fingerprint binding; idempotent exact retry and conflicting-fingerprint handling; crash-safe replay reservation; deterministic recovery across deadline expiry, revocation, grant expiry, and outbox failures; bounded retention; accurate worker-visible receipt-pending semantics.
- **Status:** OWNER-SELECTED — CONDITIONAL. This is a policy selection, not evidence that the ledger, quarantine, reconciliation, or runtime exists or works.
- **Decision basis:** preserve authenticated ingress evidence without making an unsupported deadline assertion or silently accepting the availability/DoS risk of Lease consumption during time failure.
- **Explicit independence:** CPR Lease terminalization Option A/B remains OPEN and unselected. ODR-001 Model A remains independently OWNER-SELECTED — CONDITIONAL.

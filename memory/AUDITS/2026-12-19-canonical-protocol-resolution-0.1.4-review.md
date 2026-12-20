# Canonical Protocol Resolution 0.1.4 — Author Adversarial Review

Audit ID: CWP-CAR7-2026-12-19-001
Date: 2026-12-19
Target: contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.4.md
Independence: author adversarial review; NOT independent assurance
Target branch: docs/public-worker-foundation

## 1. Disposition

PASS WITH OPEN GATES for documentation consistency only. Four CAR6 design gaps are addressed in the proposal. Two explicit gates remain: one HIGH operational time-trust gate and one MEDIUM owner policy decision. NO-GO for protocol acceptance, schema freeze, or implementation.

## 2. CAR6 disposition

| Finding | 0.1.4 treatment | Status |
|---|---|---|
| CAR6-001 trusted time | Controller-authoritative clock, monotonic elapsed time, online activation linearization, fail-closed on clock uncertainty | Partially resolved; HIGH deployment gate OPEN |
| CAR6-002 registry package | RFC 8785 JCS snapshot, deterministic entry ordering and exact digest preimages | Resolved at proposal level; executable vectors pending |
| CAR6-003 revocation freshness | Online activation transaction and controller-authoritative revocation ordering; offline start prohibited | Resolved at proposal level; runtime evidence pending |
| CAR6-004 atomic idempotency/quarantine | Submission fingerprint, durable uniqueness, linearizable Lease transaction, quarantine-first artifact staging, outbox recovery | Resolved at proposal level; datastore/object-store tests pending |
| CAR6-005 outcome adapter | Closed declarative exact-match table; no executable code or dynamic evaluation | Resolved at proposal level; schema/vectors pending |

## 3. Findings

### CWP-CAR7-001 — Controller time trust remains an operational root of authority
Severity: HIGH
Status: OPEN

The proposal correctly removes worker wall-clock authority and defines activation as the start authorization linearization point. However, the controller still makes security-sensitive decisions from UTC time. RFC 8915 can authenticate NTP exchanges, but it does not prove correct host clock behavior, source independence, uncertainty bounds, holdover, or operator monitoring. Before freeze, provide a deployment time-assurance profile, measured uncertainty, rollback/step tests, loss-of-sync behavior, and independent review. No numeric skew value should be guessed. Time-sensitive activation remains NO-GO until then.

### CWP-CAR7-002 — Lease terminalization Option A versus Option B requires explicit owner decision
Severity: MEDIUM
Status: OPEN

The document exposes the availability/security trade-off but intentionally does not choose for the owner. Option A consumes the Lease on the first authenticated attempt-bound submission, including malformed semantic results. Option B adds a bounded pre-validation phase but increases parser/resource and race complexity. Before freeze, the owner must select one and approve exact terminal/non-terminal failure classes. No implementation may infer the choice.

## 4. Verification status

Reviewed the 0.1.4 text for internal consistency and traceability to CAR6. No executable checks were performed:
- no JCS implementation or RFC 8785 vectors;
- no registry package parser or cross-language digest test;
- no trusted time/NTS deployment or clock rollback test;
- no activation/revocation state machine or concurrency test;
- no datastore transaction, uniqueness, crash-recovery, or outbox test;
- no artifact quarantine/object-store test;
- no adapter schema or evaluator test;
- no JSON Schema, JWS verifier, runtime, sandbox, network, or production test;
- no independent third-party review.

Existing PDR, schemas, and vectors remain unchanged. No runtime, workflow, runner, dispatch, credential, signing key, Vault, relay, infrastructure, settings, or merge operation.

## 5. Prior finding status

CAR6-002 through CAR6-005 are addressed at proposal level only; none is independently validated. CAR6-001 is partially resolved and remains HIGH OPEN. CAR5-004 remains an owner acceptance gate and is carried into CAR7-002. Earlier CAR3/AR2 findings are not formally closed by this document.

## 6. Governance

Working branch only. Draft PR remains open. Main untouched. No implementation or production authorization.

# Canonical Protocol Resolution 0.1.3 — Author Adversarial Review

Audit ID: CWP-CAR6-2026-12-19-001
Date: 2026-12-19
Target: contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.3.md
Independence: author adversarial review; NOT independent assurance
Target revision: 0.1.3 proposal on docs/public-worker-foundation

## 1. Disposition

PASS WITH OPEN GATES for documentation consistency only. CAR5 has been addressed at proposal level where possible. One HIGH and four MEDIUM findings remain OPEN. NO-GO for protocol acceptance, schema freeze, or implementation.

## 2. CAR5 disposition

| Finding | 0.1.3 treatment | Status |
|---|---|---|
| CAR5-001 | exact UTC whole-second lexical form; trusted clock and skew tolerance explicitly remain a deployment gate | Partially resolved; clock gate OPEN |
| CAR5-002 | initial NETWORK_NONE_V1 forbids all egress; future network needs separate version and enforcement evidence | Resolved conservatively for initial profile |
| CAR5-003 | Grant binds registry ID/version/snapshot digest/entry ID/entry digest | Resolved in proposal; lifecycle validation pending |
| CAR5-004 | explicit authenticated-bound vs unbound submission state effects and terminalization rule | Explicit proposal; owner acceptance OPEN |
| CAR5-005 | PROCESS_V1/NON_PROCESS_V1 and immutable typed outcome adapter | Resolved in proposal; executable vectors pending |

## 3. Findings

### CWP-CAR6-001 — Trusted-clock uncertainty is not yet a verifiable Grant/worker contract
Severity: HIGH
Status: OPEN

The lexical timestamp profile is deterministic, but the worker's ability to decide whether not_before/start_deadline has arrived still depends on a trustworthy clock and a bounded uncertainty source. The proposal correctly refuses to invent a numeric skew value, but it does not define how the worker obtains authenticated time, how uncertainty is represented, or what evidence is retained. A worker-local wall clock alone is not sufficient. Before freeze, specify the trusted time source, uncertainty bound, monotonic/wall-clock relationship, rollback handling, and fail-closed test vectors. Until then, time-gated execution is NO-GO.

### CWP-CAR6-002 — Registry digest preimage depends on an as-yet unspecified immutable snapshot packaging format
Severity: MEDIUM
Status: OPEN

Hashing exact registry bytes is sound only if the byte artifact and entry extraction boundaries are unambiguous. Define a canonical registry package format, duplicate-entry behavior, encoding, entry framing, and a reproducible extraction algorithm. Do not rely on parsed JSON object serialization or filesystem directory hashing. Until specified, registry binding is a design shape, not interoperable verification.

### CWP-CAR6-003 — Registry revocation behavior can diverge between offline worker and controller
Severity: MEDIUM
Status: OPEN

The controller re-checks revocation at dispatch and result acceptance, while the worker may be offline and execute a Grant whose registry version has since been revoked. Define whether revocation is controller-only acceptance control or a worker pre-execution revocation check, and how freshness/availability is proven. Worker must not infer revocation state from an untrusted cache. This is not solved by immutable versioning alone.

### CWP-CAR6-004 — Lease terminalization rule needs idempotency key and atomic transaction definition
Severity: MEDIUM
Status: OPEN

The proposal says the first authenticated, attempt-bound submission atomically consumes the Lease and byte-identical duplicates are idempotent, but it does not define the idempotency key, exact byte preimage for submission identity, transaction isolation/uniqueness constraints, or crash-recovery behavior between artifact quarantine and state commit. Specify an atomic state transition and durable outbox/quarantine protocol before implementation.

### CWP-CAR6-005 — Process and Non-Process outcome status mapping needs a closed adapter contract
Severity: MEDIUM
Status: OPEN

The proposal binds adapter ID/version/digest, but does not yet define the complete adapter interface, allowed outcome-code registry, mapping table, error behavior, and whether adapter execution is pure or can cause side effects. Adapters must be declarative/pure validators, not executable plugin code supplied by the worker. Define a closed, versioned schema and test vectors before schema freeze.

## 4. Checks not performed

- No JSON Schema or semantic validator.
- No signature verifier, trusted-time implementation, or clock rollback test.
- No registry packaging/parser implementation or cross-language digest vectors.
- No revocation freshness or offline-worker test.
- No lease database transaction, idempotency, concurrency, crash-recovery, or quarantine atomicity test.
- No process/non-process adapter implementation or executable vectors.
- No network sandbox or egress test; initial profile is design-level no-egress only.
- No artifact/archive/path validation.
- No independent third-party review.
- No PDR, schema, or existing vector change.
- No runtime, workflow, runner, dispatch, credential, key, Vault, relay, infrastructure, or production operation.

## 5. Prior finding disposition

CAR5-002 is resolved conservatively for the initial no-egress profile; this is not evidence that a runtime enforces it. CAR5-003 and CAR5-005 are addressed at proposal level but require vectors and independent review. CAR5-001 is partially resolved; clock uncertainty remains OPEN. CAR5-004 has an explicit proposed rule but remains subject to owner acceptance because of availability impact. CAR3 and AR2 remain open until coordinated migration and executable validation.

## 6. Governance

Working branch only. Draft PR remains open. Main untouched. No merge or settings change. No runtime, workflow, runner, dispatch, credentials, signing key, Vault, relay, infrastructure, billing, or production execution.

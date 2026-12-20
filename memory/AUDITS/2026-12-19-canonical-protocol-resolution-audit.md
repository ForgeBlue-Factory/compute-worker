# Public Canonical Worker Protocol Resolution 0.1.1 — Author Audit

Audit ID: CWP-CAR4-2026-12-19-001
Date: 2026-12-19
Target branch: docs/public-worker-foundation
Target: contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.1.md
Scope: public contract consistency, worker-visible behavior, shared-contract parity, public-safety boundary
Independence: author self-audit; NOT independent assurance

## 1. Executive disposition

The 0.1.1 public resolution improves the prior proposal with a parity matrix, illustrative Task/Grant/Result JSON, digest shape, resource migration and set semantics, separate execution and result-receipt deadlines, worker-visible refusal behavior, shared result statuses, artifact preflight, and coordinated migration requirements.

Disposition: PASS WITH OPEN DESIGN GATES for documentation review only. NO-GO for protocol acceptance, schema freeze, worker implementation, or execution.

This review does not close CAR3 findings as verified. It records unresolved design choices and validation gaps.

## 2. Checks performed

- Reviewed public/private parity categories without copying private endpoints, policy thresholds, signing keys, customer data, or confidential operational evidence.
- Checked that the worker is not presented as authority for classification, lease state, result receipt, or acceptance.
- Checked claims-only payload versus JWS transport separation.
- Checked digest preimages and identity-bound input records.
- Checked resource unit migration and set-subset semantics for network destinations.
- Checked separate start, execution, expiry, result submission, and controller receipt-time meanings.
- Checked worker-local lease/replay behavior, result status matrix, and artifact preflight.
- Checked non-authorization and public-safe content boundaries.

## 3. Findings

### CWP-CAR4-001 — Deadline source and policy binding remain unresolved
Severity: HIGH
Status: OPEN
Confidence: HIGH

The proposal names separate start, execution, expiry, and result-receipt deadlines, but does not yet decide whether each is a signed claim or derived from immutable referenced policy. Exact requiredness, policy binding, and precedence are not frozen.

Required: define one authoritative source and immutable version/digest binding; define per-task requiredness; add exact boundary and policy-mismatch vectors. Worker-local defaults must not widen a grant.

### CWP-CAR4-002 — Digest encoding and deterministic input ordering remain unresolved
Severity: HIGH
Status: OPEN
Confidence: HIGH

The algorithm/value object and input identity metadata improve clarity, but value encoding, input ID grammar/collation, canonical array ordering, and structured JSON definition canonicalization remain open.

Required: freeze a reviewed byte-level profile and publish cross-language fixtures before schema freeze.

### CWP-CAR4-003 — Resource applicability and destination identity remain unresolved
Severity: MEDIUM
Status: OPEN
Confidence: HIGH

Zero/omission and destination-set subset rules are stated, but non-applicable resource representation and exact network destination normalization/enforcement are not defined.

Required: registry-level applicability and a separately reviewed destination policy. No omitted field may mean unlimited.

### CWP-CAR4-004 — Status-dependent result field constraints remain non-executable
Severity: MEDIUM
Status: OPEN
Confidence: HIGH

The status table distinguishes rejected from controller rejection and defines broad artifact defaults, but exact field presence/nullability and contradictory combinations for exit, failure, artifacts, and usage remain to be formalized.

Required: publish a machine-checkable status truth table and error codes, then add schema/semantic vectors.

## 4. CAR3 disposition

| CAR3 finding | 0.1.1 proposal response | Disposition |
|---|---|---|
| shared parity | explicit shared/private/worker matrix | addressed in proposal; not closed |
| expiry vs delayed result | separate deadlines and trusted receipt semantics | partially addressed; CAR4-001 remains |
| digest shapes | common digest object and identity-bound input records | partially addressed; CAR4-002 remains |
| resource migration | field/unit map and set-subset semantics | partially addressed; CAR4-003 remains |
| status/artifact parity | public status matrix and worker preflight | partially addressed; CAR4-004 remains |
| old schemas vs proposal | coordinated migration map; current schemas unchanged | addressed as proposal only; mismatch remains pending approved migration |

## 5. Public-safety and validation limits

No private control-plane endpoint, key, credential, customer data, policy threshold, or confidential evidence is intentionally included.

Not performed:
- Draft 2020-12 validation or offline schema resolution;
- JWS verification or key lifecycle review;
- executable vectors or cross-language digest tests;
- replay, concurrency, clock, delayed-result, cancellation, or revocation tests;
- resource isolation/network enforcement tests;
- artifact/archive/path/quarantine tests;
- independent third-party security or cryptographic review.

No schema, PDR, vector, worker code, workflow, runner, dispatch, secret, Vault, relay, or infrastructure was changed or created.

## 6. Residual risk and next gate

All four CAR4 findings remain OPEN. CAR3 and AR2 findings are not closed by this design proposal. Next: resolve deadline source/binding, digest encoding/order, resource applicability/destination semantics, and status-field truth table. Then prepare a coordinated protocol/PDR/schema/vector migration for explicit review.

The worker remains unimplemented and untrusted. A worker claim does not prove execution time, resource enforcement, identity, lease state, or result acceptance.

## 7. Governance

Working branch only. Draft PR remains open. Main untouched. No merge, runtime, workflow, runner, dispatch, credentials, secrets, signing keys, Vault, relay, infrastructure, production execution, billing, or branch-protection changes.

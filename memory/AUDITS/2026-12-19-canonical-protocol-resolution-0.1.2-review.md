# Canonical Protocol Resolution 0.1.2 — Author Adversarial Review

Audit ID: CWP-CAR5-2026-12-19-001
Date: 2026-12-19
Target: contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.2.md
Independence: author review; NOT independent assurance

## 1. Disposition

PASS WITH OPEN VALIDATION GATES for documentation consistency only. The four CAR4 design questions now have explicit proposed answers. CAR4 is resolved at proposal level, not closed as independently verified. NO-GO for protocol acceptance, schema freeze, or implementation.

## 2. CAR4 disposition

| Finding | 0.1.2 treatment | Status |
|---|---|---|
| CAR4-001 | all deadlines are mandatory signed claims; strict ordering and exclusive boundaries; policy can only tighten | Resolved in proposal; vectors/clock review pending |
| CAR4-002 | SHA-256/lowercase hex; exact preimages; ASCII input IDs; bytewise order | Resolved in proposal; cross-language vectors pending |
| CAR4-003 | explicit applicability map; zero/empty semantics; canonical TCP endpoint tuple and connection-time enforcement | Resolved in proposal; runtime feasibility review pending |
| CAR4-004 | required common fields and status truth table; separate controller disposition and Lease terminalization | Resolved in proposal; schema/semantic vectors pending |

## 3. Adversarial checks and residual issues

### FBC-CAR5-001 — Timestamp precision and clock-skew profile still need one normative parser profile
Severity: MEDIUM
Status: OPEN

The proposal requires strict RFC 3339 UTC with Z, but permits whole-second or fractional-second precision to be fixed by a later schema profile and leaves bounded start skew for a later profile. This is acceptable as a proposal gate only if schema freeze remains blocked. Before freeze, precision, maximum fractional digits, clock source, skew treatment, and boundary vectors must be fixed. Skew must never extend controller receipt deadline.

### FBC-CAR5-002 — Network endpoint tuple needs an explicit resolver and transport enforcement profile
Severity: HIGH
Status: OPEN

The tuple representation is more precise, but DNS resolution, CNAME handling, address-family behavior, IP/CIDR policy matching, proxy controls, connection pooling, redirects, and rebinding protections need a testable enforcement profile. A hostname tuple alone does not enforce the actual peer address. If enforcement cannot be demonstrated, network must remain unavailable for the task.

### FBC-CAR5-003 — Resource applicability registry must be immutable and version-bound
Severity: MEDIUM
Status: OPEN

The applicability map is explicit, but the task-type registry version and digest are not yet bound as a required Grant claim. The worker must not consult a mutable registry to interpret a signed Grant. Bind immutable registry ID/version/digest and include mismatch vectors before freeze.

### FBC-CAR5-004 — Lease consumption on semantic rejection creates an availability trade-off
Severity: MEDIUM
Status: OPEN

The proposal consumes a one-attempt Lease when a correctly bound timely submission fails semantic/artifact validation. This prevents replacement/replay but can turn a malformed result into a terminal attempt failure. The controller must distinguish unauthenticated/unbound submissions (no state mutation) from authenticated, attempt-bound submissions (terminal outcome), record precise error codes, and require a new attempt for recovery. Confirm this is the intended denial-of-service/availability trade-off before acceptance.

### FBC-CAR5-005 — Exit/signal semantics need task-runtime registry binding
Severity: MEDIUM
Status: OPEN

The status matrix uses exit code 0 and signal semantics, but task types may not be process-based or may use platform-specific termination codes. Registry must declare execution model and exit interpretation; non-process tasks need a versioned outcome adapter, not invented process exit values.

## 4. Checks not performed

- No JSON Schema validator or semantic validator.
- No JWS implementation or key lifecycle test.
- No cross-language digest vectors.
- No timestamp boundary or clock-skew tests.
- No DNS/IP enforcement, proxy bypass, rebinding, or network sandbox test.
- No lease transaction, concurrency, replay, crash-recovery, or rejection/availability test.
- No artifact/archive/path/quarantine test.
- No independent third-party review.
- No schema, PDR, or existing vector change.
- No worker/runtime/workflow/runner/dispatch/secret/key/Vault/relay/infrastructure/production operation.

## 5. CAR3/AR2 disposition

CAR4 is resolved at proposal level only. CAR3 and AR2 are not closed by this document; their themes require coordinated PDR/schema/vector migration and executable validation. The old schemas remain incompatible with the proposed claims/JWS shape until that migration.

## 6. Governance

Working branch only. Draft PR remains open. Main untouched. No merge or settings change. No runtime, workflow, runner, dispatch, credentials, signing key, Vault, relay, infrastructure, billing, or production execution.

# Public Contract Compatibility Audit

Audit ID: CWP-CCA-2026-12-19-001
Date: 2026-12-19
Scope: public-safe documentation review only

## Audit posture

This is a documentation-level compatibility review, not an independent security assessment, cryptographic review, implementation test, or runtime assurance. No wire schema is frozen. Findings remain OPEN.

## Result

The public task and result contracts are directionally sound but do not yet define enough detail for a safe implementation. The envelope is descriptive input and must not itself grant authority. The receiving controller and worker need a separately verifiable, narrowly scoped execution grant.

## Findings

### CWP-CCA-001 — Define a verifiable execution grant
Severity: HIGH
Status: OPEN

The task contract refers to expired authorization but does not define what a worker can verify. An opaque reference or task-provided flag is not authorization proof.

Required resolution:
- Require a separately signed execution grant, bound to protocol version, task ID, attempt ID, lease ID, worker audience, task type, input digest(s), permitted capabilities, resource ceilings, issue/not-before/expiry times, unique grant ID/nonce, and signing-key ID.
- Verify the grant over a canonical representation against an approved public-key trust set.
- Keep private signing keys out of this public repository and out of the worker runtime.
- Fail closed on invalid signature, audience mismatch, identifier/digest mismatch, expiry, unsupported version, or unknown critical fields.
- Document key rotation and revocation before implementation.

### CWP-CCA-002 — Specify one-attempt lease and replay behavior
Severity: HIGH
Status: OPEN

The contract does not define lease uniqueness, single-use semantics, or replay handling.

Required resolution:
- One lease authorizes one attempt for one worker audience.
- Retries use a new attempt ID and a new lease ID/nonce while retaining the logical task ID.
- The controller must atomically reject duplicate lease consumption and stale results.
- Expiry, cancellation, heartbeat, clock-skew, and renewal rules must be explicit.
- The worker cannot extend or widen its grant.

### CWP-CCA-003 — Normalize identifiers and result binding
Severity: MEDIUM
Status: OPEN

Use one shared meaning throughout all public contracts:
- task_id: stable logical task identity.
- attempt_id: unique execution attempt; never reused.
- lease_id: unique one-attempt grant identity; never reused.

The result manifest must include task_id, attempt_id, lease_id, and the digest of the verified execution grant. Replace the ambiguous term “lease reference” with lease_id in the eventual schema.

### CWP-CCA-004 — Separate identity claims from provenance evidence
Severity: HIGH
Status: OPEN

A worker identifier, runtime/image digest, or provenance field supplied by the worker is a claim, not independent attestation.

Required resolution:
- Distinguish declared identity, authenticated transport identity, and independently verified runtime provenance.
- Document the issuer and trust root for any attestation and its freshness.
- Until independent provenance exists, do not claim that public worker output is trusted. Keep the pilot restricted to explicitly approved synthetic, low-risk tasks with controller-side validation.

### CWP-CCA-005 — Make limits and artifact validation machine-checkable
Severity: MEDIUM
Status: OPEN

Define units and hard maxima for CPU, memory, wall time, disk, network, file count, per-file size, and total output size. Specify enforcement points. Artifact paths must be normalized relative paths; reject absolute paths, traversal, escaping symlinks, duplicate/colliding paths, undeclared files, digest mismatch, and size mismatch. Recompute digests after transfer.

### CWP-CCA-006 — Define canonical encoding and time semantics
Severity: MEDIUM
Status: OPEN

Choose a versioned serialization and canonicalization profile before signing. Reject ambiguous encodings, duplicate keys, unsupported versions, and unknown critical fields. Define UTC timestamps, expiry boundaries, clock-skew tolerance, and monotonic local duration measurement. Do not silently downgrade protocol versions.

## Compatibility gate

NO-GO for runtime implementation or production execution. Documentation may proceed, but the public contracts are not implementation-ready. Close or explicitly risk-accept HIGH findings, freeze a reviewed versioned schema and signing profile, obtain independent security review, and secure separate authorization for runtime/infrastructure work.

## Public-safety note

This report intentionally contains no private endpoints, credentials, signing keys, customer data, or confidential controller implementation details.

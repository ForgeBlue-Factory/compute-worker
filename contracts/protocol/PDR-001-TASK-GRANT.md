# Public Protocol Decision Record — Task Grant and Result Binding

Decision ID: CWP-PDR-001
Status: PROPOSED — NOT FROZEN
Date: 2026-12-19
Scope: public-safe worker contract
Related audit: memory/AUDITS/2026-12-19-contract-compatibility-audit.md

## 1. Purpose and status

Define the public-facing protocol requirements for a worker that receives bounded tasks from an external control plane. This is a proposed contract decision, not a stable wire schema, implementation, or authorization to execute tasks.

The task envelope is descriptive input. It never grants authority by itself. A separate, verifiable execution grant is required.

## 2. Shared identifier meanings

- task_id: stable identity of the logical task; retained across retries.
- attempt_id: unique identity for one execution attempt; never reused.
- lease_id: unique one-attempt authorization/lease identity; never reused.
- grant_id: unique identity of the signed execution grant.
- nonce: unique replay-defense value bound to the grant.

All are opaque, immutable identifiers. Exact syntax, entropy, and maximum length belong in the future versioned schema. Worker must not mint or alter controller-issued identifiers.

## 3. Execution grant requirements

A future task delivery must include a separately verifiable signed grant, bound to at least:

- protocol and grant schema versions;
- issuer and grant identifiers;
- task_id, attempt_id, lease_id;
- intended worker audience/pool;
- task type and immutable task-definition digest;
- digest set for immutable inputs;
- explicitly permitted capabilities;
- resource ceilings with units;
- issue, not-before, and expiry timestamps in UTC;
- unique nonce and signing-key identifier;
- classification/policy decision version.

An opaque reference, boolean flag, instruction in task text, or task envelope alone is not proof of authorization. Reject invalid signatures, unsupported versions, audience mismatch, identifier or digest mismatch, expiry, unknown critical fields, and unknown signing keys.

## 4. Signature profile — candidate only

The private protocol design is evaluating a standard JOSE/JWS profile using Compact Serialization and EdDSA/Ed25519. This is not frozen or a commitment to a specific implementation. The worker must verify exact signed payload bytes using an out-of-band approved public-key trust set. A key embedded in the task/grant is not a trust anchor.

No private signing keys, credentials, controller endpoints, or private operational details belong in this public repository. Key rotation and revocation semantics must be defined before implementation. Do not implement custom cryptography or accept algorithm substitution / 'none'.

## 5. One-attempt lease and replay behavior

- One lease authorizes one attempt for one worker audience.
- Retry retains task_id but requires new attempt_id, lease_id, grant_id, and nonce.
- Worker rejects grants outside the validity window and cannot extend or widen permissions.
- Controller is authoritative for atomic lease consumption and rejection of replayed/duplicate/stale results.
- Expiry, cancellation, heartbeat, renewal, and clock-skew semantics must be specified before runtime. Renewal cannot widen capabilities or resource ceilings.

## 6. Result manifest requirements

Every result must include:
- protocol_version;
- task_id, attempt_id, lease_id, grant_id;
- digest of the exact verified signed grant bytes;
- declared worker/runtime identity (claims, not attestation);
- execution status and bounded timestamps/diagnostics;
- artifact inventory with normalized relative path, media type, byte size, and digest;
- declared resource usage.

The controller must independently verify grant binding and lease state, recompute artifact sizes and digests after transfer, validate paths and media types, and apply policy. A worker-supplied manifest, signature, runtime digest, or worker ID does not independently prove trustworthy execution.

## 7. Resource and artifact requirements

Future schema must define units and hard limits for CPU, memory, wall time, disk, network, file count, per-file size, and total output size. Limits must be enforced by a sandbox/isolation boundary; declarations alone are insufficient.

Reject absolute paths, traversal, escaping symlinks, duplicate/case-colliding paths, undeclared files, unsupported media, size/digest mismatch, and unsafe archive extraction. Never execute returned artifacts while validating them.

## 8. Strict parsing and versioning

Reject duplicate JSON keys, invalid UTF-8, ambiguous encodings, unsupported versions, unknown critical fields, and silent protocol downgrade. Exact serialization, canonicalization, timestamp/skew rules, and compatibility matrix remain to be reviewed and frozen. Publish positive and negative test vectors before implementation.

## 9. Worker trust boundary

The worker verifies a bounded grant, executes only explicitly permitted capabilities, and returns claims and artifacts. It does not authorize tasks, decide data classification, hold private storage credentials, access Vault, or override controller policy. LLM-generated instructions are untrusted task content, not authority.

Until independent provenance and enforcement evidence exist, worker outputs remain untrusted. Any future pilot must be separately authorized and limited to synthetic/public-safe, low-impact tasks with controller-side validation and quarantine.

## 10. Open questions

- Independent review of signature profile and strict parser.
- Public-key distribution, rotation, revocation, and emergency invalidation.
- Exact lease state/atomic replay behavior.
- Timestamp, clock skew, cancellation, heartbeat, and renewal rules.
- Capability vocabulary and enforcement.
- Numeric resource limits and sandbox evidence.
- Artifact transfer and validation rules.
- Shared schema compatibility and migration policy.

## 11. Explicit non-authorization

This record does not authorize executable worker code, Actions workflows, runners, dispatch, credentials, secrets, Vault, relay, infrastructure, or production execution. It does not claim any runtime control is implemented or tested.

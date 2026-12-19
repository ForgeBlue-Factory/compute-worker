# Canonical Protocol Resolution 0.1.4 — Public Worker Contract

Document ID: CWP-CPR-0.1.4
Status: PROPOSED — NOT FROZEN
Date: 2026-12-19
Supersedes for design discussion: CWP-CPR-0.1.3
Authority: design proposal only; no implementation or settings authorization

## 1. Scope and disposition

This revision resolves four CAR6 design gaps at specification level: deterministic registry packaging, online revocation freshness, crash-safe idempotent Lease terminalization, and a closed declarative outcome-adapter contract. It does not claim that any implementation or runtime enforcement exists.

| CAR6 finding | 0.1.4 treatment | Status |
|---|---|---|
| CAR6-001 trusted time | Controller-authoritative time and activation linearization are specified; worker local clock is not authoritative. Trusted controller clock uncertainty remains a deployment gate. | Partially resolved; HIGH gate OPEN |
| CAR6-002 registry packaging | Single canonical JCS JSON snapshot, deterministic entry selection and exact digest preimages. | Resolved in proposal; implementation vectors pending |
| CAR6-003 revocation freshness | Online controller activation transaction checks revocation; no offline start. Revocation after activation has defined linearization semantics. | Resolved in proposal; runtime evidence pending |
| CAR6-004 atomic idempotency/quarantine | Submission fingerprint, unique constraints, durable transaction/outbox, quarantine-first artifact staging, crash recovery. | Resolved in proposal; DB/object-store tests pending |
| CAR6-005 outcome adapter | Closed, declarative, pure mapping table; no worker-supplied code, expressions, plugins, or external lookups. | Resolved in proposal; schema/vectors pending |

The Lease terminalization/availability trade-off from CAR5 remains subject to explicit owner acceptance. Existing PDR, schemas, and vectors remain unchanged.

## 2. Deterministic Task Registry Package

### 2.1 Registry format

A registry snapshot is exactly one UTF-8 JSON document conforming to RFC 8785 JSON Canonicalization Scheme (JCS), with this logical shape:

```json
{
  "registry_id": "forgeblue.tasks",
  "registry_version": "1.0.0",
  "entries": [
    {
      "task_entry_id": "example.task",
      "execution_model": "PROCESS_V1"
    }
  ]
}
```

The example is illustrative and not a complete registry schema.

The stored snapshot bytes MUST equal the JCS serialization of the parsed JSON value byte-for-byte. Reject BOM, invalid UTF-8, duplicate object property names, lone surrogates, non-I-JSON values, non-canonical property order/number/string serialization, trailing bytes, and any alternate representation. No parser may silently normalize input before comparing canonical bytes.

Entries MUST be sorted by task_entry_id using ASCII byte order. IDs MUST be unique and conform to the 0.1.2 ASCII identifier grammar. Registry metadata and every entry MUST be validated against a versioned registry schema. Unknown critical registry fields are rejected; non-critical extension handling must be explicitly defined by schema version and cannot alter execution semantics.

### 2.2 Digest preimages

- `task_registry_digest`: SHA-256 over the complete canonical snapshot bytes, including the complete JSON object and no trailing newline.
- `task_entry_digest`: SHA-256 over the JCS UTF-8 serialization of the selected entry object alone, with no trailing newline.
- The controller MUST recompute both digests from the exact stored bytes and selected entry. A worker MUST perform the same verification before task execution.
- The Grant's registry_id/version/entry_id MUST exactly equal the values inside the verified snapshot.
- Directory hashes, archive extraction order, parsed-object reserialization by unspecified libraries, and mutable aliases are not valid digest preimages.

The JCS profile is selected as a deterministic serialization standard, not as a substitute for schema validation or input hardening. Implementations must pass the RFC 8785 test vectors plus protocol-specific negative vectors.

### 2.3 Version immutability and retention

A published registry version is immutable. Corrections require a new version and new digest. A registry entry is never edited in place. The exact canonical bytes and schema version are retained for the full applicable Grant/result/audit retention period. Retention duration remains a policy decision.

## 3. Controller Time and Activation / Revocation Linearization

### 3.1 Authority

The controller's trusted UTC clock is authoritative for Grant issuance, start authorization, execution deadline, result receipt, and revocation ordering. Worker wall-clock time is informational only and MUST NOT authorize execution, extend a deadline, or make a late result timely.

The controller MUST use a monotonic clock for local elapsed-time measurement and a monitored UTC source for absolute protocol deadlines. A clock step, rollback, loss of synchronization, or uncertainty outside the deployment-approved bound MUST fail closed for new Grant issuance, activation, and deadline-sensitive acceptance. No numeric uncertainty/skew bound is invented in this proposal.

RFC 8915 Network Time Security is a candidate authenticated NTP mechanism for deployment evaluation, not a mandated dependency or proof that the host clock is correct. The deployment must independently specify source diversity, holdover, monitoring, uncertainty calculation, rollback handling, and operator response.

### 3.2 Online activation handshake

A worker MUST NOT begin a task merely because it possesses a signed Grant or because its local clock appears within the Grant interval.

Before execution, the worker sends an authenticated activation request bound to task_id, attempt_id, lease_id, grant_id, exact Grant digest, worker identity, and a fresh challenge. The controller performs one atomic authorization transaction that:
1. verifies the Grant and exact Lease binding;
2. checks controller time against not_before and start_deadline;
3. checks the Grant/registry version is not revoked;
4. checks the Lease is ISSUED and not cancelled, expired, consumed, or otherwise terminal;
5. checks the worker audience and task/resource policy;
6. transitions the Lease to ACTIVE and records activation time and challenge consumption.

The controller returns an authenticated, single-use activation response bound to the request challenge and exact attempt. The worker MUST verify the response and persist its activation/consumption marker before starting. If it cannot persist this marker, it MUST refuse to execute. Replayed responses, reused challenges, or a second activation for the same Lease are rejected.

This online activation is the start authorization linearization point. A revoked registry version cannot newly activate. Revocation committed after activation prevents new activations and result acceptance; cancellation of an already ACTIVE attempt requires an explicit controller cancellation transition/message. If the worker cannot maintain the required authenticated control channel for activation, it does not start. No offline execution is permitted in this profile.

### 3.3 Time gate remains open

This handshake removes dependence on the worker's wall clock for start authorization, but it does not remove dependence on the controller's clock. Before freeze, deployment evidence must establish trusted UTC source, uncertainty bound, monitoring, holdover, rollback detection, and fail-closed behavior. Until accepted and tested, time-sensitive dispatch remains NO-GO. Worker timestamps never override controller receipt time or deadline checks.

## 4. Revocation Semantics

Revocation is an authoritative, monotonic controller state with a version/epoch and immutable audit event. It is checked:
- before issuing a Grant;
- atomically during activation;
- before accepting a result.

The controller MUST NOT rely on a worker's stale local registry cache for revocation status. A worker cannot start offline. Revocation prevents future activations immediately after the revocation transaction commits. For ACTIVE attempts, the controller records a cancellation/revocation request and applies the serialized cancellation transition; whether an already running workload can be forcibly stopped depends on future runtime enforcement and is not assumed here.

A result from an attempt whose Grant/registry was revoked before the result-acceptance transaction is rejected, even if execution began before revocation. This is intentionally conservative and may reduce availability. A future policy may define a bounded exception, but it requires a new versioned decision and must not be inferred.

## 5. Declarative Outcome Adapter Contract

### 5.1 Data-only adapter

An outcome adapter is a canonical, immutable JSON document, digest-bound by the registry entry. It is data, not code. It MUST NOT contain executable scripts, expressions, templates that evaluate code, dynamic imports, plugin references, network lookups, environment-dependent rules, or worker-supplied logic.

Required logical fields:
- adapter_id and adapter_version;
- execution_model: PROCESS_V1 or NON_PROCESS_V1;
- outcome_code_registry_version;
- mappings: a finite list of exact input outcome tuples to one protocol terminal status;
- default_behavior: reject_unknown;
- adapter_schema_version and adapter_digest.

Mappings are exact-match only. Duplicate input tuples, duplicate outcome codes, overlapping rules, unknown statuses, and unknown fields are rejected. There are no wildcard/range rules in protocol 0.1.4. Adapter bytes use the same JCS canonicalization and SHA-256 digest rules as registry entries.

### 5.2 PROCESS_V1

Process outcomes are finite typed tuples:
- `exit_code`: signed integer within the implementation-defined OS adapter range, or
- `signal`: registered symbolic signal identifier.

A mapping table explicitly maps each accepted tuple to succeeded, failed, cancelled, or timed_out. No implicit success for missing exit status. No arbitrary numeric ranges. Unknown exit codes/signals are rejected. A task may declare a finite set of expected outcomes; unlisted outcomes are failures or rejection only if the immutable adapter explicitly maps them.

### 5.3 NON_PROCESS_V1

Non-process outcomes use an adapter-defined finite ASCII outcome_code registry. Each registered code maps to exactly one protocol status. Process exit_code/signal fields are forbidden. Unknown, missing, or duplicate outcome codes are rejected.

### 5.4 Purity and evaluation

The controller and worker independently interpret the same adapter document using a small, deterministic, side-effect-free table lookup. The adapter cannot cause actions. Its evaluation is total: every input either maps to one declared status or returns reject_unknown. The adapter does not authorize capabilities, change resources, decide artifact trust, or override controller policy.

## 6. Atomic Lease Submission, Idempotency, and Quarantine

### 6.1 Submission identity

The result submission is a canonical envelope plus canonical manifest. Define the submission fingerprint as:

`SHA-256("CWP-COMPUTE-RESULT-SUBMISSION-V1\0" || uint64_be(len(envelope_bytes)) || envelope_bytes || uint64_be(len(manifest_bytes)) || manifest_bytes)`

Both envelope and manifest bytes MUST be valid canonical JCS UTF-8 bytes with no trailing newline. The exact signed Grant compact-token bytes and digest are separately bound by the envelope. Artifact bytes are not embedded in this fingerprint; their declared digests/sizes are validated against staged bytes before acceptance.

### 6.2 Durable uniqueness and state transition

The authoritative datastore MUST enforce unique constraints for lease_id terminalization, attempt_id terminal result, grant_id result binding, and (lease_id, submission_fingerprint) idempotency. The exact physical database is not mandated, but the transaction must provide serializable or equivalent linearizable compare-and-set semantics for the Lease transition.

Within one durable transaction, the controller:
1. locks/claims the authoritative Lease row;
2. verifies authentication, Grant and attempt binding, receipt deadline, and current Lease state;
3. checks whether the same submission fingerprint already has a committed disposition;
4. if identical, returns the previously committed disposition;
5. if a different terminal submission already won, records conflict without replacing it;
6. otherwise commits the terminal Lease state, result metadata, stable reason/disposition, and an outbox event atomically.

No success response is returned before the transaction commits. Crash recovery replays the outbox idempotently. A uniqueness conflict is resolved by reading the committed winner, never by last-write-wins replacement.

### 6.3 Artifact quarantine boundary

Artifacts are uploaded only to an isolated quarantine namespace using server-generated opaque object keys. They are never exposed to consumers or executed during validation. Before the Lease/result transaction can accept a result, the controller verifies each staged artifact's byte count and SHA-256 digest and applies the existing path, media, archive, symlink, and size policies.

The transaction records the immutable quarantine object references and their validation results. A durable outbox event drives later promotion only after ACCEPTED disposition. If a crash occurs before the DB commit, staged objects remain untrusted orphans and are garbage-collected after a conservative retention interval. If a crash occurs after commit, outbox replay completes promotion idempotently. No artifact is visible merely because upload succeeded.

The object store and database are not assumed to share a distributed transaction. The design is a quarantine-first saga with the database as authority and an idempotent outbox. Failure to validate or promote leaves artifacts quarantined and the result non-accepted.

### 6.4 Terminalization trade-off

The 0.1.3 rule remains proposed: the first timely authenticated and attempt-bound submission terminalizes the one-attempt Lease, including a semantically invalid result; unauthenticated/unbound submissions do not mutate it. This prevents replacement/replay but permits an authenticated malformed submission to consume an attempt.

This is an OWNER ACCEPTANCE GATE, not accepted policy. The owner must explicitly choose between:
- Option A — consume on first authenticated attempt-bound submission (strongest anti-replacement semantics; higher availability/DoS risk); or
- Option B — consume only after a bounded pre-validation phase (lower accidental-consumption risk; greater parser/resource abuse and race complexity; requires a precise, independently reviewed definition of which failures are non-terminal).

No implementation may choose either option implicitly. Until the owner decision and adversarial review, Lease terminalization is not frozen.

## 7. Required Validation Matrix

Before protocol freeze, machine-readable vectors and tests must cover:
- JCS canonical registry valid/invalid bytes, duplicate keys, invalid UTF-8, BOM, lone surrogate, noncanonical property ordering, numeric serialization, duplicate entry IDs, wrong entry digest and wrong registry digest;
- registry ID/version/entry binding and mutable alias rejection;
- activation before not_before, at start_deadline, after start_deadline, replayed challenge, duplicate activation, revoked registry, stale worker cache, clock rollback, loss of time synchronization and unknown uncertainty;
- revocation before activation, after activation, before result receipt, cancellation race, and controller transaction ordering;
- adapter duplicate mapping, unknown field/status/code, missing process outcome, process/signal conflict, process fields on non-process result, unknown adapter digest, and deterministic cross-language lookup;
- concurrent identical submissions, concurrent conflicting submissions, crash before/after transaction commit, outbox replay, duplicate request, DB uniqueness conflict;
- artifact upload then crash, digest mismatch, quarantine retention, orphan cleanup, failed promotion, and proof that unaccepted artifacts remain inaccessible;
- terminalization Option A and Option B race/DoS tests before the owner selects one.

Vectors must distinguish parse, JCS, schema, cryptographic, registry, time, revocation, state-machine, policy, datastore, and artifact layers. Documentation is not evidence that a vector passed.

## 8. External Standards and Design Notes

- RFC 8785 (JCS) is the proposed canonical JSON serialization basis. It requires duplicate property names to be absent, constrains inputs to I-JSON, defines deterministic property sorting and UTF-8 output. It does not replace schema validation.
- RFC 8915 (NTS) is a candidate mechanism for authenticated NTP synchronization. It authenticates time-server identity and NTP exchanges but does not, by itself, prove correct system-clock operation, source diversity, uncertainty bounds, or operational monitoring.

References:
- https://www.rfc-editor.org/rfc/rfc8785.html
- https://www.rfc-editor.org/rfc/rfc8915.html

## 9. Remaining Gates and Non-Decisions

OPEN:
1. Trusted controller clock source, uncertainty calculation/bound, monitoring, holdover, rollback handling, and fail-closed operational evidence (HIGH).
2. Owner acceptance of Lease terminalization Option A versus Option B (MEDIUM).
3. Independent review and executable validation of JCS registry, activation/revocation, atomic transaction/outbox, and declarative adapter design.
4. JOSE profile and signing-key lifecycle, numeric resource maxima, sandbox enforcement, artifact/archive policy, provenance trust root, and independent cryptographic/security review.

No numeric clock uncertainty, resource maximum, key algorithm, retention duration, or owner policy is invented.

## 10. Governance

Status: PROPOSED — NOT FROZEN. This document does not close earlier audits as independently verified. Existing PDR, schemas, and vectors remain unchanged pending an explicit coordinated migration approval. No runtime, workflow, runner, dispatch, credential, signing key, Vault, relay, infrastructure, production execution, settings change, or merge is authorized.

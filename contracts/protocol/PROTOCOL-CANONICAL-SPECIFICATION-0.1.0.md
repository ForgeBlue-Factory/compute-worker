# Public Canonical Worker Protocol Specification 0.1.0

Document ID: CWP-CPS-0.1.0
Status: PROPOSED — NOT FROZEN
Date: 2026-12-19
Scope: public-safe shared wire-contract semantics for the ForgeBlue compute worker
Authority: proposal only; not implementation authorization
Related: CWP-PDR-001; CWP-AR2-2026-12-19-001; private counterpart FBC-CPS-0.1.0

## 1. Purpose and boundary

This document proposes a canonical public worker contract aligned with the private control-plane protocol. It resolves the public-facing portion of the nine open adversarial-review findings: field vocabulary, signed-grant representation, digest binding, schema references, time semantics, resource ceilings, task types, result invariants, artifact validation, and executable test-vector expectations.

This is a proposal, not a frozen wire format, cryptographic algorithm decision, implementation, or authorization to execute tasks. The public repository intentionally excludes private controller internals, private endpoints, signing keys, credentials, customer data, internal policy thresholds, and storage details.

The task envelope is descriptive and never grants authority. The worker is an untrusted execution boundary. Only a valid, independently verifiable, attempt-scoped grant may authorize a bounded operation, and worker-side verification does not replace controller-side acceptance.

## 2. Normative language and status

MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY express proposed requirements only while this document remains PROPOSED. They become normative only after explicit acceptance.

A schema, fixture, token-shaped string, or worker self-report does not prove implementation or security verification.

## 3. Canonical shared field dictionary

The following names are proposed as the only canonical vocabulary for the shared wire contract. Do not emit multiple aliases in one message.

| Concept | Canonical field | Meaning |
|---|---|---|
| Protocol version | `protocol_version` | Shared protocol semantics version |
| Grant claims schema | `grant_schema_version` | Claims schema version |
| Issuer | `issuer_id` | Stable issuer identifier |
| Grant | `grant_id` | Unique grant identifier |
| Task | `task_id` | Logical task ID retained across retries |
| Attempt | `attempt_id` | Unique one-execution attempt ID |
| Lease | `lease_id` | Unique one-attempt authorization ID |
| Audience | `audience` | Authorized worker pool/service |
| Task type | `task_type` | Registry-controlled operation identifier |
| Task definition | `task_definition_digest` | Digest of immutable task definition bytes |
| Inputs | `input_digest_set` | Identity-bound immutable input digest records |
| Capabilities | `permitted_capabilities` | Explicit granted capability allowlist |
| Resource ceilings | `resource_limits` | Authorized maximum values |
| Issue time | `issued_at` | Grant issuance instant |
| Earliest start | `not_before` | Earliest permitted execution instant |
| Expiry | `expires_at` | Exclusive expiry instant |
| Replay nonce | `nonce` | Unique unpredictable anti-replay value |
| Policy version | `policy_version` | Policy version used for authorization |
| Classification decision | `classification_decision_id` | Decision reference; opaque to worker if not needed |
| Grant digest in result | `grant_digest` | Algorithm and digest of exact signed grant bytes |

The JOSE protected header's `kid` is proposed as the sole signing-key identifier. No claim-level duplicate is required. The worker resolves `kid` only through an out-of-band trusted key configuration; a key embedded in the token is not trusted.

### 3.1 Identifier semantics

Identifiers are opaque, immutable, case-sensitive strings. Exact syntax, entropy, and length limits must be fixed before schema freeze.

- `task_id` remains stable across retries.
- Every retry receives fresh `attempt_id`, `lease_id`, `grant_id`, and `nonce`.
- A grant and lease authorize exactly one attempt and one audience.
- The worker never mints or rewrites controller-issued identifiers.
- Reused attempt-scoped identifiers are rejected.

## 4. Grant claims and signed transport

### 4.1 Proposed representation

The grant claims payload is a JSON object validated against a claims-only schema and MUST NOT contain a `signature` property.

The signed transport is proposed to be a standard JWS Compact Serialization string: protected header, payload, signature. The worker verifies the token using an out-of-band trusted key set, then validates the decoded claims. The current draft model of placing a signature field inside the claims object is not retained.

This is a preferred model, not a final JOSE decision. Do not implement custom cryptography or a bespoke wrapper.

### 4.2 Candidate protected header and cryptographic boundary

Candidate protected header parameters are `alg`, `typ`, and `kid`. The final profile must pin the allowed algorithm and type. The earlier JWS Compact + EdDSA/Ed25519 candidate remains unapproved.

Reject `none`, algorithm substitution, unsupported critical headers, unknown keys, malformed UTF-8, duplicate JSON member names, invalid base64url, and ambiguous parser behavior. Never trust a key supplied by the token itself. Key rotation and revocation behavior must be specified before implementation.

### 4.3 Exact digest preimages

Proposed byte-level rules:

1. Verify the JWS using the selected standard serialization's defined signing input.
2. In the result, `grant_digest` is SHA-256 over the exact ASCII bytes of the complete compact JWS token as received, including separators—not decoded claims alone.
3. `task_definition_digest` hashes the exact bytes of an immutable definition artifact. Structured JSON requires a separately reviewed canonicalization profile; ordinary parse-and-reserialize is not sufficient.
4. Each input digest hashes exact immutable input bytes and binds `input_id`, algorithm, digest, `size_bytes`, and `media_type`.
5. Algorithm identifiers are explicit and allowlisted. SHA-256 is a candidate interoperability default, not a final cryptographic policy decision.
6. Input IDs are unique. The grant's input set must match the authorized immutable inputs exactly; positional association alone is insufficient.

## 5. Schema resolution and validator profile

The current relative `$ref` from a URN base is not a portable design.

Preferred proposal: use a versioned, self-contained schema bundle with stable absolute resource identifiers and absolute references, preloaded into a local validator registry. Runtime schema validation must not fetch network resources. Public and private shared-contract copies must use matching identifiers and deterministic content digests.

Inlining shared definitions is an alternative but increases duplication. Whichever strategy is chosen, a clean local validation test with network access disabled is required. The validator profile must pin JSON Schema Draft 2020-12 and explicitly require format assertion or an equivalent strict application parser for security-sensitive formats.

## 6. Time semantics

All timestamps use a strict UTC representation ending in `Z`; numeric offsets are rejected. The exact grammar, fractional precision, and leap-second handling remain open pending parser-profile review.

Proposed invariants:

- `issued_at <= not_before < expires_at`.
- Grant lifetime must not exceed the task-type and worker-pool policy TTL.
- Expiry is exclusive: execution is invalid when trusted current time is greater than or equal to `expires_at`.
- Only an explicitly configured skew allowance may be applied to not-before checks. It never extends expiry or TTL.
- Use monotonic time for runtime duration; wall-clock time is for correlation and audit.
- Result `started_at` and `finished_at` must be ordered and reconciled with the grant window.
- Worker-side validation is not authoritative for controller acceptance.
- Renewal, heartbeat, cancellation, and clock trust require separate state-machine rules; renewal must not silently widen scope.

No numeric skew or TTL is selected by this proposal.

## 7. Resource ceilings

Task requests and grant ceilings are separate. A grant expresses the maximum authorized budget.

Proposed dimensions:

| Dimension | Proposed field | Unit / interpretation |
|---|---|---|
| CPU | `cpu_millicores` | Enforceable CPU quota/budget |
| Memory | `memory_bytes` | Maximum memory |
| Wall time | `wall_time_ms` | Maximum elapsed duration |
| Disk | `disk_bytes` | Maximum writable workspace |
| Network volume | `network_egress_bytes` | Maximum outbound bytes |
| Network destinations | `network_destinations` | Explicit destination allowlist |
| File count | `max_file_count` | Maximum output files |
| Per-file size | `max_file_bytes` | Maximum bytes per file |
| Total output | `max_total_output_bytes` | Aggregate output ceiling |

Omission must never mean unlimited. Every applicable dimension is mandatory; disabled dimensions must be explicitly represented. Destination allowlisting and egress byte budgets are independent controls.

The controller must ensure:

`0 <= granted_limit <= requested_limit <= policy_maximum`

Policy maxima remain undecided and must not be invented in this contract. The worker must enforce granted ceilings through a real isolation boundary; schema fields and self-reported usage do not prove enforcement. Resource measurement and provenance must be reported honestly.

## 8. Task type and capability registry

The worker supports only task types in a versioned, controller-authoritative registry. Each entry defines its stable identifier/version, public-safe eligibility, immutable definition format, input media/size rules, capability allowlist, resource requirements, output contract, side-effect policy, and deprecation rules.

Unknown or unsupported task types are rejected. Free-form task instructions, prompts, LLM output, environment variables, or result metadata never grant capabilities.

The worker's permitted capabilities must be a subset of the task registry and grant. It cannot widen permissions or reinterpret descriptive text as authority.

## 9. One-attempt lease and replay behavior

One lease authorizes one attempt for one audience. The controller remains authoritative for durable lease state and replay prevention.

The worker must reject invalid signatures, unsupported versions, audience mismatch, identifier mismatch, input/task digest mismatch, not-before violations, expiry, and unknown critical fields. Worker-local nonce tracking is defense in depth only.

Retries preserve `task_id` but use new attempt-scoped identifiers. Duplicate claims, replayed results, stale attempts, cancelled/expired/revoked leases, and duplicate terminal submissions must be rejected or handled by deterministic idempotent rules at the controller. Atomic state transitions and concurrency behavior require a separate controller state-machine decision.

## 10. Result binding and status invariants

Every result binds `protocol_version`, `task_id`, `attempt_id`, `lease_id`, `grant_id`, and `grant_digest`. It includes worker/runtime identity claims (not attestation unless an independent trust root is defined), ordered timestamps, terminal status, bounded diagnostics, artifact inventory, and resource usage with measurement provenance.

Proposed status rules:

- `succeeded`: success exit semantics and all required outputs must pass validation.
- `failed`: include bounded failure classification; partial outputs remain quarantined unless policy says otherwise.
- `cancelled`: a worker claim is not proof of controller cancellation.
- `timed_out`: duration is reconciled against the granted wall-time ceiling.
- Unknown statuses are rejected.

Schema validation alone cannot prove cross-message binding, lease state, actual bytes, resource enforcement, or policy compliance.

## 11. Artifact validation and quarantine

The worker should perform preflight checks, but the controller must independently validate received bytes. The worker's manifest is untrusted metadata.

Required validation concepts:

1. Bind result to the exact grant and attempt.
2. Enforce transfer byte/object-count limits before extraction.
3. Normalize paths under a specified Unicode/separator policy.
4. Reject absolute paths, traversal, NUL/control characters, escaping symlinks/hard links, duplicate normalized paths, and case-fold collisions where relevant.
5. Reject undeclared files and unsupported media types.
6. Recompute digests and sizes from actual received bytes.
7. Enforce file-count, per-file, and total-output limits.
8. Inspect archive metadata before extraction; reject traversal, link escapes, archive bombs, excessive expansion, and unsupported features.
9. Quarantine output until all required checks pass.
10. Never execute or import artifacts during validation.

Exact Unicode normalization, archive allowlist, expansion limits, and platform-specific path rules remain open. Uncertain content is rejected.

## 12. Executable contract-vector format

Test vectors must be machine-readable and identify their validation layer:

- PARSE: UTF-8, duplicate keys, JSON grammar, token/base64url structure.
- SCHEMA: dialect, local references, fields, types, enums, bounds.
- CRYPTO: signature, algorithm, key state, protected header.
- TIME: UTC grammar, ordering, TTL, not-before, expiry, skew.
- STATE: replay, duplicate lease use, retry, cancellation, supersession.
- POLICY: registry, classification, audience, capabilities, resource ceilings.
- ARTIFACT: path, bytes, digest, media type, archive, symlink, collision, quarantine.

Each case requires a stable ID, fixture or deterministic mutation, expected outcome, expected error code, and rationale. Duplicate JSON keys and invalid UTF-8 require raw byte fixtures or explicit byte-generation recipes. A placeholder/invalid signature fixture must never be labelled cryptographically valid.

Negative coverage must include algorithm substitution, `alg=none`, unknown/revoked key, unknown critical header, audience mismatch, invalid time boundaries, replay races, unknown task types, capability widening, resource overruns, symlink escape, traversal, Unicode/case collisions, undeclared files, digest/size mismatch, archive traversal, and aggregate output overflow.

## 13. Versioning and compatibility

Task envelope, grant claims, result manifest, task registry, and policy are independently versioned but share one compatibility matrix.

- No silent downgrade or permissive fallback.
- Unsupported major versions are rejected.
- Unknown security-critical fields and unregistered extensions are rejected.
- Extensions cannot add authority unless explicitly registered and versioned.
- Changes to authorization scope, digest preimage, signature input, or required semantics require an explicit compatibility/migration decision.
- The worker must use the exact schema bundle/version approved for the grant.
- Public and private shared-contract copies are compared by deterministic digest.
- Backward compatibility never weakens validation.

### 13.1 Draft vocabulary migration map

| Existing draft term | Proposed canonical term | Required action |
|---|---|---|
| `issuer` | `issuer_id` | Rename or define versioned alias |
| absent | `grant_schema_version` | Add in coordinated schema revision |
| `task_definition_sha256` | `task_definition_digest` | Algorithm+digest structure |
| `input_digests` | `input_digest_set` | Bind ID, digest, size, media type |
| `allowed_capabilities` | `permitted_capabilities` | Align all contract documents |
| claim `key_id` | protected-header `kid` | Remove duplicate claim unless justified |
| `policy_decision_version` | `policy_version` + `classification_decision_id` | Separate policy version and decision identity |
| `grant_sha256` | `grant_digest` | Define exact token-byte preimage |

This is a proposed mapping only. Existing schemas and vectors are unchanged.

## 14. Public/private compatibility boundary

| Component | Shared contract | Public worker may know | Must remain private |
|---|---|---|---|
| Task envelope | IDs, task type, immutable inputs, requested resources | Public-safe task content | Internal classification evidence |
| Grant | Canonical claims, audience, capabilities, ceilings, time | Claims required for verification and execution | Signing private keys and internal policy thresholds |
| JWS | Same serialization/profile | Trusted public verification material | Key custody and signing operation |
| Lease | One-attempt semantics | Worker-observed lifecycle | Authoritative controller state |
| Result | IDs, grant digest, status, artifacts, usage | Submission contract | Acceptance decisions and audit internals |
| Artifact | Path and byte-safety requirements | Worker preflight rules | Quarantine/storage/promotion internals |
| Task registry | Stable public task IDs and versions | Supported entries | Eligibility and rollout controls |
| Test vectors | Shared wire-contract cases | Parser/crypto/worker cases | Controller-only state/policy cases |

No private endpoint, secret, credential, customer data, private storage access, or internal operational evidence belongs in this repository.

## 15. Open decisions and acceptance gates

Still undecided: final JOSE profile and algorithm; key lifecycle; schema ID/bundle strategy; exact timestamp grammar, skew and TTL; numeric resource ceilings and network destinations; task registry governance; task-definition canonicalization; controller lease state machine; worker provenance trust root; artifact/archive/path policy; vector format and independent review ownership.

Before implementation: independent cryptographic and security review; accepted canonical field dictionary; pinned local Draft 2020-12 validator profile; executable positive/negative vectors; replay/concurrency tests; resource enforcement evidence; artifact quarantine tests; cross-repository compatibility verification; and separate explicit user authorization.

## 16. Explicit non-authorization

This document does not authorize worker code, Actions workflows, runners, dispatch, credentials, secrets, signing-key generation, Vault, relay, private storage access, infrastructure, production execution, billing or branch-protection changes, or merging.

No runtime security property is claimed to exist. The worker remains unimplemented and untrusted. All decisions remain PROPOSED until explicitly accepted.

# Canonical Protocol Resolution 0.1.3 — Public Worker

Document ID: CWP-CPR-0.1.3
Status: PROPOSED — NOT FROZEN
Date: 2026-12-19
Supersedes for design discussion: CWP-CPR-0.1.2 (no accepted protocol exists)
Authority: design proposal only; no implementation or settings authorization

## 1. Purpose and change boundary

This revision addresses CAR5 design findings by binding task interpretation to immutable registry content, fixing the timestamp lexical profile, defining a fail-closed initial network profile, separating Process and Non-Process outcomes, and making the one-attempt rejection rule explicit.

This is not protocol acceptance, schema approval, independent security assurance, or implementation authorization. Existing PDRs, schemas, and vectors remain unchanged. No runtime, workflow, runner, dispatch, credential, signing key, Vault, relay, infrastructure, billing, branch-protection change, or merge is authorized.

## 2. CAR5 disposition

| Finding | 0.1.3 proposal | Status |
|---|---|---|
| CAR5-001 timestamp profile | UTC Z, whole seconds, no fractions or leap seconds; trusted-clock and skew bound remain a separate deployment gate | Partially resolved; skew/clock gate OPEN |
| CAR5-002 network enforcement | Initial profile forbids all egress; any future network profile requires a separately versioned enforcement specification and evidence | Resolved conservatively for initial profile; future network remains NO-GO |
| CAR5-003 immutable registry | Grant binds registry ID, version, digest, and entry digest; worker verifies exact immutable bytes | Resolved in proposal; vectors and registry lifecycle review pending |
| CAR5-004 lease consumption | Bound authenticated timely submissions terminalize the attempt even when semantically invalid; unbound/unauthenticated submissions do not mutate lease state | Explicit proposal; availability acceptance remains OPEN |
| CAR5-005 runtime outcome semantics | Registry binds execution model and versioned outcome adapter; Process exit semantics cannot be used for Non-Process tasks | Resolved in proposal; vectors and adapter review pending |

## 3. Timestamp lexical profile

Protocol 0.1.3 fixes the lexical representation to exactly UTC RFC 3339 whole-second form:

`YYYY-MM-DDTHH:mm:ssZ`

Fractional seconds, numeric offsets, lowercase `z`, whitespace, leap-second value `:60`, invalid calendar values, and parser normalization are rejected. The parser MUST validate calendar correctness, not merely match a regular expression. No implementation may round or truncate an input timestamp.

The ordering and exclusive-boundary rules in 0.1.2 remain unchanged:
`issued_at <= not_before < start_deadline <= execution_deadline < expires_at <= result_submit_deadline`.

Controller receipt time is recorded by the controller's trusted UTC clock. Elapsed execution budgets use a monotonic clock local to the enforcing execution boundary; wall-clock adjustments MUST NOT extend elapsed budgets. Worker-reported timestamps remain claims.

This lexical decision does not establish clock correctness. Before protocol freeze, the deployment profile MUST identify the trusted clock source, its monitoring/holdover behavior, the maximum uncertainty/skew accepted for worker-side start gating, and fail-closed behavior when uncertainty is unknown or exceeds the approved bound. No numeric skew tolerance is invented here. A skew allowance MUST NOT extend controller-side result receipt deadlines. Until this profile is approved and testable, time-sensitive worker execution remains NO-GO.

## 4. Immutable Task Registry binding

### 4.1 Required Grant claims

Every signed Grant MUST bind:
- `task_registry_id`: stable ASCII registry namespace identifier;
- `task_registry_version`: immutable version identifier;
- `task_registry_digest`: SHA-256 digest object over the exact raw bytes of the immutable registry snapshot;
- `task_entry_id`: stable identifier of the selected task definition;
- `task_entry_digest`: SHA-256 digest object over the exact raw bytes of that entry's immutable definition artifact.

The registry snapshot format MUST define deterministic entry boundaries and byte extraction. The registry digest is over the complete stored snapshot bytes; the entry digest is over the exact stored entry bytes, not a parse-and-reserialize representation. Registry and entry digests use the 0.1.2 SHA-256 object representation.

### 4.2 Worker interpretation rules

The worker MUST obtain the registry snapshot from a trusted, immutable distribution mechanism, verify its digest and selected entry digest, and verify that registry ID/version and task entry match the Grant. It MUST NOT resolve a mutable alias such as `latest`, consult an unversioned remote registry for execution semantics, or silently substitute a newer entry.

Missing snapshot, unknown registry/version/entry, digest mismatch, unsupported execution model, or disagreement between registry and Grant is a pre-execution refusal. No task code runs. A refusal is reported under the one-attempt rules in Section 7.

The registry entry MUST define task type, execution model, input requirements, resource applicability, permitted capabilities, output contract, and outcome adapter identity/version. The Grant MUST be a subset of the immutable entry and current issuer policy. A registry entry is descriptive policy input, never a substitute for the signed Grant.

### 4.3 Revocation and retention

Registry versions are immutable and never overwritten. A version may be marked revoked by the authoritative controller policy. New Grants MUST NOT be issued against a revoked version. The controller MUST re-check revocation before dispatch and result acceptance. A worker MUST fail closed if the Grant carries an explicit revocation epoch/version that it cannot validate under the selected deployment profile.

The registry owner MUST retain exact registry and entry bytes for at least the lifetime of every Grant, result, audit record, and applicable dispute/retention period. The precise retention duration is a policy decision and is not set here.

## 5. Initial network profile: no egress

The initial public-safe execution profile is `NETWORK_NONE_V1`:
- `network_egress_bytes = 0`;
- `network_destinations = []`;
- network applicability is false;
- no DNS resolution, outbound socket, proxy, tunnel, redirect, package fetch, metadata endpoint, or alternate egress path is permitted during task execution.

A task requiring network access is ineligible for this initial profile and MUST be denied or routed to a separately reviewed environment; it MUST NOT receive an exception through an ad hoc hostname allowlist.

Any future network-enabled profile requires a new versioned protocol/profile and a separate evidence package covering resolver behavior, CNAME chains, A/AAAA answers, IPv4/IPv6 policy, DNS rebinding, actual peer-address verification, proxies, tunnels, connection pooling, redirects, TLS identity, and all alternate egress paths. Hostname-only allowlisting is insufficient. Until that package is independently reviewed and runtime-enforced, network remains unavailable.

## 6. Execution model and outcome adapter

### 6.1 Registry-bound execution model

Each immutable task entry MUST declare exactly one:
- `PROCESS_V1`: a bounded operating-system process whose exit status is defined by the selected process adapter;
- `NON_PROCESS_V1`: a task executed by a non-process engine or service adapter, with a separately versioned typed outcome contract.

The registry entry MUST bind `outcome_adapter_id`, `outcome_adapter_version`, and `outcome_adapter_digest`. The Grant binds the registry and entry digests, thereby transitively binding this adapter. The worker MUST reject unknown or mismatched adapters.

### 6.2 Result shape

Every Result carries a common status and timing envelope. Execution-specific outcome is a discriminated object:
- For `PROCESS_V1`, `execution_outcome.kind = "process"` and contains exactly one terminal representation: integer exit_code or registered signal. Exit code zero is success; nonzero exit or registered signal is failure unless a task-specific adapter explicitly defines a narrower mapping.
- For `NON_PROCESS_V1`, `execution_outcome.kind = "non_process"` and contains adapter_id, adapter_version, and a registered outcome_code. It MUST NOT contain process exit_code or signal fields. The adapter defines the mapping from typed outcomes to succeeded/failed/cancelled/timed_out.
- For a pre-start refusal, `execution_outcome = null`.

The common status values remain `succeeded`, `failed`, `cancelled`, `timed_out`, and `rejected`. Status validity is checked against the execution model and adapter, not by assuming every task has a process exit code. The adapter definition MUST be immutable, digest-bound, and available to the controller for independent interpretation. Worker-provided adapter text is never executable policy.

### 6.3 Cross-field validation

The controller MUST validate:
1. Grant signature and audience;
2. task/attempt/lease/grant binding;
3. registry snapshot and entry digests;
4. execution model and adapter identity;
5. status/outcome compatibility;
6. timestamps and controller-side deadlines;
7. artifact inventory and independently recomputed digests;
8. resource usage and policy constraints.

A mismatch causes quarantine/rejection; it does not cause the controller to reinterpret the result using a different adapter.

## 7. One-attempt Lease and invalid submissions

### 7.1 Authentication and binding boundary

A submission is `authenticated_and_attempt_bound` only after the controller verifies the transport/authentication mechanism selected for the deployment, validates the Grant signature and audience, and matches task_id, attempt_id, lease_id, grant_id, and the exact Grant digest to the authoritative issued Lease.

Unauthenticated, malformed-before-authentication, unknown-Grant, wrong-audience, wrong-attempt, wrong-lease, or otherwise unbound submissions MUST NOT mutate authoritative Lease state. They are rate-limited and recorded only in a bounded security telemetry channel that cannot create or overwrite an attempt result.

### 7.2 Terminalization rule

For a timely, authenticated, attempt-bound submission:
- the first submission atomically consumes the one-attempt Lease;
- if semantic, status, resource, or artifact validation fails, the controller records a terminal `result_rejected` outcome with a stable machine-readable reason code and quarantines untrusted artifacts;
- a valid result transitions to the normal accepted/rejected controller disposition as defined by policy;
- an authenticated pre-start worker refusal is also terminal for that attempt;
- duplicate byte-identical submissions are idempotent and return the recorded disposition;
- a different submission after terminalization cannot replace the first result and is recorded as a conflict/replay event.

A late submission is classified as LATE under the controller receipt clock and cannot reopen or consume an already terminal Lease. Cancellation/revocation ordering remains controller-serialized as defined in 0.1.2.

### 7.3 Recovery and availability trade-off

Recovery requires a new attempt_id, lease_id, grant_id, nonce, and newly issued Grant. Reusing the consumed Lease to upload a corrected result is prohibited. The controller may issue a new attempt only after policy re-evaluation and any required operator approval.

This rule prevents same-Lease replacement/replay but creates an availability and denial-of-service trade-off: a validly authenticated but malformed first submission can terminalize an attempt. Mitigations belong outside the Lease semantics: strict sender-side validation, bounded submission size, rate limits, authenticated transport, per-principal quotas, alerting, and controlled new-attempt issuance. These controls are requirements for a future deployment, not implemented here.

The trade-off is explicit but remains an owner-acceptance gate. No implementation may silently choose a different consumption rule.

## 8. Required validation vectors before freeze

Add machine-readable vectors for:
- whole-second UTC acceptance; fractional seconds, offsets, lowercase z, leap second, invalid dates, whitespace, and boundary equality rejection;
- missing, mismatched, revoked, or substituted registry snapshot/entry; mutable alias rejection;
- registry resource-applicability mismatch and unknown adapter;
- PROCESS_V1 success/failure/signal combinations and rejection of process fields on NON_PROCESS_V1;
- NON_PROCESS_V1 adapter/version/outcome mapping and unknown outcome codes;
- unauthenticated/unbound submission leaves Lease unchanged;
- first authenticated bound invalid result terminalizes Lease;
- duplicate identical submission is idempotent; conflicting replacement is rejected;
- late result, cancellation/revocation ordering, and new-attempt recovery.

Vectors MUST distinguish parse, schema, cryptographic, registry, state-machine, policy, and artifact validation layers. No vector is considered passed merely because it is documented.

## 9. Remaining gates and explicit non-decisions

Still unresolved:
- trusted clock source, uncertainty measurement, and numeric start-skew tolerance;
- independent review of registry snapshot canonical storage and distribution trust;
- independent acceptance of the Lease terminalization/availability trade-off;
- future network-enabled profile and actual enforcement evidence;
- JOSE profile, signing-key lifecycle, and independent cryptographic review;
- numeric resource policy maxima, sandbox enforcement, artifact/archive policy, and provenance trust root;
- executable validators, concurrency/replay tests, and cross-language vectors.

The initial network profile remains no-egress. No numeric clock tolerance, resource maximum, cryptographic algorithm, or retention duration is invented.

## 10. Governance

Status remains PROPOSED — NOT FROZEN. This document does not close CAR3, AR2, or CAR5 as independently verified. Existing PDR, schemas, and vectors remain unchanged pending a separately reviewed coordinated migration. No runtime, workflow, runner, dispatch, credentials, signing keys, Vault, relay, infrastructure, production execution, settings change, or merge is authorized.

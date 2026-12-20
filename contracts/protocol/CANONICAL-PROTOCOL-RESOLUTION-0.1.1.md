# Canonical Worker Protocol Resolution 0.1.1 — Public Contract

Document ID: CWP-CPR-0.1.1
Status: PROPOSED — NOT FROZEN
Date: 2026-12-19
Scope: public-safe shared wire contract and worker-visible defensive behavior
Authority: design proposal only; no implementation or execution authorization

## 1. Purpose and status

This resolution responds to CWP-CAR3-2026-12-19-001 and aligns the public contract with the private counterpart FBC-CPR-0.1.1. It defines shared JSON shapes, digest object semantics, resource migration rules, time/deadline distinctions, worker-visible lease/result behavior, and artifact preflight requirements.

This is not an accepted or frozen protocol. Examples are illustrative, not production fixtures or valid signed grants. No JOSE algorithm, key lifecycle, numeric resource ceiling, TTL, skew value, schema namespace, or archive allowlist is selected. Existing PDR, schemas, and vectors remain drafts and unchanged.

MUST/MUST NOT/SHOULD/SHOULD NOT are proposed requirements only. This document authorizes no worker code, Actions workflow, runner, dispatch, credential, secret, signing key, Vault, relay, infrastructure, production execution, billing/settings change, or merge.

## 2. Shared contract parity

| Requirement | Identical shared wire contract | Private-only responsibility (not exposed here) | Public worker responsibility |
|---|---|---|---|
| Task | IDs, task type/version, immutable input records, requested resources | classification evidence and internal approval | validate structure and exact declared inputs |
| Grant | canonical claims, audience, capabilities, resource ceilings, time window | issuance and signing-key custody | verify standard signed transport against preconfigured trust |
| Lease | one grant = one attempt + one audience; retries use fresh attempt-scoped IDs | durable authoritative state and replay store | local replay checks are defense in depth only |
| Time | grammar, start/finish meanings, grant/deadline fields | trusted receipt timestamp and acceptance decision | enforce local start/finish constraints; report timestamps as claims |
| Result | IDs, grant digest, status, artifacts, resource usage | receipt ledger, acceptance/rejection, quarantine/promotion | submit bounded untrusted result; do not claim acceptance |
| Resources | field names, units, zero/omission semantics | policy maxima and independent measurement | enforce only through actual isolation controls; report measurement source |
| Artifacts | manifest/path/digest/size rules | independent receive validation and quarantine | preflight only; never treat it as controller acceptance |
| Task registry | stable public task type/version | eligibility and rollout policy | support only provisioned entries |
| Vectors | shared parse/schema/time/crypto/artifact cases | controller-only state/policy/replay tests | parser, verification, local enforcement and preflight cases |

Any field crossing the worker/controller boundary, status value, timestamp meaning, and digest preimage must have one shared definition and cross-repository test. Private endpoints, policy thresholds, signing keys, customer data, and private operational evidence do not belong in this repository.

## 3. Illustrative canonical JSON

Examples below are explanatory only. Exact identifier syntax, string bounds, digest encoding, extension policy, and schemas remain open.

### 3.1 Descriptive task envelope (not authority)

```json
{
  "protocol_version": "0.1",
  "task_id": "task_example_01",
  "task_type": "synthetic.transform",
  "task_type_version": "1",
  "task_definition_digest": {"algorithm": "sha-256", "value": "TASK_DEFINITION_DIGEST_TBD"},
  "inputs": [
    {
      "input_id": "source-1",
      "digest": {"algorithm": "sha-256", "value": "INPUT_DIGEST_TBD"},
      "size_bytes": 128,
      "media_type": "application/octet-stream"
    }
  ],
  "requested_capabilities": ["read_declared_inputs", "write_declared_outputs"],
  "requested_resource_limits": {
    "cpu_millicores": 250,
    "memory_bytes": 67108864,
    "wall_time_ms": 30000,
    "disk_bytes": 1048576,
    "network_egress_bytes": 0,
    "network_destinations": [],
    "max_file_count": 4,
    "max_file_bytes": 262144,
    "max_total_output_bytes": 524288
  }
}
```

Values are arbitrary examples, not recommendations. A task envelope never grants capabilities or resources.

### 3.2 Claims-only grant payload

```json
{
  "protocol_version": "0.1",
  "grant_schema_version": "0.1.1",
  "issuer_id": "issuer.example",
  "grant_id": "grant_example_01",
  "task_id": "task_example_01",
  "attempt_id": "attempt_example_01",
  "lease_id": "lease_example_01",
  "audience": "worker-pool.synthetic-v1",
  "task_type": "synthetic.transform",
  "task_type_version": "1",
  "task_definition_digest": {"algorithm": "sha-256", "value": "TASK_DEFINITION_DIGEST_TBD"},
  "input_digest_set": [
    {
      "input_id": "source-1",
      "algorithm": "sha-256",
      "value": "INPUT_DIGEST_TBD",
      "size_bytes": 128,
      "media_type": "application/octet-stream"
    }
  ],
  "permitted_capabilities": ["read_declared_inputs", "write_declared_outputs"],
  "resource_limits": {
    "cpu_millicores": 250,
    "memory_bytes": 67108864,
    "wall_time_ms": 30000,
    "disk_bytes": 1048576,
    "network_egress_bytes": 0,
    "network_destinations": [],
    "max_file_count": 4,
    "max_file_bytes": 262144,
    "max_total_output_bytes": 524288
  },
  "issued_at": "2026-12-19T12:00:00Z",
  "not_before": "2026-12-19T12:00:00Z",
  "expires_at": "2026-12-19T12:05:00Z",
  "start_deadline": "2026-12-19T12:01:00Z",
  "execution_deadline": "2026-12-19T12:04:00Z",
  "result_submit_deadline": "2026-12-19T12:10:00Z",
  "nonce": "NONCE_VALUE_TBD",
  "policy_version": "policy.example.v1",
  "classification_decision_id": "classification_decision_example"
}
```

The claims contain no `signature`, `key_id`, or `signing_key_id`. `kid` is proposed only in the JOSE protected header; final profile remains undecided.

### 3.3 Signed transport shape

Candidate standard JWS Compact Serialization:

```text
BASE64URL(protected-header).BASE64URL(exact-claims-payload-bytes).BASE64URL(signature)
```

Illustrative header only:

```json
{"alg":"<PINNED_PROFILE_VALUE>","typ":"<REGISTERED_OR_SPECIFIED_TYPE>","kid":"key-id-from-trust-registry"}
```

The verifier resolves the key only from out-of-band trusted configuration. Algorithm, type, key type, library profile, critical headers, and key lifecycle remain OPEN. This proposal does not authorize key generation or signing implementation.

### 3.4 Digest object

```json
{"algorithm":"sha-256","value":"ENCODING_TO_BE_FROZEN"}
```

Proposed rules:
- `algorithm` is a lowercase identifier from a closed allowlist.
- One encoding (base64url or lowercase hex) must be selected and pinned; mixed encodings are rejected.
- `task_definition_digest` hashes exact immutable definition bytes; structured JSON requires a separately approved canonicalization profile.
- Each input record binds unique `input_id`, algorithm, value, `size_bytes`, and `media_type`. The array is deterministic; exact bytewise ordering/collation must be fixed before freeze.
- `grant_digest` hashes the exact ASCII bytes of the complete JWS Compact token received by the controller, including separators. Candidate algorithm is SHA-256.
- JWS signing input follows the selected standard JWS serialization/profile; no custom JSON signing preimage is introduced.
- A digest proves byte equality against a preimage, not authenticity of the source.

### 3.5 Result manifest

```json
{
  "protocol_version": "0.1",
  "task_id": "task_example_01",
  "attempt_id": "attempt_example_01",
  "lease_id": "lease_example_01",
  "grant_id": "grant_example_01",
  "grant_digest": {"algorithm": "sha-256", "value": "EXACT_COMPACT_TOKEN_DIGEST_TBD"},
  "worker_identity": {"kind": "claim", "value": "worker-instance-claim"},
  "started_at": "2026-12-19T12:00:02Z",
  "finished_at": "2026-12-19T12:00:08Z",
  "status": "succeeded",
  "exit": {"code": 0, "signal": null},
  "failure": null,
  "artifacts": [
    {
      "path": "output/result.bin",
      "media_type": "application/octet-stream",
      "size_bytes": 64,
      "digest": {"algorithm": "sha-256", "value": "ARTIFACT_DIGEST_TBD"}
    }
  ],
  "resource_usage": {
    "cpu_millicores_peak": 120,
    "memory_bytes_peak": 33554432,
    "wall_time_ms": 6000,
    "disk_bytes_peak": 131072,
    "network_egress_bytes": 0,
    "measurement_source": "worker_self_report"
  }
}
```

Illustrative only. The final schema must define status-dependent presence/nullability. Worker identity and resource usage are claims unless independently measured. The controller recomputes artifact digests and sizes.

## 4. Resource field and unit migration

| Old draft field | Canonical proposal | Migration rule |
|---|---|---|
| `cpu_millis` | `cpu_millicores` | rename only after confirming identical milli-CPU semantics |
| `wall_time_seconds` | `wall_time_ms` | exact multiplication by 1000 only for integral seconds without overflow; never round down |
| `max_output_bytes` | `max_total_output_bytes` | rename only if old meaning was aggregate output |
| absent | `network_egress_bytes` | add explicitly; old omission is not unlimited |
| absent | `network_destinations` | explicit set; empty means no network destinations |
| absent/optional | `max_file_count`, `max_file_bytes` | explicit for applicable task classes; no inferred defaults |
| `memory_bytes`, `disk_bytes` | same | preserve units and semantics |

Scalar rule: `0 <= granted <= requested <= policy_maximum`, in the same unit. Any lossy, overflowing, or semantically uncertain conversion fails closed; no implicit rounding.

Set rule: granted `network_destinations` MUST be a subset of both requested destinations and policy-allowed destinations. Destination identity, DNS/IP resolution, redirects, proxies, and rebinding protections remain open. Egress byte ceiling is independent.

Zero is explicit zero. Omission is invalid for applicable dimensions and never means unlimited. Whether non-applicable dimensions use zero or an explicit applicability map remains OPEN. No numeric maximum is chosen here.

## 5. Time: start, execution completion, and result delivery

One expiry instant cannot safely express all three. Proposed distinct meanings:

| Field / instant | Meaning |
|---|---|
| `issued_at` | grant issuance |
| `not_before` | earliest valid start |
| `start_deadline` | latest permitted start, exclusive |
| `execution_deadline` | latest permitted completion, exclusive |
| `expires_at` | authorization boundary; no start/continued execution at or after it unless an explicitly approved completion rule says otherwise |
| `result_submit_deadline` | latest trusted controller receipt time |
| `received_at` | controller-observed receipt time; never worker supplied |

Proposed fail-closed behavior:
1. Start only in `[not_before, start_deadline)` while grant is valid.
2. Stop by earliest of `execution_deadline`, `expires_at`, cancellation, revocation, or granted monotonic wall-time budget.
3. A worker-reported `finished_at` before deadline does not prove timely completion.
4. Accept a delayed result only when trusted `received_at < result_submit_deadline`, authoritative lease state allows it, and every other validation passes.
5. Late receipt is rejected/quarantined even if the worker claims earlier completion.
6. No grace period is implied. Any grace must be represented by an explicit bounded result receipt deadline.
7. Cancellation/revocation/supersession precedence and any grandfathering for pre-event completion remain undecided; pending approval, fail closed.

No TTL, skew, grace, or deadline duration is selected.

## 6. Worker-visible lease behavior

| Worker observation | Required behavior |
|---|---|
| invalid signature, unsupported version, wrong audience, mismatched IDs/digests | reject before execution |
| not-before not reached or start deadline/expiry passed | do not start |
| duplicate locally observed nonce/lease/attempt | reject as defense in depth |
| task type not in provisioned registry | reject |
| requested capability not in grant/registry | reject; never widen |
| runtime budget exceeded | stop execution and report bounded timeout/failure |
| cancellation/revocation signal received | stop safely; report observation, not authoritative state |
| result already submitted | do not create a second distinct terminal result; controller handles idempotency |

Worker-local state is not authoritative. The worker cannot prove controller lease state, result receipt, or acceptance.

## 7. Shared result status matrix

| Status | Required worker-side semantics | Controller meaning (not asserted by worker) | Artifact default |
|---|---|---|---|
| succeeded | task-defined success exit; ordered timestamps; required outputs declared | candidate success only after all controller checks | quarantine then promote after validation |
| failed | bounded failure class and exit details when applicable | terminal failure candidate | quarantine; partial outputs only if policy permits |
| cancelled | cancellation claim/reason | not proof controller cancellation occurred | quarantine; normally no promotion |
| timed_out | timeout claim and measured duration source | reconcile against grant budget/deadline | quarantine; normally no promotion |
| rejected | refusal reason; no success claim | worker refusal, distinct from controller rejection | no artifacts expected; unexpected files rejected |
| unknown | any other value | reject | quarantine/reject |

Contradictory status/exit/failure fields are rejected. A result submission is not a consumed lease or accepted result. Unknown statuses are rejected.

## 8. Artifact preflight and controller boundary

Worker preflight must not be described as controller acceptance. Worker should:
- emit only declared relative paths;
- reject absolute paths, traversal, NUL/control characters, ambiguous separators and duplicate normalized paths;
- reject symlinks/hardlinks by default and any link escaping output root;
- reject undeclared files, special files and unsupported media;
- enforce file-count, per-file and aggregate byte ceilings;
- inspect archive metadata before extraction and reject traversal, link escapes, nested bombs, excessive expansion and unsupported features;
- compute digest and size from actual bytes;
- never execute, import, render active content from, or invoke artifact scripts during validation.

The controller independently validates received bytes and keeps outputs quarantined until every check passes. Unicode normalization, archive allowlist/limits, platform path rules, and retention remain OPEN.

## 9. Migration and compatibility requirements

| Existing draft | Proposed 0.1.1 | Required change |
|---|---|---|
| grant object embeds `signature` | claims-only payload + JWS transport | split schema and transport |
| claim `key_id` | protected-header `kid` | remove duplicate claim |
| `issuer` | `issuer_id` | rename |
| absent | `grant_schema_version` | add |
| `task_definition_sha256` | `task_definition_digest` | algorithm/value object |
| `input_digests` | `input_digest_set` | identity/size/media-bound records |
| `allowed_capabilities` | `permitted_capabilities` | rename and registry subset |
| `policy_decision_version` | `policy_version` + `classification_decision_id` | separate meanings |
| `grant_sha256` | `grant_digest` | exact compact-token bytes |
| `cpu_millis` | `cpu_millicores` | semantic equivalence required |
| `wall_time_seconds` | `wall_time_ms` | exact ×1000 conversion only |
| `max_output_bytes` | `max_total_output_bytes` | only if aggregate meaning confirmed |
| missing resource fields | explicit dimensions | no unlimited defaults |

Migration must be coordinated across PDR, private/public schemas, protocol docs, task/result docs, vectors and compatibility matrix. No mixed aliases or implicit downgrade. Existing 0.1.0 drafts remain historical until an approved migration.

## 10. Open decisions and acceptance gates

Still OPEN: JOSE profile/algorithm/key lifecycle; digest encoding and canonical ordering; schema namespace; strict timestamp grammar and all deadline semantics; TTL/skew; numeric resource ceilings and applicability representation; destination identity/enforcement; task registry governance; authoritative lease state machine and crash recovery; cancellation/revocation precedence; status-dependent exit/failure schema; path/archive policy; independent review and executable vectors.

Before acceptance: identical shared fixtures in both repos; deterministic cross-repo digest check; offline Draft 2020-12 validation with format assertion; executable parse/schema/crypto/time/state/policy/artifact vectors; replay/concurrency/crash-recovery/delayed-result tests; resource and destination-set tests; artifact quarantine tests; independent cryptographic/security review; and separate approval for implementation.

## 11. Current disposition and exclusions

CWP-CPR-0.1.1 is PROPOSED — NOT FROZEN. It does not close audit findings without review and evidence. Existing PDR, schemas and vectors are unchanged. No worker runtime, workflow, runner, dispatch, key, secret, Vault, relay, infrastructure, production execution, billing/settings change, or merge is authorized or performed.

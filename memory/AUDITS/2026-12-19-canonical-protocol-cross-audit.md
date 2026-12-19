# Public Canonical Protocol Cross-Audit — CWP-CAR3-2026-12-19-001

Date: 2026-12-19
Status: REVIEW COMPLETE — FINDINGS OPEN
Review type: adversarial author review; not independent third-party assurance
Targets:
- `contracts/protocol/PROTOCOL-CANONICAL-SPECIFICATION-0.1.0.md` (CWP-CPS-0.1.0)
- Private counterpart FBC-CPS-0.1.0 (cross-repository parity only)
- Public PDR-001, public Task/Grant/Result contract drafts and schemas
- Prior public second-pass report CWP-AR2-2026-12-19-001

## 1. Executive disposition

The public canonical proposal improves the intended contract, but it is not yet a complete wire-level specification and is not fully equivalent to its private counterpart. Six cross-specification findings are recorded. They do not close the nine prior CWP-AR2 findings.

**NO-GO remains in force for schema freeze, worker implementation, or execution.**

No private endpoints, credentials, internal thresholds, storage implementation details, or private operational data are included in this report.

## 2. Scope and method

- Re-fetched the public canonical specification, PDR, public Grant schema, Task schema, and prior adversarial report.
- Compared public-safe shared semantics with the private counterpart without copying private implementation details.
- Compared proposed canonical digest/resource vocabulary with current public schemas.
- Cross-checked RFC 7515, JSON Schema Draft 2020-12 format behavior, and RFC 3339.
- No schema validator, cryptographic verifier, runtime, replay-state, artifact parser, or sandbox was executed.

## 3. Findings

### CWP-CAR3-001 — HIGH — Shared contract parity with the private counterpart is incomplete

Evidence:
- CWP-CPS sections 9–11 provide a shorter lease, result, and artifact description than the paired private canonical specification.
- Shared worker-visible requirements such as complete terminal status interpretation, artifact validation ordering, and explicit handling of partial outputs need equivalent wording in both documents.
- Some controller-only details may remain private, but worker-visible contract obligations must be public and consistent.

Risk:
The worker and controller can interpret the same result or artifact differently.

Required resolution:
Create a parity matrix that classifies every requirement as shared wire contract, private controller-only detail, or worker-local defense-in-depth. Mirror every shared requirement in both documents without exposing secrets, private endpoints, policy thresholds, or storage internals.

Confidence: High.
Disposition: OPEN.

### CWP-CAR3-002 — HIGH — Expiry and delayed result delivery are not fully defined

Evidence:
- CWP-CPS section 6 says execution is invalid at or after expires_at and says result timestamps must be reconciled with the grant window.
- It does not distinguish latest execution start, latest execution completion, and latest result receipt/acceptance.
- It does not say whether a result completed within the grant window can be accepted when transfer reaches the controller later.

Risk:
A valid completed attempt may be rejected due only to delayed delivery, or stale results may be accepted without a bounded rule.

Required resolution:
Define separate execution start/completion and result receipt deadlines, delivery grace if any, controller-side lease-state conditions, and the precedence of cancellation, revocation, and supersession. Worker timestamps alone must not prove timely completion.

Confidence: High.
Disposition: OPEN.

### CWP-CAR3-003 — HIGH — Digest JSON shapes and algorithm representation are incomplete

Evidence:
- CWP-CPS section 3 calls grant_digest an algorithm-and-digest value.
- Section 4.3 fixes SHA-256 over exact compact JWS token bytes but does not define the exact JSON object shape or say whether the algorithm is implicit.
- The migration map requires task_definition_digest to become an algorithm+digest structure, while its exact JSON shape is not provided.
- input_digest_set has described member semantics but no canonical JSON example/schema.
- Current public schemas use scalar grant_sha256/task_definition_sha256 and bare input_digests.

Risk:
Different implementations may serialize incompatible field shapes even when they agree on the hash preimage.

Required resolution:
Provide exact JSON examples and schema definitions for grant_digest, task_definition_digest, and input_digest_set entries, including algorithm identifier, encoding, ordering, duplicates, and empty-set behavior. State whether SHA-256 is fixed by protocol version or carried explicitly in each object.

Confidence: High.
Disposition: OPEN.

### CWP-CAR3-004 — HIGH — Resource names, units, and set-valued constraints lack a complete migration contract

Evidence:
- CWP-CPS section 7 proposes cpu_millicores, wall_time_ms, network_egress_bytes, network_destinations, max_file_count, max_file_bytes, and max_total_output_bytes.
- Current public Task schema uses cpu_millis, wall_time_seconds, and max_output_bytes and omits network egress/destination fields.
- No complete legacy-to-canonical resource mapping or rounding rule is provided.
- The numeric inequality for granted/requested/policy values does not define set-subset semantics for network_destinations.

Risk:
Resource budgets may be interpreted inconsistently or accidentally widened during migration. An omitted destination allowlist could be treated as unrestricted.

Required resolution:
Define exact request/grant shapes, mandatory and applicable dimensions, units, zero/disabled semantics, conversion rules, and set-inclusion behavior for destinations. Do not invent numeric ceilings; retain them as explicitly governed policy parameters.

Confidence: High.
Disposition: OPEN.

### CWP-CAR3-005 — MEDIUM — Public result status and artifact acceptance rules need an explicit matrix

Evidence:
- CWP-CPS section 10 describes result binding and broad status invariants but does not provide a complete status/exit/artifact decision table.
- The current Result schema includes rejected as a status, but the canonical proposal does not define its terminal semantics, exit information, or artifact behavior.
- Artifact requirements are summarized; the shared public contract should state the full worker-visible checks and quarantine expectations.

Risk:
The worker can submit structurally valid but semantically ambiguous results, especially for rejected, cancelled, failed-with-partial-output, or delayed artifact transfer.

Required resolution:
Publish a shared status matrix for succeeded, failed, cancelled, timed_out, and rejected. Define exit information, diagnostics, time rules, artifact/quarantine behavior, and controller acceptance. Include all worker-visible artifact checks and mirror them in the private counterpart.

Confidence: High.
Disposition: OPEN.

### CWP-CAR3-006 — MEDIUM — Current public schemas remain inconsistent with the proposed claims/transport model

Evidence:
- CWP-CPS says the claims payload must not contain a signature property and proposes JWS Compact as a separate transport.
- The existing public Grant schema still requires a signature property and claim-level key_id, uses old field names, and contains a relative $ref from a URN base.
- The existing public Result schema uses grant_sha256 instead of grant_digest.
- The canonical proposal explicitly says existing schemas and vectors are unchanged.

Risk:
A developer could implement against the older schema while believing it represents the new canonical proposal.

Required resolution:
Keep proposal-versus-current-draft status visible. After explicit protocol acceptance, update the PDR, schemas, docs, and executable vectors together in one coordinated versioned change. Do not partially update one contract artifact.

Confidence: High.
Disposition: OPEN.

## 4. External standards cross-check

- RFC 7515 separates JWS signing input from the full Compact Serialization. The proposal's distinction is directionally correct; the protocol still needs exact payload/transport schemas and interoperable examples.
- JSON Schema 2020-12 defaults to format annotation; the proposal correctly requires assertion behavior or an equivalent strict parser.
- RFC 3339 permits numeric UTC offsets; Z-only timestamps are an application profile and must be enforced by the pinned parser/validator.

References:
- RFC 7515: https://www.rfc-editor.org/rfc/rfc7515.html
- JSON Schema 2020-12 release notes: https://json-schema.org/draft/2020-12/release-notes
- RFC 3339: https://www.rfc-editor.org/rfc/rfc3339.html

## 5. Positive observations

- Proposal remains PROPOSED — NOT FROZEN and explicitly denies implementation authorization.
- Worker is treated as untrusted; identity claims are not represented as attestation.
- No algorithm or numeric resource ceilings are fabricated.
- JWS and JSON Schema format descriptions are directionally consistent with the cited standards.
- Public/private security boundary is explicitly stated.

## 6. Checks not performed

No independent third-party review, Draft 2020-12 validation, cryptographic signing/verification, executable vector run, replay/concurrency test, clock-skew or delayed-result test, artifact extraction/quarantine test, worker runtime, workflow, runner, dispatch, secret, Vault, relay, infrastructure, or production test was performed.

## 7. Overall disposition

- Six new findings recorded: 4 HIGH, 2 MEDIUM.
- All nine CWP-AR2/FBC-AR2 findings remain OPEN.
- CWP-CPS-0.1.0 and FBC-CPS-0.1.0 remain PROPOSED — NOT FROZEN.
- PDR-001 remains PROPOSED.
- Public schemas and vectors remain DRAFT / NOT FROZEN.
- NO-GO for schema freeze, worker implementation, and execution.

Next safe step: resolve shared-contract parity, exact digest/resource JSON shapes, expiry-versus-result-delivery semantics, and the status/artifact decision table in a reviewed protocol revision. Independent review and separate implementation authorization remain mandatory.

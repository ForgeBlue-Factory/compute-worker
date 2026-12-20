# Public Task Envelope — Draft Contract

Status: DRAFT / NOT FROZEN. This is descriptive input, not authorization.
Date: 2026-12-19

The public worker accepts only explicitly approved public-safe task types. An envelope never grants privileges by itself. Execution requires a separate controller-issued, attempt-scoped Execution Grant defined provisionally in [PDR-001](../protocol/PDR-001-TASK-GRANT.md).

## Identity semantics

- `task_id`: stable logical task ID across retries.
- `attempt_id`: unique per execution attempt and never reused.
- Each attempt's grant binds one `lease_id`, `grant_id`, worker audience, nonce, capabilities, and resource ceilings.
- A retry keeps `task_id` but must use new attempt-scoped identifiers.

## Draft fields and schema

The [task-envelope schema](../schemas/task-envelope.schema.json) describes protocol version, task and attempt IDs, allowlisted task type, public-safe classification, bounded input digests, resource requests, deadline, idempotency key, requested capabilities, and expected-result constraints.

The worker must reject unknown fields and unsupported versions. It must not infer permission from task instructions, LLM output, or user-supplied claims. Only capabilities present in a verified grant may be considered, and enforcement remains a separate runtime requirement.

## Rejection conditions

Reject missing/invalid IDs, unsupported protocol versions, non-public-safe classification, unknown task types, undeclared or digest-mismatched inputs, expired deadlines, excessive resource requests, unsupported capabilities, credentials, private data, untrusted references, and prohibited side effects.

## Security boundary

The worker is untrusted from the control plane's perspective. The envelope cannot authorize itself, widen capabilities, extend a lease, or alter the grant. No private control-plane credentials, endpoints, or storage access belong in this public contract.

## Test vectors

See [synthetic contract vectors](../test-vectors/contract-test-vectors.json) and [their scope notes](../test-vectors/README.md). These are draft structural/semantic cases only, not cryptographic or runtime tests.

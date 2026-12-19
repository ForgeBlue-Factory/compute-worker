# Public Result Manifest — Draft Contract

Status: DRAFT / NOT FROZEN. All worker output is untrusted.
Date: 2026-12-19

## Required binding fields

A result MUST include `protocol_version`, `task_id`, `attempt_id`, `lease_id`, `grant_id`, and `grant_sha256` (the digest of the exact signed grant bytes). It also includes worker/runtime identity claims, bounded timestamps, terminal status, artifact inventory, and declared resource usage.

Use `lease_id` consistently; the older phrase “lease reference” is intentionally retired because it is ambiguous. Identifiers are distinct and must match the controller's authoritative grant and lease state.

## Artifact and resource validation

Each artifact declares a relative path, media type, byte size, and SHA-256 digest. The controller must independently recompute size and digest after transfer and validate path containment, symlinks, duplicate/case-colliding names, undeclared files, media type, archive safety, and grant limits. Never execute artifacts while validating them.

Worker-reported resource use and runtime identity are claims, not attestation. Compare against independent enforcement evidence when available. A JSON Schema cannot prove actual resource enforcement, worker identity, or cryptographic authenticity.

## Schema and rejection

See [result-manifest.schema.json](../schemas/result-manifest.schema.json). Reject or quarantine mismatched task/attempt/lease/grant IDs, grant digest mismatch, stale/replayed leases, unsafe paths, unexpected files, digest/size mismatch, excessive output, unsupported media, and policy violations.

The shared protocol remains proposed and not frozen. See [PDR-001](../protocol/PDR-001-TASK-GRANT.md).

## Test vectors

See [synthetic contract vectors](../test-vectors/contract-test-vectors.json) and [their scope notes](../test-vectors/README.md). These do not validate actual transferred bytes, lease state, or cryptographic signatures.

# Current State — Compute Worker

Last updated: 2026-12-19

## Verified repository state

- Repository: ForgeBlue-Factory/compute-worker (public).
- Bootstrap commit on main: f06d86e775557d07648dca68e1a65c56ff5d65ac.
- Working branch: docs/public-worker-foundation.
- Draft PR: https://github.com/ForgeBlue-Factory/compute-worker/pull/1
- Public contract audit: memory/AUDITS/2026-12-19-contract-compatibility-audit.md.
- Proposed public protocol decision: contracts/protocol/PDR-001-TASK-GRANT.md.
- Decision W-005 is PROPOSED, not accepted.
- Draft task, grant, and result schemas are in contracts/schemas/.
- Synthetic draft vectors are in contracts/test-vectors/.
- This branch contains public-safe documentation, contracts, synthetic examples, memory, and audits only.

## Scope

Public worker interface, documentation, synthetic examples, and versioned task/result contract design.

## Security posture

- Worker is not a policy authority.
- Inputs and outputs are untrusted.
- No secrets or private data belong in this repository.
- No direct private-storage access is part of the public worker contract.
- Unknown or unsupported task types must be rejected.
- Task envelopes are descriptive data, not authorization proofs.
- A separately verifiable, least-privilege execution grant and one-attempt lease are required before runtime implementation.
- task_id remains stable across retries; attempt_id and lease_id are unique per attempt.
- Candidate JWS Compact + EdDSA/Ed25519 profile is under review only; no cryptographic profile is frozen.
- Worker-supplied identity and provenance are claims unless independently verified.
- Draft schemas define structural shapes only; they do not authenticate grants, prove lease state, or enforce runtime boundaries.
- Synthetic vectors include a deliberately invalid cryptographic placeholder and are not security tests.

## Open gates

Independent cryptographic review, key lifecycle, strict parsing, anti-replay, lease binding, independent provenance, resource enforcement, artifact validation, canonicalization, and time semantics remain unresolved. PDR-001 and W-005 are PROPOSED; schemas and vectors are DRAFT / NOT FROZEN.

## Not implemented or verified

No executable worker, workflow, runner, dispatch endpoint, secret, Vault integration, relay, or infrastructure is provisioned. Security requirements are not runtime-enforced or independently tested.

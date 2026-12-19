# Current State — Compute Worker

Last updated: 2026-12-19

## Verified repository state

- Repository: ForgeBlue-Factory/compute-worker (public).
- Bootstrap commit on main: f06d86e775557d07648dca68e1a65c56ff5d65ac.
- Working branch: docs/public-worker-foundation.
- Draft PR: https://github.com/ForgeBlue-Factory/compute-worker/pull/1
- Public contract audit commit: f65f2cd562099efd9db59199944bcf0fa24a62bc.
- This branch contains public-safe documentation, contract requirements, memory, and audits only.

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
- Worker-supplied identity and provenance are claims unless independently verified.
- Public contract compatibility audit: memory/AUDITS/2026-12-19-contract-compatibility-audit.md.

## Open gates

Execution-grant verification, key lifecycle, anti-replay, identifier semantics, lease binding, independent provenance, resource enforcement, artifact validation, canonicalization, and time semantics remain unresolved. The wire schema is not frozen.

## Not implemented or verified

No executable worker, workflow, runner, dispatch endpoint, secret, Vault integration, relay, or infrastructure is provisioned. Security requirements are not runtime-enforced or independently tested.

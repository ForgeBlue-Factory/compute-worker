# Current State — Compute Worker

Last updated: 2026-12-19

## Verified repository state

- Repository: ForgeBlue-Factory/compute-worker (public).
- Bootstrap commit on main: f06d86e775557d07648dca68e1a65c56ff5d65ac.
- Working branch: docs/public-worker-foundation.
- This branch contains public-safe documentation and contract requirements only.

## Scope

Public worker interface, documentation, synthetic examples, and versioned task/result contract design.

## Security posture

- Worker is not a policy authority.
- Inputs and outputs are untrusted.
- No secrets or private data belong in this repository.
- No direct private-storage access is part of the public worker contract.
- Unknown or unsupported task types must be rejected.

## Not implemented or verified

No executable worker, workflow, runner, dispatch endpoint, secret, Vault integration, relay, or infrastructure is provisioned. Security requirements are not yet runtime-enforced or independently tested.

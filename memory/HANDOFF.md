# Public Worker Handoff

## Current workstream

Public documentation and contract foundation on branch docs/public-worker-foundation.
Draft PR: https://github.com/ForgeBlue-Factory/compute-worker/pull/1

## Completed

1. Public worker architecture and security baseline.
2. Draft task-envelope and result-manifest requirements.
3. Public-safe project memory and author self-audit.
4. Public contract compatibility audit: memory/AUDITS/2026-12-19-contract-compatibility-audit.md.

## Current gate

NO-GO for runtime implementation or production execution. Contracts are not implementation-ready and the wire schema is not frozen.

HIGH open issues: verifiable execution grant, one-attempt lease/replay handling, and independent runtime provenance. Medium open issues: identifier/result binding, machine-checkable resource and artifact limits, canonical encoding, and time semantics. This is a documentation review, not independent security assurance.

## Next actions

1. Define the shared protocol decision record for task_id, attempt_id, lease_id, execution grant, canonicalization, key lifecycle, and anti-replay.
2. Align the public contract and private controller requirements without exposing private implementation details.
3. Define resource enforcement and artifact validation requirements.
4. Obtain independent security review before runtime work.

## Constraints

No worker runtime, Actions workflow, runner, secret, Vault integration, relay, or infrastructure deployment. No private source, confidential policy, or operational evidence may be copied into this repository. Runtime/infrastructure work requires separate explicit authorization.

# Public Worker Handoff

## Current workstream

Public documentation and contract foundation on branch docs/public-worker-foundation.
Draft PR: https://github.com/ForgeBlue-Factory/compute-worker/pull/1

## Completed

1. Public worker architecture and security baseline.
2. Draft task-envelope and result-manifest requirements.
3. Public-safe project memory and author self-audit.
4. Public contract compatibility audit: memory/AUDITS/2026-12-19-contract-compatibility-audit.md.
5. Proposed public protocol decision record: contracts/protocol/PDR-001-TASK-GRANT.md.
6. W-005 added to memory/DECISIONS.md as PROPOSED, not accepted.

## Current gate

NO-GO for runtime implementation or production execution. PDR-001 is a proposed design only; no wire schema is frozen. The task envelope is not authorization. A separately verifiable grant and one-attempt lease are required.

The candidate JWS Compact + EdDSA/Ed25519 profile requires independent review. Key lifecycle, atomic anti-replay, independent runtime provenance, resource enforcement, artifact validation, strict parsing, and time semantics remain open.

## Next actions

1. Independently review the signature profile, parser requirements, key lifecycle, and anti-replay design.
2. Align public task/result contract requirements with PDR-001 without exposing private controller details.
3. Define resource limits and enforcement plus artifact validation.
4. Obtain independent security review before runtime work.

## Constraints

No worker runtime, Actions workflow, runner, secret, Vault integration, relay, or infrastructure deployment. No private source, confidential policy, or operational evidence may be copied into this repository. Runtime/infrastructure work requires separate explicit authorization.

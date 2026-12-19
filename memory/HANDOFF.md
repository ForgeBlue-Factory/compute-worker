# Public Worker Handoff

## Current workstream

Public documentation and contract foundation on branch docs/public-worker-foundation.
Draft PR: https://github.com/ForgeBlue-Factory/compute-worker/pull/1

## Completed

1. Public worker architecture and security baseline.
2. Task-envelope and result-manifest requirements aligned with PDR-001.
3. Public-safe project memory and author self-audit.
4. Public contract compatibility audit: memory/AUDITS/2026-12-19-contract-compatibility-audit.md.
5. Proposed public protocol decision record: contracts/protocol/PDR-001-TASK-GRANT.md.
6. W-005 recorded as PROPOSED, not accepted.
7. Draft Task Envelope, Execution Grant, and Result Manifest JSON Schemas added under contracts/schemas/.
8. Synthetic positive/negative contract vectors added under contracts/test-vectors/.

## Current gate

NO-GO for runtime implementation or production execution. PDR-001, schemas, and vectors remain PROPOSED / DRAFT / NOT FROZEN. The task envelope is not authorization. A separately verifiable grant and one-attempt lease are required.

The candidate JWS Compact + EdDSA/Ed25519 profile requires independent review. Key lifecycle, atomic anti-replay, independent runtime provenance, resource enforcement, artifact validation, strict parsing, and time semantics remain open.

Schemas validate structure only. They do not prove signature validity, authoritative lease state, worker identity, actual resource enforcement, or safety of transferred artifacts. The synthetic signature fixture is deliberately invalid and MUST NOT be accepted by cryptographic verification.

## Next actions

1. Independently review signature profile, parser requirements, key lifecycle, canonicalization, and anti-replay design.
2. Jointly review schema semantics and expected outcomes across the private control plane and public worker.
3. Define resource limits and enforcement plus artifact validation.
4. Obtain independent security review before runtime work.

## Constraints

No worker runtime, Actions workflow, runner, secret, Vault integration, relay, or infrastructure deployment. No private source, confidential policy, or operational evidence may be copied into this repository. Runtime/infrastructure work requires separate explicit authorization.

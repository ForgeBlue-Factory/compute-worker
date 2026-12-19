# Public Worker Handoff

## Current workstream

Public documentation and contract foundation on branch docs/public-worker-foundation.
Draft PR: https://github.com/ForgeBlue-Factory/compute-worker/pull/1

## Completed

1. Public worker architecture and security baseline.
2. Task-envelope and result-manifest contract drafts.
3. Public-safe project memory and initial audit.
4. Initial public contract compatibility audit.
5. Proposed protocol decision record contracts/protocol/PDR-001-TASK-GRANT.md; W-005 remains PROPOSED.
6. Draft Task, Execution Grant, and Result JSON Schemas and synthetic vectors.
7. Adversarial second-pass review: memory/AUDITS/2026-12-19-adversarial-contract-review.md.

## Current gate

**NO-GO for runtime implementation or production execution.** Nine second-pass findings remain OPEN. The schemas are not ready to freeze. Main blockers include relative $ref resolution from URN, unclear JWS claims/transport representation, field drift from PDR-001, incomplete resource ceilings, weak timestamp validation, and undefined digest preimages.

This report is an adversarial author review, not independent third-party assurance. No Draft 2020-12 validator, cryptographic verification, runtime, replay-state, sandbox, or artifact-transfer test has been executed. PDR-001 and W-005 remain PROPOSED; schemas/vectors remain DRAFT / NOT FROZEN.

## Next documentation-only actions

1. Align a normative field dictionary and compatibility matrix with the private control plane.
2. Resolve JWS payload/transport and exact digest rules.
3. Select a portable schema-reference strategy and strict UTC validation.
4. Define resource dimensions and hard policy maxima.
5. Make the test vectors executable and layered by parser/schema/crypto/state/policy/artifact validation.
6. Request separate authorization before any runtime or infrastructure work.

## Constraints

No worker runtime, Actions workflow, runner, dispatch, credential, Vault, relay, or infrastructure. No private control-plane internals or confidential operational evidence in this public repository. Runtime/infrastructure work requires separate explicit authorization.

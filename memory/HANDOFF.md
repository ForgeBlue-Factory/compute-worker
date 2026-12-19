# Public Worker Handoff

## Current workstream

Public documentation and contract foundation on branch docs/public-worker-foundation.
Draft PR: https://github.com/ForgeBlue-Factory/compute-worker/pull/1

## Completed

1. Public worker architecture and security baseline.
2. Task-envelope and result-manifest contract drafts.
3. Public-safe project memory and initial audit.
4. Proposed PDR-001, draft Task/Execution Grant/Result schemas, and synthetic vectors.
5. Adversarial second-pass review: memory/AUDITS/2026-12-19-adversarial-contract-review.md.
6. Public canonical protocol proposal: contracts/protocol/PROTOCOL-CANONICAL-SPECIFICATION-0.1.0.md (CWP-CPS-0.1.0).

## Current gate

**NO-GO for runtime implementation or production execution.** Nine second-pass findings remain OPEN. CWP-CPS-0.1.0 is a proposal, not acceptance. It aligns shared field vocabulary and proposes claims/JWS separation, digest rules, schema resolution, UTC/time rules, resource ceilings, task registry, lease/result/artifact semantics, and machine-readable vectors.

The review was adversarial author review, not independent third-party assurance. No Draft 2020-12 validator, cryptographic verification, runtime, replay-state, sandbox, or artifact-transfer test has been executed. PDR-001, W-005, and CWP-CPS-0.1.0 remain PROPOSED; schemas/vectors remain DRAFT / NOT FROZEN.

## Next actions

1. Review the shared field dictionary and proposed transport model.
2. Decide JOSE profile, digest preimages, schema resource strategy, time parser profile, resource maxima, task registry, lease state machine, and artifact policy.
3. Only after accepted coordinated revision, update PDR, schemas, contract docs, and vectors together.
4. Obtain independent review and separate authorization before runtime work.

## Constraints

No worker runtime, Actions workflow, runner, dispatch, credential, Vault, relay, or infrastructure. No private control-plane internals or confidential operational evidence in this public repository. Runtime/infrastructure work requires separate explicit authorization.

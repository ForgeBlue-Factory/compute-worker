# Public Worker Decision Log

## W-001 — Public-safe content only

Status: ACCEPTED  
Date: 2026-12-19

This repository may contain only intentionally public-safe code, documentation, contracts, and synthetic examples. Private control-plane memory and confidential operational evidence remain outside this repository.

## W-002 — Worker is not an authorization authority

Status: ACCEPTED  
Date: 2026-12-19

The worker must not infer or grant permissions. It accepts only bounded, externally authorized tasks under a versioned contract.

## W-003 — Documentation-first phase

Status: ACCEPTED  
Date: 2026-12-19

This foundation phase does not authorize executable worker code, Actions workflows, runners, credentials, Vault/relay access, or infrastructure provisioning.

## W-004 — No direct private storage access

Status: PROPOSED  
Date: 2026-12-19

The worker must not receive direct credentials or read/list/delete permissions for private artifact storage. Any future transfer boundary requires separate design and approval.

## W-005 — Descriptive task envelope plus separately verifiable execution grant

Status: PROPOSED  
Date: 2026-12-19  
Record: contracts/protocol/PDR-001-TASK-GRANT.md

The task envelope is not authorization. A future worker contract requires a signed grant bound to task_id, attempt_id, lease_id, grant_id, audience, immutable input/task digests, permitted capabilities, resource ceilings, validity interval, nonce, and signing-key ID. One lease authorizes one attempt; retries receive new attempt/lease/grant IDs and nonce. The controller is authoritative for atomic replay prevention and result acceptance. Candidate signature details remain subject to independent review; no wire schema is frozen and no runtime implementation is authorized.

## W-006 — Public canonical protocol resolution 0.1.1

Status: PROPOSED
Date: 2026-12-19
Record: contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.1.md

Propose shared wire-contract parity, claims-only grant plus standard signed transport, identity-bound digest objects, resource migration and destination-set semantics, distinct execution and result-receipt deadlines, worker-visible one-attempt behavior, shared result statuses, and artifact preflight. This is not acceptance or implementation authorization. Existing PDR/schemas/vectors remain unchanged. Four CAR4 design findings remain OPEN.


## W-007 — Public canonical protocol resolution 0.1.2

Status: PROPOSED
Date: 2026-12-19
Record: contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.2.md

Propose mandatory signed deadlines with exclusive boundary semantics; SHA-256/lowercase-hex digest objects with exact byte preimages and deterministic ASCII input ordering; explicit resource applicability and canonical TCP destination tuples; and a Result status truth table separated from controller disposition. CAR4 is resolved at proposal level only; CAR5 findings remain open. No PDR/schema/vector is accepted or changed and no worker implementation is authorized.


## W-008 — Public canonical protocol resolution 0.1.3

Status: PROPOSED
Date: 2026-12-19
Record: contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.3.md

Propose whole-second UTC timestamp syntax; immutable registry and task-entry digest binding; NETWORK_NONE_V1 as the initial no-egress profile; registry-bound PROCESS_V1/NON_PROCESS_V1 outcomes; and a one-attempt Lease rule distinguishing authenticated attempt-bound submissions from unbound traffic. Trusted-clock uncertainty, registry packaging, revocation freshness, atomic idempotency/quarantine, and outcome-adapter closure remain open. No PDR/schema/vector is accepted or changed and no worker implementation is authorized.


## W-009 — Public canonical protocol resolution 0.1.4

Status: PROPOSED
Date: 2026-12-19
Record: contracts/protocol/CANONICAL-PROTOCOL-RESOLUTION-0.1.4.md

Propose RFC 8785 JCS canonical registry snapshots and entry digests; controller-authoritative online activation and revocation ordering; crash-safe idempotent Lease submission with quarantine-first artifacts and transactional outbox; and a closed declarative outcome adapter. Trusted controller clock assurance remains HIGH OPEN. Lease terminalization Option A versus Option B requires explicit owner acceptance (MEDIUM OPEN). Existing PDR/schemas/vectors remain unchanged; no worker implementation authorized.

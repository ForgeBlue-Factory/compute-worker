# Adversarial Contract Review — Second Pass

Audit ID: CWP-AR2-2026-12-19-001
Date: 2026-12-19
Status: OPEN FINDINGS — NO SCHEMA APPROVAL
Scope: public worker PDR-001, task/result contracts, mirrored JSON Schemas, and synthetic vectors.
Review type: adversarial author review using repository artifacts and public specifications. NOT an independent third-party security review, formal verification, runtime test, or cryptographic assessment.

## Executive decision

**NO-GO for worker implementation.** The public schemas parse as JSON but are not ready to freeze. They share the private control-plane defects, and the public contract must not create an alternate interpretation of grant fields or result binding.

## Findings

### CWP-AR2-001 — HIGH — Relative schema reference is incompatible with URN base

The execution-grant schema uses `$id = urn:forgeblue:compute:execution-grant:0.1.0` and references `task-envelope.schema.json#/$defs/resources` relatively. This is not a portable URI resolution design from a URN base. Define a shared absolute schema resource/registry, inline the common definition, or use stable hierarchical schema IDs. Test resolution without network access.

### CWP-AR2-002 — HIGH — JWS signature representation is ambiguous/self-referential

The PDR describes JWS Compact signing exact payload bytes, but the grant JSON Schema requires a `signature` property inside the grant object. JWS Compact serializes protected header, payload, and signature as separate parts. Separate claims from signed transport; define exact bytes hashed for result binding and the relationship between protected `kid` and any claim field. Do not invent a custom wrapper.

### CWP-AR2-003 — HIGH — Public grant/result field names diverge from the PDR

PDR claims include `issuer_id`, `grant_schema_version`, `task_definition_digest`, `input_digest_set`, `permitted_capabilities`, `signing_key_id`, and `policy_version/classification_decision_id`; schema uses `issuer`, omits grant schema version, and uses alternate names/structures. PDR says `grant_digest`; Result schema uses `grant_sha256`. Publish a normative field dictionary and align both repositories and vectors in one coordinated change.

### CWP-AR2-004 — HIGH — Resource dimensions and policy ceilings are incomplete

PDR requires network egress, file count, per-file bytes, and total output bytes. The schema omits network egress and leaves file count/per-file bytes optional. No numeric hard maxima are encoded or cross-checked against controller policy. Define mandatory units, requested-vs-authorized semantics, policy ceilings, and independent enforcement evidence.

### CWP-AR2-005 — HIGH — Date-time format does not enforce UTC or temporal rules

Draft 2020-12 format defaults to annotation behavior unless format assertion is explicitly required/configured. The schema does not enforce Z-only UTC, issue/not-before/expiry ordering, maximum TTL, result time ordering, expiry boundary, or clock skew. Specify strict parsing and semantic checks plus negative vectors.

### CWP-AR2-006 — HIGH — Digest preimage and input mapping are not defined

The task-definition digest preimage is unspecified. The grant's bare digest list does not bind each digest to a stable input identity, size, or media type. JSON serialization ambiguity makes structured-object hashing unsafe without a canonicalization decision. Define byte-level digest preimages and cross-language test vectors.

### CWP-AR2-007 — MEDIUM — Task allowlist and input identity are not represented

The task schema accepts any non-empty task type string despite the worker's allowlist requirement. Input names need unique stable IDs and an unambiguous grant binding. Reject unknown task types at the authoritative policy boundary.

### CWP-AR2-008 — MEDIUM — Result cross-field and artifact invariants are not machine-checked

The schema allows inconsistent status/exit-code/time combinations. Artifact path safety, symlink containment, case/Unicode collisions, undeclared files, archive hazards, actual digest/size, and resource ceilings require a separate deterministic validator and quarantine process. Add explicit negative vectors.

### CWP-AR2-009 — MEDIUM — Current vectors are not executable test cases

Most cases describe a mutation in prose, not a complete invalid instance or deterministic mutation operation. They have no validator layer or expected error code. The nominal grant fixture has an intentionally invalid signature and does not prove PDR conformance. Expand into machine-readable parser/schema/crypto/state/policy/artifact cases before implementation.

## Validation performed

- Re-fetched the public PDR, three public schemas, and vector file from the active branch.
- JSON syntax was parsed successfully in the prior stage; no Draft 2020-12 validator or runtime was executed in this review.
- Compared against official JSON Schema 2020-12 and RFC 7515 requirements.
- No worker runtime, cryptographic verification, replay-state, sandbox, or artifact-transfer tests were run.

## Disposition

All nine findings remain OPEN. This report is an author review, not independent assurance. PDR-001 remains PROPOSED; schemas/vectors remain DRAFT / NOT FROZEN. Do not implement the worker until the shared protocol defects are resolved, independently reviewed, and separately authorized.

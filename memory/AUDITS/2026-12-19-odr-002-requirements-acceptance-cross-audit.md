# ODR-002 Requirements and Acceptance Criteria — Cross-Audit

- Audit ID: CWP-CAR15-2026-12-19-001
- Counterpart audit ID: FBC-CAR15-2026-12-19-001
- Date: 2026-12-19
- Decision basis: ODR-002 Alternative A — OWNER-SELECTED — CONDITIONAL
- Private document: `specs/protocol/ODR-002-REQUIREMENTS-AND-ACCEPTANCE-CRITERIA-0.1.0.md`
- Public document: `contracts/protocol/ODR-002-REQUIREMENTS-AND-ACCEPTANCE-CRITERIA-0.1.0.md`

## Scope

Documentation-level cross-review of the ODR-002 requirements and acceptance criteria. The review checks decision fidelity, separation of receipt from acceptance and Lease, public/private parity, security boundaries, and whether the document overstates implementation evidence.

## Findings

| ID | Check | Result | Notes |
|---|---|---|---|
| CAR15-001 | Faithful to owner-selected ODR-002 Alternative A | PASS | Durable authenticated evidence, quarantine, and deferred disposition are explicit. |
| CAR15-002 | No Lease terminalization at TIME_UNSAFE ingress | PASS | Explicit invariant and AC-007. |
| CAR15-003 | CPR Lease A/B remains independent and OPEN | PASS | Explicitly excluded from this decision and document adoption. |
| CAR15-004 | Receipt, authentication, acceptance, disposition, promotion are distinct | PASS | Requirements and conceptual states preserve the separation. |
| CAR15-005 | Original time evidence governs recovery | PASS | Recovery-time substitution is prohibited; interval ambiguity remains non-accepted. |
| CAR15-006 | Idempotency, conflicts, crash recovery, outbox, revocation and deadline races covered | PASS WITH OPEN GATES | Requirements and test catalogue exist; exact design choices remain unresolved. |
| CAR15-007 | Public/private content parity | PASS AT DOCUMENT-TEXT LEVEL | Both documents are 243 lines; normalized text comparison after repository-specific ID/scope substitution is identical. |
| CAR15-008 | No accidental normative or implementation change | PASS | Document is PROPOSED — NOT FROZEN; no schemas, protocol, runtime, or tests changed. |
| CAR15-009 | Independent security/operational evidence | OPEN | This is an author cross-review, not independent assurance or execution evidence. |
| CAR15-010 | Privacy, retention, quotas, least privilege and auditability | PASS WITH OPEN GATES | Requirements are present; numeric values and operational design remain unresolved. |

## Important limitations

- The acceptance criteria are proposed; none has been executed.
- The receipt-store durability boundary, identity format, fingerprint details, replay reservation lifecycle, clock evidence representation, event precedence, retention values, and response contract are not selected here.
- The deadline interval rule is a proposal and must be coordinated with the adopted time profile and protocol before normative use.
- No finding from CAR8–CAR14 is automatically closed by this document.

## No-change verification boundary

No PDR/CPR/TAP/RRB, schema, vector, runtime, workflow, runner, dispatch, credential, key, Vault, relay, infrastructure, production, repository settings, or main-branch change is authorized or claimed. No tests were run. Draft PRs remain unmerged.

# Controller Time Assurance Cross-Repository Audit

Audit ID: CWP-CAR9-2026-12-19-001
Date: 2026-12-19
Targets:
- `specs/protocol/CONTROLLER-TIME-ASSURANCE-PROFILE-0.1.0.md`
- `memory/AUDITS/2026-12-19-controller-time-assurance-profile-review.md`
- Public counterpart in `ForgeBlue-Factory/compute-worker`
Target branch: `docs/public-worker-foundation`
Review type: cross-repository consistency and adversarial document review
Independence: author review; NOT independent assurance

## 1. Disposition

PASS WITH OPEN GATES for cross-repository document parity. The public worker and private control-plane time-assurance profiles are semantically identical after normalizing the repository-specific document/audit identifiers and scope header. The public profile contains no detected private identifier or private/confidential/internal operational marker in the inspected text. This is a bounded text inspection, not a full repository-wide secret scan or independent public-release review.

The audit does NOT close CWP-CAR8 findings, approve CPR 0.1.4, freeze protocol/schema, or authorize implementation.

## 2. Checks performed

1. Fetched both profile documents from their current working branches.
2. Compared all 148 lines after normalizing only:
   - CWP-TAP-0.1.0 ↔ CWP-TAP-0.1.0
   - CWP-CPR-0.1.4 ↔ CWP-CPR-0.1.4
   - CWP-CAR7-001 ↔ CWP-CAR7-001
   - private/public scope-header wording.
3. Result: zero remaining line differences.
4. Searched the public profile text for private identifiers and obvious private/confidential/internal operational markers; no matches.
5. Compared the declared scope, requirements, test cases, open decisions, and governance statements. They are textually aligned.
6. Consulted the standards references cited by the profile: RFC 8915 describes cryptographic identity/authentication and replay protection for NTP exchanges; NIST SP 800-53 AU-8 and SC-45 address timestamping and system time synchronization. These standards do not themselves supply this project's numeric uncertainty, source-independence, or holdover thresholds.

## 3. Findings

### CWP-CAR9-001 — Shared profile parity verified at document-text level
Severity: INFORMATIONAL
Status: PASS

The two profiles have the same 148-line structure and identical substantive content after the limited identifier/header normalization above. No public/private semantic drift was detected in this pair of documents.

Evidence limitation: a text comparison does not prove runtime interoperability, nor does it cover all protocol documents or repository contents.

### CWP-CAR9-002 — Result-receipt timestamp capture point remains ambiguous
Severity: MEDIUM
Status: OPEN

The profile says the controller receipt time is sampled at the authoritative "ingress/transaction boundary." These can be different events: network ingress, authenticated request completion, durable quarantine write, or the database transaction that serializes Lease state. Under load or queueing, those instants may straddle the result-submit deadline.

Required resolution before protocol adoption:
- define one authoritative receipt event and its exact capture point;
- bind the timestamp to the authenticated submission fingerprint and Lease transaction;
- define behavior when ingress is timely but durable persistence/transaction occurs after the deadline;
- specify what happens if the time-health state changes between ingress and transaction;
- add deterministic tests for queue delay, transaction contention, crash/retry, and deadline-boundary races.

Do not infer that network arrival alone is accepted, or that a later database commit necessarily makes a previously captured timely ingress late. This is a protocol/state-machine decision.

### CWP-CAR9-003 — Time-unsafe result path and Lease terminalization remain coupled but unresolved
Severity: HIGH
Status: OPEN

The time profile disables deadline-sensitive result acceptance when time health is UNSAFE or the uncertainty interval overlaps a deadline. CPR 0.1.4 also proposes terminalization of a one-attempt Lease on the first timely authenticated attempt-bound submission, including a semantically invalid result, while the owner has not selected terminalization Option A or B.

The documents do not yet define the atomic disposition of an authenticated submission received while time is UNSAFE/TIME_UNCERTAIN:
- whether it is rejected without Lease mutation;
- whether it is durably quarantined as an untrusted/nonterminal receipt;
- whether it consumes the Lease under either owner-selected policy;
- how retries/replays are handled after time assurance recovers;
- how the system proves ordering across time-health transitions and the Lease transaction.

Required resolution: make the time-health gate and Lease transition one explicit state-machine decision, with unique event ordering and crash-safe semantics. This finding must not be resolved by silently choosing Option A or B.

### CWP-CAR9-004 — Active-attempt behavior during time degradation remains unspecified
Severity: MEDIUM
Status: OPEN

CAR8-005 already records that the profile does not decide whether an ACTIVE attempt is cancelled, allowed to finish, or quarantined when trusted time degrades. This cross-audit confirms the gap is shared-contract relevant: worker-visible behavior must be deterministic and must not depend on private controller implementation details.

Required resolution: define controller actions, worker-visible response, cancellation precedence, artifact quarantine, and eventual result disposition. Preserve the rule that worker wall-clock timestamps cannot establish deadline compliance.

## 4. External standards cross-check

- RFC 8915: https://www.rfc-editor.org/rfc/rfc8915.html
  NTS provides cryptographic protection for NTP exchanges, including identity/authentication and replay protection. It is not a proof that a time source is accurate or independent.
- NIST SP 800-53 Rev. 5 AU-8 / SC-45: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
  These controls address audit timestamp generation/granularity and system-clock synchronization. Organization-defined parameters remain necessary; the controls do not prescribe this protocol's numeric thresholds.

## 5. Residual status

- CAR8-001 through CAR8-005 remain OPEN.
- CAR9-002 and CAR9-004 are MEDIUM OPEN.
- CAR9-003 is HIGH OPEN.
- No clock source, NTS client, host setting, monitoring, infrastructure, runtime, or test harness was configured or executed.
- No independent reviewer, measurement, or fault-injection evidence was obtained.
- CPR 0.1.4, PDR, schemas, and vectors remain unchanged and PROPOSED/DRAFT.
- Lease terminalization Option A/B remains an explicit owner decision.

## 6. Governance

This report is an author cross-audit, not independent security assurance. No merge, main-branch change, workflow, runner, dispatch, credential, secret, key, Vault, relay, infrastructure, or production execution is authorized or performed.

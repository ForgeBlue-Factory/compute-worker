# Controller Time Assurance Profile 0.1.0 — Author Adversarial Review

Audit ID: CWP-CAR8-2026-12-19-001
Date: 2026-12-19
Target: specs/protocol/CONTROLLER-TIME-ASSURANCE-PROFILE-0.1.0.md
Independence: author adversarial review; NOT independent assurance
Target branch: docs/compute-control-plane-foundation

## 1. Disposition

PASS WITH OPEN GATES for requirements decomposition only. The profile turns the trusted-clock concern into a measurable evidence plan and conservative deadline semantics. It does not prove a trusted clock exists. CWP-CAR7-001 remains OPEN; no protocol freeze or time-sensitive runtime authorization.

## 2. Review findings

### CWP-CAR8-001 — Source independence and selection policy remain deployment parameters
Severity: HIGH
Status: OPEN

The profile rejects hostname/IP multiplicity as proof of independence and requires operator, upstream, routing, hosting, and administrative-domain analysis. It does not set a minimum source count, quorum, or disagreement threshold. These cannot be responsibly inferred without deployment topology and risk-owner input. Before deployment, provide the actual source map and approved policy; test common-mode loss and conflicting sources.

### CWP-CAR8-002 — Uncertainty budget requires measured implementation-specific evidence
Severity: HIGH
Status: OPEN

The profile enumerates major uncertainty contributors and prohibits stale fixed bounds, but the formula, correlation treatment, oscillator model, and maximum accepted uncertainty remain uninstantiated. A generic NTS setup or statistical average is insufficient. Supply measured inputs, conservative bounds, drift/holdover evidence, and independent metrology/security review.

### CWP-CAR8-003 — UTC/monotonic correlation and recovery are not yet executable
Severity: MEDIUM
Status: OPEN

The profile requires clock epochs, discontinuity detection, and re-establishment after reboot/suspend/migration, but no concrete host/VM implementation or fault-injection evidence exists. Specify selected runtime/OS clock APIs and demonstrate step, rollback, monotonic reset, and recovery behavior before activation is enabled.

### CWP-CAR8-004 — Deadline interval semantics need coordinated protocol adoption
Severity: MEDIUM
Status: OPEN

The conservative interval rule avoids treating a point estimate as certainty and fails closed when uncertainty overlaps a boundary. CPR 0.1.4 currently describes controller time authority but does not encode this interval rule as a normative wire/state-machine requirement. A future coordinated protocol revision must adopt it consistently for Grant issuance, activation, result receipt, revocation ordering, and audit records. No schema changes are made here.

### CWP-CAR8-005 — Time-service degradation during an ACTIVE attempt is policy-open
Severity: MEDIUM
Status: OPEN

The profile stops new Grants, activations, and deadline-sensitive result acceptance when time becomes unsafe. It does not decide whether an already ACTIVE attempt is cancelled, allowed to finish, or quarantined when the time service degrades. Define this policy with the Lease state machine and cancellation semantics; do not infer it from the fail-closed start rule.

## 3. Positive controls

- NTS is described as authentication/integrity for NTP exchanges, not proof of clock correctness.
- UTC and monotonic clocks have separate roles.
- Worker timestamps cannot override controller receipt time.
- Deadline decisions use an uncertainty interval; ambiguous boundary cases fail closed.
- No numeric uncertainty, source count, polling interval, holdover duration, or provider is invented.
- Operational readiness requires fault-injection evidence and independent review.

## 4. Verification limitations

This was a text-only author review. No time server, NTS client, host clock, VM, kernel clock discipline, monitoring, alerting, or runtime was configured or tested. No measurement, oscillator characterization, fault injection, or independent review was performed.

## 5. Governance

CWP-TAP-0.1.0 is PROPOSED — NOT FROZEN. CWP-CAR7-001 remains OPEN. CPR 0.1.4, PDR, schemas, and vectors are unchanged. No workflow, runner, credential, secret, key, Vault, relay, infrastructure, production, settings, or merge operation.

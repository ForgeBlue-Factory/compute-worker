# Controller Time Assurance Profile — Proposal 0.1.0

Document ID: CWP-TAP-0.1.0
Status: PROPOSED — NOT FROZEN
Date: 2026-12-19
Scope: public-safe shared time-assurance requirements; no deployment or implementation authorization

## 1. Purpose and relationship to protocol 0.1.4

This document decomposes the HIGH open trusted-controller-clock gate in CWP-CPR-0.1.4 / CWP-CAR7-001 into an auditable deployment profile. It is a requirements proposal, not evidence that a trusted time service exists.

The controller's UTC time is security-authoritative for Grant issuance, activation, execution deadlines, result receipt, and revocation ordering. Worker wall-clock time is never authoritative. A monotonic clock measures elapsed durations and detects discontinuities; it does not independently establish UTC.

This profile does not select a vendor, cloud service, NTP server, hardware clock, numeric uncertainty limit, source count, polling interval, or holdover duration. Those are deployment-specific parameters requiring evidence and approval.

## 2. Security objectives and threat model

The time service must resist or detect spoofed or modified time responses; compromise or failure of a single source or source operator; common-mode source errors and correlated network paths; network delay/asymmetry that biases offset estimates; controller host clock steps, rollback, drift, suspend/resume, VM migration, and loss of synchronization; stale health data and monitoring blind spots; uncertainty growth during holdover; and attempts to exploit deadline boundaries or disagreement between UTC and monotonic clocks.

NTS (RFC 8915) can authenticate NTP exchanges and server identity. Authentication alone does not prove that the server is correct, independent, sufficiently accurate, or continuously available. NTS is a candidate transport security mechanism, not the time-assurance solution by itself.

## 3. Required architecture

### 3.1 Separate time roles

The controller MUST expose a time-assurance component with at least these distinct values:
- utc_estimate: current estimated UTC instant;
- utc_uncertainty: conservative non-negative bound around that estimate;
- utc_lower_bound and utc_upper_bound: estimate minus/plus uncertainty;
- monotonic_now: monotonic reading for elapsed-time measurement;
- time_health: explicit state such as HEALTHY, DEGRADED, or UNSAFE;
- source_set_id and source-health evidence;
- last_valid_sync and holdover age.

The implementation must define units, precision, overflow behavior, update atomicity, and the relationship between the UTC and monotonic samples. A caller must not combine values sampled at unrelated instants without a bounded correlation method.

### 3.2 Source independence

The deployment MUST document source operators, upstream references, administrative control, network paths, hosting/failure domains, and shared dependencies. Merely configuring multiple hostnames or IP addresses does not establish independence.

The approved profile must define minimum independent source count; source-selection and disagreement policy; whether a quorum/consensus rule is used; handling of outliers and source loss; maximum common-mode risk accepted; and how source identity/configuration changes are authorized and audited.

These values remain OPEN; they must not be inferred from this proposal. If the deployment cannot demonstrate its approved independence criteria, time health is UNSAFE.

### 3.3 Authentication and integrity

Time synchronization MUST use an approved authenticated mechanism where supported. RFC 8915 NTS is a candidate for NTP. The profile must record authentication mode, trust anchors, certificate validation behavior, key/cookie lifecycle, server identity, and failure handling.

Unauthenticated fallback MUST NOT silently preserve HEALTHY status. Authentication failure, trust-anchor failure, unexpected server identity, or downgrade must transition the service to DEGRADED or UNSAFE according to an approved policy; security-sensitive operations fail closed whenever the approved assurance bound cannot be established.

### 3.4 Uncertainty budget

The service MUST calculate and publish a conservative uncertainty bound. The documented method must account for, as applicable: source-reported/reference uncertainty; network round-trip delay and path asymmetry; timestamp capture and software/hardware timestamping error; source disagreement and selection error; oscillator frequency error and temperature/aging effects; elapsed time since last valid synchronization; kernel clock-discipline behavior, slew/step, virtualization, suspend/resume, and measurement resolution.

The budget must state assumptions, confidence interpretation, units, combination method, worst-case versus statistical terms, and how correlated errors are handled. Statistical averaging MUST NOT be presented as a hard worst-case bound unless its assumptions justify that claim.

During holdover, uncertainty MUST grow according to a documented conservative drift model based on the actual clock source and elapsed monotonic time. If the model or required input measurements are unavailable, the bound is unknown and time health is UNSAFE. A stale fixed uncertainty value is prohibited.

No numeric uncertainty or holdover threshold is set here. The owner must approve a maximum uncertainty bound and maximum holdover duration before deployment.

## 4. Deadline decision semantics

Protocol deadlines are exclusive upper bounds where specified by CPR 0.1.4. The controller MUST make deadline decisions using the full uncertainty interval, not only the point estimate.

For a required interval [not_before, deadline):
- accept as definitely inside only when utc_lower_bound >= not_before AND utc_upper_bound < deadline;
- reject as definitely outside when the entire uncertainty interval is outside the permitted interval;
- if the uncertainty interval overlaps a boundary, classify the decision as TIME_UNCERTAIN and fail closed.

For result receipt, controller receipt time is sampled at the authoritative ingress/transaction boundary. Worker-supplied timestamps are evidence only and cannot convert a late or uncertain receipt into a timely one.

Activation, Grant issuance, and deadline-sensitive result acceptance MUST be disabled whenever time health is not HEALTHY; uncertainty is unknown or exceeds the approved bound; source independence/authentication criteria are not met; UTC/monotonic correlation is invalid; a detected step/rollback has not been reconciled; or monitoring evidence is stale or unavailable.

No automatic grace period is implied. Any grace policy requires a new protocol decision and must not weaken exclusive deadline semantics silently.

## 5. Clock discontinuity and rollback controls

The controller MUST continuously compare UTC progression with monotonic progression. A backward UTC step, unexpected forward step, rate deviation beyond the approved profile, monotonic reset, suspend/resume, VM migration, host reboot, or loss of clock discipline MUST trigger an explicit health transition.

On discontinuity:
1. stop issuing new Grants;
2. stop authorizing new activations;
3. stop deadline-sensitive result acceptance;
4. preserve last known time-health evidence and the discontinuity event;
5. re-establish source authentication, independence, synchronization, uncertainty, rollback handling, and UTC/monotonic correlation;
6. require approved recovery criteria before returning to HEALTHY.

The controller MUST NOT silently clamp, rewrite, or backdate timestamps to conceal a discontinuity. A reboot or monotonic-clock reset starts a new clock epoch; prior monotonic values cannot be compared across epochs without an explicit trusted correlation.

## 6. Monitoring, audit, and operator response

For each synchronization/health evaluation, retain enough evidence to reconstruct UTC estimate and uncertainty interval; monotonic sample and clock epoch; source identities, authentication state, source disagreement, and selected source set; last successful synchronization and holdover age; clock offset/frequency estimate and discontinuity events; health-state transition, reason code, and policy version; affected Grant/activation/result decisions and transaction identifiers; and operator intervention/recovery approval.

Monitoring MUST alert on source loss, source disagreement, uncertainty growth, authentication failure, stale telemetry, holdover entry, step/rollback, and HEALTHY-to-DEGRADED/UNSAFE transitions. Alert delivery itself must be tested. The time-health decision path must not depend solely on the monitoring system it is meant to monitor.

Recovery from UNSAFE requires evidence, not merely a green status from one time daemon. The approved runbook must define who may restore service, what evidence is required, and how the event is recorded.

## 7. Deployment acceptance evidence

A deployment cannot be marked time-assured until all of the following are supplied and independently reviewed:
1. Architecture/data-flow diagram for time sources, controller hosts, network paths, and trust anchors.
2. Source-independence analysis, including common operators, upstreams, routing, hosting, and administrative domains.
3. Authenticated synchronization configuration and trust-anchor/key lifecycle.
4. Uncertainty-budget specification with measured inputs, assumptions, units, worst-case/correlation treatment, and approved maximum.
5. Holdover model and measured drift evidence across the approved operating envelope.
6. UTC/monotonic correlation method and discontinuity detection thresholds.
7. Monitoring, alert delivery, retention, access control, and operator runbook.
8. Test evidence for spoofing/authentication failure, source loss, source disagreement, asymmetric delay, stale telemetry, drift/holdover, forward/backward step, rollback, reboot, suspend/resume, VM migration (if applicable), and recovery.
9. Demonstration that Grant issuance, activation, and result receipt fail closed while time is UNSAFE or uncertainty straddles a deadline.
10. Independent review of design, measurements, configuration, and test evidence.

A design document, NTS-enabled configuration, or successful ordinary synchronization is not sufficient evidence by itself.

## 8. Required test cases

| ID | Fault or condition | Required behavior |
|---|---|---|
| TA-001 | Approved sources healthy and within approved disagreement | HEALTHY only if uncertainty is within approved bound |
| TA-002 | One source unavailable | Apply documented independence/quorum policy; otherwise DEGRADED/UNSAFE |
| TA-003 | Sources disagree beyond policy | Do not select a convenient source; fail closed |
| TA-004 | NTS/authentication or trust-anchor failure | No silent unauthenticated fallback; fail closed for sensitive actions |
| TA-005 | Network asymmetry/delay inflates uncertainty | Increase uncertainty or mark unknown; never retain stale bound |
| TA-006 | Holdover drift exceeds approved envelope | UNSAFE; disable time-sensitive operations |
| TA-007 | UTC moves backward or unexpectedly forward | Detect discontinuity; stop sensitive operations pending recovery |
| TA-008 | Monotonic clock resets or epoch changes | Invalidate old correlation; require re-establishment |
| TA-009 | Deadline interval wholly inside permitted range | Accept only if all other policy/state checks pass |
| TA-010 | Uncertainty interval overlaps deadline boundary | TIME_UNCERTAIN; fail closed |
| TA-011 | Worker timestamp claims earlier receipt | Ignore for timeliness; use controller ingress/transaction time |
| TA-012 | Health telemetry becomes stale or unavailable | Mark time UNSAFE |
| TA-013 | Recovery after fault | Require complete approved recovery evidence and audit event |

Tests must include deterministic boundary fixtures and fault-injection evidence. No test is claimed as executed by this document.

## 9. Open decisions and explicit non-decisions

Still requiring owner/deployment approval: time-source operators and source count; independence and quorum/disagreement policy; synchronization mechanism and trust-anchor operations; uncertainty calculation and approved maximum; maximum holdover and drift envelope; synchronization/monitoring intervals and alert thresholds; clock-step/rollback thresholds and recovery authority; time-service degradation behavior for already ACTIVE attempts; and retention/access policy for time-assurance evidence.

This document does not select numeric values, a provider, a time server, a cloud service, or a hardware clock. It does not authorize provisioning, configuration changes, credentials, secrets, keys, workflows, runners, runtime, dispatch, or production execution.

## 10. References

- RFC 8915, Network Time Security for the Network Time Protocol: https://www.rfc-editor.org/rfc/rfc8915.html
- NIST SP 800-53 Rev. 5, AU-8 (Time Stamps) and SC-45 (System Time Synchronization): https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

## 11. Governance

Status: PROPOSED — NOT FROZEN. This proposal decomposes CAR7-001 but does not close it. Deployment acceptance requires measured evidence and independent review. CPR 0.1.4, PDR, schemas, and vectors remain unchanged.

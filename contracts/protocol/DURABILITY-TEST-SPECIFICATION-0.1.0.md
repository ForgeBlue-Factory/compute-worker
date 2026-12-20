# Durability Test Specification 0.1.0

Document ID: CWP-DTS-0.1.0
Status: PROPOSED — NOT FROZEN — TESTS NOT EXECUTED
Class: Future test design and acceptance-evidence specification
Scope: Durable authenticated-ingress receipt ledger, quarantine, recovery, failover, restore and audit

## 1. Purpose and status

This specification decomposes the 26 proposed acceptance criteria in Durability Acceptance Matrix 0.1.0 (DAM-AC-001..026) into 26 reproducible future test designs (DTS-001..026). It is a documentation artifact only. It does not assert that a test has run, passed, or that any failure domain is currently tolerated.

The tests are conditional on owner decisions, architecture choices, test harness availability, and explicit authorization. A test whose prerequisite decision is still OPEN must be recorded as NOT RUN or INCONCLUSIVE, not passed by assuming a default.

## 2. Normative boundaries and governing decisions

- ODR-001 Model A remains OWNER-SELECTED — CONDITIONAL; append-before-ACK durability and its proof gates are not demonstrated by this document.
- ODR-002 Alternative A remains OWNER-SELECTED — CONDITIONAL: preserve authenticated TIME_UNSAFE ingress evidence and quarantine; defer disposition; use original evidence after recovery. No Lease terminalization at unsafe-time ingress.
- CPR Lease terminalization Option A/B remains independently OPEN and unselected.
- DRL-DEC-001..012 remain OPEN; no topology, storage, quorum, RPO/RTO, ACK contract, retention, or provider is selected.
- All 56 DAM owner cells remain OPEN / FC unless separately changed by an explicit owner decision record.
- Receipt persistence, replay reservation, deadline classification, result acceptance, Lease terminalization, and artifact promotion are distinct states.
- Public/private parity is a document-level requirement; it does not authorize disclosure of private operational details.

## 3. Safety, environment and execution prerequisites

Every future execution must use an isolated, synthetic, non-production environment. Before any test run, record:
1. explicit test authorization and approved scope;
2. approved owner disposition for every cell being claimed;
3. architecture/configuration/build identities and immutable test fixture version;
4. synthetic identities, keys and payloads that cannot access production or private control-plane assets;
5. deterministic fault-injection mechanism and independent observer;
6. clock source/uncertainty evidence where time is under test;
7. backup/restore boundary and clean target where relevant;
8. stop conditions, rollback/cleanup plan and operator accountability;
9. evidence retention/access policy and integrity verification;
10. reviewer independent of test author for HIGH-risk claims.

No production data, real credentials, live customer payloads, production fault injection, real dispatch, or public worker execution is permitted by this specification. Any such activity requires separate explicit authorization and its own security review.

## 4. Result semantics

- PASS: all prerequisites and owner decisions are satisfied; the injected condition is proven to have occurred; every required observation is collected; expected invariants hold; evidence is reproducible and independently reviewable.
- FAIL: a valid, reproducible execution violates an approved requirement or invariant.
- INCONCLUSIVE: prerequisites, approved policy, failure injection, observation, evidence integrity, or interpretation is insufficient or ambiguous.
- NOT RUN: no execution has occurred. Documentation review is not a test execution.
- NOT APPLICABLE: only where the test explicitly states a conditional scope is absent; the reason and approving owner must be recorded.

A PASS applies only to the exact build, configuration, data class, failure scope, and owner-approved objective tested. It must not be generalized to neighboring cells, untested failure modes, or an entire architecture.

## 5. Evidence package common to every test

Each execution record must include: test ID/version; DAM revision; exact R×F cell IDs; owner decision references; test author/operator/reviewer; environment isolation proof; build/configuration and fixture hashes; UTC and monotonic event timeline with clock-health evidence; fault schedule and proof the fault occurred; pre/post state snapshots; raw logs and independent observer records; data counts and cryptographic hashes; recovery/reconciliation output; deviations; result and rationale; evidence integrity manifest; cleanup confirmation.

Evidence must be immutable or tamper-evident, attributable, access-controlled and retained according to an approved policy. Redact secrets and personal data; never place private endpoints, credentials, or confidential evidence in the public contract copy.

## 6. Test cases

### DTS-001 — Matrix cardinality and key integrity

**Maps to:** DAM-AC-001; DAM-AC-001.  
**Preconditions:** All seven R1–R7 classes and F1–F8 domains are loaded from the reviewed DAM; identifiers are generated from the Cartesian product.  
**Fault injection / procedure:** Remove one cell, duplicate another, then independently enumerate the expected Cartesian product.  
**Expected state before and after recovery:** Before: 56 distinct R×F cells. After: validation reports exactly the injected omission/duplicate; no silent normalization.  
**PASS / FAIL / INCONCLUSIVE:** PASS only when the unmodified candidate has exactly 56 unique valid cells and mutations are detected; FAIL on omission/duplication accepted; INCONCLUSIVE if source version is unknown.  
**Evidence to collect:** DAM revision, enumerated keys, validator output, mutation fixtures and hashes.  
**False-positive prevention:** Do not count rendered table rows only; compare canonical cell IDs, not display text.  
**Traceability to matrix cells:** R1-F1..R7-F8 (all 56)

### DTS-002 — Explicit owner disposition completeness

**Maps to:** DAM-AC-002; DAM-AC-002.  
**Preconditions:** A versioned owner-decision register exists with an accountable owner and schema for all 56 cells.  
**Fault injection / procedure:** Create fixtures with blank, inherited, malformed, and explicit dispositions; attempt acceptance evaluation.  
**Expected state before and after recovery:** Before: cells are OPEN. After: only explicit, attributable dispositions qualify; blanks/inheritance remain unresolved.  
**PASS / FAIL / INCONCLUSIVE:** PASS when every cell has a valid explicit owner disposition and invalid fixtures are rejected; FAIL if inferred values pass; INCONCLUSIVE without owner identity/signature evidence.  
**Evidence to collect:** Decision register, actor attribution, schema validation, rejected-fixture output.  
**False-positive prevention:** Do not treat default values, document prose, or previous neighboring cell values as owner approval.  
**Traceability to matrix cells:** R1-F1..R7-F8 (all 56)

### DTS-003 — Required/conditional survival guarantee specificity

**Maps to:** DAM-AC-003; DAM-AC-003.  
**Preconditions:** Owner has marked at least one cell REQUIRED or CONDITIONAL for this test fixture.  
**Fault injection / procedure:** Submit dispositions with missing failure boundary, data class, acknowledged/unacknowledged scope, or survival statement.  
**Expected state before and after recovery:** Before: incomplete requirement is pending. After: complete requirement binds exact R×F scope and guarantee; incomplete records remain blocked.  
**PASS / FAIL / INCONCLUSIVE:** PASS when all required fields are machine-checkable and ambiguity is rejected; FAIL if vague statements pass; INCONCLUSIVE if owner disposition is absent.  
**Evidence to collect:** Decision record, field-level validation, traceability to exact cell and approval.  
**False-positive prevention:** Use deliberately similar but non-identical failure scopes to detect accidental broadening.  
**Traceability to matrix cells:** Each selected REQUIRED/CONDITIONAL R×F cell; otherwise NOT APPLICABLE

### DTS-004 — Deferred decision evidence and review trigger

**Maps to:** DAM-AC-004; DAM-AC-004.  
**Preconditions:** A cell is DEFERRED and names an accountable owner.  
**Fault injection / procedure:** Remove missing-evidence reference, owner, due/review trigger, or completion condition in separate fixtures.  
**Expected state before and after recovery:** Before: deferred item is unresolved. After: only a complete deferral remains tracked; incomplete deferral is rejected.  
**PASS / FAIL / INCONCLUSIVE:** PASS when all deferrals identify evidence, accountable owner, and review trigger; FAIL if a bare DEFERRED label is accepted; INCONCLUSIVE if no deferred cell exists.  
**Evidence to collect:** Deferral register, owner attribution, trigger and evidence references.  
**False-positive prevention:** Do not confuse a target date alone with a review trigger or evidence requirement.  
**Traceability to matrix cells:** Each DEFERRED cell

### DTS-005 — Not-required exposure and rationale

**Maps to:** DAM-AC-005; DAM-AC-005.  
**Preconditions:** A cell is marked NOT REQUIRED by an authorized owner.  
**Fault injection / procedure:** Remove accepted-loss/exposure statement or rationale; vary whether acknowledged data is included.  
**Expected state before and after recovery:** Before: disposition awaits rationale. After: accepted exposure is explicit and bounded; no default loss tolerance is inferred.  
**PASS / FAIL / INCONCLUSIVE:** PASS when rationale and exposure are explicit and approved; FAIL if NOT REQUIRED is accepted without them; INCONCLUSIVE if no such cell exists.  
**Evidence to collect:** Owner decision, loss/exposure statement, approval and risk acceptance reference.  
**False-positive prevention:** Ensure the test does not interpret NOT REQUIRED as permission to violate unrelated security/integrity invariants.  
**Traceability to matrix cells:** Each NOT REQUIRED cell

### DTS-006 — No false durability claims for OPEN cells

**Maps to:** DAM-AC-006; DAM-AC-006.  
**Preconditions:** A baseline report/dashboard/documentation build and source cell states are available.  
**Fault injection / procedure:** Seed an OPEN cell and inject phrases/status labels implying protected, tested, or accepted; run claim-consistency review.  
**Expected state before and after recovery:** Before: OPEN/FC. After: report continues to expose OPEN and makes no unsupported protection claim.  
**PASS / FAIL / INCONCLUSIVE:** PASS when all claims remain consistent and seeded false claims are flagged; FAIL if OPEN appears accepted/protected; INCONCLUSIVE if reporting sources are incomplete.  
**Evidence to collect:** Source-to-rendered report, claim scan, findings and exact source revisions.  
**False-positive prevention:** Check generated summaries, badges, exports and cached views, not only the source matrix.  
**Traceability to matrix cells:** R1-F1..R7-F8 (all 56), especially any OPEN cell surfaced in reporting

### DTS-007 — ACK only after complete durable evidence boundary

**Maps to:** DAM-AC-007; DAM-AC-007.  
**Preconditions:** Synthetic receipt includes identity, original time/clock-health evidence and exact payload or immutable verified payload reference; owner-approved boundary is defined in test fixture.  
**Fault injection / procedure:** Pause/fail persistence independently for R1, R2 and R3/reference; attempt positive ACK at each pre-boundary point, then complete boundary.  
**Expected state before and after recovery:** Before boundary: no positive ACK. After boundary: receipt and all bound evidence are discoverable and integrity-verifiable before ACK is observable.  
**PASS / FAIL / INCONCLUSIVE:** PASS when every pre-boundary ACK is prevented and post-boundary ACK follows verified durability; FAIL on early ACK or missing bound evidence; INCONCLUSIVE if boundary/topology is not approved.  
**Evidence to collect:** Ordered event trace, durable-store acknowledgements, byte hashes, receipt IDs, client-visible ACK capture.  
**False-positive prevention:** Use independent observer and durable read-back; do not treat process memory or local write completion as durability.  
**Traceability to matrix cells:** R1-F1,R2-F1,R3-F1; extend to owner-required F2–F8 cells

### DTS-008 — Crash at every append/commit/ACK boundary

**Maps to:** DAM-AC-008; DAM-AC-008.  
**Preconditions:** Instrumented synthetic harness enumerates append, persistence confirmation, commit, ACK enqueue, ACK send and state transition boundaries.  
**Fault injection / procedure:** Crash/restart immediately before and after each boundary, including ambiguous client disconnect after server commit.  
**Expected state before and after recovery:** After recovery: each operation is either discoverably committed with complete evidence or safely retryable as unknown; no partial receipt is falsely acknowledged.  
**PASS / FAIL / INCONCLUSIVE:** PASS when every fault point maps to one permitted state and no acknowledged receipt disappears; FAIL on orphaned ACK, lost acknowledged record, or unrecoverable ambiguity; INCONCLUSIVE if any boundary is uninstrumented.  
**Evidence to collect:** Fault-point inventory, crash schedule, before/after snapshots, recovered records, ACK packet capture, hashes.  
**False-positive prevention:** Verify fault actually occurred at intended boundary; repeat with randomized timing and independent read path.  
**Traceability to matrix cells:** R1-F1,R2-F1,R3-F1,R5-F1,R7-F1

### DTS-009 — Lost ACK followed by exact retry

**Maps to:** DAM-AC-009; DAM-AC-009.  
**Preconditions:** A committed synthetic receipt exists; client has not observed its ACK; retry identity and bytes are identical.  
**Fault injection / procedure:** Drop the ACK after commit, reconnect, and resubmit exact bytes with the same idempotency identity.  
**Expected state before and after recovery:** Before retry: one committed logical receipt with unknown client outcome. After retry: same logical receipt/outcome is returned; no second receipt is created.  
**PASS / FAIL / INCONCLUSIVE:** PASS when identity, fingerprint and resulting state are unchanged and count remains one; FAIL on duplicate logical receipt or inconsistent response; INCONCLUSIVE if commit status cannot be independently observed.  
**Evidence to collect:** Client/server traces, receipt count, identity/fingerprint, retry response, durable read-back.  
**False-positive prevention:** Ensure retry payload is byte-for-byte identical; distinguish transport retransmission from a new application request.  
**Traceability to matrix cells:** R1-F1,R4-F1,R5-F1,R7-F1

### DTS-010 — Conflicting bytes cannot overwrite receipt

**Maps to:** DAM-AC-010; DAM-AC-010.  
**Preconditions:** A receipt identity is committed for payload A; conflict detection is enabled in the synthetic harness.  
**Fault injection / procedure:** Submit payload B under the same idempotency identity; vary one byte, length, encoding and manifest independently.  
**Expected state before and after recovery:** Before: original immutable receipt A. After: A remains unchanged; B is rejected/quarantined as conflict evidence and does not replace the original.  
**PASS / FAIL / INCONCLUSIVE:** PASS when original bytes/hash remain intact and conflict is attributable; FAIL if B overwrites or is silently treated as exact retry; INCONCLUSIVE if byte binding is not defined.  
**Evidence to collect:** Original and conflicting byte hashes, identity, conflict event, quarantine reference, immutable audit log.  
**False-positive prevention:** Include same semantic JSON with different bytes to ensure the test follows exact-byte policy rather than parsed equivalence.  
**Traceability to matrix cells:** R1-F1,R3-F1,R4-F1,R7-F1

### DTS-011 — Acknowledged receipt survives accepted failure scope

**Maps to:** DAM-AC-011; DAM-AC-011.  
**Preconditions:** Owner dispositions, failure scope and loss allowance are approved for the selected R×F cell; synthetic data is acknowledged.  
**Fault injection / procedure:** Inject the exact accepted failure event and recover using the approved procedure.  
**Expected state before and after recovery:** Before: acknowledged record and linked evidence exist. After: survival/integrity meet the owner-approved guarantee; no broader guarantee is inferred.  
**PASS / FAIL / INCONCLUSIVE:** PASS only against a specific approved cell and objective; FAIL on loss/corruption beyond allowance; INCONCLUSIVE if disposition, scope, or objective is OPEN.  
**Evidence to collect:** Cell decision, fault evidence, pre/post inventories, checksums, recovery timeline, reviewer sign-off.  
**False-positive prevention:** Never aggregate unlike failure scopes; verify data class separately and include acknowledged marker from an independent client.  
**Traceability to matrix cells:** Each explicitly accepted R×F cell; no test may mark OPEN cells passed

### DTS-012 — Block ACK when durability guarantee degrades

**Maps to:** DAM-AC-012; DAM-AC-012.  
**Preconditions:** Configured durability health signal and approved ACK boundary are available in isolated test environment.  
**Fault injection / procedure:** Degrade or remove a required replica/store/commit confirmation; attempt ingress and ACK; restore health.  
**Expected state before and after recovery:** Before degradation: normal policy. During: no positive ACK unless approved boundary remains provable. After recovery: ACK resumes only after health revalidation and reconciliation.  
**PASS / FAIL / INCONCLUSIVE:** PASS when ACK gating is fail-closed and recovery is evidence-gated; FAIL if ACK continues without proof; INCONCLUSIVE if health signal is not tied to approved boundary.  
**Evidence to collect:** Health transitions, ACK capture, dependency state, recovery evidence, operator/audit events.  
**False-positive prevention:** Inject stale/false healthy status and delayed telemetry to ensure health is not inferred from a single cached signal.  
**Traceability to matrix cells:** R1-F1,R2-F1,R3-F1,R7-F1; applicable owner-required F2–F8

### DTS-013 — Original time evidence survives recovery

**Maps to:** DAM-AC-013; DAM-AC-013.  
**Preconditions:** A receipt includes signed/attributed original ingress-time and clock-health evidence; an owner-required failure scope is approved.  
**Fault injection / procedure:** Destroy or isolate the primary copy of time evidence within that scope; recover from the approved path and compare provenance and bytes.  
**Expected state before and after recovery:** Before: original evidence attached to receipt. After: exact evidence and provenance are verifiable; recovery does not synthesize replacement time evidence.  
**PASS / FAIL / INCONCLUSIVE:** PASS when original evidence survives and verifies; FAIL if replaced, mutated, detached or provenance lost; INCONCLUSIVE if source authenticity profile remains undefined.  
**Evidence to collect:** Original/recovered hashes, provenance chain, clock-health record, cell scope, recovery log.  
**False-positive prevention:** Do not compare only parsed timestamp values; compare original evidence bytes and attribution.  
**Traceability to matrix cells:** R2-F1..F8 for each owner-required cell; R7 matching cells

### DTS-014 — TIME_UNSAFE ingress remains evidenced and quarantined

**Maps to:** DAM-AC-014; DAM-AC-014.  
**Preconditions:** ODR-002 Alternative A fixture: authenticated request, TIME_UNSAFE state, durable receipt path, quarantine store; Lease state observable.  
**Fault injection / procedure:** Submit during TIME_UNSAFE; interrupt normal disposition path; inspect ingress response, receipt, quarantine and Lease state.  
**Expected state before and after recovery:** After ingress: durable original evidence and bytes are quarantined; no deadline classification, result acceptance, Lease terminalization or artifact promotion occurs.  
**PASS / FAIL / INCONCLUSIVE:** PASS when evidence is durable and all prohibited transitions remain absent; FAIL on inferred deadline/Lease consumption/promotion or missing evidence; INCONCLUSIVE if clock-health state cannot be proven.  
**Evidence to collect:** Clock-health snapshot, authenticated-byte hash, receipt ID, quarantine reference, Lease/outcome/promotion snapshots.  
**False-positive prevention:** Test with both valid-looking and invalid-looking payloads; ingress authentication must not be conflated with semantic acceptance.  
**Traceability to matrix cells:** R1-F1,R2-F1,R3-F1,R4-F1,R5-F1,R6-F1,R7-F1

### DTS-015 — Recovery uses original evidence, not recovery time

**Maps to:** DAM-AC-015; DAM-AC-015.  
**Preconditions:** A TIME_UNSAFE quarantined receipt has immutable original receipt and clock-health evidence; recovery environment has a deliberately different time.  
**Fault injection / procedure:** Advance/reverse recovery clock within isolated harness, restore TIME_SAFE, and reconcile same receipt repeatedly.  
**Expected state before and after recovery:** After recovery: classification uses original receipt evidence and approved interval rules; recovery timestamp is recorded only as recovery metadata.  
**PASS / FAIL / INCONCLUSIVE:** PASS when outcome is invariant to recovery-time manipulation and traces cite original evidence; FAIL if recovery time substitutes; INCONCLUSIVE if interval policy/receipt model unresolved.  
**Evidence to collect:** Original and recovery timestamps, clock-health provenance, reconciliation inputs/output, hashes, repeated-run comparison.  
**False-positive prevention:** Keep receipt evidence fixed while varying only recovery time; verify no hidden dependence on wall clock.  
**Traceability to matrix cells:** R2-F1,R5-F1,R7-F1; applicable R1/R4 cells

### DTS-016 — Replay reservation distinct and idempotent

**Maps to:** DAM-AC-016; DAM-AC-016.  
**Preconditions:** Receipt and replay-reservation states are independently observable; Lease state is separately observable; approved owner/protocol semantics available.  
**Fault injection / procedure:** Retry exact receipt, retry after failover, submit conflict, and replay reservation transition at crash boundaries.  
**Expected state before and after recovery:** After each operation: reservation remains uniquely bound and idempotent; no reservation event implicitly terminalizes Lease.  
**PASS / FAIL / INCONCLUSIVE:** PASS when retries/failover converge to one reservation and Lease remains governed by separate decision; FAIL on duplicate reservation or implicit Lease mutation; INCONCLUSIVE if Lease semantics remain undecided for a path that needs them.  
**Evidence to collect:** Reservation IDs, identity/fingerprint, state snapshots, Lease event log, failover traces.  
**False-positive prevention:** Use independent state stores/read APIs and assert absence of Lease mutation, not merely success response.  
**Traceability to matrix cells:** R4-F1..F8; R1/R5 matching failure cells

### DTS-017 — Outbox/reconciliation replay exactly-once effect

**Maps to:** DAM-AC-017; DAM-AC-017.  
**Preconditions:** Committed logical transition and outbox record exist in a synthetic transactional/reconciliation harness.  
**Fault injection / procedure:** Crash before publish, after publish before marking delivered, duplicate delivery, reorder and retry; include consumer restart.  
**Expected state before and after recovery:** After recovery: event may be delivered more than once but produces one logical effect; committed transition is neither lost nor duplicated.  
**PASS / FAIL / INCONCLUSIVE:** PASS when idempotent replay converges and every committed transition is represented; FAIL on missing/duplicate logical effect; INCONCLUSIVE if authority/atomicity model is unspecified.  
**Evidence to collect:** Outbox rows, delivery IDs, consumer idempotency keys, before/after state, crash schedule and audit trace.  
**False-positive prevention:** Distinguish at-least-once message delivery from exactly-once state effect; compare canonical state, not message count alone.  
**Traceability to matrix cells:** R5-F1,R5-F4,R5-F8; corresponding R1/R4/R6/R7 cells

### DTS-018 — Revocation/expiry/cancellation/deadline race determinism

**Maps to:** DAM-AC-018; DAM-AC-018.  
**Preconditions:** Versioned grant, revocation, cancellation, deadline and receipt evidence fixtures exist; precedence rules are approved for test scope.  
**Fault injection / procedure:** Enumerate pairwise and concurrent interleavings around ingress, durable receipt, recovery, disposition and promotion.  
**Expected state before and after recovery:** After recovery: one deterministic auditable outcome consistent with the approved precedence; no stale grant or cancelled work is promoted.  
**PASS / FAIL / INCONCLUSIVE:** PASS when all enumerated schedules converge to permitted outcomes; FAIL on contradictory outcomes or unauthorized promotion; INCONCLUSIVE while precedence rules remain open.  
**Evidence to collect:** Schedule seeds, event ordering, decision inputs, state transitions, audit trail and protocol decision reference.  
**False-positive prevention:** Use deterministic scheduler and repeat seeds; do not label unspecified precedence as a test failure or silently choose one.  
**Traceability to matrix cells:** R1-F1/R4,R2-F1/R4,R4-F1/R4,R5-F1/F4,R6-F1/F4,R7-F1/F4

### DTS-019 — Single authority and fencing under partition

**Maps to:** DAM-AC-019; DAM-AC-019.  
**Preconditions:** Approved authority/term/fencing design and isolated multi-node harness exist; no production systems involved.  
**Fault injection / procedure:** Partition old authority from quorum/control path; promote candidate authority; attempt stale writes/ACKs from old node; heal partition.  
**Expected state before and after recovery:** After failover: only one authority can commit/ACK; stale authority is fenced before new authority serves writes; no divergent acknowledged histories exist.  
**PASS / FAIL / INCONCLUSIVE:** PASS when fencing is externally evidenced and histories are linearizable; FAIL on dual writers/ACKs or stale commit; INCONCLUSIVE if topology/quorum/fencing design is undecided.  
**Evidence to collect:** Partition schedule, authority epochs, fencing proof, write/ACK histories, consistency checker output.  
**False-positive prevention:** Do not infer fencing from leader-election logs alone; probe old authority directly during partition.  
**Traceability to matrix cells:** R1-F4,R4-F4,R5-F4,R7-F4; extend R1/R4/R5/R7 to F5/F6 where selected

### DTS-020 — Backup/restore completeness and cross-reference integrity

**Maps to:** DAM-AC-020; DAM-AC-020.  
**Preconditions:** Owner-approved backup scope and restore procedure; synthetic snapshots include receipt, time evidence, payload refs, reservations, outbox, promotion metadata and audit.  
**Fault injection / procedure:** Restore into isolated clean environment; verify referential integrity, fingerprints, state links and owner-required completeness.  
**Expected state before and after recovery:** After restore: all required objects and links are present, cryptographic/integrity checks pass, and no dangling or silently substituted references remain.  
**PASS / FAIL / INCONCLUSIVE:** PASS when completeness and all cross-references verify against approved scope; FAIL on missing/mismatched object; INCONCLUSIVE if backup scope/retention policy is OPEN.  
**Evidence to collect:** Backup manifest, provenance, restored inventory, checksums, reference graph, restore timeline and reviewer report.  
**False-positive prevention:** Restore to clean target; do not use source volume or live replicas as hidden fallback.  
**Traceability to matrix cells:** Each owner-required R1–R7 × F2/F3/F5/F6/F7 scope included in approved backup plan

### DTS-021 — Corruption and logical deletion restore

**Maps to:** DAM-AC-021; DAM-AC-021.  
**Preconditions:** Isolated synthetic backup/restore environment with known-good baseline and independently retained backup.  
**Fault injection / procedure:** Inject silent corruption and logical deletion after replication; restore from backup and verify data classes and audit trail.  
**Expected state before and after recovery:** After recovery: corrupted/deleted state is detected; known-good data is restored with provenance; replication alone is not counted as backup.  
**PASS / FAIL / INCONCLUSIVE:** PASS when both corruption and deletion are detected and recovery source is independent; FAIL if corruption propagates or no recoverable clean copy exists; INCONCLUSIVE if backup independence is unproven.  
**Evidence to collect:** Baseline hashes, corruption/deletion records, backup lineage, restore output, integrity diff and audit evidence.  
**False-positive prevention:** Ensure corruption is not merely overwritten by replication before the backup path is exercised; verify backup immutability/isolation.  
**Traceability to matrix cells:** R1-F3/F7/F8,R2-F3/F7/F8,R3-F3/F7/F8,R4-F3/F7/F8,R5-F3/F7/F8,R6-F3/F7/F8,R7-F3/F7/F8

### DTS-022 — Attributable and tamper-evident operations evidence

**Maps to:** DAM-AC-022; DAM-AC-022.  
**Preconditions:** Synthetic operator identities, privileged actions, recovery decisions and audit pipeline are configured in isolated harness.  
**Fault injection / procedure:** Perform approved, denied, failed and interrupted operator actions; attempt unauthorized audit alteration and identity spoofing.  
**Expected state before and after recovery:** After: every material action is attributable and ordered; tampering is detected; unauthorized changes do not become authoritative state.  
**PASS / FAIL / INCONCLUSIVE:** PASS when actor/action/time/configuration linkage and tamper detection are demonstrated; FAIL on unattributed privileged action or undetected alteration; INCONCLUSIVE if identity/key custody model is undefined.  
**Evidence to collect:** Audit records, identity proof, integrity chain, denied-action logs, independent verification report.  
**False-positive prevention:** Use independent audit export/verification and test clock-quality caveats; do not treat application self-report as sole proof.  
**Traceability to matrix cells:** R7-F1..F8; associated R1/R5/R6 cells where action changes state

### DTS-023 — RPO/RTO measured against approved objectives

**Maps to:** DAM-AC-023; DAM-AC-023.  
**Preconditions:** Owner-approved RPO/RTO values exist per selected R×F cell; measurement start/end definitions are fixed.  
**Fault injection / procedure:** Execute the corresponding approved failure and recovery scenario with synchronized evidence capture.  
**Expected state before and after recovery:** After: measured data loss and recovery duration are computed using approved definitions and compared to that cell's objectives.  
**PASS / FAIL / INCONCLUSIVE:** PASS only if both measurements meet approved objectives; FAIL if either exceeds; INCONCLUSIVE if objectives, measurement boundaries, or sample evidence are missing.  
**Evidence to collect:** Owner objective, timestamps/uncertainty, pre/post data inventory, recovery milestones, calculation worksheet.  
**False-positive prevention:** Do not aggregate across data classes or use recovery completion as service restoration without defined criteria.  
**Traceability to matrix cells:** Each REQUIRED/CONDITIONAL cell with an approved RPO/RTO; otherwise NOT RUN

### DTS-024 — Degraded-mode behavior matches approved policy

**Maps to:** DAM-AC-024; DAM-AC-024.  
**Preconditions:** A versioned owner-approved mode policy defines ingress, ACK, read, reconciliation and promotion behavior for relevant dependency failures.  
**Fault injection / procedure:** Inject each declared degraded condition separately and in combinations; exercise all five operation classes.  
**Expected state before and after recovery:** After each condition: observed behavior matches the mode table; no forbidden ACK, reconciliation, acceptance or promotion occurs; recovery is gated.  
**PASS / FAIL / INCONCLUSIVE:** PASS when all observations match approved policy; FAIL on any unauthorized transition; INCONCLUSIVE if mode policy is not approved or condition not reproducible.  
**Evidence to collect:** Mode-policy version, dependency health, request/ACK traces, state transitions, recovery evidence.  
**False-positive prevention:** Test each operation independently; a blocked ingress does not prove promotion/read paths are safe.  
**Traceability to matrix cells:** R1–R7 across each selected degraded-mode failure cell

### DTS-025 — Public/private contract parity and public safety

**Maps to:** DAM-AC-025; DAM-AC-025.  
**Preconditions:** Approved public/private document revisions are available; normalization rules explicitly whitelist only repository-specific IDs and scope labels.  
**Fault injection / procedure:** Compare normalized normative sections and scan public document for private endpoints, credentials, private identifiers and confidential evidence markers.  
**Expected state before and after recovery:** After: substantive shared requirements match; public document contains only public-safe material and no private operational data.  
**PASS / FAIL / INCONCLUSIVE:** PASS when normalized comparison has no substantive diff and public scan findings are reviewed/cleared; FAIL on unexplained divergence or disclosure; INCONCLUSIVE if normalization hides substantive content.  
**Evidence to collect:** Both commit SHAs, normalized diff, scan rules/results, manual review record.  
**False-positive prevention:** Do not normalize away normative clauses, examples, field names or security constraints; scan results are not a substitute for human review.  
**Traceability to matrix cells:** R1–R7 and F1–F8 insofar as shared contract/matrix content applies

### DTS-026 — Independent review before high-risk claims/freeze

**Maps to:** DAM-AC-026; DAM-AC-026.  
**Preconditions:** A defined HIGH-risk claim register, evidence bundle, independent reviewer qualification and conflict-of-interest criteria exist.  
**Fault injection / procedure:** Submit a representative durability claim with full test/evidence package; attempt closure without independent review and with an unqualified reviewer.  
**Expected state before and after recovery:** Before sign-off: claim remains OPEN. After valid review: only reviewed claim may be marked accepted per owner authority; no blanket protocol freeze is implied.  
**PASS / FAIL / INCONCLUSIVE:** PASS when unreviewed/unqualified closure is blocked and qualified independent review is attributable; FAIL if author self-review alone closes claim; INCONCLUSIVE if reviewer criteria/authority are undefined.  
**Evidence to collect:** Claim register, reviewer identity/qualification, conflict check, evidence references, signed disposition and scope limitation.  
**False-positive prevention:** Ensure reviewer did not author the claim/test and review covers the exact failure scope, not adjacent evidence.  
**Traceability to matrix cells:** Each HIGH-risk claim and its exact R×F cells; no global pass inferred


## 7. Cross-test controls and execution order

1. Establish owner policy and cell dispositions before any durability claim; DTS-001..006 validate the decision/reporting substrate.
2. Establish receipt identity, exact-byte binding and approved durability boundary before DTS-007..012.
3. Establish trusted-time evidence and ODR-002 recovery semantics before DTS-013..015.
4. Establish replay, outbox, precedence and authority/fencing design before DTS-016..019.
5. Establish approved backup/restore scope and retention before DTS-020..021.
6. Establish identity/audit controls and owner-approved objectives before DTS-022..024.
7. Perform parity and independent review gates before any protocol freeze or implementation decision (DTS-025..026).

This is a dependency suggestion, not authorization to execute tests. A blocked prerequisite must be recorded explicitly; do not skip it and infer a pass.

## 8. Coverage and traceability rules

- The 26 test cases map one-to-one to DAM-AC-001..026.
- The cell mapping in each test is a candidate coverage set. A cell is covered only when its owner disposition is approved, the exact failure scope is injected, all data-class integrity checks are performed, and evidence is accepted.
- Cross-product references such as R1-F1..R7-F8 mean the exact 56 cell IDs, not a wildcard approval.
- A single test may cover several cells, but evidence and results must be recorded per cell. A failure in one cell cannot be averaged away by success in another.
- A test that has no approved cell scope is NOT RUN for durability-acceptance purposes, even if a synthetic harness can exercise it.
- Replication, backup configuration, successful process restart, or a passing unit test alone is not evidence of survival across a broader failure domain.

## 9. Open dependencies and decision gates

Before the corresponding test can be accepted, resolve the relevant DRL-DEC decisions, owner cell dispositions, trusted-time assurance, receipt-boundary semantics, revocation/cancellation precedence, Lease terminalization choice where relevant, storage/replication/fencing design, backup/retention policy, and evidence/reviewer requirements.

Any test result that depends on an undecided semantic choice must be INCONCLUSIVE. This specification does not choose among alternatives or amend upstream protocol documents.

## 10. Explicit exclusions

- No tests, fault injection, benchmark, restore rehearsal, runtime, workflow, runner, dispatch, credential, key, Vault, relay, infrastructure, production change, or live worker execution was performed or authorized.
- No main branch was modified and no PR was merged.
- No schema, protocol, PDR, CPR, TAP, RRB, ODR, DRL, FMD, or DAM document was frozen or amended.
- No owner disposition was selected for any of the 56 cells.
- ODR-001 and ODR-002 remain conditional; DRL-DEC-001..012 and CPR Lease A/B remain open.

## 11. Review checklist

- [ ] Every DAM-AC-001..026 has exactly one DTS test mapping.
- [ ] Every test states preconditions, injection, before/after state, result semantics, evidence and false-positive controls.
- [ ] Every test maps to explicit R×F cells.
- [ ] All owner decisions required by a claimed cell are recorded.
- [ ] PASS is limited to exact tested scope and configuration.
- [ ] INCONCLUSIVE and NOT RUN are used when prerequisites/evidence are missing.
- [ ] Public copy contains no private operational information.
- [ ] Independent review is completed for each HIGH-risk claim.
- [ ] Separate authorization exists before any execution or implementation.

## 12. Change control

Changes to test semantics, expected state, cell coverage, owner policy, evidence requirements, or result interpretation require versioned review, traceability to DAM and upstream decisions, public/private parity verification, and explicit approval. This document grants no test-execution or implementation authority.

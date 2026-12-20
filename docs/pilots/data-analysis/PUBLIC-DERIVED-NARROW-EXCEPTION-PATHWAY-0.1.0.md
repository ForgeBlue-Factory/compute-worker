# Narrow PUBLIC_DERIVED Exception Pathway — Public Worker Notice 0.1.0

Document ID: CWP-PDA-0.1.0
Status: PROPOSED — NOT EFFECTIVE; OWNER REVIEW REQUIRED
Date: 2026-12-20
Related owner decision: WDI-ELIG-001 = ACCEPT OPTION B, CONDITIONAL / POLICY-CHANGE REQUIRED

## Purpose

This public-safe notice describes a proposed, narrowly scoped exception pathway for a specific reviewed PUBLIC_DERIVED dataset and a named task type. It is not effective policy and does not authorize public-worker dispatch.

The existing default-deny rule remains in force: only explicitly approved PUBLIC_SYNTHETIC workloads may be considered for the initial public-worker pilot. PUBLIC_DERIVED remains denied unless and until a separately reviewed and explicitly approved policy amendment becomes effective.

## Core rules

1. Dataset classification and execution eligibility are separate. An approved exception does not relabel PUBLIC_DERIVED data as PUBLIC_SYNTHETIC.
2. No blanket PUBLIC_DERIVED permission or class-wide allowlist is proposed.
3. Any future exception must bind the exact immutable artifact digest and slice, named task type/version, worker audience, policy version, approver, and expiry.
4. Missing, stale, conflicting, changed, or ambiguous evidence must fail closed to DENY / HOLD.
5. Automated or LLM classification is advisory; it cannot grant permission or replace required deterministic checks and human approval.
6. No exception grants access to credentials, secrets, private repositories, private storage, or control-plane systems.

## Required evidence before any exception

A future approval process must verify:
- source identity, release, retrieval details, exact artifact bytes and digest;
- exact slice definition and transformations;
- rights and attribution obligations for each relevant source component;
- privacy, linkage, small-cell and re-identification risks;
- deterministic classification evidence;
- explicit human approval for the exact dataset/task/worker/policy tuple;
- no-egress execution containment and resource ceilings;
- controller-side output validation, scanning, quarantine and promotion controls;
- bounded expiry, revocation, and re-review after any material change.

Public availability alone does not establish licensing permission, privacy safety, or execution eligibility.

## WDI status

WDI-ELIG-001 Option B has been selected conditionally as a policy direction only. The proposed WDI slice has not been approved. Its indicators, geographies, period, release, artifact digest, coverage, licensing and privacy review remain unresolved. The public dataset manifest must remain CANDIDATE_NOT_APPROVED, classification PUBLIC_DERIVED, and public_worker_dispatch_eligible=false until all gates and a separate owner approval are complete.

## Non-effects

This notice does not modify effective policy, approve a dataset, register a task type, alter protocol/schema/Grant/Lease/Result semantics, or authorize data retrieval, analysis, tests, runtime, workflow, runner, credentials, infrastructure, production, or dispatch. No changes to the default branch or merge are authorized.

## State

Policy amendment: PROPOSED — NOT EFFECTIVE.
WDI-DATA-001: OPEN.
CPR Lease terminalization Option A/B: OPEN and independent.

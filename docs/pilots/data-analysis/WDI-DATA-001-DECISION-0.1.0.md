# WDI-DATA-001 — Public Owner Decision Notice 0.1.0

Decision ID: CWP-WDI-DATA-001-ODR-0.1.0
Date: 2026-12-20
Status: ACCEPT WITH MODIFICATIONS — CANDIDATE SCOPE ONLY
Dataset approval: NOT GRANTED
Dispatch eligibility: false

The owner accepted the WDI candidate scope with modifications. The five proposed indicator codes, eight World Bank aggregate geography candidates and 2000–2020 query window are retained as a candidate universe, but each indicator must independently pass source provenance, license/third-party rights, attribution, coverage, privacy and approval gates.

The revised candidate specification is examples/public-datasets/world-bank-wdi/CANDIDATE-SLICE-0.1.1.md. Missing values must be preserved; no imputation, gap filling or silent substitution is allowed. No indicator inherits another indicator's license or approval.

This decision does not approve any data artifact, authorize API retrieval/download, analysis, task registration, policy activation, runtime, workflow, runner or public-worker dispatch. The effective default-deny policy remains unchanged. The manifest must remain CANDIDATE_NOT_APPROVED / PUBLIC_DERIVED / public_worker_dispatch_eligible=false until all gates and separate owner approval are complete.

WDI-ELIG-001 Option B remains conditional and not effective. CPR Lease terminalization Option A/B remains independent and OPEN.

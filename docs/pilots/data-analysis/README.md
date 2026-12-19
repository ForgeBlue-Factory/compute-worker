# Data Analysis Pilot — Public Worker Scope

Document ID: CWP-DAP-0.1.0
Status: PROPOSED — PUBLIC-SAFE — NOT FROZEN
Execution status: NO RUNTIME AUTHORIZED
Date: 2026-12-20

## Purpose

This directory documents the public-worker side of ForgeBlue's first proposed standard-depth general exploratory data analysis task. The worker is an execution component, never a policy authority. This repository does not contain private controller rules, credentials, endpoints, or operational secrets.

## Proposed task

- Task type: DATASET_EDA_V1 (proposed; not registered or executable).
- Input: one fixed, digest-pinned dataset artifact and a public-safe analysis profile.
- Network: no egress during analysis.
- Side effects: none beyond bounded artifacts.
- Output: report, structured profile/quality/summary, provenance assertions, charts, and canonical result manifest.

## Eligibility warning

The private control-plane workload policy currently permits only explicitly approved PUBLIC_SYNTHETIC workloads to be considered for initial public-worker dispatch. A dataset sourced from a public external provider is expected to be PUBLIC_DERIVED. This public repository does not authorize or redefine that classification. Public execution remains blocked until the owner approves a compatible policy and the controller records dataset-specific approval.

Do not re-label public-derived data as synthetic. Until the policy gate closes, only synthetic fixtures may be used for any separately authorized local contract rehearsal.

## Worker requirements

- Accept only a fixed input artifact whose digest/size are independently bound by the controller grant.
- Never fetch arbitrary URLs or use credentials.
- Reject unknown task types, unsupported contract versions, malformed or oversized inputs, unsafe paths, and prohibited data.
- Enforce independent resource limits in a future isolated runtime.
- Produce bounded outputs and a result manifest consistent with the shared contract.
- Treat dataset contents and all output as untrusted.
- Do not claim that self-reported provenance proves execution integrity.

## Output set

analysis_report.md, summary.json, data_profile.json, quality_report.json, provenance.json, result-manifest.json, and a bounded charts/ directory.

See the task and result contract documents under contracts/. All documents remain proposals; no worker code, workflow, runner, dispatch, runtime, or infrastructure is included or authorized.

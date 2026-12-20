# Public Worker Test Matrix — Synthetic Project Lane 0.1.0

- Document ID: CWP-PWTM-0.1.0
- Status: PROPOSED — OWNER REVIEW — NOT EXECUTED — NOT ACTIVATED
- Fixture: CWP-SYN-EDA-001 (`tests/fixtures/synthetic/eda-smoke-v1.csv`)
- Scope: tests of this public repository's own source, contracts, schemas, parsing and deterministic EDA behavior

## 1. Lane eligibility

The public lane is limited to repository-owned development/testing using public source and explicitly public synthetic fixtures. It is not a generic user workload service and must not be used to avoid private quota by moving unrelated workloads into a public repository.

No GitHub Actions workflow or runner is created or activated by this document.

## 2. Test matrix

| ID | Test | Input | Expected result | Proposed lane | Status |
|---|---|---|---|---|---|
| PUB-001 | Fixture encoding and CSV parse | Canonical v1 CSV | UTF-8, exact header, 12 rows | Public | NOT RUN |
| PUB-002 | Schema/domain validation | Canonical v1 CSV | 5 columns; non-empty strings; finite numeric values | Public | NOT RUN |
| PUB-003 | Key uniqueness | Canonical v1 CSV | 12 unique (entity, period, metric) keys | Public | NOT RUN |
| PUB-004 | Deterministic profile | Canonical v1 CSV | 3 entities, 4 periods, 1 metric, 0 missing | Public | NOT RUN |
| PUB-005 | Summary arithmetic | Canonical v1 CSV | Per-entity expected values match fixture README | Public | NOT RUN |
| PUB-006 | Stable serialization | Same input twice | Deterministic artifacts byte-identical; runtime telemetry excluded | Public | NOT RUN |
| PUB-007 | Duplicate-key rejection | Derived negative fixture | Reject duplicate composite key | Public | NOT RUN |
| PUB-008 | Invalid numeric rejection | Derived negative fixture | Reject NaN, +Inf, -Inf and malformed number | Public | NOT RUN |
| PUB-009 | Missing/extra column rejection | Derived negative fixture | Reject schema drift | Public | NOT RUN |
| PUB-010 | Invalid UTF-8 rejection | Derived negative fixture | Fail closed | Public | NOT RUN |
| PUB-011 | Unknown domain rejection | Derived negative fixture | Reject unknown metric/entity/period where registry is strict | Public | NOT RUN |
| PUB-012 | Output path safety | Isolated test filesystem | Reject traversal, absolute artifact path and symlink escape | Public CI only if safe isolated runner; otherwise private | NOT RUN |
| PUB-013 | Resource ceiling behavior | Controlled test process | Verify configured limits; report unsupported controls honestly | Private/approved executor | NOT RUN |
| PUB-014 | Network isolation | Controlled test process | Demonstrate actual enforced network denial, not a task claim | Private/approved executor | NOT RUN |
| PUB-015 | Credential absence | Runner environment inspection | No secrets or broad tokens exposed to test process | Private governance review | NOT RUN |
| PUB-016 | Fork/PR threat model | Untrusted contribution simulation | No privileged token or secret available to untrusted code | Private governance review | NOT RUN |

## 3. Negative-fixture policy

Negative inputs are derived from the canonical public fixture only inside an isolated test process or ephemeral test storage. The canonical CSV must remain unchanged. No private data is used to create negative cases.

Examples: duplicate one row; replace a numeric value with NaN; remove a column; add an unexpected column; encode invalid UTF-8; inject an unknown metric; attempt a traversal artifact name. Each mutation is a test vector, not a new trusted fixture.

## 4. Public/private boundary

Public lane may cover source-level parsing, schema validation, deterministic arithmetic, serialization, and negative input handling using the canonical synthetic fixture.

Private lane is required for Control Plane authentication, signing/key handling, Grant/Lease lifecycle, replay prevention, trusted clock and receipt ledger, revocation, private policy decisions, private data, credential handling, result acceptance transactions, and production-like integration.

Resource and network isolation tests cannot be marked PASS merely because code declares limits. They require evidence from the actual executor environment and therefore remain blocked until an executor is selected and approved.

## 5. Activation gates

Before any CI workflow:
- review current GitHub Actions terms and plan/usage limits against the exact repository-project test workload;
- decide whether project CI is needed at all (static review/API checks may suffice);
- approve exact workflow permissions, trigger set, fork behavior, concurrency, timeout, artifact retention, and cost ceilings;
- ensure no secrets are exposed to untrusted PR code;
- obtain separate owner approval to create/enable the workflow.

Before any Worker runtime:
- separately identify and approve executor/provider;
- resolve task registration, classification and data eligibility;
- close Grant/Lease, trusted time, receipt, revocation and result-validation gates;
- approve exact task, fixture digest, audience, resources, network policy and expiry;
- obtain separate owner approval for runtime and dispatch.

## 6. Non-actions

No workflow, runner, runtime, dispatch, credential, secret, key, infrastructure, production resource, local file, test process, or generated test output was created or executed by this specification. All tests are NOT RUN.


## 7. Fixture-level reference harness — CAR36

Added a standard-library-only reference harness:
- `tests/fixture_contract.py`
- `tests/test_synthetic_fixture_contract.py`
- `tests/README.md`

The 19 test methods cover the canonical 12-row fixture, exact header/domain constraints, finite numeric values, composite-key uniqueness, documented summary arithmetic, deterministic reference serialization, invalid UTF-8/BOM/CRLF, duplicate keys, NaN/±Inf, malformed numbers, missing/extra columns, blank fields, and unknown entity/period/metric/unit values.

Important limitation: the repository still has no production parser, EDA engine, Worker entry point, or result serializer. These tests exercise only a test-support reference validator and the synthetic fixture; they do not establish production behavior. The JSON serialization check is a reference determinism check, not validation of a production artifact serializer.

All tests remain NOT RUN. The documented invocation is not authorization to execute. No workflow or Actions run was created or triggered.

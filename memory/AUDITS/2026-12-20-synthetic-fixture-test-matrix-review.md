# CAR35 — Public Synthetic Fixture and Test Matrix Review

- Audit ID: CWP-CAR35-2026-12-20-001
- Date: 2026-12-20
- Outcome: PASS WITH OPEN GATES
- Review type: static public-artifact consistency review
- Execution status: NOT EXECUTED

## Reviewed

- tests/fixtures/synthetic/eda-smoke-v1.csv (CWP-SYN-EDA-001)
- tests/fixtures/synthetic/README.md
- docs/testing/PUBLIC-WORKER-TEST-MATRIX-0.1.0.md (CWP-PWTM-0.1.0)

## Results

- Fixture is manually authored synthetic data, not real-world observations.
- Expected counts and per-entity summary values are explicitly documented.
- Negative vectors are to be derived from the fixture in isolated test memory/storage; canonical fixture must not be mutated.
- Public test scope is limited to repository-owned source, contracts and synthetic fixtures.
- Control Plane authorization, credentials, time/receipt/revocation, private data, and result-acceptance tests are excluded from the public lane.
- No workflow or runtime activation is authorized.

## Open gates

- Independent recalculation/provenance review.
- Implementation and execution of tests after separate approval.
- GitHub terms/plan review before any project-specific Actions workflow.
- Executor/provider selection and actual isolation evidence for resource/network tests.

No private data or digest is present. No workflow, runner, runtime, dispatch, credentials, infrastructure, local write, or test execution occurred. CAR35 is a document/fixture review only, not execution assurance.

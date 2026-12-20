# Public Worker Architecture Review — Stage 01

- Audit ID: CWP-CAR37-2026-12-20-001
- Date: 2026-12-20
- Scope: public Worker repository role, contracts, test harness maturity, GitHub-first public execution boundary
- Reviewed branch: `docs/public-worker-foundation`
- Reviewed HEAD: `4a91558ec1e171e10406a5a454634bc4fc5d0a7a`
- Status: **PASS WITH OPEN GATES — PUBLIC REPOSITORY STATIC REVIEW ONLY**
- Independence: author-led review, not independent third-party assurance
- Execution: no tests, workflow, runner, runtime, dispatch, credentials, or infrastructure were executed or activated

## 1. Executive conclusion

The repository is a public-safe contract and reference-test foundation. It is not currently an executable Worker or compute service. The repository's GitHub-first notice correctly distinguishes repository-specific project CI from a general-purpose compute service and explicitly leaves runtime/provider activation unapproved.

## 2. Findings

### CWP-CAR37-001 — CRITICAL: No production Worker implementation exists
The repository contains protocol contracts, schemas, documentation, a synthetic fixture, and a fixture-level reference test harness. It does not contain a production task parser, Grant verifier, Worker entry point, EDA engine, sandbox launcher, or result serializer. The 19 tests are reference tests for the fixture contract, not production Worker tests, and remain NOT RUN.

**Required:** Keep the repository status explicit. Define production components only after product/provider scope and trust boundaries are settled.

**Status:** OPEN.

### CWP-CAR37-002 — HIGH: Public repository CI is not a general-purpose Worker service
The GitHub-first notice correctly limits any future public Actions workflow to bounded checks of this repository's own source, contracts, schemas, synthetic fixtures, and packaging. It does not authorize arbitrary workload dispatch or establish compute capacity.

**Required:** Preserve this boundary in README and all future workflow proposals. Any separate executor must have its own provider, terms, isolation, identity, cost, and owner-approval review.

**Status:** OPEN.

### CWP-CAR37-003 — HIGH: Result contract is more mature than transfer implementation
The manifest contract describes IDs, grant digest, artifact inventory, hashes, sizes, and controller-side checks. It does not define an operational upload/download protocol or prove that any bytes have crossed a trusted ingress boundary.

**Required:** Keep transport and storage explicitly unimplemented. Coordinate with the private Control Plane design before implementing public egress or upload behavior.

**Status:** OPEN.

### CWP-CAR37-004 — HIGH: Worker identity and provenance remain claims
The contract correctly says worker/runtime identity and resource usage fields are not attestation. No executor identity root or independently verifiable runtime evidence is implemented.

**Required:** Do not promote self-reported provenance to trust evidence. Define an executor-specific assurance model before execution.

**Status:** OPEN.

### CWP-CAR37-005 — MEDIUM: Reference harness does not validate production behavior
The test support checks the manually authored synthetic fixture and reference arithmetic. It does not exercise a production parser/engine/serializer or runtime controls. Tests are NOT RUN.

**Required:** Keep the test name and documentation scoped to fixture/reference checks. Add production component tests only when those components exist and an approved test environment is available.

**Status:** OPEN.

### CWP-CAR37-006 — MEDIUM: Fixture summary semantics depend on input ordering
The reference summarizer uses the first and last values in input order for `first`, `last`, and `change`; the parser validates membership in the allowed period set but does not itself enforce chronological row order or sort by period. Reordering otherwise valid rows can therefore change the reported change value.

**Required:** Decide whether canonical fixture order is part of the contract or summaries must order by an explicit period key. Add reordered-row test cases before treating the calculation as a general EDA reference.

**Status:** OPEN — source-level finding, not runtime-tested.

## 3. Positive controls to preserve

- Task Envelope is descriptive and is not authorization.
- Grant/Attempt/Lease binding is separate.
- Public input must be intentionally cleared; public availability alone is not sufficient.
- Worker output and provenance remain untrusted.
- Controller independently recomputes artifact digests and sizes.
- Public Actions lane is limited to repository-specific project CI subject to current terms and usage limits.
- No private Control Plane data, credentials, or private pilot data are intentionally mirrored here.

## 4. Overall disposition

PASS WITH OPEN GATES applies only to static public-repository review. It does not establish a working Worker, successful tests, isolation, provenance, transport, or dispatch readiness. No workflows, runners, runtime, dispatch, credentials, infrastructure, main-branch changes, or merges were created or activated.

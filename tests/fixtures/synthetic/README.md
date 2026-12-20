# Synthetic EDA Smoke Fixture v1

- Fixture ID: CWP-SYN-EDA-001
- Status: PROPOSED — OWNER REVIEW — NOT APPROVED FOR EXECUTION OR DISPATCH
- Data classification: PUBLIC_SYNTHETIC
- Rows: 12
- Columns: 5
- Encoding: UTF-8
- Delimiter: comma
- Line endings: LF
- Header: entity,period,metric,value,unit
- Primary key candidate: (entity, period, metric)
- Intended use: repository-owned parser, schema, deterministic summary, and negative-test development
- Not intended as: real-world evidence, benchmark evidence, model training data, or production workload data

## Provenance and semantics

Every row and value in this file was manually authored as synthetic test data. Identifiers SYN-A, SYN-B, and SYN-C are synthetic labels. `synthetic_index` is an invented metric; `arbitrary_units` has no real-world unit. The periods are illustrative labels only. No World Bank, government, personal, customer, or third-party observations were copied or transformed into this fixture.

The fixture is intentionally tiny and deterministic. It is not representative of a population, market, country, organization, or physical process.

## Expected baseline facts

- Data rows: 12
- Entities: 3 (SYN-A, SYN-B, SYN-C)
- Periods: 4 (2025-Q1 through 2025-Q4)
- Metric codes: 1 (synthetic_index)
- Units: 1 (arbitrary_units)
- Missing cells: 0
- Duplicate (entity, period, metric) keys: 0
- Non-finite numeric values: 0
- Minimum value: 5
- Maximum value: 20

Per-entity summaries (population is the full four-row entity series):
| Entity | Count | Mean | Min | Max | First | Last | Change |
|---|---:|---:|---:|---:|---:|---:|---:|
| SYN-A | 4 | 13 | 10 | 16 | 10 | 16 | 6 |
| SYN-B | 4 | 17 | 14 | 20 | 20 | 14 | -6 |
| SYN-C | 4 | 5 | 5 | 5 | 5 | 5 | 0 |

## Safe-use rules

- Keep this fixture in the public repository.
- Do not append private or real-world rows to it.
- Do not silently change its values while retaining fixture ID v1; create a new version and update expected facts if it changes.
- Negative cases should be generated in isolated test memory/temp storage by future tests; do not mutate this canonical fixture in place.
- No network, credentials, private repository access, or external services are required to read it.
- Presence of this fixture does not authorize a workflow, runner, Worker runtime, dispatch, or general-purpose compute use.

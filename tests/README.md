# Public Worker tests

The current test code is a fixture-level reference harness only. The repository
does not yet contain a production CSV parser, EDA engine, Worker entry point,
or result serializer. These tests therefore validate the canonical synthetic
fixture against a small independent contract implementation; they do not prove
that a Worker implementation works.

## Scope

The current suite defines 19 test methods. They are source-only and all remain NOT RUN.

- Standard-library-only Python tests.
- Canonical input: `fixtures/synthetic/eda-smoke-v1.csv`.
- In-memory negative mutations; the canonical fixture is never rewritten.
- Exact header/domain checks, UTF-8/CSV handling, finite numbers, composite-key
  uniqueness, reference summary arithmetic, and deterministic reference JSON.
- No network, external package, credential, private dataset, or service access.

## Proposed invocation (NOT RUN)

From the repository root, in an owner-approved environment:

```sh
python -m unittest discover -s tests -p 'test_*.py' -v
```

This command is documentation only. No test process has been started in this
change. All cases remain NOT RUN until execution is separately authorized and
evidence is captured.

## Explicit non-coverage

This harness does not test production code, protocol Grant/Lease behavior,
cryptography, replay protection, filesystem isolation, resource enforcement,
network isolation, credential exposure, GitHub Actions security, or Worker
dispatch. It creates no workflow and grants no execution authority.

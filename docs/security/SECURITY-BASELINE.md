# Public Worker Security Baseline

Status: proposed baseline; requires review before runtime implementation.  
Date: 2026-12-19

1. Accept only supported protocol versions and allowlisted task types.
2. Reject unknown, malformed, oversized, expired, or unauthorized task envelopes.
3. Treat all task content, referenced files, dependencies, and output as untrusted.
4. Never request, store, print, or forward secrets or credentials.
5. Do not attempt to access private repositories, private services, or private storage.
6. Apply task-scoped CPU, memory, wall-clock, disk, and output-size ceilings.
7. Restrict filesystem access to an isolated task workspace.
8. Avoid persistent side effects; tasks must be deterministic and idempotent where practical.
9. Produce a result manifest with task and attempt identifiers and artifact digests.
10. Do not claim that self-reported provenance proves execution integrity.
11. Fail closed when authorization, schema, policy, or resource constraints cannot be verified.
12. Do not execute returned artifacts as part of result packaging.

These requirements are not yet implemented or tested. No production or untrusted multi-tenant execution should be inferred from this document.

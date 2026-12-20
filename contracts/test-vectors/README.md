# Draft Contract Test Vectors

Status: DRAFT / NOT FROZEN.

The adjacent `contract-test-vectors.json` contains synthetic fixtures and expected outcomes for future contract validators. The fixtures are not production credentials, signatures, or evidence of a trusted worker.

## Required interpretation

- `ACCEPT_STRUCTURALLY` means only that the object may satisfy the draft JSON structure.
- Grant signature placeholder text MUST fail any real cryptographic verification.
- Semantic checks require authoritative controller state (trusted time, worker audience, active lease, nonce-consumption state, policy decision, and grant bytes).
- Artifact checks require actual transferred bytes and safe extraction/inspection.
- Resource checks require independent enforcement evidence, not worker-reported values alone.
- Duplicate JSON keys, malformed UTF-8, ambiguous encodings, unknown critical signature headers, unsupported algorithms, and unknown signing keys must be covered by parser/crypto tests once the signature profile is approved.

These vectors do not constitute runtime tests, security assurance, or authorization to implement the worker.

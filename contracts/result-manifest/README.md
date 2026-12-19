# Public Result Manifest — Contract Requirements

Status: draft requirements; no stable wire schema.  
Date: 2026-12-19

A result manifest is expected to include:

- protocol version, task ID, attempt ID, and lease reference;
- worker identifier and declared runtime identity;
- execution status and bounded timestamps;
- artifact paths, media types, byte sizes, and cryptographic digests;
- bounded diagnostic references;
- declared resource usage;
- provenance metadata where available.

## Validation expectations

The receiving controller should independently validate task binding, authorization/lease validity, artifact paths, digest values, file sizes, media types, and output policy. A manifest is a worker-supplied claim and does not independently establish that execution was trustworthy.

## Unsafe output handling

Never execute output files during packaging or validation. Reject or quarantine path traversal, unexpected files, oversized artifacts, unsupported media types, and digest mismatches.

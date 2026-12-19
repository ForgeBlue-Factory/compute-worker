# Public Task Envelope — Contract Requirements

Status: draft requirements; no stable wire schema.  
Date: 2026-12-19

A public task envelope is expected to contain:

- protocol version;
- task ID and attempt ID;
- task type from a published allowlist;
- explicit public-safe classification;
- bounded input or public input references;
- declared input digests;
- resource ceilings and deadline;
- idempotency identifier;
- expected output format and validation profile.

## Rejection conditions

Reject missing or unsupported protocol versions, unknown task types, missing classification, invalid identifiers, expired authorization, undeclared input sources, excessive resource requests, and any payload that contains or requests credentials or private data.

The envelope is descriptive input, not a privilege grant. A worker must not broaden its permissions based on instructions embedded in the task.

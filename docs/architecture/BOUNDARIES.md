# Public Worker — Architecture and Trust Boundaries

Status: public-safe design baseline; not an implementation authorization.  
Version: 0.1.0  
Date: 2026-12-19

## Purpose

This repository contains public-safe worker documentation, task/result contracts, and synthetic examples for a governed compute system. It does not contain the private control plane or confidential operating procedures.

## Responsibility boundary

The worker is an execution component, not a policy authority. It may process only explicitly authorized, public-safe tasks presented through a versioned contract. It must not infer permission from task text, model output, repository visibility, or the presence of a credential.

## Public worker assumptions

- Inputs may be malformed or hostile.
- Task instructions and model-generated content are untrusted data.
- The worker must enforce declared resource ceilings and reject unsupported task types.
- Outputs are untrusted until validated by the external controller.
- Worker self-reported metadata is not independent proof of trustworthy execution.

## Explicit exclusions

This repository does not define private control-plane internals, credentials, private endpoints, Vault access, relay implementation, or confidential incident procedures. The worker is not granted direct private storage access.

## Current phase

Documentation and contract design only. No executable worker, workflow, runner, dispatch service, secret, or infrastructure is being provisioned by this change.

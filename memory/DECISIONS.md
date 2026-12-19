# Public Worker Decision Log

## W-001 — Public-safe content only

Status: ACCEPTED  
Date: 2026-12-19

This repository may contain only intentionally public-safe code, documentation, contracts, and synthetic examples. Private control-plane memory and confidential operational evidence remain outside this repository.

## W-002 — Worker is not an authorization authority

Status: ACCEPTED  
Date: 2026-12-19

The worker must not infer or grant permissions. It accepts only bounded, externally authorized tasks under a versioned contract.

## W-003 — Documentation-first phase

Status: ACCEPTED  
Date: 2026-12-19

This foundation phase does not authorize executable worker code, Actions workflows, runners, credentials, Vault/relay access, or infrastructure provisioning.

## W-004 — No direct private storage access

Status: PROPOSED  
Date: 2026-12-19

The worker must not receive direct credentials or read/list/delete permissions for private artifact storage. Any future transfer boundary requires separate design and approval.

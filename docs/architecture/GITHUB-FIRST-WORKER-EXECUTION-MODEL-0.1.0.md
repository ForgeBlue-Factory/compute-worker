# GitHub-First Worker Execution Model — Public Architecture Notice 0.1.0

- Document ID: CWP-GFWEM-0.1.0
- Date: 2026-12-20
- Status: PROPOSED — PUBLIC-SAFE DESIGN — NOT ACTIVATED

## 1. Purpose

The ForgeBlue Compute project is being designed to keep normal development and repository coordination in GitHub while minimizing unnecessary local-machine writes and avoiding unnecessary use of private-repository CI capacity.

This notice defines public-safe boundaries for future project development and testing. It does not publish private Control Plane policies, private dataset details, credentials, or execution authority.

## 2. Public repository and public compute are different things

A public repository is a source/documentation location; it is not itself an executor and does not provide compute capacity merely by existing.

GitHub currently documents standard GitHub-hosted runners in public repositories as free, while private/internal standard runners draw from included compute usage. Larger runners in public repositories are billable. GitHub also reserves the ability to restrict excessive public-runner usage. See:
- https://docs.github.com/en/billing/concepts/product-billing/github-actions
- https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features

These terms do not establish unlimited or general-purpose free compute. Actions usage must remain associated with eligible development/testing/deployment/publication of the repository project and within applicable terms and service limits. This repository must not be used to multiply allowances, evade quotas, or provide a prohibited standalone/commercial compute service.

## 3. Proposed execution lanes

### A. Repository project checks

A future, separately approved workflow may test this public repository's own public source, contracts, schemas, synthetic fixtures, and packaging. It must use bounded jobs and least privilege. Standard hosted runners are the default candidate; larger runners are not assumed free.

No workflow is active or authorized by this notice.

### B. Governed Worker execution

A future Worker executor must be explicitly identified and reviewed. This repository currently contains public-safe source, contracts, examples, and documentation; it does not by itself establish an operational executor, dispatch endpoint, isolation boundary, or available compute capacity.

Any future execution must require an independently authenticated task grant, attempt/lease binding, strict resource and network isolation, untrusted-result quarantine, Controller-side validation, provider-terms review, and explicit owner approval.

### C. Private Control Plane

Classification, approval, grant issuance, lease/replay state, private data, credentials, receipt evidence, result acceptance, and audit remain outside this public repository. A public Worker must not receive private Control Plane credentials, Vault/relay access, or broad private repository access.

## 4. Data boundary

Only intentionally public and cleared inputs may enter a public Worker lane. Public availability alone does not establish transfer rights, third-party processing rights, or task eligibility.

Synthetic fixtures are preferred for public project CI. Synthetic data must be clearly labelled and must not be represented as observed real-world evidence.

Personal, confidential, credential-bearing, restricted, or unclassified inputs are denied by default. No private pilot dataset, digest, manifest, or raw input is included in this repository.

## 5. Governance

Before activation, the project must review:
- current GitHub Actions terms and public-runner usage limits;
- task classification and exact input/output eligibility;
- provider/executor identity and isolation guarantees;
- fork/PR security, permissions, tokens, artifact retention, and supply-chain risk;
- resource ceilings, cost controls, and audit evidence;
- explicit owner authorization for workflow, runner, runtime, and dispatch.

No workflow, runner, runtime, dispatch, policy activation, credential, secret, key, Vault, relay, infrastructure, or production resource is created or authorized by this document.

## 6. Status

PROPOSED — NOT ACTIVATED. This notice is public-safe architecture documentation only. It does not register a task type, approve a dataset, amend effective policy, or authorize execution.

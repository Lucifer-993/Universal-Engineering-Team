---
name: github-deployment-readiness
description: Prepare any tool or application for safe GitHub publication and reproducible releases.
---

# GitHub Deployment Readiness

## Activation
Use when a project is ready to be committed, published, packaged or released on GitHub.

## Required inputs
- Project root
- Repository owner and name
- Visibility: public or private
- Release version, if a release is requested
- Existing Git remotes and branch rules
- Approval for repository creation, push and release

## Method
1. Inventory the project and remove temporary artifacts, build products, caches and local configuration.
2. Confirm README, license, `.gitignore`, security policy, contributing guide and changelog.
3. Check for credentials, private paths, personal data and generated secrets.
4. Confirm reproducible install, test and build commands.
5. Add or preserve CI validation appropriate to the project.
6. Prepare a release workflow only when a deterministic archive or package already exists.
7. Initialize or verify Git, default branch and remote.
8. Preview repository creation, commit, push and tag actions before execution.
9. Publish only after explicit approval. Never force-push or rewrite existing history.
10. Verify the public repository, branch, workflow result, release and downloadable asset.

## GitHub metadata
Set:
- concise repository description;
- topics relevant to the project;
- public/private visibility;
- security reporting;
- branch protection for `main`;
- issue and pull-request templates;
- license and source attribution.

## Quality criteria
- No known secrets or private user data.
- Fresh clone can install and run documented commands.
- Validation command succeeds.
- CI uses pinned action major versions and least-privilege permissions.
- Release asset does not contain `.git`, caches or credentials.
- README distinguishes implemented, tested and not-yet-tested capabilities.

## Safety
Repository creation, pushing, deleting, force-pushing, retagging and deploying are approval-gated. Public visibility must
be confirmed before repository creation. Never print or commit authentication tokens.

## Deliverables
- Readiness report
- Missing/recommended files
- Secret/private-data findings
- Deterministic validation result
- Commit and release plan
- Verified GitHub repository and release URL

---
description: Prepare a tool or application for GitHub publication and an immutable v1 release.
---

# GitHub Deployment Readiness

1. Inspect the project root and existing GitHub metadata.
2. Run `python tools/prepare_github_release.py --project <project-root> --repo owner/repository --tag v1.0.0`.
3. Return a readiness report covering README, license, `.gitignore`, security, CI, secrets, tests and release asset.
4. Generate only missing standard files that are safe to add.
5. Preview repository creation, commit, push and tag commands.
6. Stop for explicit approval before creating or publishing a public repository.
7. After approval, execute the publisher and verify the repository, branch, workflow and downloadable release.
8. Report exact URLs, commit hash, tag and any unresolved risk.

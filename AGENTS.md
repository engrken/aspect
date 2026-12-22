# Repository instructions for coding agents

Read this file and any applicable project-specific guidance before making changes. Read .github/copilot-instructions.md when present. Preserve the repository's architecture, security requirements, tests, deployment guardrails, and user data.

## GitHub Actions resource policy — mandatory

This repository belongs to the user's GitHub educational account. Treat the account's GitHub Actions allowance, included minutes, and concurrency as scarce resources. Minimize usage across all development work.

- Prefer focused local validation, static analysis, and existing results. Do not use GitHub Actions as an interactive development loop or run CI for every small commit.
- Batch related implementation work. Run only the essential final validation for a cohesive milestone or approved major release.
- Before pushing or opening a pull request, inspect workflow triggers and path filters to understand which runs will start. Avoid unnecessary push/PR triggers, throwaway branches, and temporary pull requests.
- Do not manually dispatch workflows, add frequent schedules, or initiate Actions runs merely to inspect, test, or demonstrate a feature.
- Avoid duplicate builds, redundant deploy jobs, oversized matrices, and unnecessary parallel jobs. Preserve sensible concurrency cancellation so superseded runs do not waste resources.
- Diagnose failed runs from logs first. When a retry is essential, rerun only the failed job(s) or the narrowest relevant workflow; do not rerun successful jobs or entire workflows without need.
- For documentation-only or policy-only commits, avoid triggering CI/deployment; use the [skip ci] commit-message convention where supported and appropriate.
- Preserve existing workflows and required checks. Do not disable Actions, weaken required checks, alter account billing/budget settings, or change workflow triggers solely to reduce usage unless the user explicitly authorizes that change.
- Follow this project's release policy. Group related changes and reserve Actions runs for essential consolidated validation and approved production releases; do not publish partial releases just to obtain feedback from CI.
- Never assume Actions usage is free or unlimited because a repository is public or the account has educational benefits.

The resource policy applies to every coding agent and contributor working in this repository.
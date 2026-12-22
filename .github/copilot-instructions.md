# aspect development instructions

aspect contains a Python FastAPI/OpenCV backend and static browser pages.

Preserve camera permission handling, capture alignment and browser fallback behavior. Use synthetic sheet fixtures rather than real student records. Check the API and static frontend together when changing capture payloads. Do not claim recognition accuracy or physical camera validation from static checks.

## Working practice

- Read existing code and applicable AGENTS.md files before editing. Keep changes focused and preserve unrelated work.
- Use the repository's existing dependencies and package manager. Do not invent test commands.
- Never print or commit credentials, environment files, personal student/customer data or production database exports.
- Prefer focused local checks. Batch changes to conserve CI and deployment quotas. Do not start cloud builds, deployments or migrations solely to validate documentation or development configuration.
- State what was actually verified and what remains untested. Successful compilation is not proof of live service or hardware correctness.
- GitHub Education entitlements belong to the eligible account/organization; repository configuration does not redeem benefits or supply public SaaS inference credits.

## Setup and validation

Review tests/test_scanner_alignment.py and tests/test_capture_browser.js before selecting runtime checks. Container provides Python 3.11 to suit the pinned NumPy/OpenCV requirements. Existing Vercel routing is not reproduced by a generic static server.

See GITHUB_EDUCATION.md for cloud development and activation steps.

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
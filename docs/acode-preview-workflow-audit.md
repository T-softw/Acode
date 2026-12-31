# T-softw/Acode Preview Workflow Audit Note

- Target workflow: `.github/workflows/on-demand-preview-releases-PR.yml`
- Observed status on `T-softw/Acode`: `0 workflow runs` ("This workflow has no runs yet").
- Direct raw YAML inspection returned `PERMISSION_DENIED`; exact `on:` types, `if:` conditions, and `permissions:` must be verified from a local checkout or authenticated `gh api` call.
- Upstream reference context: `Acode-Foundation/Acode` uses `pull_request_target` with preview release / builder / comment-update jobs, and GitHub's `pull_request_target` restrictions on public repositories (starting November 2, 2026) can affect fork execution.

## Pre-push checks
- Confirm `permissions:` are least-privilege per job.
- Confirm third-party actions are pinned to commit SHAs.
- Add `workflow_dispatch` with explicit inputs if manual fork testing is needed.

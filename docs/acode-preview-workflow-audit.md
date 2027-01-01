# Acode Preview Workflow Audit

Target: `.github/workflows/on-demand-preview-releases-PR.yml`

## Verified behavior

- The workflow listens for labeled and synchronized pull requests through `pull_request_target`.
- It skips documentation-only and `.github`-only changes, and requires a non-draft pull request in the `Acode-Foundation` organization with a preview label and no opt-out label.
- The previous reusable-workflow call passed inherited secrets and built the pull-request revision. That privileged build path has been removed.
- The workflow now only removes the manual trigger label and posts a comment explaining that preview builds are disabled. It does not check out or build pull-request code.
- The action that posts the comment is pinned to an immutable commit. Permissions are limited to pull-request and issue updates.

## Remaining work

- Restore preview builds only after they can build untrusted revisions without signing secrets or write-capable credentials.
- Keep third-party actions pinned to reviewed commit SHAs.
- Validate the event filters and permissions whenever the workflow changes.

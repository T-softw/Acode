# Acode Preview Workflow Audit

Target: `.github/workflows/on-demand-preview-releases-PR.yml`

## Verified behavior

- The workflow listens for opened, reopened, labeled, and synchronized pull requests through `pull_request`, avoiding `pull_request_target` for untrusted PR code.
- It skips documentation-only and `.github`-only changes, and requires a non-draft, same-repository pull request with a preview label and no opt-out label. Fork pull requests are skipped for write operations.
- The previous reusable-workflow call passed inherited secrets and built the pull-request revision. That privileged build path has been removed.
- The workflow now only removes the manual trigger label and posts a comment explaining that preview builds are disabled. It does not check out or build pull-request code.
- The action that posts the comment is pinned to an immutable commit. Permissions are limited to pull-request and issue updates.
- The Security Alignment Check tests its checker and validates changed workflows for an explicit permissions declaration, rejects `read-all` and `write-all`, and requires external actions to use immutable commit references.

## Remaining work

- Restore preview builds only after they can build untrusted revisions without signing secrets or write-capable credentials.
- Keep third-party actions pinned to reviewed commit SHAs.
- Validate the event filters and permissions whenever the workflow changes.

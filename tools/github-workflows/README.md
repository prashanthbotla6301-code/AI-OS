# GitHub Actions workflows (staged, not yet active)

These workflow definitions are staged here because the Arena agent token
used to prepare this branch does **not** have the GitHub `workflows`
permission: pushing files under `.github/workflows/` is rejected by
GitHub ("refusing to allow a GitHub App to create or update workflow …
without `workflows` permission"). The files are complete and ready;
a maintainer account with workflow permission needs to move them into
place once (takes seconds):

```sh
mkdir -p .github/workflows .github/actions/build-boot
git mv tools/github-workflows/ci.yml \
       tools/github-workflows/audit.yml \
       tools/github-workflows/image.yml \
       tools/github-workflows/release.yml \
       .github/workflows/
git mv tools/github-actions/build-boot/action.yml \
       .github/actions/build-boot/action.yml
git commit -m "ci: activate GitHub Actions workflows"
git push
```

No content edits are needed after the move: the workflows already refer
to the composite action as `./.github/actions/build-boot`, which is
where the `git mv` puts it.

## What each workflow does

| File | Trigger | Purpose |
| --- | --- | --- |
| `ci.yml` | PRs, pushes to `main`, manual | `scripts/check.sh` (fmt, clippy `-D warnings`, cargo check, license gate) + `scripts/test.sh` (build + full test suite) |
| `audit.yml` | Weekly, manual, dependency-manifest changes | RustSec `cargo audit` on `Cargo.lock` |
| `image.yml` | Pushes to `main`, tags, weekly, manual | Build pinned kernel + ISO, boot BIOS+UEFI in QEMU |
| `release.yml` | Version tags `v*` (publish), manual (build only) | Boot-tested ISO + SHA-256 sums + SBOM (`cargo metadata`/`cargo tree`) as a GitHub release; `0.x.y-…` tags are prereleases |

All third-party actions are pinned by full commit SHA with the version
in a trailing comment. Workflows run with minimal permissions
(`contents: read`, except `release.yml` which needs `contents: write`
to create the release, and only on tags). No secrets are used beyond
the automatic `GITHUB_TOKEN`.

Until these files are moved, **there is no CI on this branch** — the
maintainer should treat the first post-move `image.yml`/`ci.yml` runs
as the baseline verification (see `docs/audit-2026-12-18.md`).

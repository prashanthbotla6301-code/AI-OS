# Codex for Open Source — readiness assessment

Assessment date: 2026-12-18. This is an evidence-based self-assessment for a
**maintainer decision**. No application has been submitted; submission
requires explicit maintainer approval. Acceptance is never guaranteed.

## What the program offers (from OpenAI's public pages, fetched 2026-12-18)

- **Codex for OSS community program**
  (<https://developers.openai.com/community/codex-for-oss>): eligible
  maintainers receive **6 months of ChatGPT Pro with Codex**, and selected
  projects may receive **API credits via the Codex Open Source Fund**
  (OpenAI states over $1M distributed in the past year).
- **Codex Security** is included in some tiers, subject to eligibility
  checks.
- Supported tools include Codex, OpenCode, Cline, pi, and OpenClaw.
- Eligibility is case-by-case: core maintainers of widely used projects
  or people playing an important role in such projects; meeting the
  criteria is **required but not sufficient** — selection is discretionary.
- Application: <https://openai.com/form/codex-for-oss/>.

## Evidence in this repository (verified 2026-12-18)

| Criterion (as inferable from the program) | Evidence |
|---|---|
| Public, actively maintained open-source project | Public repo, MIT OR Apache-2.0; 2 substantive commits; a sustained development branch with foundation + Phase 2 work merged via PR-readiness. **Young project** — created 2026-08-22. |
| Real community / usage | 0 stars, 0 forks, 0 issues, 0 external contributors at audit time. **No evidence of external adoption yet.** |
| Security posture | `SECURITY.md` with disclosure policy; deny-by-default permissions; strict package validation; no network crates; credential-file gitignore patterns; pinned actions/toolchain; minimal-permission workflows; dependency license gate. |
| Code quality gates | `cargo fmt --check`, `cargo clippy -D warnings`, `cargo test` (73 tests), `cargo audit` (scheduled + on-push), license allowlist check. PR template + issue templates + CODEOWNERS. |
| Documentation honesty | README and `docs/audit-2026-12-18.md` distinguish implemented/mock/missing; no fabricated metrics. |
| Maintainer identity | Single maintainer (Prashanth Botla). Clear `CODEOWNERS`, `GOVERNANCE.md`, `CONTRIBUTING.md`. |

## Gaps before applying (honest list)

1. **Adoption signals are absent.** The program targets maintainers of
   widely used projects; at 0 stars/forks/contributors this application
   would currently be weak. Build real usage first: tagged releases,
   a bootable ISO people can try, issues/discussions from real users.
2. **First release not yet published.** Tag `v0.1.0`, publish the ISO +
   SHA-256, and link the release from the README. (Needs the staged CI
   workflows activated and one real QEMU smoke run.)
3. **CI must be green in public.** Workflows are staged in
   `tools/github-workflows/` pending maintainer activation; the
   application should link to a passing CI run, not a plan.
4. **Screenshots/video**: none exist. Capture real ones from a QEMU boot
   (the environment used for this work had no QEMU; the maintainer's
   machine or CI can produce them).
5. **Recent-activity cadence**: a few months of steady, atomic,
   reviewed changes reads better than one large import.

## Recommended sequence

1. Maintainer activates workflows (`tools/github-workflows/README.md`)
   and confirms a green CI run.
2. Maintainer runs the QEMU smoke test locally or via CI `image` workflow;
   fixes any boot issues; captures real screenshots/logs.
3. Cut `v0.1.0` (dev/alpha labelling), publish ISO + SHA-256 + notes.
4. Grow genuine adoption (README accuracy, responsive issues,
   `good first issue` labels).
5. **Then** submit at <https://openai.com/form/codex-for-oss/>, describing
   the project factually: young but actively developed, security-focused
   agent OS, concrete Codex use cases (sandbox implementation, model
   provider integration, test expansion).

No statement in this document promises acceptance, credits, or timelines.

# Governance

AgentOS is currently maintained by a single maintainer. This document
records how decisions are made today and how that may evolve as the
project grows. It is a description of current practice, not a legal
entity or foundation charter.

## Maintainer

- **Maintainer:** Prashanth Botla (`prashanthbotla6301-code` on GitHub),
  listed in `.github/CODEOWNERS` for all paths.

The maintainer has final say on:

- merging pull requests and cutting releases,
- the security posture and roadmap direction,
- licensing questions (changes to the MIT OR Apache-2.0 terms require
  explicit maintainer approval),
- Code of Conduct enforcement.

## Decision-making

- Day-to-day changes (bug fixes, documentation, tests) are decided by the
  maintainer reviewing the pull request, with discussion in the PR.
- Larger design changes — new IPC surface, package-format changes,
  security-boundary changes, roadmap changes — should start as a GitHub
  issue describing the proposal, pros/cons, and test plan before code is
  written. The maintainer may request changes or decline with reasons.
- Silence is not consent for security-sensitive changes: enabling
  execution of untrusted agent code, weakening deny-by-default
  permissions, or publishing a release binary requires an explicit,
  recorded decision.

## Becoming a maintainer

There is no formal process yet. Sustained, high-quality contributions
(code, tests, reviews, documentation, issue triage) over multiple
releases are the path: the maintainer may invite active contributors to
take on triage or merge rights, recorded here when that happens.

## Releases

Releases are tagged from `main` only after CI (including the QEMU boot
test) passes on the release candidate. Version tags use `vMAJOR.MINOR.PATCH`;
`0.x.y` tags are development releases and are marked as prereleases on
GitHub. Untested binaries must never be published as releases.

## Trademarks and name

"AgentOS" is the project name used by this repository. No trademark policy
exists yet; don't imply endorsement by the project for unrelated products.

## Amendments

Changes to this file require maintainer review and merge like any other
change, with the reasoning recorded in the pull request.

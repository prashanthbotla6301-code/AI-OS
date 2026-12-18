# Changelog

All notable changes to AgentOS are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html) once
version `1.0.0` is reached. Until then, versions are `0.x.y` development
releases and may change interfaces without notice.

Release tags are only created for tested builds. Untagged commits on `main`
are development snapshots, not releases.

## [Unreleased]

### Added

- Open-source project foundation: dual MIT/Apache-2.0 license files,
  `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `GOVERNANCE.md`,
  `SUPPORT.md`, issue/PR templates, `CODEOWNERS`, and Dependabot config.
- GitHub Actions CI definitions (formatting, Clippy, tests, license gate,
  scheduled cargo-audit, ISO/QEMU boot smoke, tag-triggered releases) staged
  under `tools/github-workflows/` pending maintainer activation; not yet
  running on GitHub.
- Permission grants now support optional expiry (`expires_at_ms`), enforced
  on every check; grant/revoke operations are audit-logged.
- Goal cancellation (`goals.cancel`, `goals.get`) and a `Cancelled` task
  state; goal status is now derived from task states (`Completed`/`Failed`).
- Agent suspend/resume (`agents.suspend`, `agents.resume`) and resource
  budget validation at agent start.
- Model router: fallback from a declared-but-unavailable preferred provider
  to a usable local provider, cost accounting from configured provider
  rates, and per-provider context-token limits.
- `agentos-ctl` operator commands for grants (`grant` with optional expiry,
  `revoke`), `goal-cancel`, and `agent-suspend`/`agent-resume`.
- Repository audit and Codex-for-Open-Source readiness reports under
  `docs/` (`docs/audit-2026-12-18.md`, `docs/codex-for-oss-readiness.md`).

### Changed

- Package installation is now staged and renamed into place atomically; a
  failed reinstall no longer destroys the previously installed version.
- `apm.verify` also re-validates the installed package tree, not only the
  manifest digest.
- IPC servers now bound frame reads to the 1 MiB protocol limit while
  reading (previously the limit was only checked after a full line was
  buffered), and the agent bus drops subscribers whose delivery fails.

### Security

- No security fixes are claimed for previously tagged releases (none
  exist). See `docs/audit-2026-12-18.md` for the full findings list,
  including known Phase 1 gaps that remain open by design.

## [0.1.0-dev] — 2026-08-26

Initial public development snapshot (single squashed commit,
`c5aed82` *"Build AgentOS Phase 1 bootable foundation"*). No version tag or
GitHub release was published for it.

### Added

- x86_64 Linux 6.12 LTS image: pinned kernel config fragment, GRUB ISO for
  legacy BIOS and UEFI, BusyBox initramfs, `agentos-core` as PID 1
  supervisor (boot exercised via the author's local harness; not
  re-verified in the 2026-12-18 audit).
- Native Rust system services over Unix-domain-socket JSON IPC:
  permission-manager (deny-by-default), agent-bus, agent-runtime (mock
  executor — no agent code runs), ai-orchestrator (deterministic mock
  planner), model-router (local echo provider only), and
  agent-package-manager (validate/install/verify `.agent` directories).
- Native framebuffer/evdev desktop shell (no X11/Wayland/browser).
- `.agent` package format v1 with Rust validator, JSON Schema companions,
  example packages, and an SDK scaffolding CLI (`agentos-sdk new`).
- Host test suite (`make test`) and in-guest QEMU acceptance harness
  (`make boot-test`, `agentos.autotest` kernel flag).

### Known limitations (unchanged in Unreleased unless noted above)

- No sandboxed execution of `process`/`wasm` agents; no real model backends
  (local/cloud) beyond the deterministic echo provider.
- Root auto-login consoles and unauthenticated permission grants (Phase 1
  bring-up choices; see `docs/security.md`).
- No package signing, persistent installer, or physical-hardware coverage
  claims.

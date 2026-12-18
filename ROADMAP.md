# AgentOS Roadmap

The canonical, detailed roadmap lives in
[`docs/roadmap.md`](docs/roadmap.md). This file is a summary and will be
kept in sync with it; if they ever disagree, `docs/roadmap.md` wins and
the discrepancy is a bug worth reporting.

## Current state: v0.1.0-dev (Phase 1 foundation)

- [x] UEFI/BIOS GRUB ISO build path on a pinned Linux 6.12 LTS kernel
- [x] `agentos-core` PID 1 supervisor; services over Unix-socket JSON IPC
- [x] Native Rust framebuffer desktop shell
- [x] Deny-by-default permission authority; package validation/install
- [x] Deterministic mock planner; agent bus; model-router registry
- [x] Unit/integration tests + in-guest QEMU acceptance harness
- [x] GitHub Actions CI (fmt/clippy/tests/licenses/audit/image/boot)

Not yet: real sandboxed agent execution, real model backends, package
signing, authenticated consent, persistent installer. **Agent package code
does not run in v0.1.0-dev.**

## Phase 2 — trusted execution boundary

Authenticated operator identity and consent path; signed packages;
sandboxed `process`/`wasm` execution (seccomp/Landlock/capability drop,
resource budgets); permission brokers for filesystem/network; persistent
storage/installer; replace root auto-login consoles.

## Phase 3 — model and agent ecosystem

Local and optional cloud model backends behind the model router (cost
controls, credential isolation); agent capability dispatch; durable bus
audit; memory service; scheduled/background goals.

## Phase 4 — distribution

Signed package index/store, reproducible `.agent` archives, graphical
consent, accessibility/localization, production hardening and
independent security review.

See [`docs/roadmap.md`](docs/roadmap.md) for the full phase definitions
and [`CHANGELOG.md`](CHANGELOG.md) for what has actually shipped.

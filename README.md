# AgentOS

**An experimental, AI-native operating system built on Linux — currently a
developer preview (`0.1.0-dev`), not a finished product.**

AgentOS boots a pinned Linux 6.12 kernel and a GRUB bootloader (BIOS and
UEFI) into a minimal initramfs, where a Rust PID 1 (`agentos-core`)
supervises six services and a native framebuffer shell. The design centres
on *agents* — installable, permission-scoped programs — but with a
deliberate Phase 1/2 posture: **deny-by-default permissions, and no agent
code executes at all yet.** The `mock` engine only simulates lifecycle;
`process`/`wasm` engines are refused until real sandboxing exists.

> Status (2026-12-18): the full service stack builds, passes 73 unit/SDK/
> integration tests, and is clippy/fmt clean. Boot and ISO behaviour are
> exercised by local scripts (`scripts/boot-test.sh`, QEMU smoke) but have
> not yet been verified in CI — the GitHub Actions workflows are staged in
> `tools/github-workflows/` pending maintainer activation. There are no
> screenshots yet; none are faked here.

## Architecture

```
BIOS/UEFI → GRUB → Linux 6.12 (pinned, config-checked) → initramfs
  → BusyBox /init → agentos-core (PID 1, supervisor)
      ├─ permission-manager   deny-by-default grants, optional expiry, audit log
      ├─ agent-runtime        lifecycle: install scan → start/suspend/resume/stop
      ├─ ai-orchestrator      goals → plans → tasks (validated DAG, cancellation)
      ├─ agent-bus            agent messaging (fail-closed identity rules)
      ├─ model-router         local-first provider routing, cost accounting
      └─ agent-package-manager  strict package validation + atomic installs
  → native fb/evdev shell (no browser, no X/Wayland)
```

Services talk newline-delimited JSON over Unix sockets
(`/run/agentos/*.sock`, mode `0660`). See `docs/architecture.md` for the
protocol and per-service RPC reference.

### How this differs

- **Permissions before capability**: an agent can only do what a grant
  explicitly allows; absent grant = deny, `ask` = blocked (no consent UI
  yet). Grants now support expiry and are audit-logged.
- **Packages are data, not code (for now)**: the package manager validates
  manifests and trees strictly (no symlinks, size/count caps, known
  permissions/engines only), installs atomically, and never executes
  package contents.
- **No network stack of trust**: the current dependency tree (26 crates)
  contains no HTTP/TLS client. Real model providers are roadmap work.
- **Native shell**: framebuffer + evdev, drawn in Rust — not a webview.

## Implemented today

- PID 1 supervisor with restart backoff; service control via IPC and
  `agentos-ctl`.
- Deny-by-default permissions (11 permissions), expiring grants, audit log.
- Agent lifecycle incl. suspend/resume (resume re-checks permissions),
  resource-budget validation at start.
- Orchestrator: goal → plan → task decomposition with graph validation,
  derived goal status, goal cancellation, journal recovery that drops
  graph-invalid plans.
- Model router: capability filtering, local-first ranking, fallback to a
  usable provider (honest refusal otherwise), context-token limits, cost
  accounting from configured per-1M-token rates.
- Package manager: strict validation, SHA-256 registry, atomic staged
  installs, verify = manifest digest **plus** full-tree re-validation.
- Bounded IPC frame reads (1 MiB cap enforced while reading).
- Developer SDK (`sdk/agentos-sdk`): build/validate `.agent` packages with
  the same validator the OS uses.
- Tests: unit + schema + a real-socket integration test that boots all six
  services; an in-guest `agentos-core autotest` (run inside the booted OS).

### Explicitly mock / not yet real

- Agent execution (mock engine simulates state only), real LLM/cloud
  providers (`echo-mock` fabricates tokens; rates unset → cost 0),
  sandbox enforcement (budgets validated, not yet cgroups/seccomp),
  consent UI, package signing, durable state across reboot, store/network
  installs. Untrusted execution stays disabled until isolation is
  implemented and tested.

## Requirements

| Need | Notes |
|---|---|
| Rust 1.88.0 | pinned by `rust-toolchain.toml` (rustfmt + clippy) |
| For the ISO | kernel build toolchain, `xorriso`, GRUB, `mtools`, QEMU — see `scripts/setup-deps.sh` |
| Disk/RAM to build | a Linux 6.12 kernel build needs several GB; the dev loop (`make test`) needs neither kernel nor QEMU |

## Build & test (developer loop — no kernel/QEMU needed)

```sh
make check   # rustfmt --check, cargo check, clippy -D warnings, license gate
make test    # build all binaries, run unit/schema/integration tests
make license # dependency license allowlist only
```

## Build the OS image & boot it

```sh
scripts/build-kernel.sh      # pinned Linux 6.12, sha256-verified, fail-closed config check
scripts/build-components.sh  # Rust services + shell
scripts/build-initramfs.sh
scripts/build-iso.sh         # BIOS + UEFI bootable ISO
scripts/qemu.sh              # boot the ISO in QEMU
scripts/boot-test.sh         # automated boot smoke harness (needs QEMU)
```

Inside the booted system: `agentos-ctl help` lists the control commands
(status, agents, suspend/resume, goals, cancel, grants…), and
`agentos-core autotest` runs the in-guest acceptance checks.

## SDK example

```rust
use agentos_sdk::AgentBuilder;
use std::path::Path;

let agent = AgentBuilder::new("com.example.hello", "Hello", "0.1.0")?
    .developer("Example", None)
    .capability("greeting")
    .request_permission("filesystem.read", "read the user's notes")?
    .build_dir(Path::new("hello.agent"))?; // validated before anything is written
```

`AgentBuilder::new` validates the manifest immediately, and `build_dir`
re-validates before writing — a package the OS would reject cannot be
produced silently. See `packages/examples/` for runnable sample packages.

## Security model (summary)

Deny-by-default permissions; group-scoped sockets (`0660`); strict package
validation; SHA-256 integrity registry; no network egress code paths in
the current tree; secrets are rejected by CI scanning conventions (see
`.gitignore`). Known limitations: services run as root in the dev image,
socket access is group-based (no per-peer credentials yet), and there is
no sandbox enforcement for future `process`/`wasm` engines. Full details
and the disclosure policy: `SECURITY.md` and `docs/security.md`.

## Roadmap

Phase 2 (in progress): orchestration completeness, suspend/resume,
expiring grants, model fallback/costing, atomic installs — done; next are
CI activation, first verified boot/ISO, and a tagged `v0.1.0` dev release.
Later: sandboxing (cgroups/seccomp/Landlock), real model providers with
credential handling, package signing, consent UI, durable state.
See `ROADMAP.md`.

## Contributing

`CONTRIBUTING.md` covers the workflow (topic branches, atomic commits,
`make check` + `make test` before PRs). Report vulnerabilities via
`SECURITY.md` — please don't open public issues for security problems.

## License

Dual-licensed under MIT OR Apache-2.0 (`LICENSE-MIT`, `LICENSE-APACHE`),
same as the Rust ecosystem convention. Third-party notices:
`THIRD-PARTY-NOTICES.md`.

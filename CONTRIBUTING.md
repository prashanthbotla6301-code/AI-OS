# Contributing to AgentOS

Thank you for considering a contribution. AgentOS is an early-stage,
AI-native operating system built on a pinned Linux kernel with native Rust
system services. Contributions that keep the system honest, bootable, and
secure are especially welcome.

## Ground rules

- **Never claim a feature works without running it.** If you cannot run the
  relevant test, say so in the pull request and let CI show the result.
- **Untrusted agent execution stays disabled.** Do not enable `process` or
  `wasm` package execution, network egress for agents, or weaker permission
  defaults. See [`docs/security.md`](docs/security.md).
- **No secrets in the repository.** No API keys, tokens, private keys, or
  personal data in code, config, comments, or test fixtures.
- Preserve the existing architecture: independent Rust processes over Unix
  domain sockets, deny-by-default permissions, and the mock execution
  boundary until a tested sandbox exists.

## Development setup

Supported host: x86_64 Debian/Ubuntu.

```sh
make setup      # installs Rust (via rustup), QEMU, GRUB, xorriso, OVMF, ...
make dev-env    # validates the local toolchain and JSON inputs
```

The repository pins Rust **1.88.0** via `rust-toolchain.toml`. Always build
with `--locked` so `Cargo.lock` stays the source of truth.

## Checks you should run

```sh
make check      # shell syntax, JSON parse, rustfmt --check, cargo check, clippy
make test       # unit + schema + dev-service integration tests (real sockets)
make boot-test  # optional but valuable: builds the ISO and boots BIOS + UEFI in QEMU
```

`make test` builds the workspace binaries first, then runs the full suite.
`make boot-test` requires QEMU and OVMF and writes serial logs under
`build/test/`. CI runs the same checks; a red CI is a failed contribution
until it is fixed or the failure is understood and documented.

Formatting: run `cargo fmt --all` before committing. Lint: `cargo clippy
--workspace --all-targets --locked`.

## Making a change

1. Open an issue first for anything larger than a typo fix, so the design
   can be discussed before code is written.
2. Work on a topic branch (not directly on `main`).
3. Keep commits atomic and meaningful: one logical change per commit, with
   a subject like `feat(runtime): add agents.suspend RPC`. Explain *why* in
   the body when it is not obvious.
4. Update the affected docs in the same change (`docs/architecture.md`
   service API table, `docs/security.md` if the security posture changes,
   `CHANGELOG.md` under *Unreleased*).
5. Add tests at the narrowest level that proves the behavior — unit tests
   for state machines, integration coverage in `tests/src/integration.rs`
   for cross-service behavior.
6. Open a pull request using the PR template: what changed, why, how you
   verified it (commands + output), and known limitations.

## Adding a system service

Follow [`docs/development.md`](docs/development.md#adding-a-service): a
dedicated Cargo package, JSON methods over the shared IPC crate, an explicit
entry in `rootfs/etc/agentos/agentos.json`, inclusion in the explicit binary
lists in `scripts/build-components.sh` / `scripts/build-initramfs.sh`,
unit tests, and a docs update. New daemons must not open ad-hoc TCP
listeners or bypass the permission authority.

## Adding package-format fields

Update all three surfaces together: the Rust types/validator in
`sdk/agentos-schema`, the JSON companion schemas in `packages/schema`, and
examples/tests/docs. Unknown permissions must remain hard errors.

## Licensing

By contributing, you agree that your contribution is licensed under the
**MIT OR Apache-2.0** terms of this repository (see `LICENSE-MIT` and
`LICENSE-APACHE`). Do not add code under a different license without
discussing it in the issue first; third-party components must be listed in
`THIRD-PARTY-NOTICES.md`.

## Code of conduct

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
Be constructive, assume good intent, and keep discussion technical.

## Getting help

See [SUPPORT.md](SUPPORT.md). For security vulnerabilities, follow
[SECURITY.md](SECURITY.md) — do not open a public issue with exploit details.

# Support

AgentOS is an experimental, pre-1.0 project maintained on a best-effort
basis by a single maintainer. There is no commercial support, SLA, or
support forum staff. The channels below are the supported ones.

## Where to ask questions / report bugs

- **Bug reports:** use the *Bug report* issue template. Include the exact
  commit (`git rev-parse HEAD`), your host OS, the command you ran
  (`make iso`, `make qemu`, `make boot-test`, `make test`), and relevant
  output (CI log link, `build/test/serial-*.log`, or service logs).
  For a guest boot problem, the serial log is the first thing to attach.
- **Feature requests / design proposals:** use the *Feature request*
  template. For anything touching the security boundary (execution,
  permissions, signing), describe the threat model you have in mind.
- **Build problems:** first re-run on a clean checkout:
  `make clean && make setup && make check && make test`. If it still
  fails, include the full output of the failing command.

GitHub Discussions are not currently enabled for this repository; please
use issues.

## Security vulnerabilities

Do **not** file a public issue. Follow [SECURITY.md](SECURITY.md).

## Documentation

- [README.md](README.md) — overview, build/boot quickstart.
- [docs/build.md](docs/build.md) — host prerequisites and build pipeline.
- [docs/boot.md](docs/boot.md) — QEMU, BIOS/UEFI boot, serial consoles.
- [docs/architecture.md](docs/architecture.md) — components and IPC APIs.
- [docs/security.md](docs/security.md) — security model and known gaps.
- [docs/agent-format.md](docs/agent-format.md) — `.agent` package format.
- [docs/development.md](docs/development.md) — contributor workflow.
- [docs/roadmap.md](docs/roadmap.md) — phase plan and honest status.

## Response times

Best-effort. A single maintainer triages in available time; security
reports are prioritized per `SECURITY.md`. Expect days to weeks, not
hours. Well-scoped pull requests (see `CONTRIBUTING.md`) usually get the
fastest path to resolution.

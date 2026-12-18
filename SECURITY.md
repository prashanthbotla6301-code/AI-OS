# Security policy

## Reporting a vulnerability

Please report suspected vulnerabilities **privately** — do not open a
public issue with exploit details.

Preferred channel: GitHub private vulnerability reporting. In the
[repository](https://github.com/prashanthbotla6301-code/AI-OS), go to the
**Security** tab → **Report a vulnerability**. If that is unavailable, open
a minimal public issue that says only that you have a security report to
make (no technical details) and the maintainer will arrange a private
channel.

Please include, if you can:

- a description of the issue and its impact,
- affected component(s) and version/commit,
- reproduction steps or a proof of concept,
- whether this is already disclosed anywhere else.

## Supported versions

AgentOS is pre-1.0 and experimental. Only the latest development builds on
`main` receive fixes; there is no stable release train yet.

| Version | Supported |
| ------- | --------- |
| 0.1.0-dev (`main`) | Yes |
| anything older | No |

## Response expectations

AgentOS is maintained by a single maintainer on a best-effort basis.
Acknowledgement and triage timelines are not guaranteed; security reports
are prioritized over feature work when they are received. Fixes are
released as commits on `main` and, once release automation is in regular
use, as tagged development releases with checksums.

## Scope notes (read before running AgentOS)

AgentOS `0.1.0-dev` is a **development** system, not a hardened
production OS:

- Agent package code is **not executed** (`process`/`wasm` engines refuse
  to start). The runtime's only executor simulates lifecycle transitions.
- The serial/first console auto-logins as root for QEMU bring-up.
  Permission grants are currently accepted from any process that can reach
  the service sockets (a coarse group boundary), not from an authenticated
  consent flow.
- There is no package signing, no secure installer, and no measured boot.

Treat every bootable image as experimental. Do not expose AgentOS services
to a network, run third-party agent packages on it, or store real user data
in it until the Phase 2 trusted-execution boundary (sandboxed execution,
authenticated consent, signed packages) is implemented and tested. The full
model and known gaps are documented in [`docs/security.md`](docs/security.md).

## Out of scope

- Vulnerabilities in the pinned upstream Linux kernel, BusyBox, or GRUB
  should be reported to those projects; please still mention them here if
  they affect the AgentOS image and a mitigation (config/kernel bump) is
  needed.
- Denial of service by a local root/CAP_SYS_ADMIN attacker is out of scope
  for Phase 1.

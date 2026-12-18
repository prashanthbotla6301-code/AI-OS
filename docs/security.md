# AgentOS security model

Security is an architectural boundary, not a claim that Phase 1 is production
hardened.

## Phase 1 invariants

- Agent packages are parsed/copy-validated data. The package manager never
  executes package contents.
- The runtime executes no arbitrary agent code. Its only executor is an honest
  mock executor that changes lifecycle records and emits an event.
- The permission set is explicit and deny-by-default. An absent grant is a
  denial; `ask` is also blocked because the Phase 1 consent UI does not exist.
  Grants may carry an optional expiry (`expires_at_ms`); an expired grant
  never satisfies a check and is reported distinctly from "never granted".
  Grant and revoke operations are audit-logged to the permission-manager log.
- Network, microphone, camera, GPU, process execution, settings, agent invoke,
  and memory permissions are not enabled by the shipped policy.
- The runtime and most system services run as the unprivileged `agent` user in
  the image. Core/APM/permission authority need root for Phase 1 filesystem or
  initialization work.
- Service sockets are group-scoped (`0660`, gid 1000 in the image). The IPC
  library refuses to replace a non-socket path and limits the protocol to
  newline-delimited JSON frames; servers bound frame reads to the 1 MiB cap
  while reading, not only after a full line has been buffered.
- Package traversal rejects symlinks, special files, invalid metadata, and
  packages over the Phase 1 file/byte limits.
- Kernel modules and unrelated driver families are disabled in the pinned
  build configuration; seccomp, Landlock, Yama, and lockdown support are built
  as future sandbox groundwork.

## Permission flow

```text
agent/runtime request
        -> permission-manager.permissions.check
        -> explicit grant + access/resource scope?
        -> allow or deny
```

A write grant satisfies the corresponding read permission for filesystem and
memory. A resource grant is an absolute path prefix without `..`; the current
runtime does not yet perform file operations, so this is an API contract for
the future sandbox.

The agent bus applies the same policy to agent-originated direct sends using
`agent.invoke`. System-originated service messages are infrastructure events,
not arbitrary third-party agent execution.

## Known Phase 1 gaps

The following are intentionally not hidden:

- the framebuffer shell and debug serial console auto-login as root/are brought
  up with broad device modes for QEMU bring-up;
- local Phase 1 grant methods are not yet backed by a user-authenticated consent
  UI or a separate privileged admin channel;
- Unix-socket group membership is a coarse boundary, not peer credential
  authentication;
- the initramfs is RAM-resident and has no secure disk installer, measured boot,
  signing key store, or signed package index;
- `process`/`wasm` agents, network egress, resource cgroups, seccomp profiles,
  Landlock rules, and capability dropping for untrusted agents are not yet
  implemented (resource budgets are validated at start time but not yet
  enforced with cgroups);
- service config is trusted image input; a production update mechanism needs
  signed, atomic configuration updates.

These gaps are why `0.1.0-dev` must not be used as a third-party-agent
execution platform. Phase 2 starts by adding authenticated operator actions,
real sandboxed execution, package signatures, and resource enforcement before
an agent can move beyond mock state.

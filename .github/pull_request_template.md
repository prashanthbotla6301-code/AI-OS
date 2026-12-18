<!--
Thanks for contributing to AgentOS. Please fill in every section.
A PR that claims a feature works must show how it was verified.
-->

## Summary

<!-- What does this change do, and why? Link the issue it addresses (Closes #...) if there is one. -->

## Type of change

- [ ] Bug fix
- [ ] New feature
- [ ] Documentation
- [ ] Build/CI/tooling
- [ ] Refactor (no behavior change)

## Verification

<!-- List the exact commands you ran and their outcomes. If you could not
run something (e.g. QEMU boot-test), say so explicitly — CI will run it. -->

- [ ] `make check` (fmt, clippy, cargo check) passes
- [ ] `make test` (unit/schema/integration) passes
- [ ] `make boot-test` passes, or is N/A / could not run because: ___
- [ ] Docs updated (`docs/architecture.md`, `docs/security.md`, `CHANGELOG.md`) or N/A

<!-- Paste relevant output or link the CI run. -->

## Security impact

<!-- Does this touch permissions, IPC, package handling, kernel config, or
execution? If it weakens any boundary, explain why that is safe.
If it enables agent code execution, stop: that needs a design issue first. -->

## Known limitations

<!-- What does this NOT do? Any follow-up work you are aware of? -->

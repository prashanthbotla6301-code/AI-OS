# Third-party notices

AgentOS is built from open-source components. This file lists what ships
in (or alongside) the AgentOS image. It is not a substitute for the
individual upstream license texts, which prevail.

## Linux kernel

The boot image contains the Linux kernel (pinned 6.12.x LTS line, see
`scripts/build-kernel.sh`), distributed under **GPL-2.0-only** (with the
kernel's syscall exception). Source: <https://www.kernel.org/> /
<https://github.com/gregkh/linux>. The AgentOS-specific kernel
configuration fragment is `kernel/config-x86_64`. The corresponding
kernel source for a given build is the pinned git tag recorded by the
build (`build/kernel/source.commit`).

The AgentOS userspace in this repository is original work licensed under
MIT OR Apache-2.0 (see `LICENSE-MIT` / `LICENSE-APACHE`); it is not
derived from kernel code.

## BusyBox

The initramfs includes a BusyBox binary (**GPL-2.0-only**) providing
`sh` and core utilities. Source: <https://busybox.net/>. It is used as a
standalone executable; AgentOS programs do not link against BusyBox
library code.

## GRUB

The ISO uses GRUB modules under **GPL-3.0+** (BIOS and EFI boot images
produced by `grub-mkrescue` from the host's `grub-pc-bin` /
`grub-efi-amd64-bin` packages).

## DejaVu fonts

`rootfs/usr/share/agentos/fonts/` contains DejaVu Sans / Sans Mono
fonts. Their license text ships in the repository at
`rootfs/usr/share/agentos/fonts/LICENSE-dejavu.txt` and is included in
the image. Upstream: <https://dejavu-fonts.github.io/>.

## Rust crates

All Rust dependencies are declared in `Cargo.toml` and pinned in
`Cargo.lock`. At the time of writing they are limited to a small set of
widely-used permissive crates (serde/serde_json, semver, sha2 and its
digest stack, libc, ab_glyph/ttf-parser for font rendering, and their
transitive dependencies — 26 external crates at the time of writing, all dual MIT/Apache-2.0,
MIT, Unlicense, Zlib, or Unicode-DFS-2016 family licenses). The exact
versions are in `Cargo.lock`; each crate's full license text ships with
the crate source in the Cargo registry cache.

CI enforces this policy mechanically: `scripts/license_check.py`
(re-run in the `license` GitHub Actions job) fails the build if any
crate in `Cargo.lock` declares a license outside the allowlist
(MIT, Apache-2.0, BSD-2/3-Clause, ISC, Zlib, Unlicense, Unicode-DFS-2016,
Unicode-3.0, CC0-1.0) or declares no machine-readable license.

Adding a dependency with a copyleft or otherwise non-permissive license
requires a maintainer discussion first (see `CONTRIBUTING.md`).

## Host build tools (not shipped in the image's AgentOS userspace)

The build uses gcc/binutils, xorriso, mtools, cpio/gzip, and Rust
(rustc/cargo) from the host. These run on the build host; only the
components listed above (plus their runtime-shared libraries as reported
by `ldd`, see `scripts/build-initramfs.sh`) are copied into the image.

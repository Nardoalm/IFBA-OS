---
name: ifba-os-development
description: Build, debug, package, or validate IFBA OS system images and desktop features. Use for Ubuntu/Plasma integration, boot, networking, services, releases, architecture support, or learning how this OS is assembled.
---

# IFBA OS development

This skill explains this repository's system construction workflow. `AGENTS.md` remains authoritative for Git, artifact preservation, release, privacy, and project safety rules.

## Learn the system before changing it

1. Read `AGENTS.md`, then inspect `git status --short --branch`, `git branch -vv`, `git remote -v`, and recent commits. Preserve user changes.
2. Read `README.md`, `docs/ARCHITECTURE.md`, `docs/BUILDING.md`, `docs/DEVELOPMENT-LOOP.md`, `docs/PROJECT-ROADMAP.md`, and the relevant audit/VM notes.
3. Confirm the active architecture from source. The current line is Ubuntu 26.04 + KDE Plasma for ARM64 and AMD64; XFCE is legacy. Do not trust stale documents without checking dates and source.
4. Trace a feature end-to-end: package selection, root filesystem configuration, copied files, services/autostart, user defaults, tests, and guest validation. A source file not copied into the image is not a shipped feature.

## Build and system engineering

- Prefer maintained Ubuntu/KDE implementations and packages. Keep architecture-dependent kernels, package sources, bootloaders, and metadata separate from shared desktop sources.
- Keep builds reproducible and release metadata honest. Do not modify historical ISO bytes or manifests. Build both architectures from the same committed source for a paired release; do not promote one-sided or unverified artifacts.
- Use project scripts and their documented preconditions. The release builder expects clean committed source and at least 30 GiB free; check available space before starting. Never delete caches or VM media to make room without explicit authorization.
- Diagnose boot, networking, service, package, or performance failures from logs and controlled reproduction. Do not guess at a fix from a symptom alone.
- For performance work, separate ISO build cost from guest runtime. Record comparable hardware/VM configuration and before/after measurements; do not call the system faster without comparable data.
- Preserve account isolation, secure credential storage, updates, accessibility, and recovery paths. Never embed secrets or private academic integrations.

## Validation ladder

Report each level separately:

1. Static/source checks and syntax.
2. Automated regression tests.
3. Package/rootfs/ISO structural integrity and checksums.
4. Booted guest, with architecture and ISO/build identity.
5. Interactive feature behavior, scaling, restart/persistence, and failures.
6. Authenticated external-service behavior, only with a user-configured credential and consent.

Passing a lower level does not establish a higher one. Update `docs/VM-TESTING.md`, `docs/ISO-RELEASES.md`, and audit/roadmap documents with dated evidence when relevant. Never claim an unobserved boot, screenshot, runtime, or external request.

## Completion

Add relevant regression tests for system, boot, network, AI, or release changes; run only appropriate checks and report their exact outcome. Inspect staged paths, generated files, secrets, and large artifacts. Follow identity, commit, fetch, push, and SHA-verification steps in `AGENTS.md` for authorized project work.

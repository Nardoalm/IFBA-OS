---
name: ifba-os-design
description: Audit, design, or refine the IFBA OS desktop, Plasma shell, visual system, native apps, and accessibility. Use for desktop appearance or user experience changes in this repository.
---

# IFBA OS design

Design for the actual product: a community-built Ubuntu 26.04 and KDE Plasma distribution for learning. The live desktop is Plasma; XFCE is historical code on `legacy/xfce4`. Read the current source before relying on older audit statements.

## Start with evidence

1. Read the repository `AGENTS.md` and inspect the current branch, worktree, recent history, and relevant source.
2. Read `docs/DESIGN-SYSTEM.md`, `docs/design/VISUAL_TARGET.md`, `docs/UPSTREAM-COMPONENTS-AUDIT.md`, and `docs/VM-TESTING.md`. Read `docs/FINAL-AUDIT.md` for historical context, checking dates and corrections.
3. Identify what is actually installed and selected in `scripts/build-iso-container.sh`, Plasma defaults/layout, generated tokens, and app styles. Distinguish source/configuration from rendered guest evidence.
4. For an audit, state findings with severity, file/line or reproducible observation, impact, likely cause, proposed fix, and acceptance check. Mark unobserved behavior as unverified.

## Design and implementation

- Use native Plasma/KDE and Qt/Kirigami components where they fit. Before adding or replacing a component, inspect its maintained upstream source, license, Plasma compatibility, dependencies, multi-architecture support, and maintenance cost. Preserve attribution and pin third-party source revisions.
- Keep one coherent IFBA visual language across Plasma, Qt, GTK, and the assistant. `packaging/design-system/tokens.json` is canonical; regenerate derived files with `python3 tools/generate_design_system.py` rather than editing generated outputs by hand.
- Preserve native desktop behavior, keyboard access, focus visibility, screen-reader semantics, scaling, contrast, and reduced-motion preferences. Effects must have a usable opaque fallback and must not be enabled at the expense of responsiveness or accessibility.
- Use institutional marks only when authorization is documented. Do not imply IFBA endorsement or invent campus imagery or provenance.
- Preserve existing user configuration and saved Plasma layouts. Defaults should target new profiles or use an explicit, reversible migration.
- Do not infer performance or visual quality from CSS, QML, tests, or a successful build. Validate the actual Plasma guest at relevant scales and architectures when available; record ISO/source commit, session type, resolution, scale, and observations.

## Completion

Make focused changes, add regression tests where behavior changes, update the applicable design/audit/VM documentation, inspect the diff, and follow the repository's commit-and-push requirements in `AGENTS.md`. Report separately what source checks, screenshots, guest interactions, and architecture checks were actually completed.

## Project references

- Tokens and generated theme: `docs/DESIGN-SYSTEM.md`, `packaging/design-system/tokens.json`
- Current visual target: `docs/design/VISUAL_TARGET.md`
- Upstream review: `docs/UPSTREAM-COMPONENTS-AUDIT.md`, `docs/DOCK-UPSTREAM-EVALUATION.md`
- Desktop packaging and build: `docs/BUILDING.md`, `scripts/build-iso-container.sh`, `packaging/plasma/`
- Runtime evidence: `docs/VM-TESTING.md`, `docs/FINAL-AUDIT.md`

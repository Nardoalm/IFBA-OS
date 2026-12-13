# IFBA OS project roadmap

`DONE` means implementation has evidence in this repository or a recorded runtime check. A mock, screenshot, or package candidate alone does not prove a system feature is operational.

## Current implementation

### Correction pass — 2026-11-21

### Release follow-up — 2026-11-22

- Matched v0.3.6 ARM64/AMD64 ISOs are built from commit `ef8481db8e5e47a11f1c96f6319bccc63d1b969d` and structurally verified. Both runtime statuses remain unvalidated. The historical UTM guest uses the v0.3.3 ISO and has inactive video output; use a separate VM and manually choose the v0.3.6 image.


- [x] **IMPLEMENTED IN SOURCE · P1** IFBA Welcome is now bounded to 80% of the available width and 72% of its height so it does not cover the Plasma top bar or dock at common VM resolutions. The chat pane shows a greeting after conversations load, and a D-Bus failure displays an explicit message and retry action instead of a blank dark area. Kickoff with the IF symbol is now present at the left of the top panel; KRunner's native Alt+Space shortcut is discoverable from the welcome screen. Included in the v0.3.5 build; GTK/Qt targeted runtime tests passed under Linux/Xvfb, while desktop rendering and interaction in a live guest remain pending.

- [x] **MITIGATED · P0 · Live demo data policy** The Live rootfs marks itself as demo-only. IFBA AI refuses personal-key storage, chat/memory persistence, capture, export, and generation without creating its SQLite database; Calamares removes the marker for installed users. Ordinary files remain shared in the unlocked Live account, so this is not multi-user isolation and the image remains unsuitable for shared/personal-data use. Added regression and packaging checks; UTM/Calamares runtime validation remains pending.
- [x] **FIXED IN SOURCE · P1 · Unbounded assistant stream** NVIDIA SSE reads now cap each line at 128 KiB and the stream/assistant response at 2 MiB before parsing, emission, or persistence. Oversized-line, aggregate-stream and injected-client regressions were added; provider behavior was not tested live.

- [ ] **IN_PROGRESS · P1** Animation pass: enabled built-in KWin Magic Lamp and Overview for new profiles; profile durations now come from canonical motion tokens (180 ms balanced, 240 ms advanced). Control Center buttons use generated QML timing/curve tokens scaled by Kirigami and KDE's global animation preference. Custom QML Behaviors disable at KDE's 1 ms reduced-motion floor; Magic Lamp remains disabled at a zero preference. Regression tests cover generated tokens, profile writes, reduced motion and packaging; no current-source visual/runtime result is claimed. Dock magnification, launch bounce and gesture transitions remain unsupported by the current native applet setup.

- [ ] **IN_PROGRESS · P0** Security/stability review: removed idle IFBA AI daemon autostart (D-Bus activation remains), rejected redirects on authenticated NVIDIA requests, and guarded cached Live-home Plasma configs/desktop launchers so rebuilds preserve existing settings/modes. Full suite passes. Package versions are still resolved from moving repositories; live shared account isolation, asset rights, actual install/runtime behavior, and performance measurements remain release blockers/open evidence.

- [ ] **IN_PROGRESS · P0** NetworkManager source now shadows Ubuntu's restrictive `10-globally-managed-devices.conf`, explicitly manages all Ethernet device types (including virtio), and autoconnects a DHCP profile. `systemd-networkd` is masked to prevent a second manager. Static regressions pass and the change is included in v0.3.5; guest DHCP/route/DNS/HTTPS testing remains pending.
- [ ] **IN_PROGRESS · P0** IFBA AI now presents its GTK window before opening the session bus and exposes a retry control for service failures. The existing `/usr/bin/ifba-ai-ui`, Python package, D-Bus activation and hardened user service remain included by the build. Static regressions pass; 2 GTK startup/error runtime cases passed under Linux/Xvfb. The application and D-Bus service have not yet been tested inside the live Plasma session.
- [ ] **IN_PROGRESS · P1** Plasma keeps native floating panels, app categories/favorites, tray/clock, wallpaper, KWin decoration, and lock screen. First-run defaults are applied once; profiles carrying the old marker are migrated without reapplying layout or wallpaper. The dock launcher now uses the official IFBA symbol; the compact Kickoff launcher is configured as grids with real educational favorites and native session actions. A KRunner extension adds search against installed `.desktop` descriptions. C++ tests compile and pass on ARM64 and AMD64; the matched v0.3.5 image includes this layout, but no VM interaction or graphical rendering has been tested yet.
- [ ] **IN_PROGRESS · P1** The custom aggregated Control Center and custom KScreenLocker shell were removed from the next-source build. New/live profiles use KDE's native System Tray applets for network, audio, notifications, battery and Bluetooth; KScreenLocker uses the stock `org.kde.plasma.desktop` shell with the IFBA wallpaper. KRunner remains the native Alt+Space search. Tests cover build selection and a safe, key-specific migration; this source has not been rebuilt or tested in a guest.
- [ ] **IN_PROGRESS · P1** Aurorae decoration, KWin native blur, and native Magic Lamp minimize animation have explicit Leve/Equilibrado/Avançado choices through a per-user opt-in tool. Durations and curves derive from `tokens.json`; the tool reads but never changes the global reduced-motion factor, and zero disables Magic Lamp. Liquid Glass remains excluded. Static tests pass; rendered visuals and performance need ARM64/AMD64 VM validation.
- [ ] **IN_PROGRESS · P1** Konsole now has an `IFBA Terminal` profile, `IFBA Glass` color scheme, a readable opaque fallback, KWin blur enabled where supported, a per-user Bash prompt, and Ubuntu's `fastfetch` package available on demand. Defaults target `/etc/skel` and the live account with guards for existing user settings. No terminal was opened in Plasma.
- [ ] **IN_PROGRESS · P0** Matched v0.3.5 ARM64/AMD64 images built and structurally verified from commit `03828a82d0ea178ca073dcc44f139c91778562c0`. Runtime remains unvalidated. UTM reports inactive `virtio-gpu-pci` output in the historical VM, and its file-picker automation failed with `noWindowsAvailable`; create separate test VMs after manual ISO selection.

- **Documentation review:** Roadmap/audit summaries overlap with detailed release, architecture, security, and VM records, but carry different current-state and historical evidence. No document was removed; the new evidence is appended without rewriting past build or VM outcomes.

- [ ] **IN_PROGRESS · P1** The IFBA lock-screen wallpaper remains configured while the lock-screen interface returns to the native Plasma shell and KScreenLocker/PAM flow. The next ISO must confirm rendering, authentication, repeated locks, scaling and performance in a real guest.

- [ ] **IN_PROGRESS · P0** The detailed audit matrix in [`FINAL-AUDIT.md`](FINAL-AUDIT.md) retains historical XFCE evidence. The latest matched v0.3.5 images remain runtime-unvalidated.

- [ ] **IN_PROGRESS · P0** Latest built artifacts are the matched Ubuntu 26.04/Plasma 6.6 ARM64 and AMD64 v0.3.5 pair from commit `03828a82d0ea178ca073dcc44f139c91778562c0`. Both pass structural checks and remain guest-runtime unvalidated. The UTM picker blocker and manual ISO paths are recorded in `VM-TESTING.md`.
- [ ] **IN_PROGRESS · P0** Embedded build metadata, guest `ifba-os-version`, external final ISO SHA-256 manifest, and fail-fast rootfs checks are implemented. Version 0.1.0 and its matching host manifest are verified; the guest reached a shell, but guest identity command remains unverified.
- [ ] **IN_PROGRESS · P0** The legacy XFCE defaults declare one lower panel/workspace and are preserved in `legacy/xfce4`. The active KDE source defines the native two-panel Plasma 6 candidate; ISO 0.2.1's earlier screenshot showed only the previous bottom panel. The updated layout and workspace count have not been runtime validated.
- [ ] **IN_PROGRESS · P1** The Plasma 6 layout now declares a top status bar, centered floating native task dock, academic app favorites, compact left-button Breeze decoration, one virtual desktop, overview activation, and moderate KWin animation speed. These are static build inputs only; applet compatibility, automatic hiding, GTK/Qt consistency, scaling, icons, corners, wallpaper, window appearance, and persistence still require real UTM screenshots and interaction checks.
- [ ] **IN_PROGRESS · P0** Native SUAP and AVA desktop links use public HTTPS URLs; the rebuilt ISO sets Firefox as default. Confirm link launching and HTTPS in the current graphical session, without logging in.
- [ ] **IN_PROGRESS · P0** Plasma ISO 0.2.1 now reaches the desktop in UTM. Collect guest build ID, network/route/DNS/HTTPS, Firefox and IFBA AI launch, and restart evidence without using personal credentials. Do not count visually present panel items or shortcuts as proof their actions work.
- [ ] **IN_PROGRESS · P0** Validate matching ARM64 and AMD64 guests without replacing historical VMs. UTM currently has `Versao ARM` running v0.3.0 and `Linux` suspended on AMD64 v0.2.1. A new ARM test VM wizard was started for v0.3.2 but canceled when the ISO file picker returned `noWindowsAvailable`; no VM was created or altered.
- [x] **DONE · P2** Keep the Electron welcome-screen prototype separate in `app/`; it is not included or auto-launched by the native XFCE ISO.
- [x] **DONE · P2** Maintain an educational package candidate list at `config/educational-apps.json`. It is not installed or connected to an installer.
- [x] **DONE · P2** Use user-supplied SUAP and EaD IFBA images for launcher tiles. This does not establish authorization for institutional endorsement.
- [ ] **IN_PROGRESS · P1** Native GTK assistant, per-user D-Bus service, private XDG/SQLite storage, Secret Service, NVIDIA SSE streaming, bounded context, cancellation, visual guidance, learning-memory controls and typed user-initiated tools remain in source. The KDE migration now routes its approved Settings action to a fixed KDE app-ID allowlist while retaining XFCE behavior. GTK/keyring/API/VM runtime checks remain unverified.
- [ ] **IN_PROGRESS · P0** The top panel says `Olá, [nome]!` and falls back to `Olá, estudante!`; real matrícula login remains blocked by the shared passwordless live account and the lack of an installer or authorized account-provisioning service.

## What comes from Linux Educacional

- No code, packages, desktop configuration, or assets have been copied from Linux Educacional (including a UFPR-associated version) into IFBA OS.
- The only related project idea so far is a curated catalogue of optional educational applications. The current candidate list is maintained in this repository and is not evidence of imported LE content.
- [ ] **TODO · P1** Research and document exact LE/UFPR releases, provenance, package manifests, and licenses before adopting any specific component.

## Remaining checklist

### KDE Plasma migration

- [x] Preserve the last XFCE implementation at local branch `legacy/xfce4` (`4c09ec5`); keep active work on `development`.
- [x] Verify package availability in official Ubuntu 26.04 LTS amd64 repositories; select Ubuntu 26.04 LTS and Plasma 6.6 as the migration target.
- [x] Add an isolated Ubuntu 26.04 LTS/Plasma 6.6 build recipe using official `resolute` repositories, separate rootfs cache and versioned output path.
- [x] Add build declarations for Plasma/KWin/SDDM, Dolphin, Konsole, Discover, System Settings, network/audio widgets, X11 and Wayland session packages.
- [x] Package the supplied wallpaper, IFBA dark green color scheme, native global theme, one-time first-run panel/workspace layout, and IFBA AI launcher; runtime application is still unverified.
- [x] Build the version 0.2.1 ISO with the corrected X11 SDDM session; UTM visibly reaches the Plasma desktop.
- [ ] Verify in UTM the single floating lower panel, menu, task switching, KRunner, wallpaper, AI app and one initial workspace.
- [ ] Validate Wayland on UTM and retain X11 as a fallback only if its actual session is available and works. Current live profile is configured for X11 to reduce VM compatibility risk; the Wayland packages are installed by the source build recipe.
- [ ] Test SDDM, Firefox, IFBA AI, NetworkManager, SUAP/AVA launchers, screen-reader/keyboard paths, persistence and recovery in UTM.
- [x] Product version `0.2.1` is built from commit `cc43d4e`; hash, package/session inspection and UTM desktop observation are recorded in `ISO-RELEASES.md`.

### Multiarchitecture and performance

- [x] Add one `--arch amd64|arm64` build interface, isolated ARM64 rootfs/cache, architecture-specific archive, bootloader, output filename, build ID and embedded architecture field while preserving the existing AMD64 cache and default command.
- [x] Build version 0.3.0 for ARM64 and verify the UEFI ARM64 payload and architecture-specific ISO contents. The build fix installs `mtools` so `grub-mkrescue` can generate the EFI image.
- [ ] Create a separate native ARM64 UTM VM and boot version 0.3.0. The wizard accepted 4 GiB/4 CPU settings, but the ISO Browse control returned `noWindowsAvailable`; the unsaved wizard was canceled. Manual file-picker selection is recorded in `VM-TESTING.md`.
- [x] Build distinct AMD64 version 0.3.1 from the shared source and verify its x86_64 UEFI payload, Casper kernel/initrd and SquashFS; existing VM and prior artifacts remain preserved.
- [x] Organize versioned artifacts under `output/versions/vX.Y.Z/{amd64,arm64}/`, verify hashes and byte sizes, and record the matched v0.3.2 pair in `latest/`.
- [x] Update `--both` to capture one clean source commit and product version, isolate filenames/build IDs/manifests per architecture, recheck source identity after each container build, and publish complete artifacts without duplicating ISO files.
- [ ] Measure comparable boot, idle CPU/RAM, Dolphin, Firefox, IFBA AI and responsiveness on emulated AMD64 and virtualized ARM64. Do not infer performance from architecture alone.
- [ ] Validate network/DHCP/DNS/HTTPS, Firefox and IFBA AI in guest sessions before marking them functional.

### Base system and release engineering

- [ ] **TODO · P0** Define supported devices/CPU, RAM/storage minimums, boot firmware, graphics, Wi-Fi, audio, and display-resolution matrix.
- [ ] **TODO · P0** Complete repeatable VM checks for boot menu, wallpaper, panel/menu interaction, welcome application, file manager, browser, terminal, network, audio, shutdown, and reboot. ISO 0.2.1 proves desktop startup and visually confirms wallpaper and panel only.
- [ ] **TODO · P1** Choose a supported installer and safe partition/recovery workflow. The current ISO is live-only and has no installer.
- [ ] **TODO · P1** Define updates, persistence, account creation, recovery, backups, and rollback.
- [ ] **TODO · P1** Pin Ubuntu archive snapshots/build dependencies and produce checksums and a package manifest.
- [ ] **TODO · P2** Verify UEFI/BIOS behavior and test install/update/recovery on disposable virtual disks.

### Desktop and applications

- [ ] **IN_PROGRESS · P0** Verify the supplied wallpaper, menu, and SUAP/AVA launchers in the live session. Current UTM screenshot confirms wallpaper rendering, desktop shortcuts, and a single bottom panel; menu and launcher actions remain untested.
- [ ] **IN_PROGRESS · P1** Package the exact user-provided image as both desktop wallpaper and custom Plymouth artwork; verify boot-to-desktop transition and wallpaper persistence. The image bytes match the source, the splash appeared, and the current UTM screenshot shows it on the desktop; restart persistence and lower-resolution readability remain untested.
- [ ] **TODO · P1** Confirm the IFBA-icon Whisker menu opens by click and Super/Windows key; verify launchers at 1366×768 and 1920×1080, task switching, and keyboard-only access. The workspace pager is intentionally omitted while the default is one workspace.
- [ ] **TODO · P1** Inspect Thunar, terminal, Firefox, XFCE Settings Manager, notification dialogs, LightDM greeter, and system dialogs for theme consistency and functional controls.
- [ ] **TODO · P2** Evaluate XFWM4's built-in compositor on software-rendered and accelerated VM/physical hardware; keep a user-accessible off switch. Do not add Picom alongside XFWM4.
- [ ] **TODO · P2** Document unavailable effects (window open/minimize animations and background blur) unless a stable, accessible, low-resource solution is proven.
- [ ] **TODO · P1** Add genuine first-start onboarding and optional app checkboxes; communicate disk use, availability, and licensing.
- [ ] **TODO · P1** Implement shared system package installation once for all local users, with explicit confirmation, progress/errors, privilege separation, and rollback.
- [ ] **TODO · P2** Add localization, accessibility/screen-reader checks, settings, and user preference management.

### SUAP, AVA, and academic data

- [x] **DONE · P2** Open the public SUAP and AVA HTTPS destinations as ordinary links; no login automation, cookies, scraping, or private endpoints.
- [ ] **TODO · P1** Test external browser launching without signing in.
- [ ] **BLOCKED · P1** Read calendars, grades, coursework, or other academic information only after written IFBA/DGTI approval and documented authorized interfaces.

### Optional AI assistant

- [ ] **IN_PROGRESS · P1** Verify assistant chat, settings/data-management windows, service startup, Secret Service behavior, tools, and per-user paths inside the live ISO. The current desktop shows an IFBA AI launcher and the optional-setup notification, but its windows and service have not been opened or tested. The live account remains shared and passwordless; do not enter real student credentials.
- [x] **DONE · P1** Implement a Secret Service adapter and fail-closed behavior for missing/locked keyrings; no key is stored in plaintext.
- [x] **DONE · P1** Implement restrictive XDG directories, schema-versioned SQLite conversations/messages/memory, validated settings, and automated isolation/permission tests.
- [ ] **IN_PROGRESS · P1** Implement an NVIDIA NIM client and GTK conversation workflow, streaming, cancellation, bounded retries/context, endpoint-specific model/reasoning adapters, and network error handling. Mocked tests pass; API availability, key entitlement, payload compatibility, and visual guidance remain unverified without an authenticated request.
- [ ] **IN_PROGRESS · P1** Add selectable X11 windows, bounded AT-SPI context, explicit capture consent and preview, a documented image-capable NVIDIA route, strict structured-response validation, and a temporary click-through outline. Tests use mocks; desktop runtime is unverified.
- [ ] **IN_PROGRESS · P1** Add local conversation summaries, bounded context controls, opt-in editable learning memories, lexical retrieval, retention, export/deletion, and typed local tools requiring GTK initiation and one-shot file-creation confirmation. Automated tests pass; XFCE/D-Bus runtime is unverified.
- [ ] **TODO · P1** Watch focus/move/resize changes, offer selected-region capture, track tutorial state changes, and exercise the full guided workflow in Eclipse or a GTK test application.
- [ ] **TODO · P1** Define operation-specific consent, visible screen sharing, confirmation before system changes, model/provider errors, rate/cost controls, and privacy retention.
- [ ] **TODO · P2** Implement chat and educational walkthroughs only after the threat model and provider terms are reviewed. No AI is currently connected and no agent has unrestricted system control.

### Identity, legal, and project health

- [ ] **BLOCKED · P1** Use an official IFBA mark in a distributed build only when supplied with authorization. The generated mark currently in the prototype is provisional and must not be represented as official.
- [ ] **TODO · P1** Audit all package licenses, asset sources/permissions, attribution, and redistribution obligations.
- [ ] **TODO · P1** Review security boundaries, local data handling, update authenticity, and build-script privilege use.
- [ ] **TODO · P2** Add relevant automated checks, contribution guide, user documentation, changelog, issue templates, and support policy.
- [ ] **TODO · P2** Prepare signed/checksummed releases only after installer, legal, hardware, and security criteria pass.

## Earlier corrective slice — 2026-11-18

- Earlier ISO `08949f17d8ebd2f676c8b99db18826df048fa6eaa9828f93ce01ec24179f3b07`: UTM confirmed its path, rendered GRUB and custom splash, then reported inactive/black output. The cause is unresolved. Latest XFCE defaults are statically corrected and rebuilt as ISO `6d320c44992edd02f3fe645c7c2016517ab498d00afe7932ce84627195091580`; UTM access failed during that follow-up, so boot and desktop behavior are still unverified. The wallpaper rendering, Firefox profile, network, and assistant launch remain pending.
- The model UI contains the five requested families. Endpoint IDs/options are adapted to current NVIDIA references rather than sending identical unsupported parameters to every family. The UI streams answer text only and discards private `reasoning_content`. The model cannot arbitrarily operate the OS; typed local tools remain user-initiated and bounded.
- This is not completion of the broader Part 2 prompt. Installer, persistent individual student accounts, software installation, complete desktop feature set, live API call, and integrated secure system control remain open.

## Final audit slice — 2026-11-19

- See [`FINAL-AUDIT.md`](FINAL-AUDIT.md) for requirement-by-requirement status and acceptance tests. It explicitly distinguishes source and mock evidence from guest runtime evidence.
- Disabled the IFBA AI settings stack animation and added a regression test. No system-wide reduced-motion control exists yet.
- 55 tests pass; shell syntax, XML parsing, ISO hybrid boot metadata and expected boot files pass inspection. Extracted SquashFS contains the single-panel XFCE profile and the no-transition assistant source.
- Latest ISO hash is recorded above. UTM window access (`cgWindowNotFound`) and `utmctl` Automation denial (`OSStatus -1743`) prevent testing this exact image in the guest.
- The installer/multiuser login, system-wide animation settings, finished visual identity, global search, verified network/Firefox/AI runtime, accessibility, performance baselines and full application workflow remain incomplete or untested.

## Known limits

- The OS is a prototype live ISO based on Ubuntu 24.04 amd64, not a finished installable distribution.
- The app-selection catalogue does not install software. Shared installation across accounts is not implemented.
- SUAP and AVA open public HTTPS sites; academic data is not integrated.
- The native GTK assistant, per-user credential/data foundation, NVIDIA text streaming, consent-based visual guidance, educational memory controls, and safe user-initiated system tools are present in source. No authenticated live model request or visual desktop integration has been tested.
- The current live ISO's single passwordless `ubuntu` account is not suitable for multiple students; matrícula login and user isolation require a proper installer/provisioning policy.
- The IFBA-branded artwork is provisional, and institutional endorsement has not been established.


### Native component replacement — 2026-11-22

- The top bar no longer loads the custom IFBA Control Center. Native tray applets now provide NetworkManager, BlueDevil, Plasma Audio, battery and notifications inside the existing dark IFBA panel. This is a set of compact KDE popups, not one unified dashboard. The retired QML imports were removed from source and the ISO pipeline.
- KScreenLocker now loads the stock Plasma shell with the IFBA wallpaper. The custom lock-screen shell and packaging helper were removed; a migration script changes only the old shell selector in the Live profile, preserving all other settings.
- The dock remains the audited upstream Matt-Anis Plasma plasmoid; Kickoff, appmenu, tray, clock, KRunner, KWin effects, Aurorae, Kvantum and Breeze SDDM remain native/upstream components with IFBA styling.
- Automated tests/syntax checks are source evidence only. No ISO or screenshot was produced for this revision; guest appearance and operation remain pending.


## Latest ISO build — v0.3.6 (2026-11-22)

- `output/latest/` now contains the verified ARM64/AMD64 pair from shared commit `ef8481db8e5e47a11f1c96f6319bccc63d1b969d` (`complete_pair: true`).
- Both images are structurally verified; no guest boot or runtime behavior is validated. The exact paths and hashes are recorded in [`ISO-RELEASES.md`](ISO-RELEASES.md).
- The prior v0.3.5 pair is retained in `output/versions/v0.3.5/`. UTM validation remains pending because the available historical VM must remain unchanged and the file-picker automation has been inaccessible.


### Próxima correção de desktop — fonte v0.3.7

- [x] Instalar o stack PipeWire áudio do Ubuntu junto ao Plasma Audio e FFmpeg; regressões de empacotamento passaram.
- [x] Restaurar medidas e ordem XIA da decoração Aurorae a partir do WhiteSur aprovado; migrar apenas o default anterior e preservar botões customizados.
- [x] Pedir ao GTK HeaderBar nativo os botões de fechar, minimizar e maximizar/restaurar do IFBA AI.
- [ ] Gerar a próxima ISO pareada após commit da fonte; testar saída de áudio, vídeo do Firefox/YouTube, controles de janela do IFBA AI e consistência visual em VM.

## 12/12/2026 — próximos ensaios

- [x] Reproduzir e corrigir truncamento, cancelamento visual, contraste e sobreposição do Dock no chat. Ver [matriz](FINAL-AUDIT.md).
- [ ] Repetir o protocolo de [VM](VM-TESTING.md) com as correções embarcadas nas duas arquiteturas, incluindo X11 instalado, Wayland, Orca e energia reduzida. Comparar custos no mesmo ambiente.
- [ ] Validar acesso por conta e parâmetros com credencial legítima já configurada. Confirmar autorização dos ativos antes de redistribuir.

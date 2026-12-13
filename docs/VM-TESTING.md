# Virtual machine test checklist

Use a disposable UTM/QEMU/VirtualBox VM with 4 GB RAM, 2 CPUs, a 30 GB virtual disk, and NAT networking. Do not mount host folders or pass through personal credentials. Select the live boot entry only; this ISO is not an installer.

## Visual motion and Control Center sizing source update — 2026-11-21

- `tokens.json` now generates the Control Center's QML timing/curve component and an INI read by the per-user KWin profile tool. QML durations scale with `Kirigami.Units.longDuration`; the custom QML Behaviors are disabled when KDE clamps reduced motion to 1 ms. The profile sets Magic Lamp to 180 ms (Equilibrado) or 240 ms (Avançado) from the generated tokens. Setting KDE's `AnimationDurationFactor` to zero disables Magic Lamp without rewriting the preference.
- The Control Center popup width changed from a 23–29 grid-unit range to 20–25; its height is 18–30 grid units and uses its existing ScrollView when modules exceed available space. This aims to keep it compact at normal resolutions while retaining controls at smaller sizes.
- Automated source tests verify generated-file freshness, profile values, zero-factor reduced motion, QML component packaging and popup bounds. The macOS host lacks Plasma/QML tools; no ISO was built and no current-source VM screenshot or rendered visual check is available. Verify both profiles, reduced motion, popup clipping/scaling and KWin fallback in fresh ARM64 and AMD64 guests before claiming visual acceptance.

## Control Center source update — 2026-11-21

- Added the `org.ifbaos.controlcenter` Plasma applet to the top-panel layout and image packaging. It reads network status and Wi-Fi control from NetworkManager, adapter/device state from BlueZ, outputs/volume from Plasma Audio, brightness and night-light inhibition from PowerDevil/KWin, available battery/profile state, Plasma Do Not Disturb, and MPRIS players/actions.
- Added `bluedevil`, `bluez`, `libspa-0.2-bluetooth`, `kscreen`, and `power-profiles-daemon`; devices and controls are gated by current native API availability. KDE configuration buttons launch their KCMs. No shell or privileged operation is issued by the UI.
- `qmlformat` parsed `packaging/plasma/ifba-control-center/contents/ui/main.qml`; all 27 `test_desktop_packaging.py` tests passed; shell syntax, panel JavaScript syntax, metadata JSON, and `git diff --check` passed. This is parser/static packaging evidence, not a live QML import or runtime test.
- No ISO build or UTM session was run. No screenshot was captured. Actual Wi-Fi/Ethernet, Bluetooth, PipeWire, display brightness, night light, battery, power profiles, DND and MPRIS behavior, popup blur/transparency, and multiple-monitor appearance remain unvalidated in a Plasma guest.

## Source correction pass — 2026-11-21

- **NetworkManager source:** the build now shadows Ubuntu's same-named global unmanaged-device snippet, adds a `device` match for `type:ethernet` with `managed=1`, retains DHCPv4/v6 autoconnect without a fixed interface name, and masks systemd-networkd service/socket. These settings are in the SquashFS copied by Calamares. Three automated regression tests cover precedence declaration, Ethernet matching, DHCP profile permissions, and install-source persistence. No guest state was changed or checked.
- **IFBA AI source:** `AssistantWindow` no longer starts session-bus work in its constructor. `Gtk.Application.do_activate` shows and presents the window, then schedules D-Bus connection through `GLib.idle_add`; a visible retry control handles service errors. Static tests cover activation order, packaging dependencies, and user-service/D-Bus activation. GTK is unavailable on the macOS host, so no process or window runtime test was possible.
- **Plasma/Konsole source:** the session setup only applies defaults to new profiles and migrates old-marker profiles without reapplying them. It removes the placeholder-mark reference rather than presenting a noncompliant mark as official. Konsole has a packaged profile/color scheme, near-opaque fallback, optional KWin blur, Bash prompt and `fastfetch` package. Automated source checks do not validate Plasma/QML rendering, blur availability, font readability, menu/app launchers, SDDM, lock/unlock or persistence.
- **Automated checks:** `PYTHONPATH=ai python3 -m unittest discover -s tests -v` — 95 passed, 2 skipped because those PyQt6 tests require the target Linux image. `bash -n scripts/build-iso-container.sh packaging/ifba-prompt.sh`, `sh -n packaging/plasma/ifba-os-session-setup`, Python `compileall`, Node `--check` for the Plasma layout, and `git diff --check` passed.
- **UTM/build limits:** `utmctl list` returned `OSStatus -1743` (automation unavailable in this SSH session) and no VM entries. No screenshot was captured. `df -h .` showed 27 GiB free against the documented 30 GiB minimum; no ISO build was started. Both architectures need fresh builds and separate guest validation after storage and UTM access are available.
- **Preserved evidence:** previous UTM results, ISO hashes and release states remain tied to the older images in `ISO-RELEASES.md`; this source pass does not upgrade their status.

## UTM inventory and test-VM attempt — 2026-11-21

- `utmctl list` now succeeds. It reports `Versao ARM` started and `Linux` stopped/suspended. UTM's GUI identifies `Versao ARM` as ARM64 with `ifba-os-ubuntu-26.04-arm64-v0.3.0.iso` attached; `Linux` is x86_64 with `ifba-os-ubuntu-26.04-amd64-v0.2.1.iso`. Both pre-existing VMs were left unchanged.
- The current latest release artifacts are v0.3.2 ARM64/AMD64 from commit `7d5b1507c028c3e7e6aca8237f548815c539ca38`, with `complete_pair: true`. `release_artifacts.py verify` passed for both; `file` identifies both as bootable ISO9660 DOS/MBR media with architecture-specific labels. Their `runtime_status` remains `unvalidated`.
- Started creating a new native ARM64 Linux VM for separate v0.3.2 testing. UTM's **Browse…** opened a macOS file-picker window that CUA could not access (`noWindowsAvailable`). The unsaved wizard was canceled; no new VM was created. Manual intervention is required in UTM: create a native ARM64 Linux VM, click **Browse…**, select `/Users/leonardo/Documents/IFBA-OS/output/versions/v0.3.2/arm64/ifba-os-ubuntu-26.04-arm64-v0.3.2.iso`, then finish the wizard. The existing `Versao ARM` VM must remain attached to v0.3.0.
- The v0.3.2 artifacts predate the currently dirty source changes to Ethernet, IFBA AI startup, and Konsole Glass. The current official build script refuses a dirty worktree and `BUILDING.md` requires 30 GiB free. The latest host reading is 27,153,748 KiB free, 4,303,532 KiB (4.104 GiB) short. Docker's Linux root filesystem reported 208,926,052 KiB free; the host SSD is the limiting resource. Project cache volumes are retained under the no-volume-deletion instruction.
- This run captured the UTM library screen, but no guest boot screenshot or runtime result. To test the current local changes, commit the build inputs, advance the shared version to v0.3.3, free at least 4.104 GiB without deleting protected data, build both architectures, then create separate test VMs and validate the new images.

## KScreenLocker interface — 2026-11-21

- Added a Plasma 6.6 `Plasma/Shell` package derived from the shell installed by the build, keeping the stock desktop files and replacing only the lock-screen QML entry and its UI. The selected image is the supplied green-wave artwork. Live and new-user defaults select the derived package.
- The QML uses KScreenLocker's `authenticator.startAuthenticating()` and `authenticator.respond()` flow, retains PAM error/success handling, and gates shutdown, reboot, user switching, and battery UI on the real `SessionManagement`/Breeze component state. It does not implement an alternate authentication service.
- Static package tests and QML source checks pass, but graphical acceptance is **pending**. No new ISO has been booted with this implementation. UTM's ARM64 VM remains attached to historical v0.3.0 media; lock/unlock, real PAM success/failure, QML runtime errors, multiple resolutions, CPU/memory use, and screenshots have not been validated.

### Build follow-up — 2026-11-21

- Built matched Ubuntu 26.04 / Plasma 6.6 v0.3.2 images from source commit `7d5b1507c028c3e7e6aca8237f548815c539ca38`; both manifests have `source_dirty: false`. ISO 9660, boot catalog, kernel/initrd, SquashFS and embedded metadata checks completed successfully for both architectures.
- Runtime validation remains **pending**. The existing UTM `Versao ARM` VM is stopped and remains attached to historical ARM64 v0.3.0 media. The UTM window became inaccessible to the UI automation when opening its library, so the new ISO was not attached and the original VM was not modified. No lock-screen screenshots or real-session observations were captured.
- Consequently Super+L, idle lock, clock rendering, PAM success and rejection, repeated lock/unlock, resolution/scaling, session restart, QML logs, CPU/memory, and visual comparison remain unvalidated. The release manifests intentionally retain `runtime_status: unvalidated`.

## Plasma top bar source update — 2026-11-20

- Updated only the top-panel portion of the Plasma Look-and-Feel layout. It now uses native Kickoff for the IFBA OS logo/system actions, Kicker for the categorized app menu, AppMenu for applications that export a global menu, Milou for search, Plasma System Tray for notification/network/audio/battery indicators, and Digital Clock for a Portuguese regional date with 24-hour time. The bottom panel and wallpaper settings were left unchanged.
- Added explicit Ubuntu package dependencies and build guards for Milou, KInfoCenter, PowerDevil/UPower, and the applet plugin files needed by the bar. The per-user Look-and-Feel setup remains installed in `/etc/skel` autostart so first login applies the layout after reboot for new accounts.
- Source checks: `node --check` on the layout, focused panel/build contract tests, full repository test suite, and `bash -n` on the ISO build script. These checks validate the source and package declarations only.
- Graphics acceptance is **pending**. UTM has a running ARM VM with historical v0.3.0 media; that image does not contain this layout update. The host's `utmctl list` returned macOS Automation `OSStatus -1743`; this run did not obtain guest screenshots or reliable input. No new ISO was built because the host had about 4.2 GiB free versus the documented 30 GiB build requirement. Therefore no claim is made about rendered widgets, system-menu actions, Wayland/X11 behavior, or scaling at different resolutions.

## Technical release audit — 2026-11-20

- Reproduced and fixed a release-publisher validation gap. The previous verifier accepted arbitrary non-ISO bytes if the sidecar hash and size matched. The updated verifier checks ISO 9660 geometry/root record, El Torito boot catalog, architecture volume label, and AMD64 UEFI entry.
- `tools/release_artifacts.py list --output output` verified the six existing local artifacts by checksum, size, and image structure. ARM64 v0.3.0 and AMD64 v0.3.1 remain on different source commits, so `latest/release-status.json` correctly remains incomplete.
- In a disposable Ubuntu 24.04 container, `xorriso` extracted the kernel, initrd, SquashFS and GRUB config from the historical AMD64 v0.3.1 and ARM64 v0.3.0 ISOs. `unsquashfs -cat` read the embedded metadata for both architectures. It confirmed AMD64 `source_dirty: false` and ARM64 `source_dirty: true`, matching their recorded source commits. This is artifact inspection, not a Linux guest boot.
- Release publication now rejects manifests whose `source_dirty` value is not exactly `false`; the historical ARM64 image remains preserved as-is and unvalidated for runtime.
- No new ISO or guest VM was created. Host disk free space was about 4 GiB versus the documented 30 GiB build requirement. Fresh UEFI boot, systemd runtime, installation, login, update behavior, ARM64/AMD64 matched release, and performance remain unvalidated. Full scope and severity details: [`TECHNICAL-AUDIT.md`](TECHNICAL-AUDIT.md).

## IFBA Welcome source runtime — 2026-11-20

- Added the native PyQt6 welcome window and tested it in disposable Ubuntu 26.04 Linux containers under Xvfb, using the distribution's `python3-pyqt6` package. ARM64 reported `arm64`/`aarch64`; AMD64 reported `amd64`/`x86_64`. Both runs opened the actual Qt window, checked the portal, AI, documentation and update sections, and verified the per-user opt-out preference and autostart skip path. Two focused runtime tests passed on each architecture.
- The complete repository suite passed 79 tests on the macOS development host; the two PyQt6 runtime tests are skipped there because native PyQt6 is unavailable. Python compilation, educational-app JSON parsing, build-script Bash syntax, and `git diff --check` passed.
- Runtime scope: Xvfb is an X11 virtual display, not a KDE Plasma session. This verifies the Linux/PyQt application process and window, not Plasma's `/etc/xdg/autostart`, menu integration, Wayland rendering, visual appearance, launcher, closing/reopening in a desktop session, or session persistence.
- No ISO was built or modified. The host did not provide an accessible Plasma guest; prior UTM checks document the existing VM limitation. The new Welcome source is therefore not present in the historical ISO artifacts. First-login KDE, launcher, Wayland, and visual acceptance remain pending a rebuilt disposable VM.
- No public website was visited, academic credentials/API used, or IFBA AI/NVIDIA request made.

## Calamares installer candidate — 2026-11-20

- Source review confirmed the active Ubuntu 26.04/Plasma build uses a shared passwordless `ubuntu` live account with SDDM autologin. The candidate install sequence explicitly removes that account and home, removes its SDDM autologin file, and purges Casper before rebuilding initramfs.
- The package build is configured for Calamares and architecture-matched signed GRUB/shim on `amd64` and `arm64`. The launcher requires UEFI, warns that installation is unvalidated, and the partition page starts with no action selected. These are source/package checks only.
- The current UTM VM uses an existing 64 GiB virtual disk. It was not selected as an install target or modified. Host free space was about 3.5 GiB, below the documented 30 GiB build requirement, so no candidate ISO or disposable installation VM was created.
- **Pending:** build both architecture images; launch Calamares in fresh live sessions; install only to new disposable UEFI virtual disks; reboot and log in on both architectures; collect sanitized Calamares, boot, and SDDM logs. The current output ISOs are unchanged and do not contain the installer candidate.

## IFBA AI relaunch fix — 2026-11-20

- Source diagnosis: `packaging/ifba-ai.desktop` points to `/usr/bin/ifba-ai-ui`, a Python 3 module launcher installed alongside `ifba_ai` under `/usr/lib/python3/dist-packages`. The Plasma image build installs `python3-dbus`, `python3-gi`, GTK 3 introspection, Secret Service, and GTK/GDK runtime libraries. The GTK application uses `org.ifba.OS.Assistant`, which is single-instance by default.
- Root cause fixed: subsequent launch requests could be routed to the existing single GTK application instance, but the application did not implement command-line activation. Its activation handler also always constructed a new window instead of presenting an existing one. The app now handles command-line requests and presents its current window; UI construction exceptions print a traceback to stderr rather than disappearing silently.
- Automated validation: 47 focused assistant/packaging tests pass; Python compilation and `git diff --check` pass. These are source checks only.
- Runtime status: **pending**. The development host is macOS arm64 with no GTK3 `gi`, Python D-Bus bindings, `DISPLAY`, `WAYLAND_DISPLAY`, or session bus. `utmctl list` failed with macOS Automation `OSStatus -1743`, so no Linux VM could be inspected or booted. The only available ARM64 ISO is historical v0.3.0 (source commit `66f71bdac5cc8a08240aa9340627bdfed6095274`), which predates this fix. No new ISO was built and no launcher, terminal, close/reopen, KDE session, NVIDIA API, or post-run journal test is claimed.
- To complete acceptance, rebuild a candidate from a committed source state and boot it in a separate ARM64 KDE VM. Verify initial menu and desktop launches, terminal invocation, second invocation after close, persistence of history, keyring setup/errors, service logs, streaming with a real authorized key only, and no credential leakage. Do not declare the graphical criterion complete until the window remains usable in the guest.

## Plasma 6 macOS-inspired layout candidate — 2026-11-20

- Updated only Plasma presentation inputs: the native Plasma 6 look-and-feel layout now declares a compact top panel with Kickoff, system tray, date/clock, and a System Settings launcher, plus a centered floating bottom panel with the five requested task launchers. The existing native Plasma panel/task applets are used; no external dock or global-menu promise is made.
- The Plasma defaults retain one virtual desktop and the project wallpaper, set a compact Breeze decoration with left-side close/minimize/maximize controls, centered new windows, and moderate KWin animation speed. The built-in Overview effect's top-left activation is configured. All remain user-adjustable through Plasma settings/shortcuts.
- The session setup applies the project's look-and-feel and wallpaper once per user, retaining the existing marker so later logins do not overwrite user-customized favorites or panels. `/etc/skel` keeps the initial setup available to future accounts; the live user's config remains ephemeral across a live reboot.
- Static validation: the layout JavaScript passes `node --check`; the packaging test subset passes (12 tests); the session/build shell syntax and `git diff --check` pass.
- Visual/runtime status: **pending**. This host lacks `plasmashell` and `qdbus6`. `utmctl list` returned macOS Automation `OSStatus -1743`; no VM screenshot, screen-resolution scaling check, launcher interaction, animation check, or post-reboot persistence test was possible. The exact dock behavior, applet properties, rendered colors/rounding and icon sizes must be inspected in the target Plasma 6 session before calling the design complete.
- No ISO was built or altered, and no network or IFBA AI code was modified.

## UTM ARM64 VM creation attempt — 2026-11-20

- Confirmed the existing `Linux` VM remains suspended, x86_64/Q35, 4 GiB RAM, Shared/NAT networking, and attached to the older AMD64 v0.2.1 ISO. It was not modified or deleted.
- Started a separate Linux QEMU wizard and set 4096 MiB RAM and 4 CPU cores. Apple Virtualization remained off. The wizard had not yet reached disk or network configuration.
- UTM's **Browse…** control for the boot ISO returned `noWindowsAvailable` from the computer-use layer. The wizard was canceled before saving because the ARM64 media path and guest architecture could not be confirmed. No ARM VM was created and no boot was attempted.
- Manual action needed: in UTM, create a Linux VM using QEMU, choose **Boot from ISO image**, click **Browse…**, and select `/Users/leonardo/Documents/IFBA-OS/output/versions/v0.3.0/arm64/ifba-os-ubuntu-26.04-arm64-v0.3.0.iso`. Before saving, confirm ARM64 guest architecture, 4 CPUs, 4 GiB RAM, a separate 30 GiB disk and Shared/NAT networking; do not attach or alter the existing AMD64 VM. Once saved, start it and resume the checklist below.
- This limitation is specific to the native UTM file-picker window. It did not block repository changes, artifact migration, tests, or documentation.

## Multiarchitecture UTM plan — 2026-11-20

- **Host:** Apple Silicon MacBook Air M4, 16 GiB RAM, 10 logical CPUs; Docker Desktop reports 8 CPUs/8.2 GiB to the build VM. Host filesystem reported 14 GiB free at the start of this work and 9.9 GiB after the ARM64 build. The ARM test VM should use 4 vCPUs, 4 GiB RAM and a separate sparse 30 GiB disk, leaving host memory for macOS and Docker.
- **Existing VM:** UTM identified `Linux` as x86_64/Q35, 4 GiB RAM, Shared/e1000, with `ifba-os-ubuntu-26.04-amd64-v0.2.1.iso` attached. This VM/disk must be preserved for AMD64 comparison.
- **ARM image:** Built `output/ifba-os-ubuntu-26.04-arm64-v0.3.0.iso` from source commit `66f71bdac5cc8a08240aa9340627bdfed6095274`; SHA-256 `e9571211d212d0c1990a8058ff76310ebdef2096f30a4e2078addbf27c08dd40`; size 1,669,216,256 bytes. Host `file` marks it bootable; ISO listing contains `efi/boot/bootaa64.efi`, Casper kernel/initrd and SquashFS. No guest boot result is claimed.
- **Existing VM:** Requeried through UTM: `Linux` is suspended, x86_64/Q35, 4 GiB RAM, Shared/e1000, still attached to `ifba-os-ubuntu-26.04-amd64-v0.2.1.iso`. It was preserved without editing.
- **ARM VM attempt:** Opened a separate UTM Virtualize → Linux wizard, retained QEMU (Apple Virtualization unchecked), set memory to 4096 MiB and 4 CPU cores, and selected ISO boot. The CUA accessibility layer did not expose the Browse control as an actionable element, and coordinate interaction returned `noWindowsAvailable`; the wizard could not select the generated ISO or be completed. No ARM VM was saved. The CUA completion state records this concrete blocker; do not report ARM runtime validation.
- **AMD64 image:** Built `output/ifba-os-ubuntu-26.04-amd64-v0.3.1.iso` from source commit `fe3960ea923108561caf58e0e5ff4bab31fdbd84`; SHA-256 `ef6039c1a5a103c8ae48cd5396ae939857e347bdf21f3b5c9df93e64d8fd11a4`; size 1,715,800,064 bytes; `source_dirty: false`. The ISO contains `efi/boot/bootx64.efi`, Casper kernel/initrd and SquashFS; the kernel identifies as x86 bzImage. No guest boot result is claimed.
- **AMD64 UTM state:** The pre-existing `Linux` VM remains preserved, suspended and attached to v0.2.1. Selecting v0.3.1 in the UTM wizard could not be completed because the native file picker remained inaccessible through CUA. The bundled `utmctl list` also returned macOS `OSStatus -1743` with its note that it cannot run from the current non-Aqua/SSH-like execution context. No permissions were bypassed and no settings of the old VM were changed.
- **Performance:** During SquashFS compression Docker reported up to 1,282.75% CPU and about 1.38 GiB memory for the build container. This is build-time resource usage, not a runtime/desktop performance benchmark.
- **Network/app state:** No guest was booted, so DHCP/IP, gateway, DNS, HTTPS, Firefox, IFBA AI, panel appearance, reboot and performance remain untested for 0.3.0.
- **UTM UI incident:** Earlier in this audit the computer-use surface timed out after the existing VM window was closed while returning to the UTM library. It subsequently recovered and showed the library and suspended AMD64 VM. No disk or configuration of that VM was edited.
- **Resource/storage constraint:** Docker reports roughly 9.2 GiB of local volumes and the host filesystem has limited free space. Do not prune Docker images/volumes or old ISO artifacts. Check available capacity before producing each additional rootfs/ISO and keep virtual disks sparse.

## Current UTM network diagnostic — 2026-11-20

- **VM/artifact:** UTM `Linux` remained on the existing x86_64/Q35 guest with 4 GiB RAM, 2 CPUs, a 64 GiB qcow2, e1000, `vmnet-shared` NAT and the 0.1.0 output ISO at boot-index 0. This is not a disposable 30 GiB VM. Host process inspection showed QEMU TCG at roughly 175% CPU; no acceleration or macOS permission setting was changed.
- **Desktop:** The current UTM screenshot shows the already-confirmed XFCE desktop with an open Terminal. The shell prompt is `ubuntu@ubuntu`; returning with `Alt+F7` restored the graphical display after an inactive-output view. The screenshot also shows the IFBA AI optional-setup notification and a red disconnected network tray icon.
- **Guest network evidence:** `ip -br a` returned `lo UNKNOWN 127.0.0.1/8 ::1/128` and `enp0s1 DOWN` with no address. `nmcli g` returned `STATE disconnected`, `CONNECTIVITY unknown`, `WIFI-HW missing`, `WIFI enabled`, `WWAN-HW missing`, `WWAN enabled`. Therefore Wi-Fi is not the guest's available transport; the configured VM Ethernet NAT path is the one to diagnose. This does not identify why `enp0s1` remained down.
- **Host/build evidence:** The active QEMU arguments show `-device e1000,...,netdev=net0` and `-netdev vmnet-shared`; the ISO's cached rootfs has NetworkManager enabled and a root-owned mode-0600 `IFBA OS Ethernet` system connection with autoconnect and DHCP for IPv4/IPv6. The static configuration is present; it does not prove runtime activation or host NAT connectivity.
- **Input limitation:** UTM keyboard input became unreliable under TCG load. A follow-up command was garbled (`nmcli nmcli de`), so it was interrupted; no state-changing guest command was executed. No guest route, DHCP lease, NetworkManager device state, resolver, journal, Firefox launch, or HTTPS page was verified. Do not use a guest command transcript that was not visibly returned as evidence.
- **Correction decision:** No source/network setting change or ISO rebuild is justified yet because the guest-side cause is not isolated. The next diagnostic needs reliable local UTM input or a supported QEMU Guest Agent session, and should collect `nmcli device status`, `ip link show enp0s1`, `systemctl status NetworkManager`, routes, resolver state, and NetworkManager journal before changing the guest. Do not enter the host Wi-Fi password; UTM Shared/NAT uses the host uplink.
- **App checks:** The visible Firefox launcher and IFBA AI notification are not proof either app launched. No clean Firefox launch was completed from this diagnostic shell; no AI key, login, chat or external academic site was used.

## Current UTM desktop observation — 2026-11-19

- UTM is running the existing `Linux` VM. The live QEMU process confirms `/Users/leonardo/Documents/IFBA-OS/output/ifba-os-ubuntu-24.04-amd64.iso` is attached as boot-index 0. The VM remains x86_64/Q35, 4 GiB RAM, 2 CPUs, Shared/NAT, virtio-gpu, TCG, with its existing 64 GiB qcow2 disk. It is not a newly created disposable 30 GiB VM.
- A current UTM screenshot visibly shows the IFBA OS XFCE desktop, so the guest is not limited to a text terminal. It displays the supplied grayscale IFBA OS wallpaper, SUAP and AVA IFBA desktop launchers, and one bottom panel with the IFBA menu mark, file manager, Firefox, terminal, IFBA AI, task area, network/audio controls and clock. Screenshot resolution was 2560×1600. This is direct visual evidence that the graphical desktop is active, superseding the earlier uncertainty about whether this boot had reached XFCE.
- The wallpaper appears very dark and its centered IFBA OS mark is faint, consistent with the supplied artwork. The screenshot does not prove image-file identity inside the running guest; the image bytes are verified in the ISO by the earlier SquashFS inspection.
- The panel's network indicator has a red disconnected mark. This is direct evidence of a disconnected guest network state, but not its cause. Firefox and IFBA AI are visible as launchers; this observation does not prove either application opened successfully. An IFBA AI notification reads “Configure o assistente educacional opcional.”
- UTM's accessibility/screenshot interface returned the screen, but subsequent click actions failed with `noWindowsAvailable`; `utmctl` also returns macOS `OSStatus -1743` from this execution context. System Settings shows ChatGPT and Codex Computer Use enabled under Accessibility, while the UTM click action still fails in the current execution context. Screen screenshots are available, but guest input/commands are not reliably available. Do not work around macOS permissions. No visual-menu, app-opening, browser-network, AI conversation, shutdown/reboot, login-greeter, or persistence checks were completed in this pass.
- The earlier switch to `tty1`/`tty2` used `Alt+F1`/`Alt+F2`. These combinations select Linux virtual terminals and explain the text-login screenshots; they were not evidence of a permanent initramfs failure or a proven LightDM failure. Returning to the graphical VT showed the desktop.
- No source correction or ISO rebuild is justified by this observation alone. The current finding is: boot passed initramfs and reached a live XFCE desktop; LightDM's exact service status and the cause of the guest network disconnect remain uncollected.

## Follow-up boot observation — 2026-11-19

- The original 0.1.0 run was recorded as stopping at `/scripts/init-premount`. In a later observation of the same running guest, the output advanced to `Ubuntu 24.04 LTS ubuntu tty1`; the passwordless live `ubuntu` account accepted login and displayed an interactive shell prompt. This proves the guest passed the initramfs and reached userspace; it corrects the earlier apparent initramfs stall, but does not prove LightDM or XFCE started.
- The image's SquashFS was inspected read-only in a disposable Ubuntu Docker container. It contains installed `casper`, `systemd-sysv`, `lightdm`, `lightdm-gtk-greeter`, `xfce4`, `xfce4-session`, `xserver-xorg`, `xserver-xorg-core`, `network-manager`, and `qemu-guest-agent`; `/etc/systemd/system/default.target` points to `graphical.target`, and `display-manager.service` points to `lightdm.service`. These are static package/configuration checks, not evidence that those services started successfully.
- Visible UTM output included the virtio GPU, e1000 NIC renamed to `enp0s1`, QEMU optical drive `sr0`, and virtual disk `sda`. The kernel reached `/scripts/init-premount` and subsequently booted far enough for a user login. This rules out a permanent media-discovery or SquashFS mount failure in this observed run; no exact LightDM/Xorg failure was captured.
- While diagnosing, the UTM display was switched to a text virtual terminal to inspect boot logs. The resulting black screen with shell prompts may represent that selected VT rather than the graphical VT. Attempts to control UTM then failed: CUA returned `noWindowsAvailable`, `utmctl` returned `OSStatus -1743` from this SSH session, `screencapture` had no display, and macOS System Events denied accessibility access (`-1719`). No further guest command could be entered or screen captured through the available session.
- The exact existing UTM QEMU command line still attaches the 0.1.0 ISO at boot-index 0. No source correction or new ISO was made because evidence does not identify a LightDM failure and host permissions prevent checking the graphical VT/journal. Do not describe the current failure as an initramfs lockup. Next action: restore authorized UTM accessibility, return to the graphical VT, inspect `systemctl get-default`, `systemctl status lightdm`, `systemctl --failed`, and `journalctl -b -u lightdm -u display-manager`, then reproduce the actual fault before changing build inputs.
- The newer current-UTM observation above confirms the XFCE desktop, supplied wallpaper appearance, and one bottom panel on the running 0.1.0 image. Network remains visibly disconnected; Firefox and IFBA AI runtime, menu interaction, workspace count, LightDM service state, persistence after restart, shutdown/reboot, and login-greeter behavior remain unverified. No host folders, Wi-Fi password, SUAP/AVA account, student data, or API key were used.

## Latest UTM observation — 2026-11-19

- The latest clean-cache artifact is product version `0.1.0`, build `ifba-20261119T180608Z-786e4d60b842`, commit `786e4d60b842f330c2f46189d9ce794df900b57a`, SHA-256 `2f190e1b8b4e842d77e710f1586502cb3d19a90026bf368a2bf5fcd2df1ac344`. The sidecar manifest matched the artifact's computed SHA-256 and size (1,362,454,528 bytes).
- The existing `Linux` VM was stopped before the artifact was replaced, then started with the ISO at `/Users/leonardo/Documents/IFBA-OS/output/ifba-os-ubuntu-24.04-amd64.iso`. The active QEMU command confirms this exact path as boot-index 0; the 64 GiB qcow2 remains attached at boot-index 1 and was not modified outside ordinary VM boot. VM configuration is x86_64/Q35, 4 GiB RAM, 2 CPUs, virtio-gpu, e1000 Shared/NAT. This is not a disposable 30 GiB VM.
- The VM display initially showed `Display output is not active`, then the custom Plymouth image, and later kernel/device output. Its final visible initramfs line was `Begin: Running /scripts/init-premount ...`; no desktop or guest build ID appeared during continued observation. Matching the host ISO path/hash is verified; matching the running guest's internal ID is **not verified**. Desktop, wallpaper, network, Firefox, IFBA AI, and restart behavior were not validated.
- After roughly 8–10 minutes under QEMU TCG, the guest had not progressed beyond the initramfs stage and host CPU use remained high. The UTM window then became inaccessible (`cgWindowNotFound`). `utmctl` could not control it from this SSH shell (OSStatus -1743). The exact QEMU launcher received SIGTERM and exited; this was a host process stop, not a graceful guest shutdown. The qcow2 file was preserved. No host shares, private credentials, Wi-Fi password, SUAP/AVA login, or API key were used. The screenshot was observed in UTM but not saved as a repository artifact.

### Earlier UTM observation — prior artifact `3022cef...`

- A prior boot used ISO SHA-256 `3022cef8989f8052dec5268c1c86b94f762e504e34ca0dd82726338be6e2a658`. UTM's saved VM is x86_64/Q35, 4 GiB RAM, 2 CPUs, virtio-gpu, e1000 on Shared networking, and an attached 64 GiB qcow2 disk; no host folder is configured. This is not the requested fresh 30 GiB VM.
- The live guest reached XFCE. A real screenshot showed a single lower panel with the IFBA menu mark, file manager, Firefox, terminal and assistant launchers, a task list, network/audio indicators and clock. Firefox opened without a visible profile-load error. This corrects the earlier claim that no interactive desktop or app appeared in that boot.
- Firefox showed `NS_ERROR_OFFLINE` while trying to load `www.google.com`; the panel network icon showed disconnected. This confirms Firefox launches but internet access does not work in this session. UTM is configured for Shared/NAT and the cached rootfs has a DHCP Ethernet profile and enabled NetworkManager symlink. The guest's DHCP/IP/route/DNS state was not captured: input through the UTM console garbled diagnostic commands, so the cause is still undetermined.
- Wallpaper appearance is still unverified: Firefox was maximized and covered the desktop, and the terminal opened over it. The desktop image file and source hash match, but that does not prove Xfdesktop displays it. The menu, IFBA AI, app launchers, workspace count, system settings, shutdown/reboot, and browser HTTPS success remain unverified.
- The VM has now been shut down through UTM and is not running. The existing qcow2 disk was not deleted or modified by host commands. No personal credentials, host Wi-Fi password, SUAP/AVA login, student data, or NVIDIA key were used.

The next run should diagnose why this clean-cache image stops after entering initramfs. If it reaches a guest shell or desktop, verify the embedded ID with `ifba-os-version` and expose the wallpaper before opening Firefox. The current 0.1.0 ISO has an embedded build ID, but this guest run could not display it.

## Validation record — 2026-11-18 and 2026-11-19

### Corrected XFCE failsafe configuration — 2026-11-19

- A live UTM run displayed the XFCE failsafe-session error and named `xfconfd`/D-Bus, `XDG_CONFIG_DIRS`, and `xfce4-session` as possible causes. Comparing the project channel with the official Ubuntu Noble `xfce4-session` package identified a concrete packaging defect consistent with this failure: replacing the whole channel removed `/general/FailsafeSessionName` and `/sessions/Failsafe`.
- Restored the packaged Ubuntu failsafe session definition (window manager, settings daemon, panel, Thunar daemon, and desktop) while keeping `SaveOnExit=false`. Added regression assertions for the failsafe name and launch commands.
- Rebuilt `output/ifba-os-ubuntu-24.04-amd64.iso`; SHA-256 `3022cef8989f8052dec5268c1c86b94f762e504e34ca0dd82726338be6e2a658`, size 1,367,744,512 bytes. ISO9660/MBR boot metadata, GRUB, Casper kernel/initrd, and SquashFS are present. The embedded ISO XML and wallpaper hashes match their source files. The failsafe dialog did not recur in this boot, but the desktop controls also did not appear; the corrected channel has not yet been validated as a complete session fix.
- Confirmed from the active QEMU command line that UTM booted this exact ISO path. The splash appeared, then the selected very-dark wallpaper/logo became visible. No panel, menu, LightDM controls, or application window appeared during 6+ minutes of observation. Switching to a text VT produced no readable diagnostic output. The failsafe dialog did not reappear, but this does not prove the full XFCE session started successfully.
- Paused the VM after the observation to stop x86 software-emulation CPU use. VM remains the existing 4 GiB/2 CPU/64 GiB-disk UTM guest with NAT and no shared folder, rather than a fresh 30 GiB disposable profile. No network, Firefox, assistant, shutdown, or reboot behavior was validated.
- Offline verification: all 55 unit tests pass with `PYTHONPATH=ai`; shell syntax, Python compilation, packaged XML parsing, and `git diff --check` pass. Extracted the ISO's embedded SquashFS and confirmed that its XFCE session XML matches source SHA-256 `f0532c853865fc5a4e637dd615b9b2ac632de68389334ae7db24e765b1da43c9` and its wallpaper matches SHA-256 `51f6f6e1ef6d4067d5427d02d3f7204565a2d7291d41b098893cf8c1eb0532c0`. The GUI remains an open runtime defect, so do not mark boot-to-desktop as passing.

### UTM run

- The existing UTM `Linux` VM is x86_64/Q35 with 4 GB RAM, 2 CPUs, a 64 GiB virtual disk, Shared Network (NAT), and the project ISO attached as its CD. No host directory is configured in its saved `Sharing` settings. This is an existing VM, not the requested fresh disposable 30 GB test profile.
- Its already-running session initially showed `Ubuntu 24.04 LTS ... tty2`; this was an old session. After a cold restart with the graphical-target correction, XFCE did start and its bottom panel appeared. The desktop field was black and the wallpaper was not visible in that earlier image.
- The user then specified `/Users/leonardo/Downloads/Logo IFBA OS em Cinza Sutil.png` as the desktop wallpaper. The source file was copied unchanged to both the desktop wallpaper asset and the Plymouth splash asset. The rebuilt ISO has SHA-256 `da1aac1820a4a7b20555b3541277505b5a3890e35e59fe1d56df2dfcde5ac059`; `unsquashfs -cat` confirmed the wallpaper and splash bytes inside the ISO match the source (SHA-256 `51f6f6e1ef6d4067d5427d02d3f7204565a2d7291d41b098893cf8c1eb0532c0`). GRUB, Casper kernel/initrd, and `filesystem.squashfs` are present.
- After restarting UTM with that rebuilt ISO, the latest boot remained on the custom Plymouth splash. Revealing systemd messages showed `NetworkManager.service` still in its start job after about 3 minutes 10 seconds; no desktop was visible at the time of observation. This is a reproduced startup delay to investigate. The latest wallpaper is verified inside the ISO, but its desktop appearance is not yet verified in this boot.
- The root filesystem contains `/etc/systemd/system/default.target -> /lib/systemd/system/graphical.target` and `display-manager.service -> /lib/systemd/system/lightdm.service`. `graphical.target` pulls in LightDM. These static checks do not prove the current live boot reaches the desktop.
- No SUAP/AVA site was opened or logged into. No AI key or academic data was used. App launchers, network/audio controls, shutdown/reboot from the latest image, and the current wallpaper display remain unverified.

### Current UTM desktop inspection — 2026-11-18

- The UTM guest reached an XFCE desktop with a tall lower panel and desktop launchers, so this visible session was not terminal-only.
- The desktop showed Ubuntu's blue default background, not the selected grayscale IFBA metallic wallpaper; the network tray icon showed a red disconnected mark. These are UI observations, not a diagnosed networking cause.
- UTM's drive menu showed an attached ISO named `ifba-os-ubuntu-24.04-amd64.iso`, but the path and SHA-256 were not established during this inspection. This does not prove the VM booted the current project artifact.
- The VM is QEMU x86_64/Q35, 4 GiB RAM, 2 CPUs, 64 GiB disk, Shared networking (NAT), and e1000 virtual Ethernet. NAT uses the Mac's active uplink; the guest does not need host Wi-Fi credentials.

### Rebuilt Firefox ISO boot — 2026-11-18

- Rebuilt `output/ifba-os-ubuntu-24.04-amd64.iso`; SHA-256 `88901ac4237d49c94003acbafd1f17d3f925acaba2774c743d6563a7218190b1`. `file` reports bootable ISO 9660 with volume label `IFBA_OS_24_04`.
- The UTM CD menu showed the expected ISO filename. Its external file path was not exposed, so the attached media cannot be tied conclusively to this hash. UTM started and displayed the grayscale IFBA OS Plymouth splash, then a text console/login; LightDM and XFCE did not appear during the observed run. The guest was stopped after the check.
- A text login shell was reachable. No guest network diagnostics were collected: QEMU Guest Agent is absent, and UTM `ip-address`/`exec` report that limitation. Therefore DHCP, gateway, DNS, and HTTPS are unverified; the red disconnected icon from the earlier desktop run remains an unresolved symptom.
- Static inspection of the built rootfs confirms `/etc/systemd/system/default.target` points to `graphical.target` and `display-manager.service` points to LightDM. The rootfs includes Firefox `160.0.1~build1` and `firefox-l10n-pt-br`, does not include `netsurf-gtk`, and sets Firefox in the panel, XFCE helper, URL MIME associations, and application alternatives.
- The wallpaper at `/usr/share/backgrounds/ifba-os/wallpaper.png` inside the ISO hashes to the source asset (`51f6f6e1ef6d4067d5427d02d3f7204565a2d7291d41b098893cf8c1eb0532c0`). The same image appeared on the Plymouth splash. Its appearance as the desktop background remains unverified because LightDM/XFCE did not start.
- No host Wi-Fi password was entered or written to project files. No websites, student accounts, API keys, or private data were used.

### Offline checks

- The build cache contains Ubuntu 24.04 amd64, Casper, XFCE 4.18, LightDM, Xorg, NetworkManager, Firefox, Yaru Dark, Yaru icons, Inter, Whisker, and the XFCE panel plugins.
- `display-manager.service` points to LightDM; the latest build script creates the graphical default target.
- Historical note: an earlier packaged Xfconf panel channel declared two panels and was parsed with `xfconf-query` in a D-Bus session. The source audit below corrects that declaration; the new ISO still needs a runtime check to confirm only one panel appears.
- The welcome/Electron prototype remains separate and is not started in the live desktop. SUAP/AVA launchers point to their public HTTPS domains.
- `hdiutil imageinfo` identifies ISO 9660 boot media with volume label `IFBA_OS_24_04`; `bsdtar -tf` confirms the expected boot files; `output/*.iso` remains ignored by Git.

### Desktop checks still required

- [ ] Create a new disposable UTM VM with 4 GB RAM, 2 CPUs, a 30 GB disk, NAT, no host shares, and boot the latest ISO to XFCE.
- [ ] Confirm LightDM/autologin succeeds.
- [ ] Confirm the user-selected grayscale IFBA OS wallpaper and single lower XFCE panel render in the latest ISO.
- [ ] Open the Whisker menu by mouse and Super/Windows key; check search, categories, favorites, and session actions.
- [ ] Check app launchers, task switching, one workspace, Thunar, Terminal, Firefox, settings, dialogs, and notifications.
- [ ] Verify SUAP/AVA launcher target URLs without visiting the sites or signing in.
- [ ] Check network/audio controls, readability at 1366×768 and 1920×1080, shutdown, and reboot.
- [ ] Investigate the previously observed Casper `/usr/bin/plymouth` message if it reappears.

### Stage 4 and final integration additions — 2026-11-18

- The assistant now uses SQLite schema v2, with a migration path from schema v1, per-conversation local summaries, user-configurable context bounds, opt-in memory search/edit/delete, JSON export, and retention controls.
- The assistant GTK window now includes memory/data management and user-initiated local tools. Tools are typed and bounded; file creation requires an expiring exact-operation confirmation, uses exclusive creation, and cannot overwrite an existing file. The model has no tool-calling path.
- A custom Plymouth script theme and the desktop both use the exact user-supplied `/Users/leonardo/Downloads/Logo IFBA OS em Cinza Sutil.png` artwork, copied unchanged to `assets/plymouth/ifba-os-startup.png` and `assets/wallpapers/ifba-os-desktop.png`.
- Automated offline suite: 36 tests pass, including schema migration, memory isolation/deletion/export/retention, sensitive-memory rejection, context limits, app/URL allowlists, folder traversal/symlink refusal, file permissions, non-overwrite behavior, and expired/replayed confirmation rejection.
- The latest ISO was rebuilt and inspected. It contains the selected wallpaper and splash bytes and the graphical target/LightDM links. The UTM boot displayed the custom splash but was still waiting for `NetworkManager.service`; current wallpaper rendering and full XFCE startup remain unverified. GTK/D-Bus assistant tools are also not runtime-verified.

### Corrective rebuild and current UTM run — 2026-11-18

- Rebuilt `output/ifba-os-ubuntu-24.04-amd64.iso`; SHA-256 `08949f17d8ebd2f676c8b99db18826df048fa6eaa9828f93ce01ec24179f3b07`. The UTM QEMU command line confirms that exact path is attached as boot-index 0. `file` identifies bootable ISO 9660 media with volume label `IFBA_OS_24_04`; the build completed successfully.
- The current UTM VM is the existing x86_64/Q35 machine with 4 GiB RAM, 2 CPUs, 64 GiB disk, e1000, and shared NAT. It was started with the rebuilt ISO. The display first showed the custom IFBA OS splash, then went black; after more than seven minutes it had not reached the XFCE desktop. `utmctl ip-address` still reports that QEMU Guest Agent is unavailable, so guest-side commands and network diagnostics could not run. The current desktop and network therefore fail runtime verification; no claim is made that this image currently opens the graphical session.
- A host-side attempt to send a keyboard event to UTM was denied by macOS Accessibility permissions. No host security settings were changed.
- The image contains the selected wallpaper at its configured desktop and Plymouth locations (source wallpaper SHA-256 `51f6f6e1ef6d4067d5427d02d3f7204565a2d7291d41b098893cf8c1eb0532c0`), but appearance as an XFCE desktop wallpaper is not verified. The previous Firefox profile-loading error has not been re-tested inside this latest boot; neither Firefox nor IFBA AI can be claimed to launch successfully in the guest.
- The build now includes `qemu-guest-agent`, a wired DHCP NetworkManager profile, `pt_BR.UTF-8`, `America/Bahia`, corrected home/cache ownership, and the XFCE top/bottom panel configuration. These are build contents, not proof of runtime operation.
- The current UTM session remains started on the custom splash/black display. Do not use the live desktop until the boot hang is diagnosed. No host Wi-Fi password, student data, NVIDIA key, SUAP/AVA login, or private site was used.
- Offline validation for this corrective slice: 48 unit tests pass; Python compilation, shell syntax checks, and `git diff --check` pass. No authenticated NVIDIA request was made. The model registry/payload path is source- and mock-tested only.

### Follow-up UTM boot observation — 2026-11-18

- Rechecked the same ISO and verified its attached path from the running QEMU command line: `/Users/leonardo/Documents/IFBA-OS/output/ifba-os-ubuntu-24.04-amd64.iso`. The ISO hash remains `08949f17d8ebd2f676c8b99db18826df048fa6eaa9828f93ce01ec24179f3b07`.
- The GRUB 2.12 menu and `IFBA OS prototype (live)` entry render. On a subsequent boot, UTM displayed the custom IFBA OS splash, then an inactive/black video output. The exact last observed UTM message was `Display output is not active.` A later restart again rendered GRUB before the output became inactive. Therefore firmware/GRUB and the attached ISO are demonstrably reached; the failure is after GRUB, but these observations do not identify whether the Linux kernel, Casper, systemd, LightDM, or UTM's video path is responsible.
- UTM is using x86_64 QEMU with Q35, 4 GiB RAM, 2 CPUs, `virtio-gpu-pci`, e1000, shared NAT, and `-accel tcg` (software CPU emulation) on this host. This is the existing VM with a 64 GiB virtual disk, not a new disposable 30 GiB VM. No shared folder is configured.
- Attempted a virtual-terminal switch, but no guest console text was captured. `utmctl` from the available shell reports `OSStatus -1743` because it is running from an SSH session; the host Terminal application is also unavailable to the computer-use session. The QEMU Guest Agent did not respond. No boot journal, LightDM/Xorg logs, or guest network state could be collected.
- No source changes or ISO rebuild were justified: the boot failure is not yet localized, so changing services or graphics settings would be speculative. The VM was paused after the observation to stop software emulation without force-stopping its virtual disk.
- Result: **boot failure reproduced, root cause not yet identified, and XFCE desktop not validated**. Wallpaper presence inside the ISO remains a byte-level check only; network, Firefox, AI UI/runtime, shutdown, and reboot remain unverified. No credentials, student data, SUAP/AVA login, or authenticated NVIDIA request were used.

This prototype has no installer, disk persistence, real educational-app installer, live-tested AI connection, or academic-data integration.

### XFCE panel/workspace source audit — 2026-11-19

- Static inspection located the direct duplicate-panel cause in `packaging/xfce4-panel.xml`: `/panels` declared IDs 1 and 2, with a second greeting/date panel; panel 1 also contained workspace pager plugin 15. `packaging/xfwm4.xml` set `/general/workspace_count` to 4.
- Updated the packaged defaults to one lower panel, removed the pager and its unused plugin entry, and set the unlocked Xfwm4 default to one workspace. Added `xfce4-session` `SaveOnExit=false` to prevent newly saved sessions from reintroducing altered panel state.
- The ISO build writes the panel, Xfwm4, and session channels into the live user's config, `/etc/xdg`, the panel profile default, and `/etc/skel` for later accounts. Added `tools/fix-xfce-panel.sh` and package it as `/usr/local/bin/ifba-os-fix-xfce-panel`; its current-session mode checks that panel 1 is running at the expected bottom position and refuses root, while its separate system-default mode writes only global/skel files.
- Added regression tests for the panel list, pager removal, workspace count, session behavior, build destinations, and repair-script safety. All 54 automated tests pass; `bash -n`, parsing all packaged XFCE XML files, and `git diff --check` pass. The repair script also passed an integration test with mocked `xfconf-query`, including secondary-panel and pager removal, workspace reset, and panel restart.
- Rebuilt `output/ifba-os-ubuntu-24.04-amd64.iso`; SHA-256 `6d320c44992edd02f3fe645c7c2016517ab498d00afe7932ce84627195091580`. `file` identifies a bootable ISO 9660 image and the ISO archive contains GRUB, Casper kernel/initrd, and SquashFS. Build-rootfs checks confirm synchronized live-user/system/skeleton XFCE defaults, executable repair tool, and removal of the stale genmon plugin config before SquashFS creation.
- Attempted to reopen the paused UTM VM after rebuild, but the computer-use interface reported `cgWindowNotFound` for UTM even though the app inventory showed UTM running. No fresh boot of this ISO could be observed. The VM was not resumed or modified in this run; no panel was changed in an active guest. Saved-session files were not removed because none were observed in the build rootfs and no runtime user session could be inspected. LightDM, desktop theme, GTK/Xfwm appearance, new-user login, panel restart, network, browser, assistant, and reboot still require runtime verification.

### Final audit follow-up — 2026-11-19

- Re-audited source, test coverage, ISO/build settings, assistant, browser defaults, network profile, system services and prior VM observations. The status-by-requirement matrix is in `docs/FINAL-AUDIT.md`.
- The assistant's settings stack was changed to a zero-duration/no-transition mode and a regression assertion was added. This is not a system-wide reduced-motion implementation.
- The current ISO has been rebuilt from this source change; its hash and boot structure are recorded below.
- UTM appears in the host application inventory but has no accessible window (`cgWindowNotFound`). `utmctl list` returns macOS Automation `OSStatus -1743` in this SSH context. The guest was not resumed or changed; no new boot/visual/network/app result is available.
- Build completed: `output/ifba-os-ubuntu-24.04-amd64.iso`, SHA-256 `9f6553df2575c710dac809c5a5d28aacdaa949056d2fb059927bc76ff4c9dffe`, size 1,367,744,512 bytes. `file` identifies a bootable ISO 9660 DOS/MBR image labeled `IFBA_OS_24_04`; `hdiutil imageinfo` identifies hybrid ISO9660 data and the archive contains `boot/grub/grub.cfg`, `casper/vmlinuz`, `casper/initrd`, and `casper/filesystem.squashfs`. Extracting that SquashFS confirmed the one-panel config and zero-transition IFBA AI source are embedded. These checks verify artifact structure, not a successful guest boot.
- The full 55-test suite passes; Bash syntax checks and parsing every packaged XML file pass. The new test asserts the assistant stack has no transition. No network, Firefox, AI, accessibility, or visual runtime checks were possible.

### Reproduced UTM boot/display failure — 2026-11-19

- Reopened the UTM `Linux` VM through the UTM application and restarted it with the current project ISO already attached. Host process inspection from this run had confirmed `/Users/leonardo/Documents/IFBA-OS/output/ifba-os-ubuntu-24.04-amd64.iso` as the CD boot medium. VM remains x86_64/Q35, 4 GiB RAM, 2 CPUs, 64 GiB disk, e1000 Shared/NAT, virtio-gpu, and QEMU TCG; it is not a fresh disposable 30 GiB VM.
- UTM rendered kernel log output, including `Initialized virtio_gpu`, the e1000 interface, the QEMU DVD-ROM and the virtual disk. The custom IFBA OS Plymouth artwork then appeared. After a further 50-second observation, no LightDM or XFCE desktop appeared and UTM displayed `Display output is not active.`
- During another attempt in this same investigation, the guest presented a BusyBox initramfs shell. Read-only `mount` output showed `/cdrom` mounted read-only as ISO9660 and `/cow` as tmpfs, but command entry/display stopped responding reliably. The observed data does not isolate whether the failure is Casper root discovery, system startup, the display backend, or an interaction between them. No service or graphics configuration was changed speculatively.
- This is a reproduced boot-to-desktop failure, not a successful VM acceptance test. Current desktop wallpaper, panel, Firefox, network, AI, accessibility, shutdown and reboot remain unverified. The ISO still contains the selected artwork by checksum from the prior build checks; that does not prove it appears on the desktop.
- No credentials, host Wi-Fi password, SUAP/AVA login, student data, or NVIDIA API request were used. No host directories were shared.
### UTM check of ISO 0.1.1 — 2026-11-20

- UTM/QEMU attached `output/ifba-os-ubuntu-24.04-amd64-v0.1.1.iso` as boot media. The VM reached a graphical XFCE desktop; the screenshot was 2560×1600. The display included the SUAP and AVA desktop launchers and one bottom panel.
- The observed desktop field was a solid Ubuntu-blue background, so the user-selected IFBA wallpaper is not considered applied in this run. The tray showed a disconnected network indicator.
- IFBA AI was present as a panel launcher in the build, but the app was not opened in this check. Firefox was also not launched. No AI key, NVIDIA request, SUAP/AVA login, or host Wi-Fi credential was used.
- No guest-side version command, network diagnostics, settings persistence, session restart, or shutdown test was performed. The build's `ifba-os-version` and static rootfs validation are not a substitute for those runtime checks.

### Aurorae window-decoration implementation — 2026-11-20

- The UTM `Versao ARM` window was accessible through the host UI, and a Linux graphical session was visible at 2560×1600 with Firefox showing an existing browser page and a full-width bottom panel. This is evidence of an accessible old guest session only; no version/boot identity was collected, so it is not identified as an image containing the current Plasma build.
- The current source adds the IFBA Aurorae decoration and its build integration, but the attached guest was not modified and no rebuilt ISO was available. The visible Firefox window did not expose the new Aurorae controls or frame. Therefore titlebar appearance, window state transitions, move/resize, application-specific decoration behavior, and resolution scaling remain unvalidated.
- `utmctl list` returned macOS Automation `OSStatus -1743` from the command-line session. The guest remained unchanged. The build host volume had 3.9 GB free, below the 30 GB build requirement in `BUILDING.md`; no ISO was generated for this change.
- No claims are made about live behavior in Dolphin, Konsole, Firefox, GTK client-side decorations, Wayland, or AMD64. Repeat those checks with an ISO containing this commit and record minimize, maximize, restore, close, move, and resize outcomes before treating the decoration as graphically accepted.

### Native Plasma Dock configuration — 2026-11-20

- The packaged bottom panel is configured in the native Plasma layout script as a centered `fit` panel, floating, 70 px tall, with `dodgewindows` visibility. It contains Kickoff, the icon-only task manager with pinned application desktop IDs, then the native Trash applet. No system tray or external dock is placed there.
- Ubuntu Resolute package file lists confirm the Thonny, GCompris, LibreOffice Writer desktop IDs and Plasma's task manager / Trash plugins. The build now fails if any configured dock launcher, task-manager metadata, or Trash plugin is absent in the assembled rootfs.
- The layout sets task grouping, manual launcher order, tooltips, and disables task hover effects by default while leaving the native applet configuration available to users. These are source/build checks only; no current-image session was available to test dock movement, pin/unpin, context menus, open-task indicators, keyboard use, smart hiding, multi-window grouping, visible width, app launching, or 64–76 px scaling.
- The UTM `Versao ARM` session available in this run was an older image; the current source was not rebuilt because the host had 4.6 GB free, below the documented 30 GB build requirement. No graphical acceptance is claimed for this Dock change.

## UTM validation attempt — 2026-11-21 16:58 UTC

- Requested test ISOs from the current source changes are not present: no newer matched release was generated. The only matched pair available is v0.3.2 from source commit `7d5b1507c028c3e7e6aca8237f548815c539ca38`; both manifests verify, but both predate the local NetworkManager, IFBA AI, Plasma and Konsole edits. Their `runtime_status` is `unvalidated`.
- `utmctl list` succeeded and reported `Versao ARM` (`B205B00C-8A75-471B-A335-D363CD7C4568`) started and `Linux` (`81D41120-662E-4342-90DC-42D3BD8242ED`) stopped. No start/stop, media change, or VM creation was performed.
- UTM UI automation failed before opening the application state: `SCStreamErrorDomain Code=-3811`, video/audio capture stream could not start. No VM wizard, guest console, or guest screenshot was available in this attempt.
- No boot, desktop, NetworkManager, DHCP, route, DNS, HTTPS, Wi-Fi, or Calamares test was performed. Do not infer runtime success from manifest verification.
- Manual follow-up requires a newly generated matched ISO pair containing the current source changes, then creating separate test VMs and selecting each ISO through UTM's file picker. Do not attach the older v0.3.2 images as evidence for these changes or alter the historical VMs.


## v0.3.3 UTM attempt — 2026-11-21 19:19 UTC

- **Artifacts:** v0.3.3 ARM64 and AMD64 were built from shared source commit `fedfa208f47a9ee54d4690a64d410c6af287cb45`. ARM64: 1,962,625,024 bytes, SHA-256 `e5ff90b8222e31aae53d66b26319879990ab03cab1a2e133c6332cdccc8aaaa7`. AMD64: 2,018,887,680 bytes, SHA-256 `326f5781dcccab0affdd2fb27d0f09b56c5c8ec871bdf3c3520039e569468d9e`. Both manifests and ISO structure verified; `latest/release-status.json` says `complete_pair: true`.
- **UTM inventory:** `utmctl status 81D41120-662E-4342-90DC-42D3BD8242ED` returned `stopped` (`Linux`); `utmctl status B205B00C-8A75-471B-A335-D363CD7C4568` returned `started` (`Versao ARM`). The UI showed the historical ARM VM as ARM64/QEMU, 6 GiB RAM, attached to v0.3.0. Neither VM was modified.
- **New ARM VM attempt:** UTM opened the native QEMU Linux wizard. Hardware was set to 4096 MiB, four CPU cores, display enabled and OpenGL disabled. The ISO Browse action caused CUA to return `noWindowsAvailable` for the macOS file picker. The wizard was canceled without saving; no test VM was created.
- **Exact manual selection paths:** in a new UTM QEMU Linux VM, choose **Boot from ISO image** > **Browse…** and select `/Users/leonardo/Documents/IFBA-OS/output/versions/v0.3.3/arm64/ifba-os-ubuntu-26.04-arm64-v0.3.3.iso`. For a separate emulated AMD64 test VM, select `/Users/leonardo/Documents/IFBA-OS/output/versions/v0.3.3/amd64/ifba-os-ubuntu-26.04-amd64-v0.3.3.iso`. Use a new virtual disk for each; do not select the disks or media of historical VMs.
- **Runtime status:** Neither architecture booted in this attempt. No guest screenshots were captured. Ethernet detection/management, DHCP, route, DNS, HTTPS, Wi-Fi, IFBA AI, Plasma rendering, Konsole and Calamares remain untested in v0.3.3 guests. Manifest and ISO checks do not substitute for these runtime tests.


## v0.3.4 UTM attempt — 2026-11-22 UTC

- **Artifacts:** Matched Ubuntu 26.04/Plasma 6.6 ARM64 and AMD64 ISOs were built from shared clean source commit `e7ebe4a27297a656517363162fd8454018ca7709`. ARM64 build ID `ifba-20261122T005234Z-arm64-e7ebe4a27297`, size 2,008,064,000 bytes, SHA-256 `2593fdc64986c3243a77c59d1e41c43b477cfb718e899220c77523770f4bfcd7`. AMD64 build ID `ifba-20261122T005542Z-amd64-e7ebe4a27297`, size 2,065,125,376 bytes, SHA-256 `25ecc7a64a7b10683263ab7254c69d79e39a412a0ed05f97cdd5c72e801b499c`. Both manifests report `source_dirty: false`; structural release checks passed and `output/latest/release-status.json` says `complete_pair: true`. Runtime is unvalidated for both.
- **UTM state observed:** The existing `IFBA OS` VM was already running as ARM64/QEMU/HVF with 4 CPUs and 6144 MiB RAM, shared NAT networking, and the v0.3.3 ARM64 ISO attached. It was left untouched. A separate unsaved ARM64 Linux VM wizard was prepared with QEMU, 4 CPUs, 4096 MiB RAM and boot-from-ISO selected.
- **Picker failure:** Activating **Browse…** returned the computer-use error `-10005: noWindowsAvailable`. The ISO field remained empty; no new VM was saved, no v0.3.4 ISO was attached, and neither architecture booted. No guest screenshot was captured. The previous live VM screen is not evidence for v0.3.4.
- **Manual action required:** In the currently open unsaved UTM wizard, click **Browse…** and select `/Users/leonardo/Documents/IFBA-OS/output/latest/arm64/ifba-os-ubuntu-26.04-arm64-v0.3.4.iso`, then finish creating a separate test VM (new virtual disk; at least 30 GiB). Do not alter the historical `IFBA OS` or `Linux` VMs. An AMD64 test requires its own suitable emulated VM and `/Users/leonardo/Documents/IFBA-OS/output/latest/amd64/ifba-os-ubuntu-26.04-amd64-v0.3.4.iso`.
- **Pending runtime checks:** Boot/splash and desktop screenshots, guest architecture/build identity, NetworkManager Ethernet ownership, DHCP/route/DNS/HTTPS, Wi-Fi if present, IFBA AI launch, Plasma visuals, Calamares installation to a VM disk, and post-install reboot remain untested for v0.3.4.
- **Archive note:** Older local ISO archives were removed at the owner’s explicit request. The v0.3.3 ARM64 ISO is the sole retained historical image because it is attached to the running historical VM; older release hashes remain in `ISO-RELEASES.md`.


## v0.3.5 UTM follow-up — 2026-11-22 UTC

- **New artifacts:** ARM64 `/Users/leonardo/Documents/IFBA-OS/output/latest/arm64/ifba-os-ubuntu-26.04-arm64-v0.3.5.iso` (2,008,068,096 bytes; SHA-256 `e2efd2c04c62a320b84c68ce46c3a68e11474819d55606230f000227e0efb0b3`) and AMD64 `/Users/leonardo/Documents/IFBA-OS/output/latest/amd64/ifba-os-ubuntu-26.04-amd64-v0.3.5.iso` (2,065,129,472 bytes; SHA-256 `d2a5f830d9b9cbe87d5f30bf6b26ba23110bc4a47134c16cdac599078f364b1f`). Both share source commit `03828a82d0ea178ca073dcc44f139c91778562c0`; manifests and ISO structure verified. Runtime status is `unvalidated` for both.
- **Observed historical VM:** UTM showed the existing ARM64 QEMU/HVF `IFBA OS` VM with 4 vCPUs and 6144 MiB RAM, still attached to `/Users/leonardo/Documents/IFBA-OS/output/versions/v0.3.3/arm64/ifba-os-ubuntu-26.04-arm64-v0.3.3.iso`. It was not reconfigured. `Display 1: virtio-gpu-pci` is disabled and the console says “Display output is not active.” This is a UTM display-output observation, not evidence of guest desktop content or failed Linux boot.
- **Manual action required:** In UTM create a separate ARM64 QEMU test VM, choose “Boot from ISO image,” click **Browse…**, and select the ARM64 v0.3.5 path above. The macOS picker had returned `noWindowsAvailable`, so the ISO is not attached and the VM must not be called configured. Use a new virtual disk (at least 30 GiB), 4 vCPUs and 4–6 GiB RAM. For independent AMD64 validation, create a separate x86_64 VM and select `/Users/leonardo/Documents/IFBA-OS/output/latest/amd64/ifba-os-ubuntu-26.04-amd64-v0.3.5.iso`.
- **Still pending for each architecture:** Actual boot result, screenshots of splash and desktop, guest build identity, visible top bar/dock/launcher, search shortcut, IFBA AI launch, Ethernet ownership and DHCP/route/DNS/HTTPS, Wi-Fi if exposed, and Calamares installation to a disposable VM disk. Do not use physical disks or historical VMs as install targets.

## Historical ARM64 VM observation — 2026-11-22 UTC

- The running `IFBA OS` UTM VM (`38953163-3A44-42CD-A675-920206D7B20F`) reported AArch64, 4 vCPUs, 6144 MiB RAM, VirtIO GPU, VirtIO Ethernet and shared NAT. Guest build metadata identified **v0.3.3**, source `fedfa208f47a9ee54d4690a64d410c6af287cb45`; this does not validate v0.3.5 or later source.
- A real UTM screen capture showed the IFBA lock screen. After an empty-password unlock, the desktop showed only the wallpaper, without the top panel or bottom Dock. The guest's `plasma-org.kde.plasma.desktop-appletsrc` contained only `[ScreenMapping]`, while `plasma-layout-applied-v2` existed. This is direct evidence that the first-session setup marked the layout applied without creating panels.
- `nmcli device status` reported `enp0s1` as `connected` through `IFBA OS Ethernet`. The guest reported IPv4 `192.168.64.3/24`, gateway `192.168.64.1` and DNS `192.168.64.1`. HTTPS was not tested because `curl` was absent. IFBA AI, Wi-Fi, Calamares and AMD64 were not tested in this observation.
- The source fix adds `--resetLayout` to `plasma-apply-lookandfeel` for new profiles and preserves a preexisting Plasma containment. It passed automated tests, but the repaired source has **not** been built into an ISO or tested in a fresh VM. The historical VM and its disk were not modified.

## Native desktop component replacement — 2026-11-22 (source only)

- The next-source layout replaces the custom aggregated Control Center with Plasma's native System Tray applets for NetworkManager, BlueDevil Bluetooth, audio, battery and notifications. The IFBA dark theme and accent remain the visual layer; each control opens its native popup rather than a single unified dashboard.
- The custom `org.ifbaos.controlcenter` source and build installation were removed because its private QML imports were never resolved in a running session. The build now asserts the plasmoid is absent and requires the native Bluetooth applet plugin.
- KScreenLocker uses the stock Plasma shell with the IFBA wallpaper. The custom `org.ifbaos.plasma` shell overlay and its QML package helper were removed. The builder migrates only the retired shell selector in the Live user's config and leaves other keys untouched; `/etc/skel` and system defaults select the stock shell.
- Source tests and syntax checks do not establish the rendered result. At the time this note was written the revision had not been built or observed in UTM; the source is now included in v0.3.7 below, which still has no guest screenshot, popup interaction, lock/unlock, multi-monitor, or installed-user persistence validation.

## v0.3.7 images — UTM follow-up pending — 2026-11-22 UTC

- ARM64 ISO: `/Users/leonardo/Documents/IFBA-OS/output/versions/v0.3.7/arm64/ifba-os-ubuntu-26.04-arm64-v0.3.7.iso` (2,021,965,824 bytes; SHA-256 `610289958067b1dac852ccc5d4d9b79f19bfcc3506563cd3bf43cb377140af55`).
- AMD64 ISO: `/Users/leonardo/Documents/IFBA-OS/output/versions/v0.3.7/amd64/ifba-os-ubuntu-26.04-amd64-v0.3.7.iso` (2,080,104,448 bytes; SHA-256 `1b3262f6dbe63bd4a4e35edd4a871c57bbdab5815ff9654fd092dadd9f377bcf`). Both were built from source commit `cb21dbbfe972c4f2cf5aafd300f51d308105e711`, structurally verified, and have runtime status `unvalidated`.
- UTM showed the existing ARM64 `IFBA OS` VM running with a v0.3.6 image filename. The backing path could not be read from its VM configuration; the VM was left untouched, and `output/latest/` remains at v0.3.6. Do not change the VM or replace any v0.3.6 media until its image path is confirmed and preserved.
- To test, create separate disposable ARM64 and AMD64 VMs, attach the corresponding versioned path above, and use new virtual disks. Capture actual boot and desktop screenshots. Test audio output/YouTube, decoration controls and IFBA AI, then inspect Ethernet ownership, DHCP, route, DNS and HTTPS. Do not infer those results from ISO structure checks.

## v0.3.8 VSCodium images — UTM pending — 2026-11-22 UTC

- ARM64: `/Users/leonardo/Documents/IFBA-OS/output/versions/v0.3.8/arm64/ifba-os-ubuntu-26.04-arm64-v0.3.8.iso` (2,151,831,552 bytes; SHA-256 `01b5cbe0938fb186588d699aeb16e01f38885da68e19e7d9afbe3a1af9fed7e1`).
- AMD64: `/Users/leonardo/Documents/IFBA-OS/output/versions/v0.3.8/amd64/ifba-os-ubuntu-26.04-amd64-v0.3.8.iso` (2,219,005,952 bytes; SHA-256 `d41b9a4b0b5acd6933477bc6c3362bb88f469391d36609d65863f4b4e34cd2dc`). Both share source commit `c9ec60405f4c0a560210cae34991c1354ced49e3` and structurally verified manifests.
- The ARM64 and AMD64 source build assertions confirm VSCodium `1.143.17232` is installed and the Thonny package absent. This is package/build evidence only; no guest was booted and no app launch or UI result is claimed.
- Use separate disposable UTM VMs with new virtual disks. Preserve the historical VM and its unknown v0.3.6 media path. Capture real screenshots and test VSCodium startup before accepting the integration.

## Estabilização do primeiro login e da mídia — 22/11/2026

- O checkout desta etapa não gerou nova mídia de produto. A VM `Linux` estava parada, e não havia mídia desta revisão para anexar. A prioridade continua sendo testar a próxima mídia candidata em VMs descartáveis ARM64 e AMD64. Mantenha os discos e as referências de mídia anteriores disponíveis.
- No Live, compare o build ID e hash da mídia, abra o desktop e confira `loginctl show-session <sessão> -p Type`. Espera-se Wayland. Verifique barra, Dock, wallpaper e `systemctl status casper-md5check`. Para ver o resultado do verificador Casper, leia `/run/casper-md5check.json`. Um checksum divergente pode gerar `result: fail` mesmo quando o processo retorna zero.
- No instalado, confirme o primeiro login manual com Plasma X11 pré-selecionado, a possibilidade de escolher Wayland e a persistência da escolha. Crie um segundo usuário descartável e verifique primeiro login, segundo login, wallpaper personalizado e a remoção voluntária de um painel. Verifique a configuração persistida e também as duas superfícies renderizadas.
- Antes desse ensaio, a verificação disponível em contêiner inclui `python3 tests/test_plasma_first_login.py` com Plasma 6.6, D-Bus e Xvfb. O teste usa diretórios temporários e observa os containments em execução e no arquivo KConfig. O ensaio X11 isolado não valida SDDM, Calamares, Wayland nem composição gráfica no UTM ou no hardware.

## Etapa 07 — Login e bloqueio — 22/11/2026

- **Sessão convencional em laboratório ARM64:** Ubuntu 26.04 com Plasma 6.6.7, SDDM real em Xvfb e PAM da distribuição. A senha incorreta exibiu falha e manteve o greeter. A senha correta iniciou Plasma X11. O KScreenLocker bloqueou essa sessão, recusou a senha incorreta e a senha correta devolveu o acesso ao mesmo processo `plasmashell`.
- **Live em UTM:** VM descartável `IFBA OS Etapa 07 Lab`, ARM64, Live v0.3.8 (fonte `c9ec60405f4c0a560210cae34991c1354ced49e3`). A configuração visual e o JPEG desta etapa foram sobrepostos no rootfs e no perfil Live de teste. A sessão usava Wayland. Após pausar e retomar a VM no UTM, o ID de boot e o processo `plasmashell` eram os mesmos e o D-Bus ainda indicava bloqueio. A senha incorreta foi recusada e a correta fez `GetActive` retornar falso.
- **Pendências:** O RTC virtual recusou a programação de um alarme (`Invalid argument`). Esse ensaio cobre a retomada pelo UTM. A suspensão interna do Linux, a instalação pelo Calamares, o reboot da mídia desta revisão e o runtime AMD64 seguem sem validação. Nenhuma nova ISO foi gerada.

## Etapa 08 — Validação final — 22/11/2026

A VM descartável ARM64 iniciou a mídia histórica 0.3.8 (`c9ec60405f4c0a560210cae34991c1354ced49e3`). O ensaio visual em Wayland aplicou os arquivos atuais na sessão Live e verificou uma barra superior, um dock flutuante, o wallpaper de Jacobina, a paleta do desktop e o aviso de demonstração do IFBA AI. A renderização usou llvmpipe a 1280×800 e escala de 100%. O boot da nova fonte, o Calamares e o boot AMD64 permanecem pendentes. Consulte o [relatório da Etapa 08](FINAL-VALIDATION.md) para a comparação e a matriz completa.

## Revisão visual e IFBA AI no Live — 22/11/2026

Em Ubuntu 26.04 ARM64, usei um contêiner descartável com Plasma 6.6.7, KWin X11, Xvfb e renderização por software. Em uma sessão nova, o Plasma criou a barra de 36 px com busca Milou e o dock flutuante de 68 px com gerenciador de tarefas e lixeira nativos. O Dolphin exibiu a seleção e as pastas verdes em sua interface Breeze. O Konsole exibiu a marca institucional em Sixel e os dados reais da sessão. A renderização de teste usa a decoração do KDE, com os botões coloridos à esquerda. Parte dos lançadores do dock aparece com ícones genéricos porque seus aplicativos da ISO estavam ausentes no contêiner.

A abertura pelo lançador principal do IFBA AI mostrou a tela inicial redesenhada. Com o serviço D-Bus e o marcador Live reais no laboratório, uma conversa recebeu uma resposta local, o histórico foi limpo e a exportação foi recusada. A suíte executou o caminho NVIDIA com um cliente simulado e verificou que a chave temporária passou ao cliente, sem uso do cofre ou criação de arquivos de conversa. A inferência NVIDIA autenticada e os efeitos com aceleração gráfica aguardam ensaio em uma mídia candidata.

### Ajuste às referências de desktop, IFBA AI, Dolphin e Konsole — 22/11/2026

A revisão visual foi renderizada no laboratório Ubuntu 26.04 ARM64, Plasma 6.6.7, KWin X11 e Xvfb. O desktop manteve a foto de Jacobina e apresentou o menu de aplicativos, busca, dock flutuante e lixeira. O IFBA AI abriu no modo Live com a marca no centro, a barra lateral e o cabeçalho GTK integrado. O Dolphin mostrou a grade com pastas verdes em fundo carvão. O Konsole exibiu o tom verde translúcido, o logo em Sixel, as informações reais da sessão e os controles do KWin à direita. Os perfis novos recebem a ordem dos controles do KWin pelos padrões do KConfig. O empacotamento deixou de iniciar o script que migrava essa ordem a cada perfil.

Em relação aos mockups, o dock usa os ícones dos aplicativos fornecidos pelo sistema. Na sessão de laboratório, os aplicativos ausentes aparecem com ícones genéricos. No terminal, o Sixel produziu fundo preto atrás do símbolo e os dados exibidos correspondem ao laboratório. A referência de wallpaper para o desktop continua sendo a foto de Jacobina. As capturas desta rodada correspondem a uma sessão de teste Linux em contêiner. Boot e renderização acelerada da revisão em mídia de instalação permanecem pendentes.

## Animação Plymouth do vídeo fornecido — 22/11/2026

O FFmpeg gerou 121 quadros de 960×540 a 12 FPS no laboratório Ubuntu 26.04 ARM64. O Plymouth real, iniciado com `quiet splash` e renderizador X11, mostrou quadros diferentes em três momentos e exibiu o prompt de desbloqueio sobre a animação escurecida. A inspeção de um initramfs de teste do Ubuntu confirmou os 121 quadros, o script, o plugin e o link do tema padrão. O módulo `grubcfg` do Calamares 3.3.14 foi exercitado com um destino temporário e detectou o cenário de Plymouth instalado, gerando `quiet splash` e preservando o parâmetro existente.

O ensaio verificou o fluxo gráfico e de empacotamento isoladamente. Boot UTM por uma nova ISO, pós-instalação e boot AMD64 seguem pendentes.

## 12/12/2026 — Live ARM64 v0.3.9 e sobreposição do chat

UTM Linux 2 iniciado com `utmctl start 'Linux 2' --disposable`, macOS ARM64, 4 vCPU, 6144 MiB, virtio-gpu-pci, Wayland confirmado por loginctl. Virtual-1 1280×800, 100%. A própria sessão reportou `ifba-20261123T191329Z-arm64-ad86608ad63a`, fonte `ad86608ad63a67396099bec71383f33361fbb98e`. Mídia `output/versions/v0.3.9/arm64/ifba-os-ubuntu-26.04-arm64-v0.3.9.iso`, SHA-256 `e7aea78c08f48af1eae5d1e0cef0f70d8649846e73852671d924b17a597142e2`, 2148212736 bytes. Boot observado até Plasma, dois painéis, fundo e boas-vindas. Sem instalação. O painel desta mídia ainda usa o estilo anterior.

Uma coleta inicial com boas-vindas aberta, sem interação, antes da sobreposição. systemd-analyze indicou 13,020 s de kernel e 20,310 s de userspace, total 33,330 s. graphical.target em 15,794 s de userspace. Tempo até interação não cronometrado. Em 30,11 s, CPU ocupada agregada 0,67% e média MemTotal menos MemAvailable 2068042 KiB (1,97 GiB), total visível 6040292 KiB. Amostra exploratória próxima do login, sem comparação posterior.

Em /tmp na sessão descartável, foram carregados módulos Python e CSS por PYTHONPATH, caminho de STYLE e unidades temporárias de usuário. Em 0280524, cores GTK do perfil sobrepunham o chat e o Dock encobria a base a 150%. Com arquivos de AI correspondentes a `0df69b26f855912c0de370cf63ec67bc0f23647e`, 12 testes do módulo test_ai_preview passaram no guest. Capturas UTM da tela inicial em 100/125/150% mostraram controles e rodapé visíveis. A 150%, digitação de Python e Enter produziram resposta de demonstração com bloco de código, estado concluído e histórico após reabrir a janela. Serviço de sessão e D-Bus reais, sem chave. As unidades temporárias não exercitam o sandbox instalado nem o lançador original.

A 100%, cronômetro monotônico do host da invocação de utmctl até o fim de uma captura UTM, uma tentativa por app. Inclui atraso deliberado e transporte. Limites superiores para presença visual, sem medir prontidão, primeiro frame ou desempenho comparativo.

| Ação | Espera programada | Observação |
|---|---:|---|
| Reiniciar chat sobreposto, daemon ativo | 1 s | Visível em até 1,477 s |
| PlasmaShell.activateLauncherMenu via qdbus6 | 0,65 s | Kickoff aberto em até 1,002 s |
| systemd-run --user dolphin | 1,5 s | Pasta inicial em até 1,895 s |
| systemd-run --user systemsettings | 2 s | Configurações rápidas em até 2,404 s |
| systemd-run --user firefox about:blank | 4 s | Ausente na captura de 4,305 s. Boas-vindas observadas mais tarde, sem aceitar termos |

AMD64 v0.3.9 `ifba-20261123T192224Z-amd64-ad86608ad63a`, mesma fonte. SHA-256 `be16376c65a7644754a3dc9c9eea91b3793fac1f67f4f5c3888d5017849613f0`, 2215518208 bytes. Hash e tamanho de ambas as mídias conferem com os manifestos. Não há VM AMD64 registrada. Sem boot AMD64 ou nova mídia com correções. Manifestos históricos preservados.

### Protocolo de repetição

1. Conferir SHA-256 no host e ifba-os-version no guest. Registrar RAM, vCPU, GPU, modo Live ou instalado, loginctl e kscreen-doctor -o. Isolar cada combinação de arquitetura e sessão.
2. Cronometrar do início da VM até Kickoff aceitar pesquisa por teclado. Separar systemd-analyze. Repetir a coleta inicial com boas-vindas e, em ensaio separado, aguardar 120 s após login e executar `python3 tools/desktop_baseline.py` dentro do guest. CPU exclui idle e iowait. Repetir cinco boots por revisão nas mesmas condições.
3. Em 1280×800, 1366×768 e 1920×1080, repetir 100/125/150%. Medir primeiro frame e controle utilizável por gravação autorizada em perfil de teste. Separar primeira abertura de reaberturas, mediana e faixa. Conferir teclado, Escape, foco, Orca, contraste, animação zero, menus, notificações e janelas maximizadas. Repetir X11 sem composição quando disponível.
4. No AI, separar demo, mock e provedor. Registrar apenas tempos até primeiro delta, conclusão e cancelamento. Nunca coletar chaves ou transcrições.

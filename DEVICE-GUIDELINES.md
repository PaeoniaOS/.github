**English** | [简体中文](DEVICE-GUIDELINES.zh-CN.md)

# Device Porting Guidelines & Support Stages

Devices indexed in [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) (phones, tablets, laptops/PCs, SBCs) are labeled `Stage 0` through `Stage 4` based on real-hardware verification.

## Hardware Safety Prerequisites

- **Read-only calibration & modem partitions (required where present)**: Apply `ro,norecovery` read-only mount protection to `persist`, `modem`, `nv`, and factory calibration partitions before userland starts.
- **OLED burn-in protection (recommended)**: Cut panel power (`BRI=0`) on unattended screen-off runs.
- **Thermal & charge bypass (recommended)**: Enable thermal current limiting or charge bypass (such as an `80%` threshold where hardware supports it) during soak tests.

## Support Stages

| Stage | Milestone | Verification Criteria | Tooling |
| :--- | :--- | :--- | :--- |
| **Stage 0: Early Bring-up** | First kernel + PID1 logs captured; rollback works. | `misc` ring buffer, UART/Ethernet console, or ConfigFS `USB ACM` log + tested stock rollback. | `PaeoniaOS/core` (`early-bringup`) |
| **Stage 1: Minimal Boot** | Kernel runs OHOS IPC, `switch_root` mounts rootfs, shell / `hdc` works. | GKI ABI checks pass (if GKI target); calibration/modem partitions stay under `ro,norecovery` read-only mount protection. | `PaeoniaOS/gki-sdk` + Route A (Pure OSS) |
| **Stage 2: Graphical Bring-up** | Native display, input (touch or keyboard/touchpad), networking, Mesa or CPU rendering. | DRM/KMS atomic commit works with Mesa (`PanVK`/`Turnip`/`RADV`/`ANV`/`Freedreno`/`PowerVR`) or software fallback. | Generic `DRM/KMS VDI` + `PaeoniaOS/mesa-ohos` |
| **Stage 3: Hardware Adaptation** | Hardware GPU (`Hybris` or open driver), media, audio, connectivity, and peripherals work; `device.yaml` valid. | `paeonia-builder validate-device` passes; zero proprietary binaries in Git history. | `PaeoniaOS/core` + `PaeoniaOS/builder` + `PaeoniaOS-Devices/*` |
| **Stage 4: Daily-Driver Ready** | `SELinux Enforcing=1` (`neverallow == 0`), deep sleep (`mem`/`s2idle`) `< 1% CPU` idle, cold boots pass. | `getenforce == Enforcing`, `neverallow == 0`, soak sleep and multi-subsystem regression green. | `enforcing-boot-guard` + `perf_daemon` |

## Archival Policy

- A registered port with **no maintainer updates for 6 consecutive months** and unresolved boot, SELinux, or stability regressions is marked `Archived / Seeking Maintainer` in `PaeoniaOS/devices` and `PaeoniaOS/docs`.
- Any contributor with the hardware can revive an archived port by re-verifying the regression checklist and opening a takeover PR.

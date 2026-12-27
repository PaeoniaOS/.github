**English** | [简体中文](https://github.com/PaeoniaOS/.github/blob/main/profile/README.zh-CN.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" width="320" alt="PaeoniaOS" />
  </picture>
</p>

<p align="center">
  <strong>Bringing HarmonyOS to more devices</strong>
</p>

<p align="center">
  <a href="https://paeoniaos.com/">Documentation</a> |
  <a href="https://github.com/PaeoniaOS/devices">Supported Devices</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md">Compliance Policy</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.md">Porting Guidelines</a>
</p>

> **Project Scope & Compliance**: **Bringing HarmonyOS to more devices.** PaeoniaOS is **not a standalone operating system**; it is an open-source project porting HarmonyOS & OpenHarmony to non-native hardware (BSP, verification, recovery, and tooling). Currently under active development with zero proprietary firmware or prebuilt commercial images hosted; see [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

---

## 1. Scope & Dual-Organization Structure

**Bringing HarmonyOS to more devices.** **PaeoniaOS is not a standalone operating system or distribution.** It is an open-source porting project providing hardware adaptation layers (BSP), kernel verification tools, graphical recovery, and testing tooling for running **HarmonyOS & OpenHarmony** on non-native ARM64 and x86_64 hardware (including `VDI`/`HDI` display, audio, and media interfaces, Linux 6.x GKI-compatible kernel patch stacks, in-process GPU bridges, and low-overhead container tooling). Target platforms (including Xiaomi `XRING`, HiSilicon `Kirin`, Qualcomm `Snapdragon`, MediaTek `Dimensity`, and Rockchip) can either reuse local device-owned firmware without redistribution or run open-source drivers and firmware.

To keep core porting and tooling code separate from device-specific maintenance, repositories are split across two GitHub organizations:

1. **[`PaeoniaOS`](https://github.com/PaeoniaOS) (Porting Core & Tooling — 8 Repositories)**: Cross-silicon runtime, graphical recovery engine, declarative build tooling, GKI kernel verification SDK, device registry, optional multi-license plugin collection, documentation portal, and community policies.
2. **[`PaeoniaOS-Devices`](https://github.com/PaeoniaOS-Devices) (Silicon & Device Porting)**: Per-silicon userspace hardware adaptation (`<vendor>-<soc>-bsp`, `Apache-2.0`) and pure-source kernel/DeviceTree (`<vendor>-<soc>-kernel`, `GPL-2.0-only`) repositories managed by dedicated silicon teams. Multiple devices sharing one SoC share a single `bsp` (using `profiles/<vendor>/<codename>/`) and a single `kernel` repository on `main`.

---

## 2. Two Porting Approaches

| Dimension | Approach A: Pure Open-Source OpenHarmony Base | Approach B: Local BYOF Firmware Synthesis |
| :--- | :--- | :--- |
| **System Source** | Built directly on upstream open-source `OpenHarmony` (`Apache-2.0`) as a base system for early bring-up and open driver development. Specification CLI lives in [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder); automated build recipes and CI preview builds are tracked on the roadmap. | Synthesized **locally on the user's computer** by combining read-only firmware partitions from the user's own unlocked device (**BYOF**, Bring Your Own Firmware) with PaeoniaOS open-source adaptation layers via [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder). |
| **Distribution Policy** | **100% Open Source (`Apache-2.0`)**, built from public sources with zero proprietary binaries. | **Zero proprietary firmware hosted by PaeoniaOS**. Only open-source tooling and declarative `device.yaml` manifests are published. |
| **Target Use Case** | Early boot bring-up, kernel verification, DRM/KMS display, open-source Mesa graphics (`PanVK` / `Turnip`), and open firmware/driver development. Note: commercial HarmonyOS HAPs and closed-source HMS Core cannot run directly. | Full hardware enablement for `OpenHarmony / HarmonyOS` ports reusing local device firmware (`bind-mount` preferred over repacking `system.img`; bounded by unlocked BL and `OUCS 631008` / `DCM 12000012`). |

Major effort pivots to pure-OSS `ohos-oss` once at least 2 of 3 objective criteria are met (`>= 2/3`): (1) open-source compatibility layer covers mainstream daily-driver apps (can stably run core daily apps), (2) open-source `window_scene_board` and system application suite reach community-sustainable maintainability, and (3) local BYOF synthesis becomes unsustainable due to upstream constraints (or the open-source stack reaches parity with consumer-grade experience).

---

## 3. Repository Overview

| Repository | License | Role |
| :--- | :--- | :--- |
| [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) | `MIT` | Organization frontpage, compliance policy, porting guidelines, brand assets, templates, and shared CI. |
| [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) | `CC-BY-4.0` | Bilingual VitePress documentation portal, porting guide, and architecture docs. |
| [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) | `Apache-2.0` | Cross-platform core runtime, graphics bridges, and common system components. |
| [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | `Apache-2.0` | Declarative device schema, validator, BYOF synthesis planner, and `fs-tools`. |
| [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) | `MIT` | Pure-Python GKI 6.x kernel ABI, KMI, KCFI, BTF, and DeviceTree verification toolkit. |
| [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) | `Apache-2.0` | Supported device registry and declarative device manifests. |
| [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) | Multi-license | Optional standalone feature plugins with per-plugin license isolation. |
| [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) | `Apache-2.0` | Cross-silicon graphical recovery engine, `HDC Sideload`, `Fastbootd`, and boot control core. |

Silicon-specific hardware adaptation (`*-bsp`) and kernel/DeviceTree (`*-kernel`) repositories live in **[`PaeoniaOS-Devices`](https://github.com/PaeoniaOS-Devices)**, with device status indexed in [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices). To propose a new silicon family or device port, review [`DEVICE-GUIDELINES.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.md) and open a **New Device Intake** issue in [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github/issues).

---

## 4. `16+1` Active Public Repositories & PR Routing Quick Reference

Combining **`16+1` active exported public repositories** (`8` `PaeoniaOS` + `3` exported `PaeoniaOS-Devices` + `5` exported `Hi-Jiajun` + `1` companion `Hi-Jiajun/mt6639-wifi7-dijun`, plus `2` HiSilicon Charlotte Stage 1 source repositories `hisilicon-charlotte-{bsp,kernel}` totaling **19 GitHub public repositories**; former `PaeoniaOS/uniodeck` transitioned to private maintenance):

<p align="center">
  <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/ecosystem-map.svg" width="960" alt="PaeoniaOS 19-Repository Architecture" />
</p>

<p align="center">
  <a href="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/ecosystem-map.svg">View full-size SVG diagram</a>
</p>

| What You Want to Do | Target Public Repository | License | Primary Focus |
| :--- | :--- | :--- | :--- |
| **Org policies, shared CI, or brand assets** | [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) | `MIT` | Frontpage, compliance rules, reusable gates |
| **Bilingual docs, guides, diagrams, or `llms.txt`** | [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) | `CC-BY-4.0` | 32 EN/ZH topic pairs, [Changelog](https://paeoniaos.com/community/changelog), [Roadmap](https://paeoniaos.com/community/roadmap) |
| **Cross-silicon PID1, Sidecar, GPU bridge, Container** | [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) | `Apache-2.0` | `early-bringup`, `sidecar-runtime`, `hybris-bridge`, `device-parts` |
| **`paeonia-builder` CLI, schema, `fs-tools`, `hotbind`** | [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | `Apache-2.0` | Device validation, Approach A/B planning, unified 16-worker EROFS |
| **Pure-Python GKI 6.x ABI/KMI/KCFI/BTF/DTBO checks** | [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) | `MIT` | 9 standalone verification CLI tools |
| **Register a supported device (`device.yaml`)** | [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) | `Apache-2.0` | `devices/<vendor>/<codename>/` board manifests |
| **Chipset-agnostic graphical recovery (`20` modules)** | [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) | `Apache-2.0` + `MIT` | LVGL v9.2 UI, `rec_charger`, `rec_boot_ctrl`, `Fastbootd`, `HDC` |
| **Optional copyleft / mixed-license plugins** | [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) | Multi-license | Mere-aggregation plugins (such as `cb1-hdr`) |
| **Silicon org governance & team rules** | [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github) | `MIT` | Per-SoC team onboarding & repo conventions |
| **XRING O1 HALs, `recovery-platform`, `dijun` profile** | [`PaeoniaOS-Devices/xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp) | `Apache-2.0` | 12 shared HALs, 10 host-tested recovery bindings (25 files), `dijun` Day-0 `Enforcing=1` |
| **XRING O1 Linux 6.18 OpenHarmony patches & `.ko`** | [`PaeoniaOS-Devices/xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) | `GPL-2.0-only` | Kernel patch stacks, USB/DP overlays, custom `.ko` |
| **Kirin 9000C / Qingyun L420x PC userspace BSP** | [`PaeoniaOS-Devices/hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) | `Apache-2.0` | Stage 1 CPU/DRM live frames (`drm-query`/splash/sw-desktop), SSH/SCP primary, `/dev/sdd7`; native OHOS desktop blocked at `SA10`; GPL-3.0 HDI VDI excluded |
| **Kirin 9000C kernel baseline & optional `ION` `.ko`** | [`PaeoniaOS-Devices/hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) | `GPL-2.0-only` | Unmodified stock UOS `5.10.97-arm64-desktop-full` (empty patch series), config fragment & optional `ion_compat.c`; `GPU/HVGR: Not started` |
| **OS-neutral XRING O1 K-track kernel modules** | [`Hi-Jiajun/xiaomi-xring-o1-kernel-modules`](https://github.com/Hi-Jiajun/xiaomi-xring-o1-kernel-modules) | `GPL-2.0-only` | 6.18 modules, sibling modules, KUnit & L1-L3 gates |
| **OS-neutral XRING O1 U-track userspace drivers** | [`Hi-Jiajun/xiaomi-xring-o1-user-drivers`](https://github.com/Hi-Jiajun/xiaomi-xring-o1-user-drivers) | `Apache-2.0` / `Apache-2.0 OR MIT` (`modem-gpl2/` `GPL-2.0-only`) | VPU, NPU, BattSecret, CDI & IPC-isolated `modem-gpl2/` |
| **Zero-blob F-track firmware safety tools (`F-1`..`F-3`)** | [`Hi-Jiajun/xiaomi-xring-o1-firmware`](https://github.com/Hi-Jiajun/xiaomi-xring-o1-firmware) | `Apache-2.0 OR MIT` | `cirrus-csdsp`, `vdsp-xrp`, `isp-overlay` (zero OEM blobs) |
| **`dijun` pure-text DeviceTree (`5` branches)** | [`Hi-Jiajun/xiaomi-dijun-devicetree`](https://github.com/Hi-Jiajun/xiaomi-dijun-devicetree) | `GPL-2.0-only` | `base.dts` + 8 `dtbo/*.dts`, `dt-bindings/xring/`, KMI symvers |
| **Native kernel policy gate & 4D runtime broker (`OmniSU`)** | [`Hi-Jiajun/OmniSU`](https://github.com/Hi-Jiajun/OmniSU) | `GPL-2.0-only` + `Apache-2.0` | Isolated `kmod/` policy gate & `userspace/` broker |
| **MT6639 Wi-Fi 7 / 6GHz EHT / LE Audio research** | [`Hi-Jiajun/mt6639-wifi7-dijun`](https://github.com/Hi-Jiajun/mt6639-wifi7-dijun) | `GPL-3.0` | Wireless study across `dijun`, `violin`, and `jinghu` |

See the dedicated [Open-Silicon K/U/F Tracks](https://paeoniaos.com/architecture/open-silicon-tracks) and [Quickstart & Repository Map](https://paeoniaos.com/guide/getting-started) guides on the docs portal.

---

## 5. Community Channels

- **GitHub Discussions**: [`PaeoniaOS/.github/discussions`](https://github.com/PaeoniaOS/.github/discussions)
- **QQ Group**: `913205784`
- **Brand Assets**: [`brand/BRAND.md`](https://github.com/PaeoniaOS/.github/blob/main/brand/BRAND.md) (Wordmark set in HarmonyOS Sans, Huawei Free Commercial License; zero `.ttf` files redistributed)
- **Sponsorship**: [Voluntary personal tip to maintainer `@Hi-Jiajun` (`KiLiminal`)](https://github.com/Hi-Jiajun/Hi-Jiajun) (under the profile README sponsorship dropdown; non-org personal account)

---

## 6. Acknowledgements

PaeoniaOS builds on and acknowledges the following open-source projects and community efforts:

- **OpenHarmony Project** (`Apache-2.0`) — core OS architecture, HDI/VDI specifications, and system service contracts.
- **Linux Kernel & AOSP** (`GPL-2.0-only` / `Apache-2.0`) — kernel subsystems, DRM/KMS, `DMA-BUF`, ConfigFS, and UAPI contracts.
- **Mesa 3D (`PanVK` / `Turnip` / `Zink`)** (`MIT`) — open-source Vulkan and OpenGL graphics drivers.
- **`libhybris`** (`Apache-2.0`) — foundational design inspiration for bridging Bionic libraries across C runtimes.
- **`ljlVink/haucet`** (`GPL-3.0-only`, [`github.com/ljlVink/haucet`](https://github.com/ljlVink/haucet)) — external optional read-only unpacker tool (never bundled, redistributed, or relicensed by PaeoniaOS).
- **`Waydroid 1.6.3` / `Lepton` / `Redroid` & `hapsigner-rs` (`MIT`)** — Phase-2 open-source container and signing references.
- **`AnyHarmonyOS` & `AnyHarmonyOSNext`** — early community porting explorations in non-invasive multi-stage boot and compatibility layers.

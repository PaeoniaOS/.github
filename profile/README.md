**English** | [简体中文](https://github.com/UniOHOS/.github/blob/main/profile/README.zh-CN.md)

<p align="center">
  <img src="https://raw.githubusercontent.com/UniOHOS/.github/main/brand/logo.svg" width="88" height="88" alt="UniOHOS Emblem" />
</p>

<h1 align="center">UniOHOS</h1>

<p align="center">
  <strong>Open-Source Community for OpenHarmony Ecosystem Porting & Multi-Platform Hardware Adaptation</strong>
</p>

<p align="center">
  <a href="https://uniohos.github.io/docs/">Documentation</a> |
  <a href="https://github.com/UniOHOS/devices">Supported Devices</a> |
  <a href="https://github.com/UniOHOS-Devices">UniOHOS-Devices</a> |
  <a href="https://github.com/UniOHOS/.github/blob/main/LEGAL.md">Compliance Policy</a> |
  <a href="https://github.com/UniOHOS/.github/blob/main/DEVICE-GUIDELINES.md">Porting Guidelines</a>
</p>

> **Early Development & Compliance**: UniOHOS is under active development and interfaces may change. Public repositories contain source code, recipes, and documentation only (no proprietary firmware or prebuilt commercial images); see [`LEGAL.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.md) for full compliance and non-affiliation terms.

---

## 1. Scope & Dual-Organization Structure

**UniOHOS** develops open-source hardware adaptation layers (`VDI`/`HDI` display, audio, and media interfaces, Linux 6.x GKI-compatible kernel patch stacks, in-process GPU bridges, and low-overhead container tooling) for porting **OpenHarmony** across ARM64 and x86_64 devices. Target platforms (including Xiaomi `XRING`, HiSilicon `Kirin`, Qualcomm `Snapdragon`, MediaTek `Dimensity`, and Rockchip) can either reuse local device-owned firmware without redistribution or run open-source drivers and firmware.

To keep core platform code separate from device-specific maintenance, repositories are split across two GitHub organizations:

1. **[`UniOHOS`](https://github.com/UniOHOS) (Core Platform — 9 Repositories)**: Cross-silicon runtime, graphical recovery engine, declarative build tooling, GKI kernel verification SDK, host device testing & forensic workbench, device registry, optional multi-license plugin collection, documentation portal, and community policies.
2. **[`UniOHOS-Devices`](https://github.com/UniOHOS-Devices) (Silicon & Device Porting)**: Per-silicon userspace hardware adaptation (`<vendor>-<soc>-bsp`, `Apache-2.0`) and pure-source kernel/DeviceTree (`<vendor>-<soc>-kernel`, `GPL-2.0-only`) repositories managed by dedicated silicon teams. Multiple devices sharing one SoC share a single `bsp` (using `profiles/<vendor>/<codename>/`) and a single `kernel` repository on `main`.

---

## 2. System Build Directions

| Dimension | Approach A: Pure Open-Source OpenHarmony Base | Approach B: Local BYOF Firmware Synthesis |
| :--- | :--- | :--- |
| **System Source** | Built directly on upstream open-source `OpenHarmony` (`Apache-2.0`) as a base system for early bring-up and open driver development. Specification CLI lives in [`UniOHOS/builder`](https://github.com/UniOHOS/builder); automated build recipes and CI preview builds are tracked on the roadmap. | Synthesized **locally on the user's computer** by combining read-only firmware partitions from the user's own unlocked device (**BYOF**, Bring Your Own Firmware) with UniOHOS open-source adaptation layers via [`UniOHOS/builder`](https://github.com/UniOHOS/builder). |
| **Distribution Policy** | **100% Open Source (`Apache-2.0`)**, built from public sources with zero proprietary binaries. | **Zero proprietary firmware hosted by UniOHOS**. Only open-source tooling and declarative `device.yaml` manifests are published. |
| **Target Use Case** | Early boot bring-up, kernel verification, DRM/KMS display, open-source Mesa graphics (`PanVK` / `Turnip`), and open firmware/driver development. | Full hardware enablement for `OpenHarmony / HarmonyOS` ports reusing local device firmware (GPU bridge, VPU/NPU/ISP/RIL Sidecar, and Android Container (Option-1 native runtime integration, R3.5.2 baseline)). |

---

## 3. Repository Overview

| Repository | License | Role |
| :--- | :--- | :--- |
| [`UniOHOS/.github`](https://github.com/UniOHOS/.github) | `MIT` | Organization frontpage, compliance policy, porting guidelines, brand assets, templates, and shared CI. |
| [`UniOHOS/docs`](https://github.com/UniOHOS/docs) | `CC-BY-4.0` | Bilingual VitePress documentation portal, porting guide, and architecture docs. |
| [`UniOHOS/core`](https://github.com/UniOHOS/core) | `Apache-2.0` | Cross-platform core runtime, graphics bridges, and common system components. |
| [`UniOHOS/builder`](https://github.com/UniOHOS/builder) | `Apache-2.0` | Declarative device schema, validator, BYOF synthesis planner, and `fs-tools`. |
| [`UniOHOS/gki-sdk`](https://github.com/UniOHOS/gki-sdk) | `MIT` | Pure-Python GKI 6.x kernel ABI, KMI, KCFI, BTF, and DeviceTree verification toolkit. |
| [`UniOHOS/devices`](https://github.com/UniOHOS/devices) | `Apache-2.0` | Supported device registry and declarative device manifests. |
| [`UniOHOS/plugin`](https://github.com/UniOHOS/plugin) | Multi-license | Optional standalone feature plugins with per-plugin license isolation. |
| [`UniOHOS/recovery`](https://github.com/UniOHOS/recovery) | `Apache-2.0` | Cross-silicon graphical recovery engine, `HDC Sideload`, `Fastbootd`, and boot control core. |
| [`UniOHOS/uniodeck`](https://github.com/UniOHOS/uniodeck) | `Apache-2.0` | Cross-platform OpenHarmony / HarmonyOS device testing, live mirroring, log forensics, and lease-gated automation workbench. |

Silicon-specific hardware adaptation (`*-bsp`) and kernel/DeviceTree (`*-kernel`) repositories live in **[`UniOHOS-Devices`](https://github.com/UniOHOS-Devices)**, with device status indexed in [`UniOHOS/devices`](https://github.com/UniOHOS/devices). To propose a new silicon family or device port, review [`DEVICE-GUIDELINES.md`](https://github.com/UniOHOS/.github/blob/main/DEVICE-GUIDELINES.md) and open a **New Device Intake** issue in [`UniOHOS/.github`](https://github.com/UniOHOS/.github/issues).

---

## 4. 20-Repository Ecosystem Panorama & PR Routing Quick Reference

Combining `UniOHOS` (`9` core repos), `UniOHOS-Devices` (`5` public silicon repos), and `@Hi-Jiajun`'s OS-neutral open-silicon `K/U/F` & companion track (`6` public repos), the complete open ecosystem spans **20 public repositories**:

<p align="center">
  <img src="https://raw.githubusercontent.com/UniOHOS/.github/main/brand/ecosystem-map.svg" width="960" alt="UniOHOS 20-Repository Ecosystem Panorama" />
</p>

<p align="center">
  <a href="https://raw.githubusercontent.com/UniOHOS/.github/main/brand/ecosystem-map.svg">View full-size SVG diagram</a>
</p>

| What You Want to Do | Target Public Repository | License | Primary Focus |
| :--- | :--- | :--- | :--- |
| **Org policies, shared CI, or brand assets** | [`UniOHOS/.github`](https://github.com/UniOHOS/.github) | `MIT` | Frontpage, compliance rules, reusable gates |
| **Bilingual docs, guides, diagrams, or `llms.txt`** | [`UniOHOS/docs`](https://github.com/UniOHOS/docs) | `CC-BY-4.0` | 28 EN/ZH topic pairs, [Changelog](https://uniohos.github.io/docs/community/changelog), [Roadmap](https://uniohos.github.io/docs/community/roadmap) |
| **Cross-silicon PID1, Sidecar, GPU bridge, Container** | [`UniOHOS/core`](https://github.com/UniOHOS/core) | `Apache-2.0` | `early-bringup`, `sidecar-runtime`, `hybris-bridge`, `device-parts` |
| **`uniohos-builder` CLI, schema, `fs-tools`, `hotbind`** | [`UniOHOS/builder`](https://github.com/UniOHOS/builder) | `Apache-2.0` | Device validation, Approach A/B planning, 64KB EROFS |
| **Pure-Python GKI 6.x ABI/KMI/KCFI/BTF/DTBO checks** | [`UniOHOS/gki-sdk`](https://github.com/UniOHOS/gki-sdk) | `MIT` | 9 standalone verification CLI tools |
| **Register a supported device (`device.yaml`)** | [`UniOHOS/devices`](https://github.com/UniOHOS/devices) | `Apache-2.0` | `devices/<vendor>/<codename>/` board manifests |
| **Chipset-agnostic graphical recovery (`19` modules)** | [`UniOHOS/recovery`](https://github.com/UniOHOS/recovery) | `Apache-2.0` + `MIT` | LVGL v9.2 UI, `rec_charger`, `rec_boot_ctrl`, `Fastbootd`, `HDC` |
| **Host mirroring, 60s GOP forensics, `LeaseGate`, MCP** | [`UniOHOS/uniodeck`](https://github.com/UniOHOS/uniodeck) | `Apache-2.0` | 6-layer workbench (`offline-simulation-v2` / `live-dev-v2`) |
| **Optional copyleft / mixed-license plugins** | [`UniOHOS/plugin`](https://github.com/UniOHOS/plugin) | Multi-license | Mere-aggregation plugins (such as `cb1-hdr`) |
| **Silicon org governance & team rules** | [`UniOHOS-Devices/.github`](https://github.com/UniOHOS-Devices/.github) | `MIT` | Per-SoC team onboarding & repo conventions |
| **XRING O1 HALs, `recovery-platform`, `dijun` profile** | [`UniOHOS-Devices/xiaomi-xring-o1-bsp`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-bsp) | `Apache-2.0` | 12 shared HALs, 10 host-tested recovery bindings (25 files), `dijun` Day-0 `Enforcing=1` |
| **XRING O1 Linux 6.18 OpenHarmony patches & `.ko`** | [`UniOHOS-Devices/xiaomi-xring-o1-kernel`](https://github.com/UniOHOS-Devices/xiaomi-xring-o1-kernel) | `GPL-2.0-only` | Kernel patch stacks, USB/DP overlays, custom `.ko` |
| **Kirin 9000C / Qingyun L420x PC userspace BSP** | [`UniOHOS-Devices/hisilicon-kirin9000c-bsp`](https://github.com/UniOHOS-Devices/hisilicon-kirin9000c-bsp) | `Apache-2.0` | Stage 1 laptop/PC bring-up & DRM/KMS adaptation |
| **Kirin 9000C kernel patches, DTS/ACPI, `ION` `.ko`** | [`UniOHOS-Devices/hisilicon-kirin9000c-kernel`](https://github.com/UniOHOS-Devices/hisilicon-kirin9000c-kernel) | `GPL-2.0-only` | Stage 1 kernel baseline for Kirin 9000C |
| **OS-neutral XRING O1 K-track kernel modules** | [`Hi-Jiajun/xiaomi-xring-o1-kernel-modules`](https://github.com/Hi-Jiajun/xiaomi-xring-o1-kernel-modules) | `GPL-2.0-only` | 6.18 modules, sibling modules, KUnit & L1-L3 gates |
| **OS-neutral XRING O1 U-track userspace drivers** | [`Hi-Jiajun/xiaomi-xring-o1-user-drivers`](https://github.com/Hi-Jiajun/xiaomi-xring-o1-user-drivers) | `Apache-2.0` / `Apache-2.0 OR MIT` (`modem-gpl2/` `GPL-2.0-only`) | VPU, NPU, BattSecret, CDI & IPC-isolated `modem-gpl2/` |
| **Zero-blob F-track firmware safety tools (`F-1`..`F-3`)** | [`Hi-Jiajun/xiaomi-xring-o1-firmware`](https://github.com/Hi-Jiajun/xiaomi-xring-o1-firmware) | `Apache-2.0 OR MIT` | `cirrus-csdsp`, `vdsp-xrp`, `isp-overlay` (zero OEM blobs) |
| **`dijun` pure-text DeviceTree (`5` branches)** | [`Hi-Jiajun/xiaomi-dijun-devicetree`](https://github.com/Hi-Jiajun/xiaomi-dijun-devicetree) | `GPL-2.0-only` | `base.dts` + 8 `dtbo/*.dts`, `dt-bindings/xring/`, KMI symvers |
| **Native kernel policy gate & 4D runtime broker** | [`Hi-Jiajun/unisu`](https://github.com/Hi-Jiajun/unisu) | `GPL-2.0` + `Apache-2.0` | Isolated `kmod/` policy gate & `userspace/` broker |
| **MT6639 Wi-Fi 7 / 6GHz EHT / LE Audio research** | [`Hi-Jiajun/mt6639-wifi7-dijun`](https://github.com/Hi-Jiajun/mt6639-wifi7-dijun) | `GPL-3.0` | Wireless study across `dijun`, `violin`, and `jinghu` |

See the dedicated [Open-Silicon K/U/F Tracks](https://uniohos.github.io/docs/architecture/open-silicon-tracks) and [Quickstart & Repository Map](https://uniohos.github.io/docs/guide/getting-started) guides on the docs portal.

---

## 5. Community Channels

- **GitHub Discussions**: [`UniOHOS/.github/discussions`](https://github.com/UniOHOS/.github/discussions)
- **QQ Group**: `913205784`
- **Telegram**: [`t.me/UniOHOS`](https://t.me/UniOHOS)
- **Brand Assets**: [`brand/BRAND.md`](https://github.com/UniOHOS/.github/blob/main/brand/BRAND.md)
- **Sponsorship**: [Voluntary personal tip to maintainer `@Hi-Jiajun` (`KiLiminal`)](https://github.com/Hi-Jiajun/Hi-Jiajun/blob/main/SPONSOR.md) (non-org personal account)

---

## 6. Acknowledgements

UniOHOS builds on and acknowledges the following open-source projects and community efforts:

- **OpenHarmony Project** (`Apache-2.0`) — core OS architecture, HDI/VDI specifications, and system service contracts.
- **Linux Kernel & AOSP** (`GPL-2.0` / `Apache-2.0`) — kernel subsystems, DRM/KMS, `DMA-BUF`, ConfigFS, and UAPI contracts.
- **Mesa 3D (`PanVK` / `Turnip` / `Zink`)** (`MIT`) — open-source Vulkan and OpenGL graphics drivers.
- **`libhybris`** (`Apache-2.0`) — foundational design inspiration for bridging Bionic libraries across C runtimes.
- **`AnyHarmonyOS` & `AnyHarmonyOSNext`** — early community porting explorations in non-invasive multi-stage boot and compatibility layers.

<p align="center">
  <strong>English</strong> | <a href="https://github.com/PaeoniaOS/.github/blob/main/profile/README.zh-CN.md">简体中文</a><br /><br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" width="280" alt="PaeoniaOS" />
  </picture>
</p>

<p align="center">
  <strong>Open-source hardware adaptation (BSP), mainline/GKI kernel tooling, graphical recovery, and multi-SoC manifests for running HarmonyOS &amp; OpenHarmony on non-native hardware</strong>
</p>

<p align="center">
  <a href="https://paeoniaos.com/"><img alt="Docs" src="https://img.shields.io/badge/Docs-paeoniaos.com-D62846?logo=readthedocs&logoColor=white" /></a>
  <a href="https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md"><img alt="Zero Blobs" src="https://img.shields.io/badge/Vendor_Blobs-0_Bytes-23644C" /></a>
  <a href="https://github.com/PaeoniaOS/PaeoniaOS/discussions"><img alt="Discussions" src="https://img.shields.io/badge/Discussions-GitHub-23644C?logo=github" /></a>
</p>

<p align="center">
  <a href="https://github.com/PaeoniaOS/PaeoniaOS"><strong>PaeoniaOS/PaeoniaOS</strong></a> |
  <a href="https://paeoniaos.com/">Documentation</a> |
  <a href="https://github.com/PaeoniaOS/devices">Devices</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md">Legal</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.md">Porting Guidelines</a>
</p>

> [!NOTE]
> PaeoniaOS is **not a standalone operating system** or distribution. Zero vendor firmware, proprietary binaries, or commercial system images are hosted here; builds follow **Route A (Pure OSS)** (`OpenHarmony` + `Mesa 3D`) or **Route B (Local BYOF)** from read-only partitions pulled locally off your own unlocked device. Start at [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) or [`paeoniaos.com`](https://paeoniaos.com/), and see [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

## Dual-Organization Ecosystem (16 Dual-Org Public + 6 Personal Companion Repos)

The public ecosystem separates **16 dual-organization public repositories** (`11` under `PaeoniaOS` + `5` under `PaeoniaOS-Devices`) from **6 personal companion repositories** maintained under `Hi-Jiajun` (`xiaomi-xring-o1-{kernel-modules,user-drivers,firmware}`, `xiaomi-dijun-devicetree`, `OmniSU`, `mt6639-wifi7-dijun`). Note that `PaeoniaOS/ohos-kernel-drivers` and `PaeoniaOS/mesa-ohos` are currently **Status: RFC / Directory Scaffold (No Source Code Yet)**.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/ecosystem-map-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/ecosystem-map-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/ecosystem-map-light.svg" alt="PaeoniaOS Dual-Organization Ecosystem" width="100%" />
  </picture>
</p>

## Core Repositories

| Repository | License | Scope |
| :--- | :--- | :--- |
| [**`PaeoniaOS/PaeoniaOS`**](https://github.com/PaeoniaOS/PaeoniaOS) | `Apache-2.0` | Flagship entry hub, `./paeonia` CLI, workspace manifests, and Discussions. |
| [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) | `Apache-2.0` | Cross-silicon Stage-1 boot, Bionic Sidecar, GPU cross-ABI bridge, Android container runtime, and device extensions. |
| [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | `Apache-2.0` | `device.yaml` schema, Route A/B BYOF planner, EROFS tools, and `MS_BIND` hot-mount debug tool. |
| [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) | `MIT` | Pure-Python offline Linux GKI 6.x ABI, KMI, KCFI, BTF, and DTBO verifier. |
| [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) | `Apache-2.0` | Cross-silicon graphical recovery (`PaeoniaOS Recovery`) with LVGL, Fastbootd, and HDC Sideload. |
| [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) | `GPL-2.0-only` | **RFC / Directory Scaffold (No Source Code Yet)** — planned home for shared OHOS kernel drivers and LTS Kconfigs. |
| [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) | `MIT` | **RFC / Directory Scaffold (No Source Code Yet)** — planned home for OpenHarmony Mesa 3D WSI, Vulkan ICD templates, and GPU recipes. |
| [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) | `Apache-2.0` | Authoritative device catalog (`catalog/devices.json`), declarative manifests, and generated [`PORTING-MATRIX.md`](https://github.com/PaeoniaOS/devices/blob/main/PORTING-MATRIX.md). |
| [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) | Per-plugin | Optional standalone plugins isolated per directory without static linking into core. |
| [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) | `CC-BY-4.0` | Bilingual VitePress documentation portal served at [`paeoniaos.com`](https://paeoniaos.com/). |
| [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) | `MIT` | Organization policies, dual-theme brand diagrams, issue templates, and shared CI gates. |

> [!TIP]
> Chipset and device repositories live in [`PaeoniaOS-Devices`](https://github.com/PaeoniaOS-Devices) using a `2+2` split (`<vendor>-<soc>-{bsp,kernel}` + `<brand>-<codename>-{overlay,firmware}`, plus `qualcomm-common`), with `xiaomi-xring-o1-{bsp,kernel}` and `hisilicon-charlotte-{bsp,kernel}` currently public. See [Open-Silicon K/U/F Tracks](https://paeoniaos.com/architecture/open-silicon-tracks).

## References & Credits

- Core platforms: [OpenHarmony](https://www.openharmony.cn/) ([GitCode](https://gitcode.com/openharmony)), [Linux Kernel](https://www.kernel.org/) ([Docs](https://docs.kernel.org/)), [Android Open Source Project (AOSP)](https://source.android.com/), and [Android GKI](https://source.android.com/docs/core/architecture/kernel/generic-kernel-image)
- Graphics, UI & standards: [Mesa 3D](https://www.mesa3d.org/), [LVGL](https://github.com/lvgl/lvgl), [`libhybris`](https://github.com/libhybris/libhybris), [SPDX License List](https://spdx.org/licenses/), and [DCO 1.1](https://developercertificate.org/)
- Complete 52-link upstream catalog: [paeoniaos.com/community/references](https://paeoniaos.com/community/references)

## Community & Policies

- **Discussions & Chat**: [`PaeoniaOS/PaeoniaOS/discussions`](https://github.com/PaeoniaOS/PaeoniaOS/discussions) | QQ Group `913205784`
- **New Device / Shared Module**: Open an issue in [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github/issues/new/choose) after reading [`DEVICE-GUIDELINES.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.md)
- **Contributing & Legal**: [`CONTRIBUTING.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.md) (DCO 1.1 `git commit -s`) | [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md) | [`brand/BRAND.md`](https://github.com/PaeoniaOS/.github/blob/main/brand/BRAND.md)
- **Acknowledgements & Support**: [Upstream credits](https://paeoniaos.com/community/acknowledgements#acknowledgements) | [Personal sponsorship (`@Hi-Jiajun`)](https://github.com/Hi-Jiajun/Hi-Jiajun)

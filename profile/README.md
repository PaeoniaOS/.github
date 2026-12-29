<p align="center">
  <strong>English</strong> | <a href="https://github.com/PaeoniaOS/.github/blob/main/profile/README.zh-CN.md">简体中文</a><br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" width="300" alt="PaeoniaOS" />
  </picture><br />
  <a href="https://github.com/PaeoniaOS/PaeoniaOS"><strong>PaeoniaOS/PaeoniaOS</strong></a> |
  <a href="https://paeoniaos.com/">Docs</a> |
  <a href="https://github.com/PaeoniaOS/devices">Devices</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md">Legal</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.md">Porting Guidelines</a>
</p>

Open-source hardware adaptation (BSP), mainline/GKI kernel tooling, graphical recovery, and multi-SoC workspace manifests for running **HarmonyOS & OpenHarmony** on non-native ARM64 and x86_64 hardware.

PaeoniaOS is not a standalone OS distribution. No vendor firmware, proprietary binaries, or commercial system images are hosted here; builds use upstream `OpenHarmony` + `Mesa 3D` (Route A) or local BYOF synthesis from your own unlocked device (Route B). Start at [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) or [`paeoniaos.com`](https://paeoniaos.com/), and see [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

## Repositories

| Repository | License | Scope |
| :--- | :--- | :--- |
| [**`PaeoniaOS/PaeoniaOS`**](https://github.com/PaeoniaOS/PaeoniaOS) | `Apache-2.0` | Entry repo, `./paeonia` CLI, `manifests/{components,devices}.toml`, `default.xml`, Discussions |
| [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) | `Apache-2.0` | Cross-silicon `early-bringup`, `sidecar-runtime`, `hybris-bridge`, `device-parts`, container runtime |
| [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | `Apache-2.0` | `device.yaml` schema, Route A/B BYOF planner, EROFS tools, `hotbind` harness |
| [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) | `MIT` | Pure-Python offline GKI 6.x ABI, KMI, KCFI, BTF, and DTBO verifier |
| [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) | `Apache-2.0` | Cross-silicon graphical recovery (`LVGL`, `Fastbootd`, `HDC Sideload`, boot control) |
| [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) | `GPL-2.0-only` | Shared OHOS kernel drivers (`accesstokenid`, `ashmem`, `ion-compat`) and LTS Kconfigs |
| [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) | `MIT` | OpenHarmony Mesa WSI, Vulkan ICD templates, `Turnip`/`Freedreno`/`PowerVR`/`PanVK`/`Venus` recipes |
| [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) | `Apache-2.0` | Board manifests (`devices/<vendor>/<codename>/`) and `PORTING-MATRIX.md` (9 SoCs / 13 devices) |
| [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) | Per-plugin | Optional standalone plugins under per-plugin license isolation |
| [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) | `CC-BY-4.0` | Bilingual VitePress docs portal served at [`paeoniaos.com`](https://paeoniaos.com/) |
| [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) | `MIT` | Organization profile, legal/device guidelines, brand kit, issue templates, shared CI |

Per-silicon and per-device repos live in [`PaeoniaOS-Devices`](https://github.com/PaeoniaOS-Devices) using a `2+2` split (`<vendor>-<soc>-{bsp,kernel}` + `<brand>-<codename>-{overlay,firmware}`, plus shared `qualcomm-common`), with `xiaomi-xring-o1-{bsp,kernel}` and `hisilicon-charlotte-{bsp,kernel}` currently public. See the [architecture diagram](https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/ecosystem-map.svg) and [Open-Silicon K/U/F Tracks](https://paeoniaos.com/architecture/open-silicon-tracks).

## Community & Policies

- **Discussions & Chat**: [`PaeoniaOS/PaeoniaOS/discussions`](https://github.com/PaeoniaOS/PaeoniaOS/discussions) | QQ Group `913205784`
- **New Device / Shared Module**: Open an issue in [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github/issues/new/choose) after reading [`DEVICE-GUIDELINES.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.md)
- **Contributing & Legal**: [`CONTRIBUTING.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.md) (DCO 1.1 `git commit -s`) | [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md) | [`brand/BRAND.md`](https://github.com/PaeoniaOS/.github/blob/main/brand/BRAND.md)
- **Acknowledgements & Support**: [Upstream credits](https://paeoniaos.com/community/acknowledgements) | [Personal tip to `@Hi-Jiajun`](https://github.com/Hi-Jiajun/Hi-Jiajun) (non-org)

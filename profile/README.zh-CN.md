<p align="center">
  <a href="https://github.com/PaeoniaOS/.github/blob/main/profile/README.md">English</a> | <strong>简体中文</strong><br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" width="300" alt="PaeoniaOS" />
  </picture><br />
  <a href="https://github.com/PaeoniaOS/PaeoniaOS"><strong>PaeoniaOS/PaeoniaOS</strong></a> |
  <a href="https://paeoniaos.com/zh/">文档站</a> |
  <a href="https://github.com/PaeoniaOS/devices">机型索引</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md">合规准则</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.zh-CN.md">移植指南</a>
</p>

面向非原生 ARM64 与 x86_64 硬件移植 **HarmonyOS 与 OpenHarmony** 的开源工程社区，提供跨芯片硬件适配层（BSP）、主线与 GKI 内核工具、图形恢复引擎及多芯片工作区清单。

PaeoniaOS 不是独立操作系统或发行版。仓库里不放厂商闭源固件或商业系统镜像，构建支持纯开源 `OpenHarmony` + `Mesa 3D`（路线 A）与基于本人已解锁设备分区的本地 BYOF 合成（路线 B）。拉代码与总览见 [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) 或 [`paeoniaos.com/zh/`](https://paeoniaos.com/zh/)，合规细节见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

## 仓库

| 仓库 | 协议 | 说明 |
| :--- | :--- | :--- |
| [**`PaeoniaOS/PaeoniaOS`**](https://github.com/PaeoniaOS/PaeoniaOS) | `Apache-2.0` | 主入口仓、`./paeonia` 引导器、`manifests/{components,devices}.toml`、`default.xml`、讨论区 |
| [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) | `Apache-2.0` | 跨芯片 `early-bringup`、`sidecar-runtime`、`hybris-bridge`、`device-parts` 与容器运行态 |
| [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | `Apache-2.0` | `device.yaml` Schema、路线 A/B BYOF 规划器、EROFS 工具与 `hotbind` 夹具 |
| [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) | `MIT` | 纯 Python 离线 GKI 6.x ABI、KMI、KCFI、BTF 与 DTBO 校验工具 |
| [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) | `Apache-2.0` | 跨芯片图形恢复引擎（`LVGL`、`Fastbootd`、`HDC Sideload`、启动控制） |
| [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) | `GPL-2.0-only` | 跨芯片 OHOS 通用内核驱动（`accesstokenid`、`ashmem`、`ion-compat`）与 LTS Kconfig |
| [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) | `MIT` | OpenHarmony Mesa WSI、Vulkan ICD 模板与 `Turnip`/`Freedreno`/`PowerVR`/`PanVK`/`Venus` 配方 |
| [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) | `Apache-2.0` | 机型档案索引（`devices/<厂商>/<代号>/`）与 `PORTING-MATRIX.zh-CN.md`（9 芯片系 / 13 机型） |
| [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) | 按插件独立 | 可选独立插件，按子目录隔离协议 |
| [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) | `CC-BY-4.0` | 双语 VitePress 文档站，线上地址 [`paeoniaos.com/zh/`](https://paeoniaos.com/zh/) |
| [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) | `MIT` | 组织首页、合规与移植规范、品牌资产、Issue 模板与跨仓 CI |

各芯片与机型仓库放在 [`PaeoniaOS-Devices`](https://github.com/PaeoniaOS-Devices)，采用 `2+2` 分层（`<厂商>-<芯片>-{bsp,kernel}` + `<品牌>-<代号>-{overlay,firmware}` 及跨代共享的 `qualcomm-common`），目前 `xiaomi-xring-o1-{bsp,kernel}` 与 `hisilicon-charlotte-{bsp,kernel}` 已公开。拓扑图见 [`ecosystem-map.svg`](https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/ecosystem-map.svg)，芯片级开源驱动轨见 [文档站 K/U/F 专题](https://paeoniaos.com/zh/architecture/open-silicon-tracks)。

## 社区与规范

- **讨论与交流**：[`PaeoniaOS/PaeoniaOS/discussions`](https://github.com/PaeoniaOS/PaeoniaOS/discussions) | QQ 群 `913205784`
- **新机型接入 / 公共模块认领**：先看 [`DEVICE-GUIDELINES.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.zh-CN.md)，再到 [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github/issues/new/choose) 提 Issue
- **贡献与合规**：[`CONTRIBUTING.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.zh-CN.md)（DCO 1.1 `git commit -s`）| [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md) | [`brand/BRAND.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/brand/BRAND.zh-CN.md)
- **致谢与支持**：[上游项目致谢](https://paeoniaos.com/zh/community/acknowledgements) | [向 `@Hi-Jiajun` 个人自愿赞赏](https://github.com/Hi-Jiajun/Hi-Jiajun)（非组织公账）

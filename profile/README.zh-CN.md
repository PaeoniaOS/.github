<p align="center">
  <a href="https://github.com/PaeoniaOS/.github/blob/main/profile/README.md">English</a> | <strong>简体中文</strong><br /><br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" width="280" alt="PaeoniaOS" />
  </picture>
</p>

<p align="center">
  <strong>面向非原生 ARM64 与 x86_64 硬件移植 HarmonyOS 与 OpenHarmony 的开源工程社区</strong>
</p>

<p align="center">
  <a href="https://paeoniaos.com/zh/"><img alt="文档站" src="https://img.shields.io/badge/Docs-paeoniaos.com-D62846?logo=readthedocs&logoColor=white" /></a>
  <a href="https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md"><img alt="零闭源固件" src="https://img.shields.io/badge/%E9%97%AD%E6%BA%90%E5%9B%BA%E4%BB%B6-0_%E5%AD%97%E8%8A%82-23644C" /></a>
  <a href="https://github.com/PaeoniaOS/PaeoniaOS/discussions"><img alt="Discussions" src="https://img.shields.io/badge/Discussions-GitHub-23644C?logo=github" /></a>
</p>

<p align="center">
  <a href="https://github.com/PaeoniaOS/PaeoniaOS"><strong>PaeoniaOS/PaeoniaOS</strong></a> |
  <a href="https://paeoniaos.com/zh/">官方文档站</a> |
  <a href="https://github.com/PaeoniaOS/devices">机型索引</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md">合规准则</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.zh-CN.md">移植指南</a>
</p>

> [!NOTE]
> PaeoniaOS **并非独立操作系统**或发行版，不开发新操作系统。本社区提供跨芯片硬件适配层（BSP）、主线与 GKI 内核工具、图形恢复环境（PaeoniaOS Recovery）以及多芯片工作区清单，不托管厂商闭源固件或商业镜像；构建支持 **路线 A（纯开源）**（`OpenHarmony` + `Mesa 3D`）与 **路线 B（本地 BYOF）**（基于本人已解锁设备本地只读分区合成）。详见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

## 双组织 22 座活跃公开仓生态全景

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/ecosystem-map-zh-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/ecosystem-map-zh-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/ecosystem-map-zh-light.svg" alt="PaeoniaOS 双组织 22 仓生态全景图" width="100%" />
  </picture>
</p>

## 核心仓库

| 仓库 | 协议 | 说明 |
| :--- | :--- | :--- |
| [**`PaeoniaOS/PaeoniaOS`**](https://github.com/PaeoniaOS/PaeoniaOS) | `Apache-2.0` | 旗舰入口仓、`./paeonia` 引导器、工作区清单与讨论区。 |
| [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) | `Apache-2.0` | 跨芯片 Stage-1 启动路由、Bionic Sidecar、GPU 跨 ABI 桥接层、Android 容器运行时与设备扩展。 |
| [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | `Apache-2.0` | `device.yaml` Schema、路线 A/B BYOF 规划器、EROFS 工具与 `MS_BIND` 热挂载调试工具。 |
| [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) | `MIT` | 纯 Python 离线 GKI 6.x ABI、KMI、KCFI、BTF 与 DTBO 校验工具。 |
| [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) | `Apache-2.0` | 跨芯片图形恢复环境（PaeoniaOS Recovery），内置 LVGL、Fastbootd 与 HDC Sideload。 |
| [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) | `GPL-2.0-only` | 跨芯片 OHOS 通用内核驱动（`accesstokenid`、`ashmem`、`ion-compat`）与 LTS Kconfig。 |
| [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) | `MIT` | OpenHarmony Mesa 3D WSI、Vulkan ICD 模板与开源 GPU 驱动配方。 |
| [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) | `Apache-2.0` | 机型档案索引与全员在研矩阵，覆盖 9 芯片平台与 13 台机型。 |
| [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) | 按插件独立 | 按插件目录独立隔离的可选扩展插件（不与核心层静态链接）。 |
| [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) | `CC-BY-4.0` | 双语 VitePress 文档站源码，托管于 [`paeoniaos.com/zh/`](https://paeoniaos.com/zh/)。 |
| [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) | `MIT` | 组织主页、合规与移植规范、明暗双主题架构图、Issue 模板与跨仓 CI 门禁。 |

> [!TIP]
> 各芯片平台与机型仓库位于 [`PaeoniaOS-Devices`](https://github.com/PaeoniaOS-Devices)，采用 `2+2` 分层（`<厂商>-<芯片>-{bsp,kernel}` + `<品牌>-<代号>-{overlay,firmware}` 及 `qualcomm-common`），目前 `xiaomi-xring-o1-{bsp,kernel}` 与 `hisilicon-charlotte-{bsp,kernel}` 已公开。芯片级开源驱动轨见 [文档站 K/U/F 专题](https://paeoniaos.com/zh/architecture/open-silicon-tracks)。

## 社区与规范

- **讨论与交流**：[`PaeoniaOS/PaeoniaOS/discussions`](https://github.com/PaeoniaOS/PaeoniaOS/discussions) | QQ 群 `913205784`
- **新机型接入 / 公共模块认领**：先看 [`DEVICE-GUIDELINES.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.zh-CN.md)，再到 [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github/issues/new/choose) 提 Issue
- **贡献与合规**：[`CONTRIBUTING.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.zh-CN.md)（DCO 1.1 `git commit -s`）| [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md) | [`brand/BRAND.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/brand/BRAND.zh-CN.md)
- **致谢与支持**：[上游项目致谢](https://paeoniaos.com/zh/community/acknowledgements) | [向 `@Hi-Jiajun` 个人自愿赞赏](https://github.com/Hi-Jiajun/Hi-Jiajun)（非组织公账）

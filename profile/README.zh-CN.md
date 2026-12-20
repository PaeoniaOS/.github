[English](https://github.com/PaeoniaOS/.github/blob/main/profile/README.md) | **简体中文**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-lockup-light.svg" width="320" alt="PaeoniaOS" />
  </picture>
</p>

<p align="center">
  <strong>面向非原生硬件的 HarmonyOS 与 OpenHarmony 移植</strong>
</p>

<p align="center">
  <a href="https://paeoniaos.github.io/docs/zh/">文档站点</a> |
  <a href="https://github.com/PaeoniaOS/devices">支持机型索引</a> |
  <a href="https://github.com/PaeoniaOS-Devices">设备移植分组织</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md">开源合规准则</a> |
  <a href="https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.zh-CN.md">设备移植指南</a>
</p>

> **项目定位与合规说明**：PaeoniaOS **并非独立操作系统**，而是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的开源项目（提供硬件适配层、内核校验、图形恢复与测试工具）。当前处于早期迭代阶段，公开仓库不托管闭源固件或商业预编译镜像；完整合规与非官方关联说明见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

---

## 1. 社区定位与双组织结构

**PaeoniaOS 并非独立操作系统或新发行版**，而是将 **HarmonyOS 与 OpenHarmony** 移植到非原生硬件的开源项目，提供硬件适配层（BSP）、内核校验工具、图形恢复与测试工具链（覆盖显示/音频/影像 `VDI`/`HDI` 接口、Linux 6.x GKI 兼容内核补丁栈、进程内 GPU 桥接与低开销容器工具）。在小米玄戒 `XRING`、海思 `Kirin`、高通 `Snapdragon`、联发科 `Dimensity`、瑞芯微 `Rockchip` 等平台上，开发者既可在本地复用自有设备的只读固件释放硬件能力，也可推进纯开源驱动与固件研发。

为将跨平台核心适配代码与具体机型维护分离，社区采用 **双组织结构**：

1. **[`PaeoniaOS`](https://github.com/PaeoniaOS)（核心适配与工具链组织，9 个仓库）**：承载跨芯片通用运行态、跨芯片图形恢复核心、构建与校验工具、GKI 内核校验工具箱、主机侧设备测试取证平台、机型总索引、可选多协议插件集、双语文档站与社区规范。
2. **[`PaeoniaOS-Devices`](https://github.com/PaeoniaOS-Devices)（芯片与设备移植组织）**：承载具体芯片平台的用户态硬件适配仓（`<厂商>-<芯片>-bsp`，`Apache-2.0`）与纯源码内核/设备树仓（`<厂商>-<芯片>-kernel`，`GPL-2.0-only`），按芯片族独立授权维护团队。同款芯片下的多台设备共享同一份 `bsp`（通过 `profiles/<厂商>/<代号>/` 隔离板级配置）与同一份 `kernel` 仓库，在单一 `main` 分支演进。

---

## 2. 两种移植路线

| 维度 | 方式 A：基于开源 OpenHarmony 的纯开源基座 | 方式 B：结合本地自有固件的 BYOF 合成方向 |
| :--- | :--- | :--- |
| **系统来源** | 直接基于上游开源 `OpenHarmony`（`Apache-2.0`）构建，用作早期启动验证与纯开源驱动研发基座。当前在 [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) 提供规格说明与校验工具，完整构建流水线与测试镜像将随社区迭代补齐。 | 由设备持有人在本人电脑上读取自有已解锁设备的只读固件分区（**BYOF**，本地自有固件），经 [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) 校验并叠加开源适配层本地合成。 |
| **分发边界** | **100% 纯开源（`Apache-2.0`）**，仅基于公开源码构建，不含任何闭源组件。 | **社区零闭源固件托管**，仅分发开源工具链与声明式 `device.yaml` 机型清单。 |
| **适用方向** | 纯开源系统启动验证、DRM/KMS 显示、开源 Mesa 图形驱动（`PanVK` / `Turnip`）及独立开源固件研发。 | 面向 `OpenHarmony / HarmonyOS` 真机移植，本地复用原厂固件以打通完整 GPU、VPU/NPU/ISP、通信基带与安卓方案（安卓容器方案原生融合路线）能力。 |

---

## 3. 仓库导览

| 仓库 | 许可证 | 核心职责 |
| :--- | :--- | :--- |
| [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) | `MIT` | 组织主页、开源合规准则、设备移植指南、品牌规范与跨组织 CI。 |
| [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) | `CC-BY-4.0` | 中英双语文档站点源码、移植指南与架构说明。 |
| [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) | `Apache-2.0` | 跨芯片通用核心运行态、图形桥接与系统基础组件。 |
| [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | `Apache-2.0` | 声明式机型 Schema、校验器、本地 BYOF 规划器与 `fs-tools`。 |
| [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) | `MIT` | 纯 Python GKI 6.x 内核 ABI/KMI/KCFI/BTF/DTB 离线校验工具箱。 |
| [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) | `Apache-2.0` | 支持机型登记索引与声明式机型档案清单。 |
| [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) | 多协议独立授权 | 按子目录独立授权与编译的可选扩展插件集合。 |
| [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) | `Apache-2.0` | 跨芯片通用图形恢复核心引擎、`HDC Sideload`、`Fastbootd` 与启动控制核心。 |
| [`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) | `Apache-2.0` | 跨平台 OpenHarmony / HarmonyOS 真机测试、实时投屏操控、多源日志脱敏取证与租约门控自动化工作台。 |

各具体芯片平台的硬件适配仓（`*-bsp`）与内核/设备树仓（`*-kernel`）托管于 **[`PaeoniaOS-Devices`](https://github.com/PaeoniaOS-Devices)**，已登记机型的状态清单见 [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices)。如需接入新芯片族或新机型，请阅读 [`DEVICE-GUIDELINES.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.zh-CN.md) 并在 [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github/issues) 提交 **New Device Intake** Issue。

---

## 4. 20 仓拓扑图与归仓速查表

结合 `PaeoniaOS`（`9` 核仓）、`PaeoniaOS-Devices`（`5` 座公开芯片仓）与 `@Hi-Jiajun` 维护的跨操作系统中立开源 `K/U/F` 及生态伴生仓（`6` 座公开仓），整个开源生态共同组成 **20 座公开仓**：

<p align="center">
  <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/ecosystem-map.svg" width="960" alt="PaeoniaOS 20 仓拓扑图" />
</p>

<p align="center">
  <a href="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/ecosystem-map.svg">查看全尺寸原图 SVG</a>
</p>

| 你想做什么（贡献或查阅场景） | 该提 PR 的目标仓库 | 开源协议 | 主要目录与职责边界 |
| :--- | :--- | :--- | :--- |
| **修改组织主页、合规准则、可复用 CI 或品牌资产** | [`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) | `MIT` | 组织介绍、开源合规、跨仓 CI 与品牌规范 |
| **完善双语官方文档、架构图或 `llms.txt`** | [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) | `CC-BY-4.0` | 28 组双语专题、[版本日志](https://paeoniaos.github.io/docs/zh/community/changelog)、[公开路线图](https://paeoniaos.github.io/docs/zh/community/roadmap) |
| **演进跨芯片 PID1、Sidecar、GPU 跳板或容器** | [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) | `Apache-2.0` | `early-bringup`、`sidecar-runtime`、`hybris-bridge`、`device-parts` |
| **更新 `paeonia-builder` CLI、Schema 或 `fs-tools`** | [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | `Apache-2.0` | 设备校验、方式 A/B 规划、统一 EROFS 与 `hotbind` |
| **增强纯 Python GKI 6.x ABI/KMI/KCFI/BTF 校验** | [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) | `MIT` | 9 个零外部依赖离线命令行工具 |
| **登记新支持机型声明式清单（`device.yaml`）** | [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) | `Apache-2.0` | `devices/<厂商>/<代号>/` 机型档案总索引 |
| **改进跨芯片图形恢复核心（`20` 模块）** | [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) | `Apache-2.0` + `MIT` | LVGL v9.2 UI、`rec_charger`、`rec_boot_ctrl`、`Fastbootd`、`HDC` |
| **贡献主机投屏、60 秒 GOP 取证或 MCP 工作台** | [`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) | `Apache-2.0` | 六层控制面（`offline-simulation-v2` / `live-dev-v2`） |
| **提交可选强著佐权或混合协议扩展插件** | [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) | 多协议独立授权 | 单纯聚合扩展插件（如 `cb1-hdr`） |
| **调整芯片分组织治理规范或团队准入规则** | [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github) | `MIT` | 芯片移植分组织首页与团队分工机制 |
| **适配玄戒 XRING O1 HAL、`recovery-platform` 或 `dijun`** | [`PaeoniaOS-Devices/xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp) | `Apache-2.0` | 12 共享子系统、10 个宿主联测恢复绑定源文件（目录共 25 文件）与 `dijun` Day-0 `Enforcing=1` |
| **修改 XRING O1 Linux 6.18 鸿蒙补丁栈或 `.ko`** | [`PaeoniaOS-Devices/xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) | `GPL-2.0-only` | 内核补丁序列、USB/DP 叠加层与自定义 `.ko` |
| **推进海思麒麟 Kirin 9000C / 擎云 L420x PC BSP** | [`PaeoniaOS-Devices/hisilicon-kirin9000c-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-kirin9000c-bsp) | `Apache-2.0` | Stage 1 笔记本启动与 DRM/KMS 适配 |
| **修改麒麟 Kirin 9000C 内核补丁、设备树或 `ION` `.ko`** | [`PaeoniaOS-Devices/hisilicon-kirin9000c-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-kirin9000c-kernel) | `GPL-2.0-only` | Kirin 9000C 内核栈与 DTS/ACPI |
| **开发跨 OS 中立 XRING O1 K 轨内核模块** | [`Hi-Jiajun/xiaomi-xring-o1-kernel-modules`](https://github.com/Hi-Jiajun/xiaomi-xring-o1-kernel-modules) | `GPL-2.0-only` | 6.18 驱动模块、同源找回模块与 KUnit / L1-L3 门禁 |
| **开发跨 OS 中立 XRING O1 U 轨用户态驱动** | [`Hi-Jiajun/xiaomi-xring-o1-user-drivers`](https://github.com/Hi-Jiajun/xiaomi-xring-o1-user-drivers) | `Apache-2.0` / `Apache-2.0 OR MIT`（`modem-gpl2/` 独立 `GPL-2.0-only`） | VPU、NPU、BattSecret、CDI 与 IPC 隔离 `modem-gpl2/` |
| **开发零原厂固件 F 轨校验器（`F-1`..`F-3`）** | [`Hi-Jiajun/xiaomi-xring-o1-firmware`](https://github.com/Hi-Jiajun/xiaomi-xring-o1-firmware) | `Apache-2.0 OR MIT` | `cirrus-csdsp`、`vdsp-xrp`、`isp-overlay`（零原厂二进制） |
| **修改 `dijun` 纯文本基础设备树（`5` 分支）** | [`Hi-Jiajun/xiaomi-dijun-devicetree`](https://github.com/Hi-Jiajun/xiaomi-dijun-devicetree) | `GPL-2.0-only` | `base.dts` + 8 份 `dtbo/*.dts`、`dt-bindings/xring/` 与 KMI symvers |
| **改进原生内核策略门禁与四维权限代理（`OmniSU`）** | [`Hi-Jiajun/unisu`](https://github.com/Hi-Jiajun/unisu) | `GPL-2.0-only` + `Apache-2.0` | 物理隔离 `kmod/` 门禁与 `userspace/` 代理 |
| **研究 MT6639 Wi-Fi 7 / 6GHz EHT 与 LE Audio** | [`Hi-Jiajun/mt6639-wifi7-dijun`](https://github.com/Hi-Jiajun/mt6639-wifi7-dijun) | `GPL-3.0` | 覆盖 `dijun`、`violin`、`jinghu` 的开源无线研究仓 |

完整架构图与分层边界请参阅文档站 [芯片级纯开源 K/U/F 替代轨](https://paeoniaos.github.io/docs/zh/architecture/open-silicon-tracks) 与 [快速开始与仓库总览](https://paeoniaos.github.io/docs/zh/guide/getting-started)。

---

## 5. 社区交流渠道

- **GitHub Discussions**：[`PaeoniaOS/.github/discussions`](https://github.com/PaeoniaOS/.github/discussions)
- **QQ 群**：`913205784`
- **官方品牌资产**：[`brand/BRAND.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/brand/BRAND.zh-CN.md)（字标署名：`Wordmark set in HarmonyOS Sans (Huawei Free Commercial License)`，仓内零 `.ttf` 字体原文件）
- **赞助支持**：[向维护者 `@Hi-Jiajun`（`KiLiminal`）个人自愿赞赏](https://github.com/Hi-Jiajun/Hi-Jiajun/blob/main/SPONSOR.zh-CN.md)（个人账户，非组织公账）

---

## 6. 致谢清单

PaeoniaOS 为独立开源实现，谨向以下上游开源项目与社区探索者致谢：

- **OpenHarmony 开源项目**（`Apache-2.0`）：提供核心操作系统架构、HDI/VDI 硬件抽象规范与系统服务接口契约。
- **Linux Kernel 与 AOSP**（`GPL-2.0-only` / `Apache-2.0`）：提供内核子系统、DRM/KMS、`DMA-BUF`、ConfigFS 与标准 UAPI 定义。
- **Mesa 3D（`PanVK` / `Turnip` / `Zink`）**（`MIT`）：提供开源 Vulkan / OpenGL 图形驱动栈支持。
- **`libhybris`**（`Apache-2.0`）：提供跨 C 库运行态桥接 Bionic 硬件驱动的架构参考。
- **`AnyHarmonyOS` 与 `AnyHarmonyOSNext`**：在非侵入式多阶段引导与兼容层方向上的早期社区实践与启发。

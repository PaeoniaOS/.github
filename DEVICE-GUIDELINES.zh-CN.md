[English](DEVICE-GUIDELINES.md) | **简体中文**

# 设备移植前提与支持阶段分级

登记在 [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) 中的手机、平板、PC/笔记本与开发板按实机验证进展划分为 `Stage 0` 到 `Stage 4`。

## 硬件安全前提

- **基带与校准分区只读（适用机型必检）**：用户态拉起前对 `persist`、`modem`、`nv` 及出厂校准分区启用 `ro,norecovery` 只读挂载保护，防止误写损坏。
- **OLED 防烧屏（建议）**：无人值守息屏测试时确保背光归零（`BRI=0`）并关闭面板供电。
- **温控与旁路供电（建议）**：长时稳定性测试开启温控限流或旁路供电（硬件支持时可在 `>= 80%` 电量切旁路，异常回退限流）。

## 工程阶段分级

| 阶段 | 里程碑 | 验收判据 | 对应工具 |
| :--- | :--- | :--- | :--- |
| **Stage 0：早期调试** | 拿到内核与 PID1 早期日志，回滚原厂可用。 | `misc` 环形日志、串口/网口或 ConfigFS `USB ACM` 日志 + 实测可无损回退原厂。 | `PaeoniaOS/core`（`early-bringup`） |
| **Stage 1：基础启动** | 内核支持 OHOS IPC，`switch_root` 挂载根文件系统，进入 shell / `hdc`。 | GKI 目标通过 `gki-sdk` ABI 校验，校准与基带分区保持 `ro,norecovery` 只读挂载保护。 | `PaeoniaOS/gki-sdk` + 路线 A（纯开源） |
| **Stage 2：图形与输入** | 原分辨率送显、触控或键鼠/触控板可用、基础联网正常，Mesa 或 CPU 渲染出图。 | DRM/KMS 原子提交正常，配合开源 Mesa（`PanVK`/`Turnip`/`RADV`/`ANV`/`Freedreno`/`PowerVR`）或软件渲染。 | 通用 `DRM/KMS VDI` + `PaeoniaOS/mesa-ohos` |
| **Stage 3：硬件适配** | GPU 硬件加速（`Hybris` 或开源驱动）、音视频、网络与外设可用，`device.yaml` 校验通过。 | `paeonia-builder validate-device` 通过，Git 历史零闭源二进制。 | `PaeoniaOS/core` + `PaeoniaOS/builder` + `PaeoniaOS-Devices/*` |
| **Stage 4：日常可用** | `SELinux Enforcing=1`（`neverallow == 0`），深睡（`mem`/`s2idle`）后台占用 `< 1% CPU`，多次冷启稳定。 | `getenforce == Enforcing`、`neverallow == 0`，深睡与多子系统长期回归通过。 | `enforcing-boot-guard` + `perf_daemon` |

## 停更归档规则

- 已登记机型连续 **6 个月无维护者更新** 且存在未解决的启动、SELinux 或稳定性回归时，在 `PaeoniaOS/devices` 与文档中标为 `Archived / Seeking Maintainer（已归档 / 征集维护者）`。
- 拥有真机的贡献者复核最新回归清单并提接管 PR 即可恢复维护状态。

[English](CONTRIBUTING.md) | **简体中文**

# PaeoniaOS 贡献指南

向 `PaeoniaOS` 与 `PaeoniaOS-Devices` 提交代码或文档均须带 DCO 1.1 签名并通过合规门禁。

## DCO 1.1 签名

每次提交须通过 `git commit -s` 签署 [DCO 1.1](https://developercertificate.org/)。可用 GitHub 隐私邮箱，也支持常规个人或企业邮箱（域名带点）：

```bash
git config user.name "YourGitHubHandle"
git config user.email "<ID>+YourGitHubHandle@users.noreply.github.com"
git commit -s -m "feat(vdi): add panel mode timing parser"
```

提交信息末尾须包含：

```text
Signed-off-by: YourGitHubHandle <<ID>+YourGitHubHandle@users.noreply.github.com>
```

## 提交前检查

- **零专有二进制**：不提交 `.so`、`.ko`、`.img`、`.erofs`、`.hap`、`.apk`、`.ta`、`.bin`、`.fw`、`.dtb`、`.dtbo`、`.aml`、`.o`、`.a`、`.pyc`、`.ttf`、`.otf` 或 `.sdf` 文件。文档配图放在 `docs/`、`brand/` 或 `assets/`。
- **零设备 PII、私钥与本机路径**：清理序列号、IMEI、真实 MAC、私钥（`PRIVATE KEY`）和 `/home/<username>/` 路径。
- **商标与提权边界**：代码与文件名不混入未授权商业商标，不夹带内核提权或反检测补丁。
- **SPDX 头与可移植脚本**：新增源码顶部写明对应仓库协议的 `SPDX-License-Identifier`（`Apache-2.0`、`MIT` 或 `GPL-2.0-only`）；脚本不写死本机路径，临时目录用 `mktemp -d` 或 Python `tempfile`。
- **归仓路由**（跨芯片代码不拷贝进单芯片仓）：
  - 主入口清单与 `./paeonia` CLI -> [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS)（`Apache-2.0`）
  - 跨芯片 C/C++/ArkTS 运行时 -> [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core)（`Apache-2.0`）
  - 跨芯片 OHOS 内核驱动与 Kconfig（RFC 与目录骨架） -> [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers)（`GPL-2.0-only`）
  - Mesa OpenHarmony WSI 与 GPU 配方（RFC 与目录骨架） -> [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos)（`MIT`）
  - 图形恢复环境（PaeoniaOS Recovery） -> [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery)（`Apache-2.0`）
  - GKI 6.x ELF/DTB/KMI/BTF 离线校验 -> [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk)（`MIT`）
  - 构建 CLI、Schema、`fs-tools` 与 `MS_BIND` 热挂载调试工具 -> [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder)（`Apache-2.0`）
  - 机型档案（`devices/<厂商>/<代号>/`）与 `PORTING-MATRIX.zh-CN.md` -> [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices)（`Apache-2.0`）
  - 独立扩展插件（`plugins/<id>/`）-> [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin)（按插件独立 `LICENSE`）
  - 双语文档站 -> [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs)（`CC-BY-4.0`）
  - 跨代高通用户态共用（`qrtr-glink`、`audio-spf`、`fastrpc`、`wcn-connectivity`）-> `PaeoniaOS-Devices/qualcomm-common`（`Apache-2.0`，私有孵化）
  - 芯片 HAL 与 `profiles/<厂商>/<代号>/` -> `PaeoniaOS-Devices/<厂商>-<芯片>-bsp`（`Apache-2.0`）
  - 纯文本 `.dts`/`.dtsi`/`.asl`、内核补丁与树外 `.c` 模块 -> `PaeoniaOS-Devices/<厂商>-<芯片>-kernel`（`GPL-2.0-only`）
  - 单机板级覆盖层 -> `PaeoniaOS-Devices/<品牌>-<代号>-overlay`（`Apache-2.0`）
  - 单机原厂固件隔离仓（永久私有）-> `PaeoniaOS-Devices/<品牌>-<代号>-firmware`（无开源许可）

动手写新的跨芯片公共模块前，先开一个 [公共模块认领 RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml)。

## 提交与 PR 联动更新文档规范

凡推送代码或发起 PR（尤其是新增或变更功能、CLI、阶段状态、设备/BSP/内核仓发布或里程碑推进），未完成关联文档同步前不宣告完整收口：

1. **本仓双语 README 同步**：修改公开接口、CLI 子命令/参数、目录结构或构建校验命令时，必须在同一仓库同步更新 `README.md` 与 `README.zh-CN.md`。
2. **跨仓文档与清单联动**：跨仓里程碑推进、设备阶段变化或新能力合入时，必须联动更新：
   - [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs)：官网双语机型页、指引页与 `docs/public/llms.txt`。
   - [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS)：旗舰清单 `manifests/devices.toml` 与双语 `README*.md`。
   - [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices)：移植矩阵 `PORTING-MATRIX.md`、`PORTING-MATRIX.zh-CN.md`（及对应 `device.yaml`）。
   - 组织主页 `profile/README*.md`（[`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) / [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github)）与兄弟公开仓互链。
   - 私有仓库（`*-overlay`、`*-firmware`、`*-dev`、`qualcomm-common`）一律使用行内代码标注，严禁写入导致公开读者 404 的可点击外链。
3. **`Draft` PR 纪律**：未完成本地自测或尚未同步关联文档前，PR 必须保持 `Draft` 状态，补齐后再转为 Ready for review。

## 仓库后缀与 CI 防误公开保险丝

- **永久私有后缀（`-firmware`、`-dev`、`-private`）**：严禁翻公。纯开源零二进制固件解析工具统一用 `*-fw-tools`。
- **孵化期标准名私仓（`*-bsp`、`*-kernel`、`*-overlay`、`<厂商>-common`）**：研发期保持 `Private` 并开启 `incubation_mode: true`（继续硬拦私钥、私域词、断链软链与非 UTF-8，其余降为 `::warning::`），用分支和本地 `git worktree` 并行开发，不重复建 `-dev` 仓；达 Stage 3+ 后导出零二进制干净历史再公开并关闭 `incubation_mode`。
- **按需 `*-dev`**：仅在标准仓已 `Public`、且团队需要远程协作推送未脱敏调试代码时开启。
- **默认审阅路由（`CODEOWNERS`）**：`PaeoniaOS` 主组织公开仓 `.github/CODEOWNERS` 统一为 `* @Hi-Jiajun`；`@PaeoniaOS/team-core-maintainers` 保留全部仓库 `maintain` 协作权但不触发全仓 PR 自动邮件通知，需要协同审阅时按需手动 `@` 邀请。
- **CI 保险丝**：`reusable-hygiene-gate.yml` 第一步（`Private-Only Visibility & Incubation Fuse`）发现 `Public` 仓命中 `(-firmware|-dev|-private)$` 或开启 `incubation_mode: true` 即以 `exit 1` 阻断。完整团队制度见 [`PaeoniaOS-Devices/.github/TEAM-GOVERNANCE.zh-CN.md`](https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.zh-CN.md)。

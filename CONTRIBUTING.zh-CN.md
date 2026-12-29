[English](CONTRIBUTING.md) | **简体中文**

# PaeoniaOS 贡献指南

提交至 `PaeoniaOS` 与 `PaeoniaOS-Devices` 的代码与文档统一遵循以下签名与合规规范。

---

## 1. DCO 1.1 原创声明签名（强制 `Signed-off-by`）

每个 Git 提交须附带符合 [DCO 1.1](https://developercertificate.org/) 的 `Signed-off-by:` 签署行（`git commit -s`）。如需在公开提交历史中隐藏个人邮箱，可配置 GitHub 隐私保护邮箱（在 GitHub 账号 Email 设置中查看；CI 同样接受常规个人或企业邮箱）：

```bash
git config user.name "YourGitHubHandle"
git config user.email "<ID>+YourGitHubHandle@users.noreply.github.com"
git commit -s -m "feat(vdi): add panel mode timing parser"
```

提交说明末尾须包含：
```text
Signed-off-by: YourGitHubHandle <<ID>+YourGitHubHandle@users.noreply.github.com>
```

---

## 2. 提交前合规自检清单

发起 Pull Request 前，请在本地核对以下 6 项：

1. **零专有二进制**：不提交 `.so`、`.ko`、`.img`、`.erofs`、`.hap`、`.apk`、`.ta`、`.bin`、`.fw`、`.dtb`、`.dtbo`、`.aml`、`.o`、`.a`、`.pyc`、`.ttf`、`.otf` 或 `.sdf` 文件（文档配图可放在 `docs/`、`brand/` 或 `assets/` 下）。
2. **零设备隐私、私钥与个人开发机路径**：清理设备序列号、IMEI、真实 MAC 地址、私钥文件（`PRIVATE KEY`）与本机 `/home/<username>/` 绝对路径。
3. **第三方商标规范与零提权框架**：代码与文件名避免混入未授权商业品牌商标，不夹带内核提权或隐匿对抗框架。
4. **标准 SPDX 许可证头**：新增源码文件顶部标注与目标仓库匹配的 `SPDX-License-Identifier`（`Apache-2.0`、`MIT` 或 `GPL-2.0-only`）。
5. **脚本可移植性**：避免写死本机路径，妥善引用变量并使用受控临时目录（`mktemp -d` / Python `tempfile`）。
6. **双组织归仓路由（避免跨仓复制）**：
   - 跨芯片通用 C/C++/ArkTS 核心运行态 -> [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core)（`Apache-2.0`）
   - 跨芯片 OHOS 通用内核驱动与配置片段（`accesstokenid`、`ashmem`、`ion-compat`）-> [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers)（`GPL-2.0-only`）
   - 跨芯片 Mesa OpenHarmony WSI 与开源 GPU 驱动配方（`wsi-ohos`、`turnip`、`panvk`、`venus`）-> [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos)（`MIT`）
   - 跨芯片通用图形恢复核心引擎 -> [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery)（`Apache-2.0`）
   - 纯 Python 内核 ELF/DTB/KMI/BTF 离线校验工具 -> [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk)（`MIT`）
   - 构建 CLI、Schema、`fs-tools`、热调夹具与内置 OHOS 通用构建/启动补丁 -> [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder)（`Apache-2.0`）
   - 机型登记档案（`devices/<厂商>/<代号>/device.yaml`）与全员在研花名册（`PORTING-MATRIX.zh-CN.md`）-> [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices)（`Apache-2.0`）
   - 可选独立扩展插件（`plugins/<id>/`）-> [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin)（按各插件独立 `LICENSE`）
   - 中英双语 VitePress 文档站与架构说明 -> [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs)（`CC-BY-4.0`）
   - 跨代高通通用用户态共享仓（`qrtr-glink`、`audio-spf`、`fastrpc`、`wcn-connectivity`）-> [`PaeoniaOS-Devices/qualcomm-common`](https://github.com/PaeoniaOS-Devices/qualcomm-common)（`Apache-2.0`，私有孵化）
   - 特定芯片用户态硬件适配与板级配置 `profiles/<厂商>/<代号>/` -> `PaeoniaOS-Devices/<厂商>-<芯片>-bsp`（`Apache-2.0`）
   - 纯文本 `.dts`/`.dtsi`/`.asl`、内核补丁与树外内核模块 C 源码 -> `PaeoniaOS-Devices/<厂商>-<芯片>-kernel`（`GPL-2.0-only`）
   - 每台具体机型标配板级覆盖仓 -> `PaeoniaOS-Devices/<品牌>-<代号>-overlay`（`Apache-2.0`）
   - 每台具体机型标配闭源厂商固件隔离仓（永久私有，严禁翻公）-> `PaeoniaOS-Devices/<品牌>-<代号>-firmware`（无开源再分发许可）

> **私有孵化期轻量 CI 说明**：`PaeoniaOS-Devices` 下的私有孵化仓可在调用 `reusable-hygiene-gate.yml@main` 时显式开启 `incubation_mode: true`，继续硬拦截明文私钥、私域敏感词、断链软链与非 UTF-8 文件，同时将 DCO、宿主机路径、图片目录与草稿期非私钥二进制降级为 `::warning::` 非阻断提示；正式毕业公开前必须经零二进制干净历史脱敏导出并通过严格公开模式（`incubation_mode: false`）。开发跨芯片公共模块前，建议先提交极简 [跨芯片公共模块认领防撞卡](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml)。

---

## 3. 公私仓库后缀命名与 CI 防误公开保险丝

在现有三组织（`PaeoniaOS`、`PaeoniaOS-Devices`、`KiLiminal-Lab`）内，仓库后缀直接标识公私边界，并由通用 CI 保险丝自动硬锁校验：

1. **永久私有后缀（`-firmware`、`-dev`、`-private`）**：凡以 `-firmware`、`-dev` 或 `-private` 结尾的仓库均永久保持 `Private`，严禁翻公。如需公开纯开源零二进制固件解析工具链，统一使用 `*-fw-tools` 命名，不得占用 `-firmware` 后缀。
2. **孵化期标准名私仓（`*-bsp`、`*-kernel`、`*-overlay`、`<厂商>-common`）**：研发期保持 `Private` + `incubation_mode: true`，直接通过 Git 分支与本地 `git worktree` 并行开发，不重复建立 `-dev` 仓；成熟达 Stage 3 后仅将洗净的零历史包袱快照导出至 `Public` 并关闭 `incubation_mode`。
3. **按需开启 `*-dev`（永久 `Private`）**：仅在标准名仓库已对外 `Public`、且团队确需多人远程推送不可公开的未脱敏或逆向调试代码时按需开启（因 GitHub 同一 `Public` 仓库下所有分支均全网可见）。
4. **CI 防误公开保险丝（`reusable-hygiene-gate.yml`）**：首步 `Private-Only Visibility & Incubation Fuse` 会自动校验仓库可见性，一旦 `Public` 仓命中 `(-firmware|-dev|-private)$`（大小写不敏感）或仍开启 `incubation_mode: true`，立即报错并 `exit 1` 阻断。详见 [`PaeoniaOS-Devices/.github/TEAM-GOVERNANCE.zh-CN.md`](https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.zh-CN.md)。

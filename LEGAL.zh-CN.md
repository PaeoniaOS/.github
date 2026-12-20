[English](LEGAL.md) | **简体中文**

# PaeoniaOS 开源合规与知识产权准则

> **法律与商标非官方免责声明**
>
> **PaeoniaOS** 并非独立操作系统或新发行版，而是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的开源项目，提供硬件适配层（BSP）、内核校验工具、图形恢复与测试工具链。
> 1. **非官方声明**：本社区与华为技术有限公司（Huawei）、海思（HiSilicon）、开放原子开源基金会（OpenAtom Foundation）、小米科技有限责任公司（Xiaomi）、高通（Qualcomm）、联发科（MediaTek）、Arm Limited 或任何终端厂商**均无隶属、合作、授权或官方背书关系**。文中出现的 `OpenHarmony`、`HarmonyOS`、`鸿蒙`、`HiSilicon`、`Kirin`、`Qingyun`、`Xiaomi`、`HyperOS`、`XRING`、`玄戒`、`Snapdragon`、`Dimensity`、`Arm` 等名称均归各自权利人所有，仅用于客观说明硬件兼容范围。
> 2. **零专有二进制托管**：`PaeoniaOS` 与 `PaeoniaOS-Devices` 的 Git 仓库仅存放开源代码、构建配方与文档，**不存储、托管或再分发任何提取自商业设备的系统镜像、闭源动态库、闭源内核模块、可信应用、闭源固件或商业应用包**。

---

## 核心合规原则

### 1. 零专有二进制托管（区分 Git 源码仓与 GitHub Releases 边界）
- **Git 源码仓库**：`PaeoniaOS` 与 `PaeoniaOS-Devices` 旗下受控文件限于 UTF-8 源码、声明式配置、纯文本文档、矢量 `.svg`、文档目录（`docs/`、`brand/`、`assets/`）内的配图或有效相对软链接；严禁提交任何编译产物、闭源固件或商业包（`.so`、`.ko`、`.img`、`.erofs`、`.hap`、`.apk`、`.ta`、`.bin`、`.fw`、`.dtb`、`.dtbo`、`.aml`、`.o`、`.a`、`.pyc`、`.ttf`、`.otf`、`.sdf`）。
- **经批准的单仓白名单例外（`PaeoniaOS/uniodeck`）**：[`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) 获组织批准保留两类确定性资产：
  - **`33` 个可重建协议黄金测试向量**（`protocol/vectors/*.bin`）：由 `protocol/vectors/generate_vectors.py` 生成，十六进制预期字节清单登记在 `protocol/vectors/golden_frames.json`，并由 `crates/uniodeck-proto/tests/golden_vectors.rs` 逐字节校验。
  - **`4` 个应用 PNG 图标**：`desktop-tauri/src-tauri/icons/128x128.png`、`desktop-tauri/src-tauri/icons/32x32.png`、`desktop-tauri/src-tauri/icons/icon.png`、`ui-web/src/assets/uniodeck-icon.png`。
  - 其余仓库严禁引入 `.bin` 文件或非文档图片；所有仓库均严禁提交任何专有固件或编译二进制。
- **GitHub Releases 发布区**：严禁上传任何提取自商业设备或闭源 SDK 的专有二进制文件。Releases 仅允许托管由公开开源源码经透明构建、附带源码溯源与校验值的开源产物（涵盖 `Apache-2.0`、`MIT` 以及 `GPL-2.0-only / GPL-2.0-or-later` 内核与插件构建产物）。

### 2. `Apache-2.0`、`GPL-2.0-only` 与多协议插件的边界隔离
- **内核与用户态物理分仓（`Linux-syscall-note`）**：Linux 内核补丁、纯文本设备树/ACPI 源码（`.dts`/`.dtsi`/`.asl`）与自定义树外内核模块 C 源码独立存放于 `PaeoniaOS-Devices/<厂商>-<芯片>-kernel`（`GPL-2.0-only`）并保留上游版权声明；用户态 `VDI`/`HDI`、`Sidecar` 与 `Hybris` 桥接严格经由标准 Linux 系统调用交互，独立存放于 `Apache-2.0` 仓库（`PaeoniaOS/core`、`PaeoniaOS/recovery` 与 `PaeoniaOS-Devices/<厂商>-<芯片>-bsp`）。
- **可选多协议插件（`PaeoniaOS/plugin`）**：采用强著佐权或混合上游协议的可选插件（如 `GPL-2.0-or-later` 的 `plugins/cb1-hdr`）独立归口于 [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin)。在**仓库与分发介质层**，顶层 `Apache-2.0` 脚手架与各插件子目录遵循 `GPLv2 Section 2` 单纯聚合原则，不与 `PaeoniaOS/core` 或 `*-bsp` 静态链接；在**运行时层**，将 `GPL-2.0-or-later` 动态库载入 `Apache-2.0` 宿主进程时，组合整体按 `GPL-3.0-or-later` 兼容条款运行（`Apache-2.0` 与 `GPL-3.0` 兼容），若需宿主进程严格保持纯 `Apache-2.0`，须通过独立进程（CLI 或 IPC）调用。

### 3. 合法设备与安全完整性底线
社区工作面向用户本人合法持有并解锁的设备。禁止提交商业应用商店鉴权伪造、云端激活锁绕过或提取 DRM 私钥的代码；生物识别与硬件密钥库执行 **`Fail-Closed`（失败即拒绝）** 语义。

### 4. 第三方商业商标合规
代码、脚本、文件名及公开文档中不得混入未经授权的第三方商业品牌商标；设备私有校准资产留存于用户本机只读分区，不进入公开仓库。

### 5. 官方仓库零提权与零隐匿对抗补丁
官方分支不内置内核提权框架或挂载隐藏、风控对抗补丁。

### 6. DCO 1.1 签名与自动化门禁
两个组织下所有仓库的非合并提交均须携带 **DCO 1.1** `Signed-off-by: Name <user@domain.tld>` 签署行（`git commit -s`），并在合入前通过自动化门禁：
- **覆盖范围**：双组织 14 座公开仓中 13 座直接调用 `reusable-hygiene-gate.yml`；[`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) 经登记采用等效的仓内独立工作流（`.github/workflows/ci.yml`）并核验其白名单资产。
- **提交校验范围**（两套门禁完全一致）：
  - `pull_request`：校验 `base..head`（回落 `origin/<base>..HEAD`）内全部非合并提交。
  - `push`：校验有效 `before..HEAD` 内全部非合并提交。
  - 无有效 `push` 基准或 `workflow_dispatch`：校验最近一条非合并提交（`git rev-list --no-merges -n 1 HEAD`）。
- **签署格式**：邮箱域名须含点号（`Signed-off-by: Name <user@domain.tld>`）。

---

## 知识产权与商标反馈渠道

PaeoniaOS 尊重所有上游作者与权利人的知识产权及商标权益。如任何权利人、上游维护者或机构认为 `PaeoniaOS` 或 `PaeoniaOS-Devices` 旗下仓库中的任一文件、标识、署名或文档表述存在疑义、需要补充归属或申请移除：
- 可在 [`PaeoniaOS/.github/issues`](https://github.com/PaeoniaOS/.github/issues) 提交公开 Issue，或通过 [`PaeoniaOS/.github/security/advisories/new`](https://github.com/PaeoniaOS/.github/security/advisories/new) 提交 **GitHub 私密报告**，注明仓库名、精确文件路径及诉求。
- 社区维护者将及时核实并处理合理的修正或移除请求。

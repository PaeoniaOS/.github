[English](README.md) | **简体中文**

<p align="center">
  <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-icon.svg" width="68" height="68" alt="PaeoniaOS 标志" />
</p>

<h1 align="center">PaeoniaOS/.github</h1>

<p align="center">
  PaeoniaOS 组织规范、品牌矢量资产、明暗双主题架构图与跨仓复用 CI 门禁仓库
</p>

<p align="center">
  <a href="https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml"><img alt="CI 状态" src="https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml/badge.svg" /></a>
  <a href="LICENSE"><img alt="许可证：MIT" src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-MIT-23644C" /></a>
  <a href="https://paeoniaos.com/zh/"><img alt="文档站" src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-paeoniaos.com-D62846" /></a>
</p>

<p align="center">
  <a href="profile/README.zh-CN.md">组织主页</a> |
  <a href="LEGAL.zh-CN.md">合规准则</a> |
  <a href="DEVICE-GUIDELINES.zh-CN.md">移植规范</a> |
  <a href="CONTRIBUTING.zh-CN.md">贡献指南</a> |
  <a href="brand/BRAND.zh-CN.md">品牌规范</a>
</p>

> [!NOTE]
> PaeoniaOS **并非独立操作系统**或发行版，不开发新操作系统，公开仓库不托管厂商闭源固件或商业镜像，详见 [`LEGAL.zh-CN.md`](LEGAL.zh-CN.md)。

## 双组织 16 座公开仓与 6 座个人伴生仓生态全景

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/diagrams/ecosystem-map-zh-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="brand/diagrams/ecosystem-map-zh-light.svg" />
    <img src="brand/diagrams/ecosystem-map-zh-light.svg" alt="PaeoniaOS 双组织生态全景图" width="100%" />
  </picture>
</p>

## 仓库目录

| 路径 | 用途 |
| :--- | :--- |
| [`profile/README.zh-CN.md`](profile/README.zh-CN.md)（[English](profile/README.md)） | [`PaeoniaOS`](https://github.com/PaeoniaOS) GitHub 组织公开主页。 |
| [`LEGAL.zh-CN.md`](LEGAL.zh-CN.md)（[English](LEGAL.md)） | 开源合规、协议边界与知识产权准则。 |
| [`DEVICE-GUIDELINES.zh-CN.md`](DEVICE-GUIDELINES.zh-CN.md)（[English](DEVICE-GUIDELINES.md)） | 移植前提、`Stage 0`..`Stage 4` 验收判据与停更归档规则。 |
| [`CONTRIBUTING.zh-CN.md`](CONTRIBUTING.zh-CN.md)（[English](CONTRIBUTING.md)） | DCO 1.1 签名、SPDX 头、归仓路由与可见性保险丝说明。 |
| [`CODE_OF_CONDUCT.zh-CN.md`](CODE_OF_CONDUCT.zh-CN.md) 与 [`SECURITY.zh-CN.md`](SECURITY.zh-CN.md) | 行为准则与安全漏洞私密披露通道。 |
| [`brand/BRAND.zh-CN.md`](brand/BRAND.zh-CN.md) 与 [`brand/diagrams/`](brand/diagrams/) | 纯平牡丹徽标、PNG 图标及 5 套中英文明暗双主题 SVG 1.1 架构图（共 20 张）。 |
| [`.github/workflows/reusable-hygiene-gate.yml`](.github/workflows/reusable-hygiene-gate.yml) | 双组织复用的可见性保险丝、零二进制、防私钥、按仓 Profile 定制与 DCO 1.1 门禁。 |
| [`scripts/hygiene_gate.py`](scripts/hygiene_gate.py) 与 [`org-sync/sync-manifest.json`](org-sync/sync-manifest.json) | 统一 PEP 420 卫生门禁 CLI（支持 `default`/`docs`/`core`/`recovery`/`plugin`/`org`）及双组织共性模板同步工具。 |
| [`.github/workflows/reusable-pr-assistant.yml`](.github/workflows/reusable-pr-assistant.yml) 与 [`reusable-stale.yml`](.github/workflows/reusable-stale.yml) | 零检出 PR 分类/DCO 指引与 60 天陈旧议题清理工作流。 |

<details>
<summary>明暗双主题 SVG 架构图清单（<code>brand/diagrams/</code>）</summary>

| 图组 | 英文版 / 中文版明暗文件 | 主要复用位置 |
| :--- | :--- | :--- |
| 生态全景图 | `ecosystem-map-{light,dark}.svg` / `ecosystem-map-zh-{light,dark}.svg` | `PaeoniaOS/.github`、`PaeoniaOS/PaeoniaOS`、`ohos-kernel-drivers`、`docs` |
| `2+2` 移植与同步流 | `porting-2plus2-{light,dark}.svg` / `porting-2plus2-zh-{light,dark}.svg` | `PaeoniaOS/PaeoniaOS`、`PaeoniaOS-Devices/.github`、`devices`、`docs` |
| 核心运行时栈 | `core-runtime-stack-{light,dark}.svg` / `core-runtime-stack-zh-{light,dark}.svg` | `mesa-ohos`、`docs`（`core`、图形与 Sidecar） |
| 双轨构建流水线 | `byof-build-flow-{light,dark}.svg` / `byof-build-flow-zh-{light,dark}.svg` | `gki-sdk`、`docs`（`byof-workflow`、`ci-and-building`、`builder`） |
| 图形恢复架构 | `recovery-architecture-{light,dark}.svg` / `recovery-architecture-zh-{light,dark}.svg` | `docs`（`recovery`、`recovery-and-plugins`） |

</details>

## 复用 CI 门禁接入方式

在任意 `PaeoniaOS` 或 `PaeoniaOS-Devices` 仓库的 `.github/workflows/ci.yml` 中调用：

```yaml
jobs:
  hygiene:
    uses: PaeoniaOS/.github/.github/workflows/reusable-hygiene-gate.yml@main
```

```bash
# 提 PR 前本地使用 DCO 1.1 签名
git commit -s -m "docs: update porting notes"
```

> **CI 校验边界**：`hygiene-selfcheck.yml` 校验 `CODEOWNERS`、工作流与 Dependabot YAML 语法、PR 助手 JS 语法、16 项可见性保险丝单测与复用卫生/DCO 1.1 门禁；**不**校验下游各仓编译、组织权限配置或 SVG 渲染效果。

## 参考资料与致谢

- 合规与提交标准：[SPDX 协议清单](https://spdx.org/licenses/)、[`Linux-syscall-note`](https://spdx.org/licenses/Linux-syscall-note.html) 与 [DCO 1.1](https://developercertificate.org/)
- 上游项目与完整 52 条参考资料目录：[OpenHarmony 官网](https://www.openharmony.cn/)、[Linux 内核](https://www.kernel.org/) 与 [paeoniaos.com/zh/community/references](https://paeoniaos.com/zh/community/references)

## 相关链接与协议

- 旗舰主仓与文档：[`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) | [`paeoniaos.com/zh/`](https://paeoniaos.com/zh/) | [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github)
- 开源协议：[MIT](LICENSE)。独立开源项目，与任何芯片或设备厂商无隶属关系。

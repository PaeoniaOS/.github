[English](README.md) | **简体中文**

# PaeoniaOS/.github

[![CI 状态](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml/badge.svg)](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml) [![最新版本](https://img.shields.io/github/v/release/PaeoniaOS/.github?include_prereleases&label=Release)](https://github.com/PaeoniaOS/.github/releases) [![开源许可证: MIT](https://img.shields.io/badge/License-MIT-23644C)](LICENSE) [![官方文档站](https://img.shields.io/badge/Docs-PaeoniaOS_Portal-D62846)](https://paeoniaos.github.io/docs/zh/)

> **官方文档专题**：[PaeoniaOS 官方文档站](https://paeoniaos.github.io/docs/zh/)  
> **开发阶段与合规说明**：PaeoniaOS 处于早期迭代阶段，接口与目录结构仍可能调整。公开仓库仅存放开源代码、构建配方与文档，不托管任何闭源固件或商业预编译镜像；完整合规与非官方关联说明见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

---

## 1. 治理文档与可复用工作流目录索引

| 文件 / 路径 | 核心职责 |
| :--- | :--- |
| [`profile/README.zh-CN.md`](profile/README.zh-CN.md)（[English](profile/README.md)） | [`PaeoniaOS`](https://github.com/PaeoniaOS) GitHub 组织公开主页。 |
| [`LEGAL.zh-CN.md`](LEGAL.zh-CN.md)（[English](LEGAL.md)） | 开源合规与知识产权准则。 |
| [`DEVICE-GUIDELINES.zh-CN.md`](DEVICE-GUIDELINES.zh-CN.md)（[English](DEVICE-GUIDELINES.md)） | 设备移植前提、工程阶段分级与维护归档规则。 |
| [`CONTRIBUTING.zh-CN.md`](CONTRIBUTING.zh-CN.md)（[English](CONTRIBUTING.md)） | DCO 1.1 签名、SPDX 许可证头与双组织归仓路由。 |
| [`CODE_OF_CONDUCT.zh-CN.md`](CODE_OF_CONDUCT.zh-CN.md)（[English](CODE_OF_CONDUCT.md)） | 社区行为准则与反馈渠道。 |
| [`SECURITY.zh-CN.md`](SECURITY.zh-CN.md)（[English](SECURITY.md)） | 安全漏洞披露策略。 |
| [`brand/BRAND.zh-CN.md`](brand/BRAND.zh-CN.md)（[English](brand/BRAND.md)）、[`brand/logo.svg`](brand/logo.svg) 与 [`brand/ecosystem-map.svg`](brand/ecosystem-map.svg) | 官方矢量徽章、20 仓生态全景矢量图与品牌使用规范。 |
| [`.github/FUNDING.yml`](.github/FUNDING.yml) | 组织默认 Sponsor 按钮配置，指向维护者 [`@Hi-Jiajun` 的个人赞助页](https://github.com/Hi-Jiajun/Hi-Jiajun/blob/main/SPONSOR.zh-CN.md)（非组织公账）。 |
| [`.github/CODEOWNERS`](.github/CODEOWNERS) 与 [`.github/dependabot.yml`](.github/dependabot.yml) | 默认代码审阅责任人与 GitHub Actions 每周依赖自动更新配置。 |
| [`.github/workflows/reusable-hygiene-gate.yml`](.github/workflows/reusable-hygiene-gate.yml) | 跨组织复用的零二进制、防私钥泄露与 DCO 1.1 CI 门禁。 |
| [`.github/workflows/reusable-pr-assistant.yml`](.github/workflows/reusable-pr-assistant.yml) 与 [`.github/workflows/reusable-stale.yml`](.github/workflows/reusable-stale.yml) | 跨仓可复用的零检出 PR 协助（DCO 自助补签指引、自动贴标与首次贡献者欢迎）及 60 天宽松陈旧生命周期工作流。 |

---

## 2. 治理边界与安全策略

- **零专有二进制托管（含已登记的 `PaeoniaOS/uniodeck` 白名单例外）**：双组织公开仓默认仅接收纯文本 UTF-8 源码、声明式配置、文档与文档配图；经组织正式批准的唯一例外登记于 [`LEGAL.zh-CN.md`](LEGAL.zh-CN.md)，仅限 [`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) 的 `33` 个可重建协议黄金测试向量（`protocol/vectors/*.bin`，由 `protocol/vectors/generate_vectors.py` 生成、在 `protocol/vectors/golden_frames.json` 中记录预期十六进制字节清单并由 `crates/uniodeck-proto/tests/golden_vectors.rs` 逐字节校验）与 `4` 个应用 PNG 图标（`desktop-tauri/src-tauri/icons/128x128.png`、`desktop-tauri/src-tauri/icons/32x32.png`、`desktop-tauri/src-tauri/icons/icon.png` 与 `ui-web/src/assets/uniodeck-icon.png`）。
- **卫生与 DCO 1.1 门禁（13 仓复用 + 1 仓登记独立实现）**：双组织 14 座公开仓中 13 座直接复用 `reusable-hygiene-gate.yml`，[`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) 经正式登记采用等效的仓内独立卫生与 DCO 1.1 工作流实现（`.github/workflows/ci.yml`）；两套门禁执行完全一致的提交范围与正则校验规则：PR 检查 `base..head`（回落 `origin/<base>..HEAD`）内全部非合并提交，`push` 检查有效 `before..HEAD` 内全部非合并提交，无有效 `push` 基准或手动触发（`workflow_dispatch`）时统一回落检查最近一条非合并提交（`git rev-list --no-merges -n 1 HEAD`，自动跳过合并提交），且均严格要求邮箱域名含点号的 `Signed-off-by: Name <user@domain.tld>` 格式。
- **零检出 PR 自动化**：`reusable-pr-assistant.yml` 在 `pull_request_target` 上仅通过 REST API 运行（绝不执行 `actions/checkout`），为贡献者提供 DCO 1.1 补签指引与自动贴标。
- **宽松陈旧生命周期**：`reusable-stale.yml` 采用 60 天标记 / 14 天关闭策略，并永久豁免 `pinned`、`roadmap`、`device-intake`、`security` 与 `keep-open` 标签。

---

## 3. 快速接入（30 秒复用门禁与 DCO 签名）

```yaml
# 在 PaeoniaOS 或 PaeoniaOS-Devices 下游仓库的 .github/workflows/ci.yml 中引用：
jobs:
  hygiene:
    uses: PaeoniaOS/.github/.github/workflows/reusable-hygiene-gate.yml@main
```

```bash
# 本地提交时强制附带 DCO 1.1 签名：
git commit -s -m "docs: update porting notes"
```

---

## 4. 上下游协同与生态仓库

- **官方文档站点**：[`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs)（`https://paeoniaos.github.io/docs/zh/`）
- **设备移植分组织与索引**：[`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github) 与 [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices)
- **核心平台仓库**：[`PaeoniaOS/core`](https://github.com/PaeoniaOS/core)、[`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder)、[`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk)、[`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin)、[`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) 与 [`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck)

---

## 5. 开源许可证与合规

- 本治理模板与工作流仓库遵循 [MIT License](LICENSE) 开源。
- **开源合规与贡献**：仅接收纯文本源码与配置（不含任何闭源固件或编译二进制），提交须附带 DCO 1.1 签名（`git commit -s`），详见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md) 与 [`CONTRIBUTING.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.zh-CN.md)。
- **非官方声明**：本项目为独立开源社区维护，与各芯片及终端厂商无隶属或背书关系，文中品牌名称仅用于硬件兼容说明。

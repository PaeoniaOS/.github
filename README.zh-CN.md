[English](README.md) | **简体中文**

# PaeoniaOS/.github

[![CI 状态](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml/badge.svg)](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml) [![最新版本](https://img.shields.io/github/v/release/PaeoniaOS/.github?include_prereleases&label=%E7%89%88%E6%9C%AC)](https://github.com/PaeoniaOS/.github/releases) [![开源许可证：MIT](https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-MIT-23644C)](LICENSE) [![官方文档站](https://img.shields.io/badge/%E6%96%87%E6%A1%A3-PaeoniaOS_%E4%B8%AD%E6%96%87%E9%97%A8%E6%88%B7-D62846)](https://paeoniaos.github.io/docs/zh/)

> **官方文档专题**：[PaeoniaOS 官方文档站](https://paeoniaos.github.io/docs/zh/)  
> **项目定位与合规说明**：PaeoniaOS **并非独立操作系统**，而是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的开源项目（提供硬件适配层、内核校验、图形恢复与测试工具）。当前处于早期迭代阶段，公开仓库不托管闭源固件或商业预编译镜像；完整合规与非官方关联说明见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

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
| [`brand/BRAND.zh-CN.md`](brand/BRAND.zh-CN.md)（[English](brand/BRAND.md)）与 [`brand/`](brand/) 资产（`paeonia-icon.svg`、`logo.svg` [镜像自 `paeonia-icon.svg`]、`paeonia-lockup-light.svg`、`paeonia-lockup-dark.svg`、`paeonia-favicon-64.png`、`paeonia-icon-512.png`、`ecosystem-map.svg`） | 官方纯平矢量标识、2 枚 PNG 图标、20 仓拓扑图与品牌使用规范。 |
| [`.github/FUNDING.yml`](.github/FUNDING.yml) | 组织默认 Sponsor 按钮配置，指向维护者 [`@Hi-Jiajun` 的个人赞助页](https://github.com/Hi-Jiajun/Hi-Jiajun/blob/main/SPONSOR.zh-CN.md)（非组织公账）。 |
| [`.github/CODEOWNERS`](.github/CODEOWNERS) 与 [`.github/dependabot.yml`](.github/dependabot.yml) | 默认代码审阅责任人与 GitHub Actions 每周依赖自动更新配置。 |
| [`.github/workflows/reusable-hygiene-gate.yml`](.github/workflows/reusable-hygiene-gate.yml) | 跨组织复用的零二进制、防私钥泄露与 DCO 1.1 CI 门禁。 |
| [`.github/workflows/reusable-pr-assistant.yml`](.github/workflows/reusable-pr-assistant.yml) 与 [`.github/workflows/reusable-stale.yml`](.github/workflows/reusable-stale.yml) | 跨仓可复用的零检出 PR 协助（DCO 自助补签指引、自动贴标与首次贡献者欢迎）及 60 天宽松陈旧生命周期工作流。 |

---

## 2. 治理边界与安全策略

- **零专有二进制托管（含 `PaeoniaOS/uniodeck` 白名单例外）**：双组织公开仓仅接收纯文本 UTF-8 源码、配置、文档与文档配图；唯一获批的仓级白名单（[`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) 的 `33` 个可重建协议黄金测试向量与 `4` 个应用 PNG 图标）详见 [`LEGAL.zh-CN.md`](LEGAL.zh-CN.md)。
- **卫生与 DCO 1.1 门禁**：双组织 14 座公开仓中 13 座调用 `reusable-hygiene-gate.yml`，[`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) 运行经登记的等效仓内工作流（`.github/workflows/ci.yml`）；两套门禁的提交范围与 DCO 1.1 签名格式规则详见 [`LEGAL.zh-CN.md`](LEGAL.zh-CN.md)。
- **零检出 PR 自动化**：`reusable-pr-assistant.yml` 在 `pull_request_target` 上仅通过 REST API 运行（绝不执行 `actions/checkout`），为贡献者提供 DCO 1.1 补签指引与自动贴标。
- **宽松陈旧生命周期**：`reusable-stale.yml` 采用 60 天标记 / 14 天关闭策略，并永久豁免 `pinned`、`roadmap`、`device-intake`、`security` 与 `keep-open` 标签。

---

## 3. 快速接入（复用门禁与 DCO 签名）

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

## 4. 相关仓库

- **官方文档站点**：[`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs)（`https://paeoniaos.github.io/docs/zh/`）
- **设备移植分组织与索引**：[`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github) 与 [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices)
- **核心适配与工具链仓库**：[`PaeoniaOS/core`](https://github.com/PaeoniaOS/core)、[`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder)、[`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk)、[`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin)、[`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) 与 [`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck)

---

## 5. 开源许可证与合规

- 本治理模板与工作流仓库遵循 [MIT License](LICENSE) 开源。
- **开源合规与贡献**：仅接收纯文本源码与配置（不含任何闭源固件或编译二进制），提交须附带 DCO 1.1 签名（`git commit -s`），详见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md) 与 [`CONTRIBUTING.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.zh-CN.md)。
- **项目定位与非官方声明**：PaeoniaOS 并非独立操作系统，而是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的独立开源项目，与各芯片及终端厂商无隶属或背书关系，文中品牌名称仅用于硬件兼容说明。

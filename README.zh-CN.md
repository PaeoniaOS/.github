[English](README.md) | **简体中文**

# PaeoniaOS/.github

[![CI 状态](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml/badge.svg)](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml) [![许可证：MIT](https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-MIT-23644C)](LICENSE) [![文档站](https://img.shields.io/badge/%E6%96%87%E6%A1%A3-paeoniaos.com-D62846)](https://paeoniaos.com/zh/)

`PaeoniaOS` 与 `PaeoniaOS-Devices` 的组织主页、合规与移植规范、品牌资产、Issue 模板和跨仓复用工作流。PaeoniaOS 不是独立操作系统或发行版，不托管厂商闭源固件或商业镜像，详见 [`LEGAL.zh-CN.md`](LEGAL.zh-CN.md)。

## 目录

| 路径 | 用途 |
| :--- | :--- |
| [`profile/README.zh-CN.md`](profile/README.zh-CN.md)（[English](profile/README.md)） | [`PaeoniaOS`](https://github.com/PaeoniaOS) GitHub 组织公开主页。 |
| [`LEGAL.zh-CN.md`](LEGAL.zh-CN.md)（[English](LEGAL.md)） | 开源合规、协议边界与知识产权准则。 |
| [`DEVICE-GUIDELINES.zh-CN.md`](DEVICE-GUIDELINES.zh-CN.md)（[English](DEVICE-GUIDELINES.md)） | 移植前提、`Stage 0`..`Stage 4` 阶段判据与停更归档规则。 |
| [`CONTRIBUTING.zh-CN.md`](CONTRIBUTING.zh-CN.md)（[English](CONTRIBUTING.md)） | DCO 1.1（`git commit -s`）、SPDX 头、归仓路由与可见性保险丝。 |
| [`CODE_OF_CONDUCT.zh-CN.md`](CODE_OF_CONDUCT.zh-CN.md)（[English](CODE_OF_CONDUCT.md)）与 [`SECURITY.zh-CN.md`](SECURITY.zh-CN.md)（[English](SECURITY.md)） | 行为准则与安全漏洞披露策略。 |
| [`brand/BRAND.zh-CN.md`](brand/BRAND.zh-CN.md)（[English](brand/BRAND.md)）与 [`brand/`](brand/) | 纯平 SVG 标识（`paeonia-icon.svg`、`logo.svg`、`paeonia-lockup-{light,dark}.svg`）、PNG 图标（`64`/`512`）及 `ecosystem-map.svg`。 |
| [`.github/FUNDING.yml`](.github/FUNDING.yml)、[`.github/CODEOWNERS`](.github/CODEOWNERS)、[`.github/dependabot.yml`](.github/dependabot.yml) | 默认赞赏配置（`@Hi-Jiajun`）、`* @Hi-Jiajun` 默认审阅路由（`team-core-maintainers` 保留 `maintain` 协作权，需请审时手动 `@`）与每周 Actions 更新。 |
| [`.github/workflows/reusable-hygiene-gate.yml`](.github/workflows/reusable-hygiene-gate.yml) | 跨组织可见性保险丝、零二进制、防私钥与 DCO 1.1 门禁。 |
| [`.github/workflows/reusable-pr-assistant.yml`](.github/workflows/reusable-pr-assistant.yml) 与 [`reusable-stale.yml`](.github/workflows/reusable-stale.yml) | 零检出（`pull_request_target`，纯 REST）PR 贴标/DCO 指引与 60 天陈旧标记（豁免 `pinned`、`roadmap`、`device-intake`、`security`、`keep-open`）。 |

## 接入方式

在任意 `PaeoniaOS` 或 `PaeoniaOS-Devices` 仓库的 `.github/workflows/ci.yml` 中调用（双组织全部 16 座公开仓默认以 `incubation_mode: false` 运行）：

```yaml
jobs:
  hygiene:
    uses: PaeoniaOS/.github/.github/workflows/reusable-hygiene-gate.yml@main
```

提 PR 前本地使用 DCO 1.1 签名：

```bash
git commit -s -m "docs: update porting notes"
```

## 相关链接与协议

- 入口总仓与文档：[`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) | [`paeoniaos.com/zh/`](https://paeoniaos.com/zh/) | [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github)
- 开源协议：[MIT](LICENSE)。独立开源项目，与任何芯片或设备厂商无隶属关系。

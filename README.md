**English** | [简体中文](README.zh-CN.md)

# UniOHOS/.github

[![CI](https://github.com/UniOHOS/.github/actions/workflows/hygiene-selfcheck.yml/badge.svg)](https://github.com/UniOHOS/.github/actions/workflows/hygiene-selfcheck.yml) [![Latest Release](https://img.shields.io/github/v/release/UniOHOS/.github?include_prereleases&label=Release)](https://github.com/UniOHOS/.github/releases) [![License: MIT](https://img.shields.io/badge/License-MIT-2563eb)](LICENSE) [![Docs Portal](https://img.shields.io/badge/Docs-UniOHOS_Portal-0A59F7)](https://uniohos.github.io/docs/)

> **Official Documentation**: [UniOHOS Documentation Portal](https://uniohos.github.io/docs/)  
> **Early Development & Compliance**: UniOHOS is under active development and interfaces may change. Public repositories contain source code, recipes, and documentation only (no proprietary firmware or prebuilt commercial images); see [`LEGAL.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.md) for full compliance and non-affiliation terms.

---

## 1. Governance & Reusable Workflow Contents

| File / Path | Scope |
| :--- | :--- |
| [`profile/README.md`](profile/README.md) ([Chinese](profile/README.zh-CN.md)) | Public GitHub Organization frontpage for [`UniOHOS`](https://github.com/UniOHOS). |
| [`LEGAL.md`](LEGAL.md) ([Chinese](LEGAL.zh-CN.md)) | Open-Source Compliance & Intellectual Property Policy. |
| [`DEVICE-GUIDELINES.md`](DEVICE-GUIDELINES.md) ([Chinese](DEVICE-GUIDELINES.zh-CN.md)) | Device Porting Prerequisites, Engineering Support Stages, and Maintenance Policy. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) ([Chinese](CONTRIBUTING.zh-CN.md)) | DCO 1.1 (`git commit -s`), SPDX headers, and Dual-Org repository routing. |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) ([Chinese](CODE_OF_CONDUCT.zh-CN.md)) | Community conduct guidelines and reporting process. |
| [`SECURITY.md`](SECURITY.md) ([Chinese](SECURITY.zh-CN.md)) | Security vulnerability disclosure policy. |
| [`brand/BRAND.md`](brand/BRAND.md) ([Chinese](brand/BRAND.zh-CN.md)), [`brand/logo.svg`](brand/logo.svg), & [`brand/ecosystem-map.svg`](brand/ecosystem-map.svg) | Official flat vector emblem, 20-repository ecosystem diagram, and brand usage rules. |
| [`.github/FUNDING.yml`](.github/FUNDING.yml) | Default organization-wide Sponsor link pointing to maintainer [`@Hi-Jiajun`'s personal sponsorship page](https://github.com/Hi-Jiajun/Hi-Jiajun/blob/main/SPONSOR.md). |
| [`.github/CODEOWNERS`](.github/CODEOWNERS) & [`.github/dependabot.yml`](.github/dependabot.yml) | Default code owner review routing and weekly GitHub Actions dependency updates. |
| [`.github/workflows/reusable-hygiene-gate.yml`](.github/workflows/reusable-hygiene-gate.yml) | Shared Zero-Blob, Secret & DCO 1.1 CI gate across both organizations. |
| [`.github/workflows/reusable-pr-assistant.yml`](.github/workflows/reusable-pr-assistant.yml) & [`.github/workflows/reusable-stale.yml`](.github/workflows/reusable-stale.yml) | Shared zero-code-execution PR triage / DCO self-service hints and 60-day stale lifecycle workflows. |

---

## 2. Governance Boundaries & Security Posture

- **Zero Proprietary Binary Hosting (With Registered `UniOHOS/uniodeck` Allowlist Exception)**: All public repositories accept UTF-8 source, configuration, documentation, and documentation images only, with one formally approved repository-scoped exception documented in [`LEGAL.md`](LEGAL.md) for [`UniOHOS/uniodeck`](https://github.com/UniOHOS/uniodeck) (`33` deterministic rebuildable protocol golden test vectors under `protocol/vectors/*.bin` with checksum manifest plus `4` PNG application icons).
- **Hygiene & DCO 1.1 Gate (13 Shared + 1 Registered Independent Implementation)**: 13 of 14 dual-org repositories invoke `reusable-hygiene-gate.yml`, while [`UniOHOS/uniodeck`](https://github.com/UniOHOS/uniodeck) is formally registered as an approved independent in-repo hygiene and DCO 1.1 workflow implementation (`.github/workflows/ci.yml`).
- **Zero-Checkout PR Automation**: `reusable-pr-assistant.yml` runs on `pull_request_target` using REST API calls only (zero `actions/checkout` execution of untrusted PR code) to assist contributors with DCO 1.1 sign-off and triage labels.
- **Conservative Stale Lifecycle**: `reusable-stale.yml` marks inactive issues/PRs after 60 days (14-day close grace) and exempts `pinned`, `roadmap`, `device-intake`, `security`, and `keep-open`.

---

## 3. Quick Start (30-Second Reusable Gate & DCO Sign-Off)

```yaml
# .github/workflows/ci.yml in any UniOHOS or UniOHOS-Devices repository
jobs:
  hygiene:
    uses: UniOHOS/.github/.github/workflows/reusable-hygiene-gate.yml@main
```

```bash
# Sign off commits locally under DCO 1.1 before opening a Pull Request
git commit -s -m "docs: update porting notes"
```

---

## 4. Upstream & Downstream Ecosystem

- **Official Documentation Portal**: [`UniOHOS/docs`](https://github.com/UniOHOS/docs) (`https://uniohos.github.io/docs/`)
- **Device Porting Sub-Organization**: [`UniOHOS-Devices/.github`](https://github.com/UniOHOS-Devices/.github) & [`UniOHOS/devices`](https://github.com/UniOHOS/devices)
- **Core Platform Repositories**: [`UniOHOS/core`](https://github.com/UniOHOS/core), [`UniOHOS/builder`](https://github.com/UniOHOS/builder), [`UniOHOS/gki-sdk`](https://github.com/UniOHOS/gki-sdk), [`UniOHOS/plugin`](https://github.com/UniOHOS/plugin), [`UniOHOS/recovery`](https://github.com/UniOHOS/recovery), and [`UniOHOS/uniodeck`](https://github.com/UniOHOS/uniodeck)

---

## 5. License & Compliance

- Repository governance templates and scripts are licensed under the [MIT License](LICENSE).
- **Compliance & Contributing**: Source and configuration only (zero proprietary binaries); commits require DCO 1.1 sign-off (`git commit -s`). See [`LEGAL.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.md) and [`CONTRIBUTING.md`](https://github.com/UniOHOS/.github/blob/main/CONTRIBUTING.md).
- **Non-Affiliation**: Independent open-source community, not affiliated with any silicon or device vendor; brand names are used solely for hardware compatibility identification.

**English** | [简体中文](README.zh-CN.md)

# PaeoniaOS/.github

[![CI](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml/badge.svg)](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml) [![Latest Release](https://img.shields.io/github/v/release/PaeoniaOS/.github?include_prereleases&label=Release)](https://github.com/PaeoniaOS/.github/releases) [![License: MIT](https://img.shields.io/badge/License-MIT-23644C)](LICENSE) [![Docs Portal](https://img.shields.io/badge/Docs-PaeoniaOS_Portal-D62846)](https://paeoniaos.github.io/docs/)

> **Official Documentation**: [PaeoniaOS Documentation Portal](https://paeoniaos.github.io/docs/)  
> **Project Scope & Compliance**: PaeoniaOS is **not a standalone operating system**; it is an open-source project porting HarmonyOS & OpenHarmony to non-native hardware (BSP, verification, recovery, and tooling). Currently under active development with zero proprietary firmware or prebuilt commercial images hosted; see [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

---

## 1. Governance & Reusable Workflow Contents

| File / Path | Scope |
| :--- | :--- |
| [`profile/README.md`](profile/README.md) ([Chinese](profile/README.zh-CN.md)) | Public GitHub Organization frontpage for [`PaeoniaOS`](https://github.com/PaeoniaOS). |
| [`LEGAL.md`](LEGAL.md) ([Chinese](LEGAL.zh-CN.md)) | Open-Source Compliance & Intellectual Property Policy. |
| [`DEVICE-GUIDELINES.md`](DEVICE-GUIDELINES.md) ([Chinese](DEVICE-GUIDELINES.zh-CN.md)) | Device Porting Prerequisites, Engineering Support Stages, and Maintenance Policy. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) ([Chinese](CONTRIBUTING.zh-CN.md)) | DCO 1.1 (`git commit -s`), SPDX headers, and Dual-Org repository routing. |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) ([Chinese](CODE_OF_CONDUCT.zh-CN.md)) | Community conduct guidelines and reporting process. |
| [`SECURITY.md`](SECURITY.md) ([Chinese](SECURITY.zh-CN.md)) | Security vulnerability disclosure policy. |
| [`brand/BRAND.md`](brand/BRAND.md) ([Chinese](brand/BRAND.zh-CN.md)) & [`brand/`](brand/) assets (`paeonia-icon.svg`, `logo.svg` mirror of `paeonia-icon.svg`, `paeonia-lockup-light.svg`, `paeonia-lockup-dark.svg`, `paeonia-favicon-64.png`, `paeonia-icon-512.png`, `ecosystem-map.svg`) | Official flat vector emblems, PNG icons, 20-repository diagram, and brand usage rules. |
| [`.github/FUNDING.yml`](.github/FUNDING.yml) | Default organization-wide Sponsor link pointing to maintainer [`@Hi-Jiajun`'s personal sponsorship page](https://github.com/Hi-Jiajun/Hi-Jiajun/blob/main/SPONSOR.md). |
| [`.github/CODEOWNERS`](.github/CODEOWNERS) & [`.github/dependabot.yml`](.github/dependabot.yml) | Default code owner review routing and weekly GitHub Actions dependency updates. |
| [`.github/workflows/reusable-hygiene-gate.yml`](.github/workflows/reusable-hygiene-gate.yml) | Shared Zero-Blob, Secret & DCO 1.1 CI gate across both organizations. |
| [`.github/workflows/reusable-pr-assistant.yml`](.github/workflows/reusable-pr-assistant.yml) & [`.github/workflows/reusable-stale.yml`](.github/workflows/reusable-stale.yml) | Shared zero-code-execution PR triage / DCO self-service hints and 60-day stale lifecycle workflows. |

---

## 2. Governance Boundaries & Security Posture

- **Zero Proprietary Binary Hosting (With `PaeoniaOS/uniodeck` Exception)**: Public repositories accept UTF-8 source, configuration, docs, and documentation images only. The sole approved allowlist (`33` rebuildable protocol golden vectors and `4` app PNG icons in [`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck)) is specified in [`LEGAL.md`](LEGAL.md).
- **Hygiene & DCO 1.1 Gate**: 13 of 14 dual-org repositories call `reusable-hygiene-gate.yml`, and [`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) runs an approved equivalent workflow (`.github/workflows/ci.yml`). Both enforce the same commit-range and dotted-domain `Signed-off-by:` DCO 1.1 rules documented in [`LEGAL.md`](LEGAL.md).
- **Zero-Checkout PR Automation**: `reusable-pr-assistant.yml` runs on `pull_request_target` using REST API calls only (zero `actions/checkout` execution of untrusted PR code) to assist contributors with DCO 1.1 sign-off and triage labels.
- **Conservative Stale Lifecycle**: `reusable-stale.yml` marks inactive issues/PRs after 60 days (14-day close grace) and exempts `pinned`, `roadmap`, `device-intake`, `security`, and `keep-open`.

---

## 3. Quick Start (Reusable Gate & DCO Sign-Off)

```yaml
# .github/workflows/ci.yml in any PaeoniaOS or PaeoniaOS-Devices repository
jobs:
  hygiene:
    uses: PaeoniaOS/.github/.github/workflows/reusable-hygiene-gate.yml@main
```

```bash
# Sign off commits locally under DCO 1.1 before opening a Pull Request
git commit -s -m "docs: update porting notes"
```

---

## 4. Upstream & Downstream Ecosystem

- **Official Documentation Portal**: [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) (`https://paeoniaos.github.io/docs/`)
- **Device Porting Sub-Organization**: [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github) & [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices)
- **Core Porting & Tooling Repositories**: [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core), [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder), [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk), [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin), [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery), and [`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck)

---

## 5. License & Compliance

- Repository governance templates and scripts are licensed under the [MIT License](LICENSE).
- **Compliance & Contributing**: Source and configuration only (zero proprietary binaries); commits require DCO 1.1 sign-off (`git commit -s`). See [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md) and [`CONTRIBUTING.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.md).
- **Non-Affiliation**: PaeoniaOS is not a standalone operating system; it is an independent open-source project porting HarmonyOS & OpenHarmony to non-native hardware, not affiliated with any silicon or device vendor; brand names are used solely for hardware compatibility identification.

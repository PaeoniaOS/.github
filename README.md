**English** | [简体中文](README.zh-CN.md)

# UniOHOS/.github

Organization-wide governance, open-source compliance policy, device porting guidelines, issue/PR templates, brand guidelines, and shared CI workflows for **`UniOHOS`** and **`UniOHOS-Devices`**.

## Contents

- [`profile/README.md`](profile/README.md) ([Chinese](profile/README.zh-CN.md)): Public GitHub Organization frontpage.
- [`LEGAL.md`](LEGAL.md) ([Chinese](LEGAL.zh-CN.md)): Open-Source Compliance & Intellectual Property Policy.
- [`DEVICE-GUIDELINES.md`](DEVICE-GUIDELINES.md) ([Chinese](DEVICE-GUIDELINES.zh-CN.md)): Device Porting Prerequisites, Engineering Support Stages, and Maintenance Policy.
- [`CONTRIBUTING.md`](CONTRIBUTING.md) ([Chinese](CONTRIBUTING.zh-CN.md)): DCO 1.1 (`git commit -s`), SPDX headers, and Dual-Org repository routing.
- [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) ([Chinese](CODE_OF_CONDUCT.zh-CN.md)): Community conduct guidelines and reporting process.
- [`SECURITY.md`](SECURITY.md) ([Chinese](SECURITY.zh-CN.md)): Security vulnerability disclosure policy.
- [`brand/BRAND.md`](brand/BRAND.md) ([Chinese](brand/BRAND.zh-CN.md)) & [`brand/logo.svg`](brand/logo.svg): Official flat vector emblem and brand usage rules.
- [`.github/FUNDING.yml`](.github/FUNDING.yml): Default organization-wide Sponsor link pointing to maintainer [`@Hi-Jiajun`'s personal sponsorship page](https://github.com/Hi-Jiajun/Hi-Jiajun/blob/main/SPONSOR.md).
- [`.github/CODEOWNERS`](.github/CODEOWNERS) & [`.github/dependabot.yml`](.github/dependabot.yml): Default code owner review routing and weekly GitHub Actions dependency updates.
- [`.github/workflows/reusable-hygiene-gate.yml`](.github/workflows/reusable-hygiene-gate.yml): Shared Zero-Blob, Secret & DCO 1.1 CI gate across both organizations.
- [`.github/workflows/reusable-pr-assistant.yml`](.github/workflows/reusable-pr-assistant.yml) & [`.github/workflows/reusable-stale.yml`](.github/workflows/reusable-stale.yml): Shared zero-code-execution PR triage / DCO self-service hints and 60-day stale lifecycle workflows.

- **Compliance & Contributing**: Source and configuration only (zero proprietary binaries); commits require DCO 1.1 sign-off (`git commit -s`). See [`LEGAL.md`](https://github.com/UniOHOS/.github/blob/main/LEGAL.md) and [`CONTRIBUTING.md`](https://github.com/UniOHOS/.github/blob/main/CONTRIBUTING.md).
- **Non-Affiliation**: Independent open-source community, not affiliated with any silicon or device vendor; brand names are used solely for hardware compatibility identification.

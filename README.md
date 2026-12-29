**English** | [简体中文](README.zh-CN.md)

# PaeoniaOS/.github

[![CI](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml/badge.svg)](https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-23644C)](LICENSE) [![Docs](https://img.shields.io/badge/Docs-paeoniaos.com-D62846)](https://paeoniaos.com/)

Organization profile, legal and device guidelines, brand assets, issue templates, and shared GitHub Actions workflows for `PaeoniaOS` and `PaeoniaOS-Devices`. PaeoniaOS is not a standalone OS distribution and hosts zero vendor firmware or commercial images; see [`LEGAL.md`](LEGAL.md).

## Contents

| Path | Purpose |
| :--- | :--- |
| [`profile/README.md`](profile/README.md) ([中文](profile/README.zh-CN.md)) | GitHub organization frontpage for [`PaeoniaOS`](https://github.com/PaeoniaOS). |
| [`LEGAL.md`](LEGAL.md) ([中文](LEGAL.zh-CN.md)) | Open-source compliance, license boundaries, and IP policy. |
| [`DEVICE-GUIDELINES.md`](DEVICE-GUIDELINES.md) ([中文](DEVICE-GUIDELINES.zh-CN.md)) | Porting prerequisites, `Stage 0`..`Stage 4` criteria, and archival policy. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) ([中文](CONTRIBUTING.zh-CN.md)) | DCO 1.1 (`git commit -s`), SPDX headers, repo routing, and visibility fuse rules. |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) ([中文](CODE_OF_CONDUCT.zh-CN.md)) & [`SECURITY.md`](SECURITY.md) ([中文](SECURITY.zh-CN.md)) | Conduct guidelines and vulnerability reporting. |
| [`brand/BRAND.md`](brand/BRAND.md) ([中文](brand/BRAND.zh-CN.md)) & [`brand/`](brand/) | Flat vector SVG marks (`paeonia-icon.svg`, `logo.svg`, `paeonia-lockup-{light,dark}.svg`), PNG icons (`64`/`512`), and `ecosystem-map.svg`. |
| [`.github/FUNDING.yml`](.github/FUNDING.yml), [`.github/CODEOWNERS`](.github/CODEOWNERS), [`.github/dependabot.yml`](.github/dependabot.yml) | Default sponsor link (`@Hi-Jiajun`), `* @Hi-Jiajun` default code owner routing (`team-core-maintainers` keeps `maintain` access; request review via `@` on demand), weekly Actions updates. |
| [`.github/workflows/reusable-hygiene-gate.yml`](.github/workflows/reusable-hygiene-gate.yml) | Shared visibility fuse, zero-blob, secret, and DCO 1.1 CI gate across both orgs. |
| [`.github/workflows/reusable-pr-assistant.yml`](.github/workflows/reusable-pr-assistant.yml) & [`reusable-stale.yml`](.github/workflows/reusable-stale.yml) | Zero-checkout (`pull_request_target`, REST-only) PR triage/DCO hints and 60-day stale workflow (exempts `pinned`, `roadmap`, `device-intake`, `security`, `keep-open`). |

## Usage

Call the shared gate from `.github/workflows/ci.yml` in any `PaeoniaOS` or `PaeoniaOS-Devices` repo (all 16 public dual-org repos run it with `incubation_mode: false`):

```yaml
jobs:
  hygiene:
    uses: PaeoniaOS/.github/.github/workflows/reusable-hygiene-gate.yml@main
```

Sign commits locally with DCO 1.1 before opening a PR:

```bash
git commit -s -m "docs: update porting notes"
```

## Links & License

- Entry hub & docs: [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) | [`paeoniaos.com`](https://paeoniaos.com/) | [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github)
- License: [MIT](LICENSE). Independent open-source project; not affiliated with any silicon or device vendor.

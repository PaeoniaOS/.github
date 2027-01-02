**English** | [简体中文](README.zh-CN.md)

<p align="center">
  <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-icon.svg" width="68" height="68" alt="PaeoniaOS Emblem" />
</p>

<h1 align="center">PaeoniaOS/.github</h1>

<p align="center">
  Organization policies, brand assets, dual-theme architecture diagrams, and reusable CI gates for PaeoniaOS
</p>

<p align="center">
  <a href="https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml"><img alt="CI" src="https://github.com/PaeoniaOS/.github/actions/workflows/hygiene-selfcheck.yml/badge.svg" /></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-23644C" /></a>
  <a href="https://paeoniaos.com/"><img alt="Docs" src="https://img.shields.io/badge/Docs-paeoniaos.com-D62846" /></a>
</p>

<p align="center">
  <a href="profile/README.md">Org Profile</a> |
  <a href="LEGAL.md">Legal</a> |
  <a href="DEVICE-GUIDELINES.md">Device Guidelines</a> |
  <a href="CONTRIBUTING.md">Contributing</a> |
  <a href="brand/BRAND.md">Brand Kit</a>
</p>

> [!NOTE]
> PaeoniaOS is **not a standalone operating system** or distribution, and hosts zero vendor firmware or commercial images. See [`LEGAL.md`](LEGAL.md).

## Dual-Organization Ecosystem

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/diagrams/ecosystem-map-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="brand/diagrams/ecosystem-map-light.svg" />
    <img src="brand/diagrams/ecosystem-map-light.svg" alt="PaeoniaOS Dual-Organization Ecosystem" width="100%" />
  </picture>
</p>

## Contents

| Path | Purpose |
| :--- | :--- |
| [`profile/README.md`](profile/README.md) ([简体中文](profile/README.zh-CN.md)) | Public organization frontpage for [`PaeoniaOS`](https://github.com/PaeoniaOS). |
| [`LEGAL.md`](LEGAL.md) ([简体中文](LEGAL.zh-CN.md)) | Open-source compliance, license boundaries, and IP policy. |
| [`DEVICE-GUIDELINES.md`](DEVICE-GUIDELINES.md) ([简体中文](DEVICE-GUIDELINES.zh-CN.md)) | Porting prerequisites, `Stage 0`..`Stage 4` verification criteria, and archival rules. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) ([简体中文](CONTRIBUTING.zh-CN.md)) | DCO 1.1 sign-off, SPDX headers, repository routing, and visibility fuse rules. |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) & [`SECURITY.md`](SECURITY.md) | Community conduct guidelines and private vulnerability reporting. |
| [`brand/BRAND.md`](brand/BRAND.md) & [`brand/diagrams/`](brand/diagrams/) | Flat vector marks, PNG icons, and 5 dual-theme SVG 1.1 architecture diagrams. |
| [`.github/workflows/reusable-hygiene-gate.yml`](.github/workflows/reusable-hygiene-gate.yml) | Shared visibility fuse, zero-blob, secret, profile-aware hygiene, and DCO 1.1 CI gate across both organizations. |
| [`scripts/hygiene_gate.py`](scripts/hygiene_gate.py) & [`org-sync/sync-manifest.json`](org-sync/sync-manifest.json) | Unified PEP 420 hygiene gate CLI (`default`/`docs`/`core`/`recovery`/`plugin`/`org`) and dual-org shared template synchronizer. |
| [`.github/workflows/reusable-pr-assistant.yml`](.github/workflows/reusable-pr-assistant.yml) & [`reusable-stale.yml`](.github/workflows/reusable-stale.yml) | Zero-checkout PR triage/DCO hints and 60-day stale lifecycle automation. |

<details>
<summary>Dual-theme SVG diagram catalog (<code>brand/diagrams/</code>)</summary>

| Diagram Set | Light &amp; Dark Files | Used Across |
| :--- | :--- | :--- |
| Ecosystem Map | `ecosystem-map-{light,dark}.svg` | `PaeoniaOS/.github`, `PaeoniaOS/PaeoniaOS`, `ohos-kernel-drivers`, `docs` |
| `2+2` Porting &amp; Sync | `porting-2plus2-{light,dark}.svg` | `PaeoniaOS/PaeoniaOS`, `PaeoniaOS-Devices/.github`, `devices`, `docs` |
| Core Runtime Stack | `core-runtime-stack-{light,dark}.svg` | `mesa-ohos`, `docs` (`core`, graphics &amp; Sidecar) |
| Dual-Route Build Flow | `byof-build-flow-{light,dark}.svg` | `gki-sdk`, `docs` (`byof-workflow`, `ci-and-building`, `builder`) |
| Recovery Architecture | `recovery-architecture-{light,dark}.svg` | `docs` (`recovery`, `recovery-and-plugins`) |

</details>

## Reusable CI Gate Usage

Call the shared gate from `.github/workflows/ci.yml` in any `PaeoniaOS` or `PaeoniaOS-Devices` repository:

```yaml
jobs:
  hygiene:
    uses: PaeoniaOS/.github/.github/workflows/reusable-hygiene-gate.yml@main
```

```bash
# Sign commits with DCO 1.1 before opening a PR
git commit -s -m "docs: update porting notes"
```

> **CI Scope**: `hygiene-selfcheck.yml` verifies `CODEOWNERS`, workflow/dependabot YAML schemas, PR assistant JS syntax, the 16-case visibility fuse, and reusable hygiene/DCO 1.1 rules. It does **not** verify downstream repository builds, org ACLs, or SVG rendering.

## References & Credits

- Compliance & contribution standards: [SPDX License List](https://spdx.org/licenses/), [`Linux-syscall-note`](https://spdx.org/licenses/Linux-syscall-note.html), and [DCO 1.1](https://developercertificate.org/)
- Upstream projects & full 52-link reference catalog: [OpenHarmony](https://www.openharmony.cn/), [Linux Kernel](https://www.kernel.org/), and [paeoniaos.com/community/references](https://paeoniaos.com/community/references)

## Links & License

- Entry hub & docs: [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) | [`paeoniaos.com`](https://paeoniaos.com/) | [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github)
- License: [MIT](LICENSE). Independent open-source project, unaffiliated with any silicon or device vendor.

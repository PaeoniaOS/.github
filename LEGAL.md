**English** | [简体中文](LEGAL.zh-CN.md)

# PaeoniaOS Open-Source Compliance & IP Policy

> **Legal & Trademark Notice**
>
> **PaeoniaOS** is not a standalone operating system or distribution. It is an open-source porting project providing hardware adaptation layers (BSP), kernel verification tools, graphical recovery, and testing tooling for running HarmonyOS & OpenHarmony on non-native hardware.
> 1. **Non-Affiliation**: PaeoniaOS is **not** affiliated with, endorsed by, sponsored by, or authorized by Huawei Technologies Co., Ltd., HiSilicon, the OpenAtom Foundation, Xiaomi Corporation, Qualcomm Incorporated, MediaTek Inc., Arm Limited, or any device manufacturer. Names such as `OpenHarmony`, `HarmonyOS`, `HiSilicon`, `Kirin`, `Qingyun`, `Xiaomi`, `HyperOS`, `XRING`, `Snapdragon`, `Dimensity`, and `Arm` are trademarks of their respective owners and are used solely for hardware compatibility identification.
> 2. **Zero Proprietary Binary Hosting**: PaeoniaOS and PaeoniaOS-Devices Git repositories contain only open-source code, build recipes, and documentation. No proprietary system images, closed-source libraries, firmware blobs, trusted applications, or commercial packages are stored or redistributed.

## Core Compliance Principles

### 1. Zero Proprietary Binary Hosting (Git Repositories vs GitHub Releases)
- **Git Source Repositories**: Tracked files across `PaeoniaOS` and `PaeoniaOS-Devices` must be UTF-8 source text, declarative configuration, pure-text documentation, vector `.svg` assets, documentation images under `docs/`/`brand/`/`assets/`, or valid relative symlinks. Compiled binaries, firmware blobs, and commercial packages (`.so`, `.ko`, `.img`, `.erofs`, `.hap`, `.apk`, `.ta`, `.bin`, `.fw`, `.dtb`, `.dtbo`, `.aml`, `.o`, `.a`, `.pyc`, `.ttf`, `.otf`, `.sdf`) must never be committed to Git history.
- **GitHub Releases**: **Zero proprietary vendor blobs** extracted from retail devices or commercial SDKs may be uploaded to GitHub Releases. Releases may carry only transparently built open-source artifacts released under the source repository's OSI-approved license (`Apache-2.0`, `MIT`, or `GPL-2.0-only / GPL-2.0-or-later` kernel and plugin builds) with matching source provenance and checksums.

### 2. Physical Separation of `Apache-2.0`, `GPL-2.0-only`, and Multi-License Plugins
- **Kernel vs Userland (`Linux-syscall-note`)**: Linux kernel patches, pure-text DeviceTree/ACPI sources (`.dts`/`.dtsi`/`.asl`), and custom out-of-tree kernel module C sources reside in `PaeoniaOS-Devices/<vendor>-<soc>-kernel` under **`GPL-2.0-only`** with upstream copyright attributions preserved. Userland `VDI`/`HDI`, `Bionic Sidecar`, and `Hybris` bridges communicate strictly over standard Linux UAPI system calls and reside in **`Apache-2.0`** repositories (`PaeoniaOS/core`, `PaeoniaOS/recovery`, and `PaeoniaOS-Devices/<vendor>-<soc>-bsp`).
- **Optional Multi-License Plugins (`PaeoniaOS/plugin`)**: Optional feature plugins with copyleft or mixed upstream licenses (such as `plugins/cb1-hdr` under `GPL-2.0-or-later`) live in [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin). At the **repository and storage level**, top-level `Apache-2.0` scaffolding and per-plugin subdirectories are maintained under mere aggregation (`GPLv2 Section 2`), without static linking into `PaeoniaOS/core` or `*-bsp`. At **runtime**, loading a `GPL-2.0-or-later` shared library into an `Apache-2.0` host process operates under `GPL-3.0-or-later` compatibility (as `Apache-2.0` is compatible with `GPL-3.0`), whereas deployments requiring a strictly `Apache-2.0` host process must invoke the plugin out-of-process (via CLI or IPC).
- **External Optional Read-Only CLI (`ljlVink/haucet`, `GPL-3.0-only`)**: [`ljlVink/haucet`](https://github.com/ljlVink/haucet) is acknowledged solely as an independent, optional, user-installed external read-only unpacker (`online`/`unpack`/`partition-info`/`oeminfo`/`entropy`). PaeoniaOS (`Apache-2.0`) never embeds, links, redistributes, or relicenses `haucet` binaries or source code.

### 3. Authorized Unlock & Security Integrity
PaeoniaOS targets devices legally owned and unlocked by the user. Bypassing cloud activation locks, spoofing commercial app store attestation, or extracting DRM private keys is prohibited. Biometrics and hardware keystores enforce **`Fail-Closed`** behavior.

### 4. Third-Party Trademark Hygiene
Source code, scripts, filenames, and documentation must not embed unauthorized third-party commercial trademarks. Device-local calibration assets remain on the user's own local read-only partitions and are never committed to open-source repositories.

### 5. Zero Root & Zero Stealth Anti-Detection Patches
Official `PaeoniaOS` and `PaeoniaOS-Devices` branches do not embed kernel root frameworks or mount-hiding / anti-detection patches.

### 6. Mandatory DCO 1.1 & Automated Hygiene Checks
Every non-merge commit across `PaeoniaOS` and `PaeoniaOS-Devices` must carry `Signed-off-by: Name <user@domain.tld>` under **Developer Certificate of Origin (DCO 1.1)** (`git commit -s`) and pass automated zero-blob, secret, and DCO checks before merge:
- **Coverage**: All `16` public dual-org repositories (`11` in `PaeoniaOS`, `5` in `PaeoniaOS-Devices`) call `reusable-hygiene-gate.yml`.
- **Commit-range rules**:
  - `pull_request`: every non-merge commit in `base..head` (fallback `origin/<base>..HEAD`).
  - `push`: every non-merge commit in valid `before..HEAD`.
  - No valid `push` base or `workflow_dispatch`: latest non-merge commit (`git rev-list --no-merges -n 1 HEAD`).
- **Trailer format**: strict dotted-domain `Signed-off-by: Name <user@domain.tld>`.

## Intellectual Property & Trademark Inquiries

PaeoniaOS respects upstream intellectual property and trademark rights. If any rightsholder, upstream author, or organization believes a file, identifier, attribution, or statement in `PaeoniaOS` or `PaeoniaOS-Devices` requires clarification, attribution correction, or removal:
- Open a public issue in [`PaeoniaOS/.github/issues`](https://github.com/PaeoniaOS/.github/issues) or submit a **GitHub Private Report** via [`PaeoniaOS/.github/security/advisories/new`](https://github.com/PaeoniaOS/.github/security/advisories/new), noting the repository, exact file path, and requested action.
- Maintainers will review good-faith notices and address verified correction or removal requests promptly.

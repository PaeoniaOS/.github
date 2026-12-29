**English** | [简体中文](CONTRIBUTING.zh-CN.md)

# Contributing to PaeoniaOS

Every contribution across `PaeoniaOS` and `PaeoniaOS-Devices` follows the DCO sign-off and compliance rules below.

---

## 1. Developer Certificate of Origin (DCO 1.1)

Every commit must be signed off under [DCO 1.1](https://developercertificate.org/) using `git commit -s`. To keep your personal email private in public Git history, you may configure your GitHub no-reply address (available in GitHub Email Settings; standard personal or work emails are also accepted by CI):

```bash
git config user.name "YourGitHubHandle"
git config user.email "<ID>+YourGitHubHandle@users.noreply.github.com"
git commit -s -m "feat(vdi): add panel mode timing parser"
```

Every commit message must end with:
```text
Signed-off-by: YourGitHubHandle <<ID>+YourGitHubHandle@users.noreply.github.com>
```

---

## 2. Pre-PR Hygiene Checklist

Before opening a Pull Request, check these items locally:

1. **Zero Proprietary Binaries**: No `.so`, `.ko`, `.img`, `.erofs`, `.hap`, `.apk`, `.ta`, `.bin`, `.fw`, `.dtb`, `.dtbo`, `.aml`, `.o`, `.a`, `.pyc`, `.ttf`, `.otf`, or `.sdf` files (documentation images are permitted under `docs/`, `brand/`, or `assets/`).
2. **Zero Device PII, Private Keys & Workstation Paths**: Remove device serial numbers, IMEI, real MAC addresses, private keys (`-----BEGIN ... PRIVATE KEY-----`), and personal `/home/<username>/` workstation paths.
3. **Trademark Hygiene & Zero Root Frameworks**: Avoid unauthorized third-party brand trademarks in code or filenames, and do not submit kernel root or stealth anti-detection frameworks.
4. **SPDX License Headers**: Include `SPDX-License-Identifier: Apache-2.0` (or `MIT` / `GPL-2.0-only` matching the target repository) at the top of new source files.
5. **Portable Shell & Python Scripts**: Quote variables properly, avoid hardcoded workstation paths, and use controlled temporary directories (`mktemp -d` / Python `tempfile`).
6. **Dual-Org Repository Routing (Zero Duplication)**:
   - Cross-silicon C/C++/ArkTS runtime code -> [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) (`Apache-2.0`)
   - Cross-silicon OHOS kernel drivers & configs (`accesstokenid`, `ashmem`, `ion-compat`) -> [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) (`GPL-2.0-only`)
   - Cross-silicon Mesa OpenHarmony WSI & GPU driver recipes (`wsi-ohos`, `turnip`, `panvk`, `venus`) -> [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) (`MIT`)
   - Cross-silicon graphical recovery engine -> [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) (`Apache-2.0`)
   - Pure-Python kernel ELF/DTB/KMI/BTF analysis tools -> [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) (`MIT`)
   - Build CLI, JSON Schema, `fs-tools`, `hotbind` harness, and generic OHOS build/init patches -> [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) (`Apache-2.0`)
   - Device manifest (`devices/<vendor>/<codename>/device.yaml`) & full porting matrix (`PORTING-MATRIX.md`) -> [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) (`Apache-2.0`)
   - Optional standalone feature plugins (`plugins/<id>/`) -> [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) (per-plugin `LICENSE`)
   - Bilingual VitePress documentation portal -> [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) (`CC-BY-4.0`)
   - Cross-generation Qualcomm shared userspace adaptation (`qrtr-glink`, `audio-spf`, `fastrpc`, `wcn-connectivity`) -> [`PaeoniaOS-Devices/qualcomm-common`](https://github.com/PaeoniaOS-Devices/qualcomm-common) (`Apache-2.0`, private incubation)
   - SoC-specific userland hardware adaptation & `profiles/<vendor>/<codename>/` -> `PaeoniaOS-Devices/<vendor>-<soc>-bsp` (`Apache-2.0`)
   - Pure-text `.dts`/`.dtsi`/`.asl`, kernel patches, and out-of-tree kernel module C sources -> `PaeoniaOS-Devices/<vendor>-<soc>-kernel` (`GPL-2.0-only`)
   - Per-device board overlay (standard paired repo per concrete device) -> `PaeoniaOS-Devices/<brand>-<codename>-overlay` (`Apache-2.0`)
   - Per-device proprietary vendor firmware quarantine (permanently private, never flip public) -> `PaeoniaOS-Devices/<brand>-<codename>-firmware` (no OSS redistribution license)

> **Private Incubation Lightweight CI**: Private incubation repositories under `PaeoniaOS-Devices` may call `reusable-hygiene-gate.yml@main` with `incubation_mode: true`, which keeps hard blocks on private keys, private leaks, broken symlinks, and non-UTF-8 files while relaxing DCO, workstation paths, and draft binaries to non-blocking `::warning::` annotations. Before graduating to public visibility, every repository must undergo a zero-binary clean-history export and pass strict public mode (`incubation_mode: false`). Before starting a new cross-silicon shared module, file a quick [Shared Module Claim / RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml).

---

## 3. Public/Private Repository Suffixes & CI Visibility Fuse

Across the three organizations (`PaeoniaOS`, `PaeoniaOS-Devices`, and `KiLiminal-Lab`), repository suffixes define visibility boundaries and are enforced automatically by CI:

1. **Permanent-Private Suffixes (`-firmware`, `-dev`, `-private`)**: Repositories ending in `-firmware`, `-dev`, or `-private` must remain `Private` permanently and must never be flipped to `Public`. Pure open-source, zero-binary firmware parsing toolchains must use `*-fw-tools` instead of `-firmware`.
2. **Private Incubation Standard Repos (`*-bsp`, `*-kernel`, `*-overlay`, `<vendor>-common`)**: Stay `Private` with `incubation_mode: true` during development (use Git branches and local `git worktree` rather than duplicating `-dev` repos). At Stage 3+, export only a sanitized zero-binary clean-history snapshot to `Public` with `incubation_mode: false`.
3. **On-Demand `*-dev` Companion**: Open a permanently `Private` `*-dev` repository only after a standard-named repository is already `Public` and the team needs multi-developer pushes for non-public or unsanitized debugging work (every branch inside a `Public` repository is publicly visible on GitHub).
4. **CI Visibility Fuse (`reusable-hygiene-gate.yml`)**: The first step (`Private-Only Visibility & Incubation Fuse`) fails fast (`exit 1`) whenever a `Public` repository matches `(-firmware|-dev|-private)$` (case-insensitive) or runs with `incubation_mode: true`. See [`PaeoniaOS-Devices/.github/TEAM-GOVERNANCE.md`](https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.md) for the full governance policy.

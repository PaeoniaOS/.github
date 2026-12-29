**English** | [简体中文](CONTRIBUTING.zh-CN.md)

# Contributing to PaeoniaOS

All contributions to `PaeoniaOS` and `PaeoniaOS-Devices` require DCO 1.1 sign-off and must pass hygiene checks.

## DCO 1.1 Sign-off

Sign every commit with `git commit -s` ([DCO 1.1](https://developercertificate.org/)). You may use your GitHub no-reply email or any standard email with a dotted domain:

```bash
git config user.name "YourGitHubHandle"
git config user.email "<ID>+YourGitHubHandle@users.noreply.github.com"
git commit -s -m "feat(vdi): add panel mode timing parser"
```

Commit messages must end with:

```text
Signed-off-by: YourGitHubHandle <<ID>+YourGitHubHandle@users.noreply.github.com>
```

## Pre-PR Checklist

- **No proprietary binaries**: Never commit `.so`, `.ko`, `.img`, `.erofs`, `.hap`, `.apk`, `.ta`, `.bin`, `.fw`, `.dtb`, `.dtbo`, `.aml`, `.o`, `.a`, `.pyc`, `.ttf`, `.otf`, or `.sdf` files. Documentation images belong under `docs/`, `brand/`, or `assets/`.
- **No PII, secrets, or local home paths**: Strip serial numbers, IMEI, real MAC addresses, private keys (`-----BEGIN ... PRIVATE KEY-----`), and `/home/<username>/` workstation paths.
- **No unauthorized trademarks or root frameworks**: Keep code and filenames free of unauthorized third-party brand marks, kernel root frameworks, and anti-detection patches.
- **SPDX headers & portable scripts**: Add `SPDX-License-Identifier` matching the target repo (`Apache-2.0`, `MIT`, or `GPL-2.0-only`); quote shell variables and use `mktemp -d` / Python `tempfile`.
- **Repository routing** (do not duplicate cross-silicon code into SoC repos):
  - Entry manifests & `./paeonia` CLI -> [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) (`Apache-2.0`)
  - Cross-silicon C/C++/ArkTS runtime -> [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) (`Apache-2.0`)
  - Shared OHOS kernel drivers & Kconfigs *(RFC / Directory Scaffold)* -> [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) (`GPL-2.0-only`)
  - Mesa OpenHarmony WSI & GPU recipes *(RFC / Directory Scaffold)* -> [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) (`MIT`)
  - Graphical recovery (`PaeoniaOS Recovery`) -> [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) (`Apache-2.0`)
  - GKI 6.x ELF/DTB/KMI/BTF tools -> [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) (`MIT`)
  - Build CLI, schema, `fs-tools`, `MS_BIND` hot-mount debug tool -> [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) (`Apache-2.0`)
  - Device manifests (`devices/<vendor>/<codename>/`) & `PORTING-MATRIX.md` -> [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) (`Apache-2.0`)
  - Standalone feature plugins (`plugins/<id>/`) -> [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) (per-plugin `LICENSE`)
  - Documentation site -> [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) (`CC-BY-4.0`)
  - Shared Qualcomm userspace (`qrtr-glink`, `audio-spf`, `fastrpc`, `wcn-connectivity`) -> `PaeoniaOS-Devices/qualcomm-common` (`Apache-2.0`, private incubation)
  - SoC HALs & `profiles/<vendor>/<codename>/` -> `PaeoniaOS-Devices/<vendor>-<soc>-bsp` (`Apache-2.0`)
  - Text `.dts`/`.dtsi`/`.asl`, kernel patches, out-of-tree `.c` modules -> `PaeoniaOS-Devices/<vendor>-<soc>-kernel` (`GPL-2.0-only`)
  - Per-device board overlay -> `PaeoniaOS-Devices/<brand>-<codename>-overlay` (`Apache-2.0`)
  - Per-device vendor firmware quarantine (permanent private) -> `PaeoniaOS-Devices/<brand>-<codename>-firmware` (no OSS license)

Before writing a new cross-silicon shared module, file a [Shared Module RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml).

## Documentation & Cross-Repo Sync on Push / PR

Pushing code or opening a PR that adds or changes features, CLI behavior, stage status, device/BSP/kernel releases, or milestones is not considered complete until linked documentation is updated:

1. **In-repo bilingual READMEs**: Any change to public interfaces, CLI subcommands/flags, directory layout, or build/verification commands must update both `README.md` and `README.zh-CN.md` in the same repository.
2. **Cross-repo milestone & status sync**: Cross-repo milestones, new capabilities, or device stage promotions must synchronously update:
   - [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs): bilingual device/guide pages and `docs/public/llms.txt`.
   - [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS): `manifests/devices.toml` and bilingual `README*.md`.
   - [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices): `PORTING-MATRIX.md` and `PORTING-MATRIX.zh-CN.md` (plus `device.yaml` where applicable).
   - Organization `profile/README*.md` ([`PaeoniaOS/.github`](https://github.com/PaeoniaOS/.github) / [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github)) and sibling public repository cross-links.
   - Keep private repositories (`*-overlay`, `*-firmware`, `*-dev`, `qualcomm-common`) as inline code only; never insert clickable GitHub URLs that return 404 to public readers.
3. **`Draft` PR discipline**: Keep a PR in `Draft` status until local self-testing and required documentation updates are complete.

## Repository Suffixes & Visibility Fuse

- **Permanent private (`-firmware`, `-dev`, `-private`)**: Never flipped public. Open-source zero-binary firmware tools must use `*-fw-tools`.
- **Incubation repos (`*-bsp`, `*-kernel`, `*-overlay`, `<vendor>-common`)**: Stay `Private` with `incubation_mode: true` during bring-up (keeping hard blocks on keys, private leaks, broken symlinks, and non-UTF-8 files while downgrading DCO, home paths, and draft binaries to warnings). Use branches and `git worktree` instead of creating duplicate `-dev` repos. At Stage 3+, export a clean zero-binary Git history to `Public` with `incubation_mode: false`.
- **On-demand `*-dev`**: Only created after the standard repo is already `Public` and the team needs shared remote pushes for unsanitized debug work.
- **Review routing (`CODEOWNERS`)**: Public repositories under `PaeoniaOS` default `.github/CODEOWNERS` to `* @Hi-Jiajun`. `@PaeoniaOS/team-core-maintainers` retains `maintain` collaboration access without automatic org-wide PR review emails; mention maintainers with `@` when review is needed.
- **CI fuse**: Step 1 of `reusable-hygiene-gate.yml` (`Private-Only Visibility & Incubation Fuse`) exits non-zero if any `Public` repo ends with `-firmware`, `-dev`, or `-private`, or sets `incubation_mode: true`. Full team rules: [`PaeoniaOS-Devices/.github/TEAM-GOVERNANCE.md`](https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.md).

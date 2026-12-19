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
   - Cross-silicon graphical recovery engine -> [`PaeoniaOS/recovery`](https://github.com/PaeoniaOS/recovery) (`Apache-2.0`)
   - Pure-Python kernel ELF/DTB/KMI/BTF analysis tools -> [`PaeoniaOS/gki-sdk`](https://github.com/PaeoniaOS/gki-sdk) (`MIT`)
   - Build CLI, JSON Schema, `fs-tools`, and `hotbind` harness -> [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) (`Apache-2.0`)
   - Device manifest (`devices/<vendor>/<codename>/device.yaml`) -> [`PaeoniaOS/devices`](https://github.com/PaeoniaOS/devices) (`Apache-2.0`)
   - Optional standalone feature plugins (`plugins/<id>/`) -> [`PaeoniaOS/plugin`](https://github.com/PaeoniaOS/plugin) (per-plugin `LICENSE`)
   - Bilingual VitePress documentation portal -> [`PaeoniaOS/docs`](https://github.com/PaeoniaOS/docs) (`CC-BY-4.0`)
   - Host device testing, live mirroring, log forensics & lease-gated automation -> [`PaeoniaOS/uniodeck`](https://github.com/PaeoniaOS/uniodeck) (`Apache-2.0`)
   - SoC-specific userland hardware adaptation & `profiles/<vendor>/<codename>/` -> `PaeoniaOS-Devices/<vendor>-<soc>-bsp` (`Apache-2.0`)
   - Pure-text `.dts`/`.dtsi`/`.asl`, kernel patches, and out-of-tree kernel module C sources -> `PaeoniaOS-Devices/<vendor>-<soc>-kernel` (`GPL-2.0-only`)

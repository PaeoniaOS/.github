**English** | [简体中文](BRAND.zh-CN.md)

# PaeoniaOS Brand & Visual Identity Guidelines

## 1. Naming & Scope (Why "OS"?)

**Is PaeoniaOS a new operating system? Why does the organization name end in OS?**

No. PaeoniaOS is neither a new operating system nor an independent OS distribution. It focuses strictly on open-source kernel patches, hardware adaptation layers (BSP), graphical recovery, and tooling to run HarmonyOS and OpenHarmony on non-native hardware. The project brand itself is **Paeonia** (the botanical genus of peony). The GitHub organization name `PaeoniaOS` indicates its focus on OS-level porting engineering (kernels, drivers, boot, and system integration), distinguishes the organization from the generic word `Paeonia` on GitHub, and pairs cleanly with `PaeoniaOS-Devices`.

## 2. Official Flat Peony Emblem & Lockups

All master brand marks are pure flat vector SVG 1.1 assets (zero gradients, zero raster pixels, zero background boxes) working on both light and dark themes:

| Asset | Role |
| :--- | :--- |
| [`paeonia-icon.svg`](paeonia-icon.svg) (mirrored as [`logo.svg`](logo.svg)) | Official 7-path flat peony icon (`1024x1024` viewBox, universal on light & dark backgrounds). |
| [`paeonia-lockup-light.svg`](paeonia-lockup-light.svg) | Horizontal lockup with `#000000` outlined wordmark for light backgrounds. |
| [`paeonia-lockup-dark.svg`](paeonia-lockup-dark.svg) | Horizontal lockup with `#FFFFFF` outlined wordmark for dark backgrounds. |
| [`paeonia-favicon-64.png`](paeonia-favicon-64.png) / [`paeonia-icon-512.png`](paeonia-icon-512.png) | Zero-metadata PNG icons (`IHDR`/`IDAT`/`IEND` chunks only). |

## 3. Official Color Palette (Option 1)

| Visual Role | Name | Hex | Light BG (`#FFFFFF`) | Dark BG (`#0D1117`) |
| :--- | :--- | :--- | :---: | :---: |
| Main Petals (5 paths) | Paeonia Crimson | `#D62846` | 4.94 | 3.83 |
| Inner Petal Accent (1 path) | Blush Rose | `#F38FA3` | 2.27 | 8.35 |
| Leaf (1 path) | Pine Jade Green | `#23644C` | 7.00 | 2.70 |
| Light Lockup Wordmark | Pure Black | `#000000` | 21.00 | Light only |
| Dark Lockup Wordmark | Pure White | `#FFFFFF` | Dark only | 18.88 |

For light-background interactive text and buttons requiring WCAG 2.1 AA contrast (`>= 4.5:1`), use deep crimson (`#AD1D38` / `#B8203B`). Legacy cobalt blue palettes are retired.

## 4. Typography & Font Licensing

- **Logo Lockup Wordmark**: Wordmark set in HarmonyOS Sans (Huawei Free Commercial License), converted fully to static SVG `<path>` outlines.
- **Zero Font Redistribution**: No `.ttf` / `.otf` binary font files are committed or redistributed in `PaeoniaOS` or `PaeoniaOS-Devices` repositories. Precomputed C SDF wordmark headers in public code exports (`PaeoniaOS/recovery`, `PaeoniaOS/core`) are reproducibly baked from SIL OFL 1.1 `Noto Sans`.

## 5. Usage Rules

- Keep clearspace around the mark equal to at least 15% of the emblem width.
- Do not imply official endorsement by Huawei, HiSilicon, OpenAtom Foundation, Xiaomi, Qualcomm, MediaTek, or Arm when displaying the PaeoniaOS mark.

- **Compliance & Contributing**: Source and configuration only (zero proprietary binaries); commits require DCO 1.1 sign-off (`git commit -s`). See [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md) and [`CONTRIBUTING.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.md).
- **Non-Affiliation**: PaeoniaOS is not a standalone operating system; it is an independent open-source project porting HarmonyOS & OpenHarmony to non-native hardware, not affiliated with any silicon or device vendor; brand names are used solely for hardware compatibility identification.

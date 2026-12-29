**English** | [简体中文](BRAND.zh-CN.md)

# PaeoniaOS Brand Guidelines

## Naming & Scope

PaeoniaOS is not a new operating system or independent OS distribution; it is an open-source porting project for running HarmonyOS and OpenHarmony on non-native hardware. The brand name is **Paeonia** (the peony genus); `PaeoniaOS` on GitHub clarifies its focus on OS-level porting (kernels, drivers, boot, integration), separates it from generic `Paeonia`, and pairs with `PaeoniaOS-Devices`.

## Flat Peony Emblem & Lockups

All master marks are flat vector SVG 1.1 assets (no gradients, raster pixels, or background boxes) usable on light and dark backgrounds:

| Asset | Role |
| :--- | :--- |
| [`paeonia-icon.svg`](paeonia-icon.svg) (mirrored as [`logo.svg`](logo.svg)) | 7-path flat peony icon (`1024x1024` viewBox, light & dark). |
| [`paeonia-lockup-light.svg`](paeonia-lockup-light.svg) | Horizontal lockup with `#000000` outlined wordmark for light backgrounds. |
| [`paeonia-lockup-dark.svg`](paeonia-lockup-dark.svg) | Horizontal lockup with `#FFFFFF` outlined wordmark for dark backgrounds. |
| [`paeonia-favicon-64.png`](paeonia-favicon-64.png) / [`paeonia-icon-512.png`](paeonia-icon-512.png) | Metadata-stripped PNG icons (`IHDR`/`IDAT`/`IEND` only). |

## Color Palette

| Role | Name | Hex | Light (`#FFFFFF`) | Dark (`#0D1117`) |
| :--- | :--- | :--- | :---: | :---: |
| Main Petals (5 paths) | Paeonia Crimson | `#D62846` | 4.94 | 3.83 |
| Inner Petal Accent (1 path) | Blush Rose | `#F38FA3` | 2.27 | 8.35 |
| Leaf (1 path) | Pine Jade Green | `#23644C` | 7.00 | 2.70 |
| Light Lockup Wordmark | Pure Black | `#000000` | 21.00 | Light only |
| Dark Lockup Wordmark | Pure White | `#FFFFFF` | Dark only | 18.88 |

For light-background interactive text and buttons needing WCAG 2.1 AA contrast (`>= 4.5:1`), use `#AD1D38` or `#B8203B`.

## Typography & Font Licensing

- **Lockup wordmark**: Set in HarmonyOS Sans (Huawei Free Commercial License) and converted to static SVG `<path>` outlines.
- **No font files redistributed**: `.ttf` and `.otf` files are not committed to `PaeoniaOS` or `PaeoniaOS-Devices`. Precomputed C SDF wordmark headers in `PaeoniaOS/recovery` and `PaeoniaOS/core` are baked from SIL OFL 1.1 `Noto Sans`.

## Usage Rules

- Keep clearspace around the mark equal to at least 15% of emblem width.
- Do not imply endorsement by Huawei, HiSilicon, OpenAtom Foundation, Xiaomi, Qualcomm, MediaTek, Apple, or Arm. See [`LEGAL.md`](../LEGAL.md).

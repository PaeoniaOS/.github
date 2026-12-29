[English](BRAND.md) | **简体中文**

# PaeoniaOS 品牌与视觉规范

## 命名与定位

PaeoniaOS 不是新的操作系统或独立发行版，而是把 HarmonyOS 与 OpenHarmony 移植到非原生硬件的开源项目。项目品牌名为 **Paeonia**（牡丹属拉丁学名）；GitHub 组织写作 `PaeoniaOS` 用于标明其聚焦操作系统底层移植（内核、驱动、引导与系统集成），与通用词 `Paeonia` 区分，并与 `PaeoniaOS-Devices` 对应。

## 纯平牡丹徽章与横版字标

所有母版均为纯平无渐变 SVG 1.1 矢量（零位图、零底板），单套色彩适配明暗双底：

| 资产 | 用途 |
| :--- | :--- |
| [`paeonia-icon.svg`](paeonia-icon.svg)（镜像为 [`logo.svg`](logo.svg)） | 7 路径纯图标母版（`1024x1024` 视口，黑白双底通用）。 |
| [`paeonia-lockup-light.svg`](paeonia-lockup-light.svg) | 浅底横版字标（`#000000` 静态转曲轮廓）。 |
| [`paeonia-lockup-dark.svg`](paeonia-lockup-dark.svg) | 暗底横版字标（`#FFFFFF` 静态转曲轮廓）。 |
| [`paeonia-favicon-64.png`](paeonia-favicon-64.png) / [`paeonia-icon-512.png`](paeonia-icon-512.png) | 零元数据 PNG 图标（仅 `IHDR`/`IDAT`/`IEND`）。 |

## 配色

| 角色 | 名称 | Hex | 白底对比度（`#FFFFFF`） | 暗底对比度（`#0D1117`） |
| :--- | :--- | :--- | :---: | :---: |
| 主花瓣（5 路径） | 国色朱绯 | `#D62846` | 4.94 | 3.83 |
| 内瓣点缀（1 路径） | 柔绯粉 | `#F38FA3` | 2.27 | 8.35 |
| 叶片（1 路径） | 古玉苍柏绿 | `#23644C` | 7.00 | 2.70 |
| 浅底字标 | 纯黑 | `#000000` | 21.00 | 仅浅底 |
| 暗底字标 | 纯白 | `#FFFFFF` | 仅暗底 | 18.88 |

浅底交互文本/按钮需满足 WCAG 2.1 AA（`>= 4.5:1`）时使用 `#AD1D38` 或 `#B8203B`。

## 字体与授权

- **横版字标**：`Wordmark set in HarmonyOS Sans (Huawei Free Commercial License)`，已全部转为静态 SVG `<path>` 轮廓。
- **不分发字体原文件**：`PaeoniaOS` 与 `PaeoniaOS-Devices` 公开仓不提交 `.ttf` / `.otf`。`PaeoniaOS/recovery` 与 `PaeoniaOS/core` 内的 C SDF 字标头文件均由 SIL OFL 1.1 `Noto Sans` 重烘焙。

## 使用规则

- 徽章四周留白不少于徽章宽度的 15%，不随意拉伸变形。
- 使用标识时不得暗示华为、海思、开放原子基金会、小米、高通、联发科、Apple 或 Arm 的官方背书，合规边界见 [`LEGAL.zh-CN.md`](../LEGAL.zh-CN.md)。

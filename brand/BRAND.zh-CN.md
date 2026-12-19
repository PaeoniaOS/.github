[English](BRAND.md) | **简体中文**

# PaeoniaOS 品牌与视觉识别规范

## 1. 官方纯平牡丹徽章与横版字标

所有官方品牌资产均为纯平无渐变 SVG 1.1 矢量（零位图、零外框底板），单套图形颜色黑白双底通吃：

| 资产文件 | 用途说明 |
| :--- | :--- |
| [`paeonia-icon.svg`](paeonia-icon.svg)（同步镜像为 [`logo.svg`](logo.svg)） | 唯一官方纯图标矢量母版（7 路径，`1024x1024` 视口，黑白双底通用）。 |
| [`paeonia-lockup-light.svg`](paeonia-lockup-light.svg) | 浅色背景横版徽标（纯黑 `#000000` 静态转曲字标）。 |
| [`paeonia-lockup-dark.svg`](paeonia-lockup-dark.svg) | 暗色背景横版徽标（纯白 `#FFFFFF` 静态转曲字标）。 |
| [`paeonia-favicon-64.png`](paeonia-favicon-64.png) / [`paeonia-icon-512.png`](paeonia-icon-512.png) | 零元数据 PNG 图标（仅含 `IHDR`/`IDAT`/`IEND` 块）。 |

## 2. 官方定稿配色（方案 1）

| 视觉角色 | 名称 | Hex | 白底对比度 (`#FFFFFF`) | 暗底对比度 (`#0D1117`) |
| :--- | :--- | :--- | :---: | :---: |
| 主花瓣（5 路径） | 国色朱绯 | `#D62846` | 4.94 | 3.83 |
| 内瓣点缀（1 路径） | 柔绯粉 | `#F38FA3` | 2.27 | 8.35 |
| 叶片（1 路径，双底通用） | 古玉苍柏绿 | `#23644C` | 7.00 | 2.70 |
| 浅底横版字标 | 纯黑 | `#000000` | 21.00 | 仅浅底用 |
| 暗底横版字标 | 纯白 | `#FFFFFF` | 仅暗底用 | 18.88 |

浅底交互文本/按钮需满足 WCAG 2.1 AA（`>= 4.5:1`）时使用深绯 `#AD1D38` / `#B8203B`；旧钴蓝配色已彻底停用。

## 3. 字标字体与授权说明

- **横版字标署名**：`Wordmark set in HarmonyOS Sans (Huawei Free Commercial License)`，已全部转为静态纯 SVG `<path>` 轮廓。
- **零字体原文件分发**：`PaeoniaOS` 与 `PaeoniaOS-Devices` 公开仓严禁提交或单独分发任何 `.ttf` / `.otf` 字体原文件。公开源码导出仓（`PaeoniaOS/recovery`、`PaeoniaOS/core`）中的 C SDF 字标标量场头文件一律使用 SIL OFL 1.1 `Noto Sans` 可复现重烘焙。

## 4. 使用边界

- 徽章四周保留不少于徽章宽度 15% 的留白，不随意拉伸变形。
- 展示 PaeoniaOS 徽章时不得与华为、海思、开放原子基金会、小米、高通、联发科或 Arm 官方标识混淆或暗示官方背书。

- **开源合规与贡献**：仅接收纯文本源码与配置（不含任何闭源固件或编译二进制），提交须附带 DCO 1.1 签名（`git commit -s`），详见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md) 与 [`CONTRIBUTING.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.zh-CN.md)。
- **非官方声明**：本项目为独立开源社区维护，与各芯片及终端厂商无隶属或背书关系，文中品牌名称仅用于硬件兼容说明。

# 16×8 WCAG 配色与 Client Profile 规范

本文档定义 16 套已校准皮肤、8 套多序列数据色板、WCAG 2.x 对比度底线以及跨项目 Client Profile 文件格式。所有 1,024 组（`16 × 8 × 8`）配色组合均可由 `scripts/verify_contrast.py --matrix` 确定性复验。

## 一、语义令牌与对比度合同

图谱与组件始终引用语义角色名，不把裸 Hex 写死在结构层：

| 语义角色 | 用途 | WCAG 最低对比度 |
| --- | --- | --- |
| `ink` | 主标题、节点正文与主描边 | ≥ 4.5:1（相对 `paper`） |
| `muted` / `soft` | 次级说明、坐标轴、分组标签 | ≥ 4.5:1（相对 `paper`） |
| `accent` | 焦点节点描边、主 CTA、焦点标签 | ≥ 4.5:1（兼具文字与描边职责） |
| `on-accent` | 实心 `accent` / 序列徽章上的前景色 | ≥ 4.5:1（亮井用 `#ffffff`，暗井用 `#14191f`） |
| `link` | HTTP/API 外部连线与语义链接 | ≥ 4.5:1（相对 `paper`） |
| `cat-1` .. `cat-8` | 多序列数据图表与可点击 `S1–S8` 焦点色票 | 全部 ≥ 4.5:1（实测全矩阵最小值 4.63:1） |
| `rule` / `accent-tint` | 辅助分隔线与半透明浅底填充 | 装饰角色，不单独承载核心语义 |

**关键原则**：半透明色（`rgba`）先与底色合成后再测对比度；不要直接把同一组饱和亮色同时套在浅底和深底上，必须按 `light` / `dark` 两套极性分别校准明度。

## 二、16 套校准皮肤总览

### 暗色皮肤（8 套）

| Key | 名称 | 主背景 (`b1`) | 图表井底 (`wbg`) | 井极性 | 默认焦点 (`wacc`) |
| --- | --- | --- | --- | --- | --- |
| `daisy-dark` | DaisyUI Dark | `#1d232a` | `#e6eaf1` | Light well | `#b53200` |
| `dracula` | Dracula | `#282a36` | `#282a36` | Dark well | `#ff79c6` |
| `mocha` | Catppuccin Mocha | `#1e1e2e` | `#1e1e2e` | Dark well | `#fab387` |
| `tokyo` | Tokyo Night | `#1a1b26` | `#1a1b26` | Dark well | `#bb9af7` |
| `dim` | DaisyUI Dim | `#2a303c` | `#2a303c` | Dark well | `#fbbf24` |
| `rosepine` | Rosé Pine | `#191724` | `#191724` | Dark well | `#f6c177` |
| `gruvbox-dk` | Gruvbox Dark | `#282828` | `#282828` | Dark well | `#fabd2f` |
| `everforest` | Everforest Dark | `#2d353b` | `#2d353b` | Dark well | `#e69875` |

### 亮色皮肤（8 套）

| Key | 名称 | 主背景 (`b1`) | 图表井底 (`wbg`) | 主文字 (`wink`) | 默认焦点 (`wacc`) |
| --- | --- | --- | --- | --- | --- |
| `flexoki` | Flexoki Paper | `#fffcf0` | `#fffcf0` | `#100f0f` | `#af3029` |
| `latte` | Catppuccin Latte | `#eff1f5` | `#eff1f5` | `#4c4f69` | `#b53200` |
| `corporate` | Corporate Light | `#f4f6f9` | `#f4f6f9` | `#1e293b` | `#1d4ed8` |
| `nord` | Nord Light | `#eceff4` | `#eceff4` | `#2e3440` | `#3b5998` |
| `emerald` | Emerald Editorial | `#f3f7f4` | `#f3f7f4` | `#172b24` | `#0f766e` |
| `cupcake` | Cupcake Warm | `#faf7f5` | `#faf7f5` | `#291334` | `#a61e69` |
| `silk` | Silk Minimal | `#f8f8f6` | `#f8f8f6` | `#1c1917` | `#b45309` |
| `caramel` | Caramel Studio | `#faf4ec` | `#faf4ec` | `#2c1d11` | `#9a3412` |

## 三、8 套多序列数据色板与 6 组精选搭配

- **8 套 8 色序列色板**（各自提供 `light` / `dark` 两套经 HLS 亮度二分校准的 8 色组，保色相与饱和度且全项 ≥ 4.63:1）：
  1. `observable`（Observable10 — 经典数据叙事）
  2. `okabe`（Okabe-Ito — 色觉友好无障碍）
  3. `paired`（Paired Vivid — 对比清晰的配对色）
  4. `catppuccin`（Catppuccin — 柔和暖粉与冷蓝）
  5. `kanagawa`（Kanagawa — 浮世绘低饱和矿物色）
  6. `cyber`（Cyber Neon — 高辨识赛博霓虹）
  7. `nord-cat`（Nord Polar — 极光冷调）
  8. `pastel`（Warm Editorial — 报刊编辑柔彩）
- **6 组开箱搭配**：`flexoki:observable`、`mocha:catppuccin`、`rosepine:okabe`、`tokyo:cyber`、`gruvbox-dk:kanagawa`、`corporate:paired`。

## 四、Client Profile 导出与复用格式

跨项目复用配色时，使用标准 Profile 文件格式存放于 `~/.diagram-design/profiles/<slug>.md`（`slug` 仅允许小写字母、数字和连字符 `[a-z0-9][a-z0-9-]{0,63}`，`default` 保留不可覆盖）：

```markdown
<!-- diagram-design-profile
name: Flexoki Paper · Observable10
slug: flexoki-observable
source-url: none
created: 2026-12-08
updated: 2026-12-08
notes: Generated from otto-diagram-studio (min WCAG 4.63:1)
-->
# Style Guide

| Role | Purpose | Default (light) | Default (dark) |
| --- | --- | --- | --- |
| `paper` | Page background, default node fill | `#fffcf0` | `#1d232a` |
| `ink` | Primary text, primary stroke | `#100f0f` | `#ecf0f7` |
| `accent` | Focal / 1–2 max per diagram | `#af3029` | `#2dd4bf` |
```

写入前必须先经用户确认路径，且不得包含真实密钥或敏感 URL；已有文件更新前先剥离旧的 `<!-- diagram-design-profile ... -->` 头块再写入唯一新头块。

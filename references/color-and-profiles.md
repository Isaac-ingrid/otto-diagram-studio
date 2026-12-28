# 16×8 WCAG 配色与 Client Profile 规范

本文档定义 16 套已校准皮肤、8 套多序列数据色板、WCAG 2.x 对比度底线以及跨项目 Client Profile 文件格式。`scripts/verify_contrast.py --matrix` 对每个表面复验 1,024 组序列色（`16 × 8 × 8`）。

## 一、语义令牌与对比度合同

图谱与组件始终引用语义角色名，不把裸 Hex 写死在结构层：

| 语义角色 | 用途 | WCAG 最低对比度 |
| --- | --- | --- |
| `ink` | 主标题、节点正文与主描边 | ≥ 4.5:1（相对 `paper` 和 `paper-2`） |
| `muted` / `soft` | 次级说明、坐标轴、分组标签 | ≥ 4.5:1（相对 `paper` 和 `paper-2`） |
| `accent` | 焦点节点描边、主 CTA、焦点标签 | ≥ 4.5:1（兼具文字与描边职责） |
| `on-accent` | 实心 `accent` / 序列徽章上的前景色 | ≥ 4.5:1（亮井用 `#ffffff`，暗井用 `#14191f`） |
| `link` | HTTP/API 外部连线与语义链接 | ≥ 4.5:1（相对 `paper` 和 `paper-2`） |
| `cat-1` .. `cat-8` | 多序列数据图表与可点击 `S1–S8` 焦点色票 | 全部 ≥ 4.5:1（色票对井底最低约 4.678:1，卡面约 4.636:1） |
| `rule` / `rule-solid` / `accent-tint` | 辅助分隔线与半透明浅底填充 | 装饰角色，不单独承载核心语义 |

共 **5,488** 项，最低 **4.63551:1**（四舍五入到五位，判定用未舍入值）。其中 368 项为井底 `wbg`、卡面 `wcard`、强调徽章与外层界面（`b1/b2/b3`、主按钮、深色面板）的角色检查。其余为井底、卡面、实心徽章、外层 `b1/b2` 五组序列检查。图表用 `wpol`，外层用 `pol`，尤其注意 `daisy-dark` 的亮色图表区。此范围不覆盖任意叠色、透明度或实际像素。

**关键原则**：半透明前景（`rgba(r,g,b,a)`，RGB 为 0–255 的整数，a 为 0–1）先与不透明背景合成，再按 sRGB 分段阈值 `0.04045` 计算相对亮度；不要直接把同一组饱和亮色同时套在浅底和深底上，必须按 `light` / `dark` 两套极性分别校准明度。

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
| `emerald` | Emerald Editorial | `#f3f7f4` | `#f3f7f4` | `#172b24` | `#0e6b63` |
| `cupcake` | Cupcake Warm | `#faf7f5` | `#faf7f5` | `#291334` | `#a61e69` |
| `silk` | Silk Minimal | `#f8f8f6` | `#f8f8f6` | `#1c1917` | `#a04708` |
| `caramel` | Caramel Studio | `#faf4ec` | `#faf4ec` | `#2c1d11` | `#9a3412` |

## 三、8 套多序列数据色板与 6 组精选搭配

- **8 套 8 色序列色板**（每套分别提供 `light` 和 `dark` 两组固定色值）：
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

从标准输出获取完整 Markdown。以下示例以第 3 色为焦点，省略 `--series` 则沿用皮肤强调色。默认日期为 UTC 当天，可用 `--date YYYY-MM-DD` 固定输出。

```text
<python> "<SKILL_DIR>/scripts/verify_contrast.py" --export-profile mocha catppuccin --series 3
<python> "<SKILL_DIR>/scripts/verify_contrast.py" --profile "<已保存文件.md>" --strict-profile
```

- 导出器先自检，再输出。工作台和 CLI 共用令牌与角色表。缺亮列时用 `flexoki`，缺暗列时用 `daisy-dark` 的暗色外层。`paper` 为画布，`paper-2` 为卡面。`--json` 将正文放入 `markdown` 字段。
- 文件首部为唯一的 `<!-- diagram-design-profile` 注释块，每行一个 `key: value`，依次提供 `name`、`slug`、`source-url`（无则 `none`）、`created`、`updated` 和 `notes`，以 `-->` 结束。日期格式为 `YYYY-MM-DD`，更新日不早于创建日。`slug` 符合 `[a-z0-9][a-z0-9-]{0,63}`，保留名 `default` 不可用。
- `# Style Guide` 下用 `Role | Purpose | Default (light) | Default (dark)` 四列表格，角色与值用反引号包裹。完整表含两种纸色及上表列出的全部角色，共 19 行。每列检查文字与各序列在两种表面上的对比度，以及实心强调色和八色徽章前景，两列共 70 项。装饰角色仅检查颜色格式。
- 兼容旧文件时可省略 `--strict-profile`，至少提供 `paper/ink/muted/accent/link`。旧式两行 `Series` 也会校验，`complete=false` 表示不满足完整导出格式。
- 默认交付片段。保存到 `~/.diagram-design/profiles/<slug>.md` 或覆盖既有文件须先获授权。更新时保留创建日，替换旧头，避免写入密钥或敏感 URL。

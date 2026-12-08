# 导出与合规核验协议

本文档用于「导出与合规核验」模式以及每次图谱/工作台改动后的发布前检查。

## 一、静态 SVG 无障碍与安全契约

每个面向独立交付或导出的图谱 HTML（如 `assets/examples/example-*.html` 或新建单图）须满足以下硬门槛（由 `scripts/lint_diagram.py` 自动验证）：

1. **完整可访问命名**：主图 `<svg>` 必须声明 `role="img"`、`aria-labelledby="<title-id> <desc-id>"`、作为首子元素的 `<title id="...">`（≤ 60 字符）以及非空 `<desc id="...">`。
2. **合法坐标系**：主图 `<svg>` 必须带正宽高 `viewBox="min-x min-y width height"`（拒绝负数、零宽高、带 `px` 单位或非法数值）。
3. **无禁用注入**：禁止在静态单图中出现内联事件属性（如 `onclick=`、`onload=`）、`javascript:` URL 或外部远程 `<script>`；装饰性小图标须显式标 `aria-hidden="true"`。
4. **静态优先可见**：禁用 JavaScript 时，节点与连线不得被 `opacity: 0` 锁死在不可见状态；带语义动效的单图须在 `prefers-reduced-motion: reduce` 与 `@media print` 下收敛到清晰终态。

## 二、离线与字体策略

- **联网排版（默认 `web`）**：可引用 Google Fonts 样式表加载 `Instrument Serif`、`Geist`、`Geist Mono`（中韩文按需扩展 `Noto Sans` / `Noto Serif`），且所有 `font-family` 栈末尾必须回退到系统字体（`system-ui, sans-serif` / `ui-monospace, monospace`）。
- **纯离线模式（`system`）**：若用户要求离线无外链交付，删除外部 Google Fonts `<link>` 并运行：

```text
<python> "<SKILL_DIR>/scripts/lint_diagram.py" "<目标HTML>" --offline
```

`--offline` 模式下若仍残留任何 `http://`、`https://` 或 `//` 外部样式/脚本/图片链接，脚本将直接返回非零退出码。

## 三、确定性脚本命令清单

| 目标 | 执行命令 | 通过标准 |
| --- | --- | --- |
| 校验 16×8×8 全矩阵对比度 | `<python> "<SKILL_DIR>/scripts/verify_contrast.py" --matrix` | 1,024 / 1,024 组 ≥ 4.5:1，退出码 `0` |
| 校验单个前背景 Hex 组合 | `<python> "<SKILL_DIR>/scripts/verify_contrast.py" --pair "#af3029" "#fffcf0"` | 正文 ≥ 4.5:1（或加 `--min-ratio 3.0` 验非文字图形） |
| 校验单个图谱 HTML 无障碍与安全 | `<python> "<SKILL_DIR>/scripts/lint_diagram.py" "<目标HTML>"` | 0 错误，退出码 `0` |
| 校验全部 68 个组件矢量预览 | `<python> "<SKILL_DIR>/scripts/daisy68_catalog.py"` | 7 大类共 68 项 XML 合法且无重复 ID |
| 重建并同步工作台 `assets/index.html` | `<python> "<SKILL_DIR>/scripts/build_studio.py"` | 62 示例链接零死链，68 视觉卡片完整写入 |
| 全量回归单测 | `<python> -m unittest discover -s "<SKILL_DIR>/tests" -v` | 全部测试用例 PASS |

所有校验脚本支持 `--json` 输出简洁机器可读摘要，便于自动化核验。

## 四、浏览器实测核查项

当运行环境提供浏览器自动化工具时，在交付工作台或复杂交互页前核查：

1. **桌面视口（`1440×900` / `1920×1080`）**：`scrollWidth <= clientWidth`（零横向溢出），画廊网格一页完整呈现且点击预览可收起目录并扩大画布，控制台 0 报错。
2. **移动视口（`390×844`）+ `prefers-reduced-motion: reduce`**：零横向溢出，画廊预览区高度 ≥ `400px`，全部 68 组件预览 SVG 正常渲染且非零尺寸，持续动画自动收敛。
3. **证据诚实原则**：若无浏览器工具或截图命令超时，只报告实际跑过的脚本、DOM 实测与未验证项，绝不虚构视觉截图结论。

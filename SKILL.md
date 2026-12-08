---
name: otto-diagram-studio
description: >-
  技术图谱、16×8 WCAG 配色、12 种弹簧交互图卡与 68 组件视觉工作台 Skill：覆盖 52 种静态优先 SVG 图型生成、对比度校验、交互式网页图卡工坊与 Profile 导出。需画架构/流程/数据图、校准深浅色板或制作交互图卡展示时使用；不用于整站网页设计（otto-ui-craft）或纯技术文档写作（otto-docs）。
license: MIT
compatibility: >-
  宿主中立，兼容任意支持 SKILL.md 的智能体；核心校验、对比度计算与工作台构建脚本仅依赖 Python 3.10+ 标准库，无第三方包或外部接口密钥。已在 Windows 实测全部脚本、单元测试与离线浏览器渲染，macOS 与 Linux 遵循标准库路径语义（待实机验证）。
metadata:
  version: "0.1.0"
---

# otto-diagram-studio

`<SKILL_DIR>` 指当前 Skill 目录；`<python>` 指 Python 3.10+（Windows 常用 `python` 或 `py -3`，macOS/Linux 常用 `python3`）。

## 一、先选工作模式

| 模式 | 适用请求 | 必读参考 | 默认停止点 |
| --- | --- | --- | --- |
| **静态图谱生成** | 画架构、时序、流程图、桑基、甘特、热力、Git 图等 52 类 SVG 图谱 | [52 图型选型与布局](references/diagram-catalog.md) | 输出单文件 HTML/SVG 并通过静态自检 |
| **配色与 Profile 校准** | 选皮肤、配多序列色板、导出 `~/.diagram-design/profiles/<slug>.md` 或验对比度 | [16×8 配色与 Profile 规范](references/color-and-profiles.md) | 校验 WCAG ≥ 4.5:1 并交付配置片段 |
| **交互图卡与组件工坊** | 做可拖拽叠卡、梯形上滑、翻转扫光、数据绘制或 DaisyUI 68 组件视觉参考 | [12 景动效与 68 组件图鉴](references/motion-cards-and-components.md) | 生成离线可交互 HTML 并完成减弱动效核查 |
| **导出与合规核验** | 审查已有 SVG/HTML 图表的无障碍语义、对比度、零脚本回退与离线字体 | [导出与核验协议](references/verification-and-export.md) | 输出实测检查结果与修复建议 |

仅执行用户明确请求的模式；只读评审或查图型时不改写任何业务源码。

## 二、执行主流程

### 1. 静态图谱生成（52 图型，静态优先）

1. 按用户描述对照 [52 图型选型与布局](references/diagram-catalog.md) 锁定唯一主图型，不把多套复杂模型硬塞进同一张图。
2. 优先从 `assets/templates/template.html`（或暗色 `template-dark.html`、杂志排版 `template-full.html`、语义动效 `template-motion.html`）起步；需要同类排版结构时参考 `assets/examples/` 中对应 `example-<slug>.html`。
3. 严守单焦点原则：整图仅保留 1–2 处 `accent` 焦点节点，所有连线与节点标签无重叠、留白清晰，无 JavaScript 时完整图谱立即可见。
4. 落盘前运行确定性静态自检脚本：

```text
<python> "<SKILL_DIR>/scripts/lint_diagram.py" "<目标HTML路径>"
```

5. 检查退出码为 `0` 后交付文件路径；若校验报错，先修根因再复测，不跳过门禁。

### 2. 配色与 Client Profile 校准

1. 按 [16×8 配色与 Profile 规范](references/color-and-profiles.md) 从 16 套已校准皮肤（8 暗 + 8 亮）与 8 套多序列数据色板中选定组合，或提取用户品牌色。
2. 凡是自定义或新组合颜色，先运行对比度脚本验证（正文与强调标签 ≥ 4.5:1，图形线框 ≥ 3:1）：

```text
<python> "<SKILL_DIR>/scripts/verify_contrast.py" --matrix
<python> "<SKILL_DIR>/scripts/verify_contrast.py" --pair "<前景Hex>" "<背景Hex>"
```

3. 需要保存为跨项目 Client Profile 时，先确认目标路径（如 `~/.diagram-design/profiles/<slug>.md`）不覆盖用户未授权文件，再写入规范的 `<!-- diagram-design-profile ... -->` 头与 `# Style Guide` 令牌表。

### 3. 交互图卡与 68 组件工作台

1. 明确边界：弹簧物理交互卡片属于**网页交互展示层**，不替代需要导出静态 PNG/SVG 的单图产物；同一页面如需导出静态图，须保留无交互最终帧。
2. 读取 [12 景动效与 68 组件图鉴](references/motion-cards-and-components.md)，按场景选用对应动效原语（如叠卡滑走、梯形透视上滑、FLIP 手风琴、原位展开、WAAPI 数据绘制、平滑刹车跑马灯、磁吸 Dock）及 FLOW 线型/流向配置。
3. 浏览或复现内置一站式工作台时，可直接打开 `assets/index.html`；修改 68 组件视觉缩略图（`scripts/daisy68_catalog.py`）或示例清单后，运行确定性构建脚本同步更新：

```text
<python> "<SKILL_DIR>/scripts/build_studio.py"
```

4. 验证必须覆盖 `prefers-reduced-motion: reduce` 降级与零控制台报错；没有可用浏览器工具时，如实标注未做浏览器实机渲染。

### 4. 导出与合规核验

1. 读取 [导出与核验协议](references/verification-and-export.md)，按离线/联网字体策略检查目标文件。
2. 运行静态图谱校验与对比度校验脚本；若检查仓库自带全部模板与示例，执行单元测试回归：

```text
<python> -m unittest discover -s "<SKILL_DIR>/tests" -v
```

3. 仅汇报实际跑过的命令、通过项与未验证层级，绝不把静态检查通过当成视觉像素已验证。

## 三、交付边界与下一步建议

- **禁止静默覆盖与外部发布**：覆盖既有图表、写入用户家目录 Profile 或推送远端仓库前，必须得到用户明确确认。
- **阶段交付后可按需给出的下一步**（仅在合理时最多列 3 条，不代替确认点）：
  1. **补齐暗色版或高对比校准**：基于同一数据生成暗色皮肤或导出可复用 Profile 文件（几乎零额外风险）。
  2. **升级为交互展示页**：将静态图谱接入 12 景弹簧图卡或切换流向动效（仅新增独立 HTML，不改原静态图）。
  3. **全量自检与浏览器实测**：核验桌面/移动端溢出、减弱动效与键盘可达性（需要可用浏览器环境）。

## 四、按需参考导航

- [52 图型选型与布局](references/diagram-catalog.md)：52 类视觉图谱速查表、场景映射、字号与留白铁律。
- [16×8 配色与 Profile 规范](references/color-and-profiles.md)：16 套深浅皮肤、8 套数据色板、WCAG 校准阈值与 Profile 格式。
- [12 景动效与 68 组件图鉴](references/motion-cards-and-components.md)：零依赖弹簧引擎参数、12 种交互图卡机制、FLOW 线型与 DaisyUI 68 组件分类。
- [导出与核验协议](references/verification-and-export.md)：无障碍 SVG 契约、离线字体策略、脚本命令与浏览器核查清单。

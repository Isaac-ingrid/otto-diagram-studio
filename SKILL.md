---
name: otto-diagram-studio
description: >-
  生成与审查独立 SVG/HTML 技术图谱，校验 WCAG 配色、导出亮暗 Profile，制作离线交互图卡。画架构、AI 管线、调用追踪、风险或数据图，选色板或查组件预览时使用；不用于整站 UI（otto-ui-craft）、纯技术文档或文内 Mermaid（otto-docs）、多页演示（otto-slide）或仅写界面提示词（otto-prompt-ui）。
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
| **静态图谱生成** | 画架构、时序、RAG、网络、调用瀑布、漏斗、ADR 矩阵等 68 类 SVG 图谱 | [68 图型选型与布局](references/diagram-catalog.md) | 输出单文件 HTML/SVG 并通过静态自检 |
| **配色与 Profile 校准** | 选皮肤、配多序列色板、导出 `~/.diagram-design/profiles/<slug>.md` 或验对比度 | [16×8 配色与 Profile 规范](references/color-and-profiles.md) | 校验 WCAG ≥ 4.5:1 并交付配置片段 |
| **交互图卡与组件工坊** | 做可拖拽叠卡、梯形上滑、翻转扫光、数据绘制或 DaisyUI 68 组件视觉参考 | [12 景动效与 68 组件图鉴](references/motion-cards-and-components.md) | 生成离线可交互 HTML 并完成减弱动效核查 |
| **导出与合规核验** | 审查已有 SVG/HTML 图表的无障碍语义、对比度、零脚本回退与离线字体 | [导出与核验协议](references/verification-and-export.md) | 输出实测检查结果与修复建议 |

仅执行用户明确请求的模式；只读评审或查图型时不改写任何业务源码。

## 二、执行主流程

### 1. 静态图谱生成（68 图型，静态优先）

1. 按用户描述对照 [68 图型选型与布局](references/diagram-catalog.md) 锁定唯一主图型，不把多套复杂模型硬塞进同一张图。
2. 优先从 `assets/templates/template.html`（或暗色 `template-dark.html`、等宽 `template-terminal.html`、杂志排版 `template-full.html`、语义动效 `template-motion.html`）起步；需要同类排版结构时参考 `assets/examples/` 中对应 `example-<slug>.html`。
3. 严守单焦点原则：整图仅保留 1–2 处 `accent` 焦点节点，所有连线与节点标签无重叠、留白清晰，无 JavaScript 时完整图谱立即可见。
4. 将成品写到获准的目标路径，替换示例文字、ID 与引用，再运行默认离线自检（用户明确需要在线资源时去掉 `--offline`）：

```text
<python> "<SKILL_DIR>/scripts/lint_diagram.py" "<目标HTML或SVG路径>" --offline
```

5. 检查退出码为 `0` 后交付文件路径；修复错误后复测，按[核验协议](references/verification-and-export.md)复核提示及实际可见性。

### 2. 配色与 Client Profile 校准

1. 按 [16×8 配色与 Profile 规范](references/color-and-profiles.md) 从 16 套已校准皮肤（8 暗 + 8 亮）与 8 套多序列数据色板中选定组合，或提取用户品牌色。
2. 内置组合运行全矩阵，自定义颜色逐对按实际表面验证（正文与强调标签 ≥ 4.5:1，图形线框 ≥ 3:1）：

```text
<python> "<SKILL_DIR>/scripts/verify_contrast.py" --matrix
<python> "<SKILL_DIR>/scripts/verify_contrast.py" --pair "<前景Hex或rgba()>" "<不透明背景Hex>"
<python> "<SKILL_DIR>/scripts/verify_contrast.py" --export-profile mocha catppuccin
<python> "<SKILL_DIR>/scripts/verify_contrast.py" --profile "<Profile路径>" --strict-profile
```

3. `--export-profile` 只向标准输出写 Markdown，替换示例中的皮肤和色板键，可加 `--series 1` 至 `8` 指定焦点。交付新文件前按完整格式校验。保存到家目录或覆盖文件前先确认路径。

### 3. 交互图卡与 68 组件工作台

1. 明确边界：弹簧物理交互卡片属于**网页交互展示层**，不替代需要导出静态 PNG/SVG 的单图产物；同一页面如需导出静态图，须保留无交互最终帧。
2. 读取 [12 景动效与 68 组件图鉴](references/motion-cards-and-components.md)，按场景选用对应动效原语（如叠卡滑走、梯形透视上滑、FLIP 手风琴、原位展开、WAAPI 数据绘制、平滑刹车跑马灯、磁吸 Dock）及 FLOW 线型/流向配置。
3. 浏览或复现内置一站式工作台时，可直接打开 `assets/index.html`；修改 68 组件视觉缩略图（`scripts/daisy68_catalog.py`）或示例清单后，运行确定性构建脚本同步更新：

```text
<python> "<SKILL_DIR>/scripts/build_studio.py"
```

4. 验证必须覆盖 `prefers-reduced-motion: reduce` 降级与零控制台报错；没有可用浏览器工具时，如实标注未做浏览器实机渲染。

### 4. 导出与合规核验

1. 读取 [导出与核验协议](references/verification-and-export.md)，按默认离线或用户指定的联网策略检查目标文件。
2. 运行静态图谱校验与对比度校验脚本；仓库回归时执行：

```text
<python> "<SKILL_DIR>/scripts/lint_diagram.py" --all-examples --all-templates --offline
<python> "<SKILL_DIR>/scripts/build_studio.py" --check
<python> -m unittest discover -s "<SKILL_DIR>/tests" -v
```

3. 仅汇报实际跑过的命令、通过项与未验证层级，绝不把静态检查通过当成视觉像素已验证。

## 三、交付边界与下一步建议

- **禁止静默覆盖与外部发布**：覆盖既有图表、写入用户家目录 Profile 或推送远端仓库前，必须得到用户明确确认。
- 按需建议暗色版、独立交互页或浏览器实测，说明所需环境与文件影响。

## 四、按需参考导航

- [68 图型选型与布局](references/diagram-catalog.md)：68 类主图型与 10 个动画变体，共 78 个离线示例，含选型与排版指引。
- [16×8 配色与 Profile 规范](references/color-and-profiles.md)：16 套深浅皮肤、8 套数据色板、WCAG 校准阈值与 Profile 格式。
- [12 景动效与 68 组件图鉴](references/motion-cards-and-components.md)：零依赖弹簧引擎参数、12 种交互图卡机制、FLOW 线型与 DaisyUI 68 组件分类。
- [导出与核验协议](references/verification-and-export.md)：无障碍 SVG 契约、离线字体策略、脚本命令与浏览器核查清单。

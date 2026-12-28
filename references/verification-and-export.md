# 导出与合规核验协议

本文档用于「导出与合规核验」模式以及每次图谱/工作台改动后的发布前检查。

## 一、静态 SVG 无障碍与安全契约

每个面向独立交付或导出的图谱 HTML（如 `assets/examples/example-*.html` 或新建单图）须满足以下契约。`scripts/lint_diagram.py` 将可确定的结构和资源错误与需实测的提示分开报告：

1. **完整可访问命名**：主图 `<svg>` 必须声明 `role="img"`、`aria-labelledby="<title-id> <desc-id>"`、作为首子元素的 `<title id="...">`（≤ 60 字符）以及非空 `<desc id="...">`。两者都是直接子元素，ID 全文唯一，必须按标题、描述顺序绑定。检查 `url(#id)` 和 `<use href="#id">` 等片段引用，可先引用后定义。
2. **合法坐标系**：主图 `<svg>` 必须带正宽高 `viewBox="min-x min-y width height"`（允许负原点，拒绝非正宽高、带 `px` 单位或非法数值）。
3. **无禁用注入**：禁止在静态单图中出现内联事件属性（如 `onclick=`、`onload=`）、`javascript:` URL 或外部远程 `<script>`；装饰性小图标须显式标 `aria-hidden="true"`。
4. **静态优先可见（人工复核）**：禁用 JavaScript 时，节点与连线不得被 `opacity: 0` 锁死在不可见状态；带语义动效的单图须在 `prefers-reduced-motion: reduce` 与 `@media print` 下收敛到清晰终态。

## 二、离线与字体策略

工作台、5 套模板与 78 个示例（68 主图型 + 10 动画）默认离线，使用本地可用字体与系统回退。需要联网排版时按用户许可添加字体资源，仍保留系统回退。

```text
<python> "<SKILL_DIR>/scripts/lint_diagram.py" "<目标HTML或SVG>" --offline
<python> "<SKILL_DIR>/scripts/lint_diagram.py" --all-templates --all-examples --offline
```

全量离线检查应覆盖 83 个文件，错误与警告均为 0。`--offline` 对常见资源属性、SVG `href/xlink:href`、内嵌 CSS 的 `@import` 与 `url()` 中的 HTTP(S) 或协议相对链接报错。允许本地相对路径、数据 URI 和片段。静态扫描不执行脚本、不递归下载资源，也不解析完整 CSS 语法。交付单文件时另查本地依赖与浏览器网络记录。

可疑隐藏样式、检测到动效却缺少减弱动效或打印规则会产生 `warnings`，不改变退出码。复核时禁用 JS、开启减弱动效并检查打印预览，确认关键节点和连线仍可见。

## 三、确定性脚本命令清单

| 目标 | 执行命令 | 通过标准 |
| --- | --- | --- |
| 校验 16×8×8 全矩阵对比度 | `<python> "<SKILL_DIR>/scripts/verify_contrast.py" --matrix` | 5,488 项均 ≥ 4.5:1，退出码 `0` |
| 校验 Hex 或 RGBA 前景与不透明背景 | `<python> "<SKILL_DIR>/scripts/verify_contrast.py" --pair "#af3029" "#fffcf0"` | 正文 ≥ 4.5:1（或加 `--min-ratio 3.0` 验非文字图形） |
| 校验新 Profile | `<python> "<SKILL_DIR>/scripts/verify_contrast.py" --profile "<文件.md>" --strict-profile` | 19 行角色、70 项检查通过 |
| 校验单个图谱 HTML 无障碍与安全 | `<python> "<SKILL_DIR>/scripts/lint_diagram.py" "<目标HTML>"` | 0 错误，退出码 `0` |
| 校验全部 68 个组件矢量预览 | `<python> "<SKILL_DIR>/scripts/daisy68_catalog.py"` | 7 大类共 68 项 XML 合法且无重复 ID |
| 重建并同步工作台 `assets/index.html` | `<python> "<SKILL_DIR>/scripts/build_studio.py"` | 核对示例清单与文件集合，同步目录、令牌和 68 个组件。加 `--check` 只读检查 |
| 全量回归单测 | `<python> -m unittest discover -s "<SKILL_DIR>/tests" -v` | 全部测试用例 PASS |

四个脚本均支持 `--json` 输出机器可读报告，便于自动化核验。

## 四、浏览器实测核查项

当运行环境提供浏览器自动化工具时，在交付工作台或复杂交互页前核查：

1. **桌面视口（`1440×900` / `1920×1080`）**：`scrollWidth <= clientWidth`（零横向溢出），画廊网格一页完整呈现且点击预览可收起目录并扩大画布，控制台 0 报错。
2. **移动视口（`390×844`）+ `prefers-reduced-motion: reduce`**：零横向溢出，画廊预览区高度 ≥ `400px`，全部 68 组件预览 SVG 正常渲染且非零尺寸，持续动画自动收敛。
3. **单图几何**：字体就绪后检查主图非零尺寸，用 `getBBox()` 对照 `viewBox`，用 `getBoundingClientRect()` 核对文字相交、节点内边距及窄屏滚动范围。缩放或变换后要先统一坐标系。
4. **证据诚实原则**：若无浏览器工具或截图命令超时，只报告实际跑过的脚本、DOM 实测与未验证项，绝不虚构视觉截图结论。

# otto-diagram-studio

一套融合 **52 种静态优先 SVG 技术图谱**、**16 套深浅皮肤 × 8 套多序列 WCAG 配色体系（1,024 组 ≥ 4.63:1）**、**12 种零依赖弹簧物理交互图卡** 以及 **DaisyUI v5 · 68 组件实时主题矢量图鉴** 的通用 Agent Skill 与离线交互工作台。

它解决三个高频痛点：手工画架构/数据图容易挤字与跑偏、深浅切换时图表与强调色对比度不达标、网页展示图卡缺少克制流畅的交互与组件参考。

## 核心能力

- **52 类技术与数据图谱画廊**：涵盖架构、时序、状态机、ER、桑基、树图、热力、甘特、轴测分层、Git 图等全部 52 类视觉图型 + 10 个语义动画示例，内建一页式多列瑞士网格索引（`assets/index.html`）与 5 套基础模板（`assets/templates/`）。
- **16×8 WCAG 配色与 Profile 导出**：内置 8 套暗色 + 8 套亮色校准皮肤、8 套数据色板与可点击 `S1–S8` 焦点色票，全矩阵 1,024 组配色对比度 ≥ 4.63:1，并可一键导出规范的 Client Profile Markdown 文件。
- **12 景弹簧交互图卡工坊**：内建零依赖 CSS `linear()` 弹簧引擎，提供叠卡滑走、3D 梯形透视上滑、FLIP 手风琴、扫光翻转、扇形展开、章节叠放、环形 3D 轮播、原位展开、径向扩散、3D 折页、节点抽屉与 WAAPI 数据绘制，配合 `FLOW` 虚线/实线/点线与单双向流向控制。
- **DaisyUI v5 · 68 组件视觉速查**：覆盖官方 7 大类全部 68 个组件，每张卡片均配备随当前皮肤、色板与 `S1–S8` 焦点实时换色的矢量预览图，支持中英文搜索、分类筛选与 2× 放大代码弹窗。
- **确定性本地校验脚本**：附带 `verify_contrast.py`、`lint_diagram.py`、`daisy68_catalog.py` 与 `build_studio.py`，纯 Python 3.10+ 标准库运行，零第三方依赖。

## 安装

### 方式一：交给 Agent 自动安装

直接把本仓库地址发送给你的编程智能体（Agent），说明要安装并使用其中的 Skill 即可：

```text
请帮我安装并使用这个 Skill：https://github.com/Isaac-ingrid/otto-diagram-studio
```

### 方式二：命令行一键安装

```bash
npx skills add https://github.com/Isaac-ingrid/otto-diagram-studio
```

## 快速使用

1. **直接打开离线工作台**：在浏览器中打开仓库内的 `assets/index.html`，可在顶部切换 `52 图型画廊`、`动效工坊 · 12景` 与 `配色 & 68组件` 三个视图。
2. **让 Agent 生成图谱或交互图卡**：
   - 画架构/数据图：`帮我用 otto-diagram-studio 画一张微服务网关与事件流架构图，暗色皮肤，导出离线单文件 HTML`
   - 配色与 Profile：`帮我挑一套高对比度亮色论文风配色，并验证 WCAG 对比度后生成 Client Profile`
   - 交互图卡展示：`用 3D 梯形上滑卡片和 WAAPI 数据绘制做一个指标解读卡片页，要求支持减弱动效`
3. **运行本地校验与工作台构建**：

```bash
python scripts/verify_contrast.py --matrix
python scripts/lint_diagram.py assets/examples/example-architecture.html
python scripts/build_studio.py
python -m unittest discover -s tests -v
```

## 配置说明

本 Skill **无需额外配置**，不要求任何 API Key、云端账号或后台常驻服务。如需在多个项目间复用个人配色规范，可在工作台的「配色 & 68组件」页导出 `.md` 文件并手动保存到 `~/.diagram-design/profiles/<slug>.md`。

## 兼容性与依赖

- **宿主兼容性**：完全遵循通用 `SKILL.md` 规范，宿主中立，不绑定特定厂商工具链或专属目录。
- **运行依赖**：仅需 Python 3.10+ 标准库与现代浏览器；无需 `pip` 或 `npm` 依赖即可运行全部校验、测试与离线工作台。
- **验证状态**：已在 Windows（Python 3.14 + Chromium）实机验证全部脚本、单元测试及桌面/移动浏览器渲染；macOS 与 Linux 采用跨平台标准库实现，待实机复验。

## 适用边界、数据与隐私

- **不做什么**：不替代整站前端架构设计与页面重构（交由专门的 Web UI Skill）、不负责纯文字润色或 GitHub 首页整版改写、不执行生产环境写入或自动推送远端仓库。
- **数据与网络边界**：全部脚本 100% 本地离线执行，不采集遥测，不上传任何本地图表或代码。`assets/index.html` 与默认模板仅引用公开的 Google Fonts 样式表以改善排版，离线或屏蔽网络时自动降级为系统字体且零脚本报错。
- **安全与权限边界**：只读取明确指定的图表或配置文件；覆盖目标文件或写入家目录配置前需获得用户确认。

## 目录结构

```text
otto-diagram-studio/
├── SKILL.md                  # Agent 触发路由与执行入口
├── README.md                 # 使用说明与安装入口
├── LICENSE                   # MIT License
├── THIRD_PARTY_LICENSES.txt  # 上游开源项目 MIT 署名与致谢
├── assets/
│   ├── index.html            # 一站式交互画廊与 12 景 / 68 组件工作台
│   ├── icons.html            # 内置 SVG 图标库
│   ├── templates/            # 5 套静态/暗色/杂志/动效/终端起始模板
│   └── examples/             # 62 个精选示例（52 主图型 + 10 语义动画）
├── references/               # 按需加载的 4 份领域参考文档
├── scripts/                  # 对比度校验、SVG 静态检查、68 组件库与构建脚本
├── tests/                    # unittest 回归测试集
└── evals/                    # 评估用例集
```

## 开源许可与致谢

本项目基于 **MIT License** 开源（见 `LICENSE`）。52 类静态图谱模板与示例、弹簧物理动效原语及 68 组件分类体系分别参考并遵循 `diagram-design`、`oil-ui` 与 `daisyUI` 的 MIT 许可协议，完整版权声明见 `THIRD_PARTY_LICENSES.txt`。

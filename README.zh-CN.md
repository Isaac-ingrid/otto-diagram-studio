<p align="right">
  <a href="./README.md">English</a> | <strong>简体中文</strong> | <a href="./SKILL.md">SKILL.md</a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/zh-CN/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/zh-CN/hero-light.svg">
    <img src="./assets/readme/zh-CN/hero-light.svg" width="100%" alt="otto-diagram-studio 中文主视觉：左侧展示 68 类静态优先 SVG 图谱、16×8 WCAG 配色、12 景弹簧动效与 68 组件图鉴；右侧工作台样张呈现单焦点架构流、5,488 项对比度检查最低约 4.63551:1 与 27/27 单测通过读数">
  </picture>
</p>

**`otto-diagram-studio` 是一套宿主中立的 Agent Skill 与离线视觉工作台，整合 68 类静态优先 SVG 技术图谱、16×8 WCAG 校准配色、12 景零依赖弹簧交互图卡以及 68 个实时换色 DaisyUI v5 组件矢量图鉴。** 配色矩阵、SVG 命名与坐标系、常见资源引用和工作台同步块均由纯 Python 3.10+ 标准库脚本本地确定性校验。

<p align="center">
  <a href="#快速开始">快速开始</a> |
  <a href="#为什么需要它">核心价值</a> |
  <a href="#四模式工作流">工作流</a> |
  <a href="#离线交互工作台">工作台</a> |
  <a href="#配置与兼容性">配置与兼容</a> |
  <a href="#边界隐私与安全">边界与隐私</a> |
  <a href="#目录结构">目录结构</a>
</p>

## 快速开始

**前置条件：** Python 3.10+（仅标准库，无需 `pip` 或 `npm` 依赖）以及任意现代浏览器即可打开 `assets/index.html`。

### 1. 安装 Skill

**直接把仓库地址交给你的编程智能体（Agent，推荐）：**

```text
请帮我安装并使用这个 Skill：https://github.com/Isaac-ingrid/otto-diagram-studio
```

**或使用命令行一键安装：**

```bash
npx skills add https://github.com/Isaac-ingrid/otto-diagram-studio
```

**或手动克隆**到你的智能体本地技能目录：

```bash
git clone https://github.com/Isaac-ingrid/otto-diagram-studio.git
```

### 2. 本地验证

```bash
python -m unittest discover -s tests -v
```

*完成标志：* 27 项回归测试全部 `ok`（`Ran 27 tests ... OK`），验证 5,488 项对比度（最低约 `4.63551:1`）、5 套离线模板和 78 个内置示例的 SVG 无障碍与安全规则、68 个 DaisyUI 组件 SVG 合法性、`references/diagram-catalog.md` 图型一致性及 `assets/index.html` 同步状态。

### 3. 打开离线工作台或直接提问

在浏览器中直接打开 [`assets/index.html`](./assets/index.html) 即可一页浏览 68 类图型、12 景交互图卡与 68 组件视觉速查。可查阅[图型选型表](./references/diagram-catalog.md)，也可直接打开单图示例，如 [RAG 工具回路](./assets/examples/example-rag-agent.html)、[调用瀑布](./assets/examples/example-trace-waterfall.html)、[风险蝴蝶结](./assets/examples/example-bowtie-risk.html)、[转化漏斗](./assets/examples/example-funnel.html)和 [ADR 选型矩阵](./assets/examples/example-comparison-matrix.html)。

也可以用下面的提示词让 Agent 生成图谱。

```text
用 otto-diagram-studio 画一张 Reader -> Edge CDN -> API Gateway -> Auth / Billing 的浅色单焦点架构图，交付前用 lint_diagram.py 自检通过。
```

```text
用 otto-diagram-studio 挑一套暗色低疲劳皮肤和数据色板，跑 verify_contrast.py 验证对比度，并导出可直接保存的 Client Profile Markdown。
```

```text
用 otto-diagram-studio 做一个离线交互展示页，带 3D 梯形透视上滑卡、可切换虚线/实线与双向流动的 FLOW 连线，并兼容 prefers-reduced-motion。
```

## 为什么需要它

用 AI 生成技术图谱和交互图卡常见三个痛点：节点框挤字压线、深浅主题切换后强调色对比度跌破 WCAG 4.5:1、交互展示强绑重型前端框架导致难以离线复用。

`otto-diagram-studio` 把「静态优先单图」与「网页交互展示层」明确分层，并以本地确定性脚本兜底：

- **单焦点 68 图型体系**：内置 5 套起始模板（`assets/templates/`）与 78 个可运行示例（`assets/examples/`：全部 68 个主图型 + 10 个语义动画），目录整洁无平铺堆积。
- **16×8 全矩阵对比度校准**：8 套暗色 + 8 套亮色皮肤搭配 8 套序列色板（`1,024` 组序列色各测五种用途，另有 `368` 项角色检查，`scripts/verify_contrast.py` 默认门槛 `4.5:1`）。
- **零依赖弹簧动效与 68 组件图鉴**：用纯 CSS `linear()` 弹簧曲线驱动 12 种卡片交互（含 3D 梯形上滑、FLIP 重排、`morphClip` 原位展开与 WAAPI 数据绘制），并附带官方 7 大类共 68 个主题联动 SVG 组件预览图。

## 四模式工作流

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/zh-CN/workflow-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/zh-CN/workflow-light.svg">
    <img src="./assets/readme/zh-CN/workflow-light.svg" width="100%" alt="otto-diagram-studio 四模式流程图：步骤一基于 diagram-catalog.md 选定 68 类图型之一，步骤二用 verify_contrast.py 校准 16×8 配色与导出 Profile，步骤三用 build_studio.py 编排 12 景弹簧图卡与 68 组件图鉴，步骤四用 lint_diagram.py 执行无障碍与安全门禁">
  </picture>
</p>

| 模式 | 适用场景 | 对应本地门禁脚本 |
| --- | --- | --- |
| **静态图谱生成** | 架构、RAG、网络拓扑、追踪、风险、分布、ADR 选型等 68 类图型 | `python scripts/lint_diagram.py <文件路径> --offline` |
| **配色与 Profile** | 深浅皮肤搭配、自定义 Hex 对比度检查、导出 `~/.diagram-design/profiles/<slug>.md` | `python scripts/verify_contrast.py --matrix` |
| **交互图卡与 68 UI** | 12 景弹簧卡片展示页、FLOW 流向连线与 DaisyUI v5 组件视觉速查 | `python scripts/build_studio.py --check` |
| **导出与合规核验** | 无障碍 SVG 审查、离线字体检查（`--offline`）与全量回归单测 | `python -m unittest discover -s tests -v` |

四个脚本均支持 `--json`。在仓库根目录执行以下命令，分别检查全部独立图、测量半透明前景、向标准输出打印已校验的亮暗双列 Profile。

```bash
python scripts/lint_diagram.py --all-templates --all-examples --offline
python scripts/verify_contrast.py --pair "rgba(0,0,0,0.7)" "#ffffff"
python scripts/verify_contrast.py --export-profile mocha catppuccin --series 3
```

加 `--date YYYY-MM-DD` 可固定日期。保存后运行 `python scripts/verify_contrast.py --profile profile.md --strict-profile` 校验完整文件，详见[配色与 Profile 规范](references/color-and-profiles.md)。

## 离线交互工作台

直接打开 [`assets/index.html`](./assets/index.html) 即可零依赖切换三个工作区：

1. **68 图型画廊（`assets/examples/`）**：无边框多列瑞士网格一页呈现全部 78 个精选示例，支持 `全部 78 / 68 主图型 / 动画 10` 筛选、按名称、编号或 slug 搜索、键盘方向键导航以及默认/暗色框预览切换。
2. **动效工坊 · 12景**：叠卡滑走、3D 梯形透视上滑、FLIP 手风琴、扫光翻转、扇形展开、章节叠放、环形 3D 轮播、`morphClip` 原位展开、径向极性扩散、3D 折页、节点抽屉/锚点菜单与 WAAPI 数据绘制 + 通知堆叠，联动 `S1–S8` 焦点色票、`FLOW` 线型/流向、平滑刹车跑马灯与磁吸 Dock。
3. **配色 & 68组件**：实时切换 16×8 皮肤与色板、6 组开箱搭配、一键复制/下载 Client Profile `.md`，以及全部 68 个实时换色组件矢量卡片（支持中英文搜索、分类筛选与 2× 代码放大弹窗）。

## 配置与兼容性

- **配置说明**：**无需额外配置**，不要求任何 API Key、云端账号或常驻服务。工作台导出的 Profile `.md` 可按需手动保存到 `~/.diagram-design/profiles/<slug>.md`。
- **宿主兼容性**：完全遵循通用 `SKILL.md` 规范，宿主中立，不绑定特定工具链或专属路径。
- **运行环境与实测状态**：全部脚本仅依赖 Python 3.10+ 标准库。已在 Windows（Python 3.14 + Chromium）实机验证全部单测、对比度检查、无障碍扫描以及桌面（`1440×900`）与移动端（`390×844`、`prefers-reduced-motion: reduce`）浏览器表现；macOS 与 Linux 遵循标准库路径约定，待实机复验。

## 边界、隐私与安全

- **适用边界**：不替代整站前端架构设计与复杂表单/路由重构（交给专门的 Web UI Skill）、不用于纯文档、多页幻灯片或仅编写 UI 提示词，也不擅自执行远端发布操作。
- **数据与网络边界**：全部 Python 脚本 100% 本地离线运行，无遥测、不上传用户图表或代码。工作台、模板与示例默认使用本地字体栈。`lint_diagram.py --offline` 可检测 HTML、SVG 与内嵌 CSS 中常见的 HTTP(S) 和协议相对链接。静态提示、动态请求、打印排版及禁用脚本时的可见性需在浏览器中复核。
- **写入安全**：仅读取用户明确指定的文件，覆盖既有产出或写入家目录 Profile 前必须获得确认。

## 目录结构

```text
otto-diagram-studio/
├── SKILL.md                      # Agent 触发路由与四模式工作流
├── README.md                     # 英文主文档
├── README.zh-CN.md               # 简体中文文档
├── LICENSE                       # MIT License
├── THIRD_PARTY_LICENSES.txt      # 上游开源项目 MIT 署名
├── assets/
│   ├── index.html                # 离线三工作区交互工作台
│   ├── icons.html                # 内置 SVG 图标集
│   ├── readme/                   # 中英双语亮暗双主题 SVG 主视觉
│   ├── templates/                # 5 套起始模板（浅色/暗色/杂志/动效/终端）
│   └── examples/                 # 78 个精选示例（68 主图型 + 10 语义动画）
├── references/                   # 从 SKILL.md 按需导航的 4 份参考手册
├── scripts/                      # verify_contrast.py、lint_diagram.py、daisy68_catalog.py、build_studio.py
├── tests/                        # unittest 回归测试集（27 项）
└── evals/                        # 评估用例集
```

## 开源许可与致谢

本项目基于 **MIT License** 开源（见 [`LICENSE`](./LICENSE)）。原有图型模板与示例、零依赖弹簧动效原语及 68 组件分类体系分别参考并遵循 `diagram-design`、`oil-ui` 与 `daisyUI` 的 MIT 许可协议，完整声明见 [`THIRD_PARTY_LICENSES.txt`](./THIRD_PARTY_LICENSES.txt)。

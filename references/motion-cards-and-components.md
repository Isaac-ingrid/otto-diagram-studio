# 12 景弹簧交互图卡与 DaisyUI 68 组件图鉴

本文档用于「交互图卡与组件工坊」模式，涵盖零依赖弹簧动效参数、12 种交互图卡实现要点、FLOW 流向配置以及 DaisyUI v5 68 组件视觉映射。

## 一、静态图谱与交互图卡的清晰边界

- **单图导出产物**（需导 PNG/SVG、打印或嵌入文档）：走静态优先模式，不靠悬停、点击或翻转隐藏关键信息。
- **网页交互展示层**（专题展示页、图谱工作台、汇报卡片页）：可按需引入下列 12 景交互图卡与组件，但仍须遵守 `prefers-reduced-motion: reduce` 完整可读与键盘可达底线。

## 二、零依赖弹簧引擎核心原语

无需外部动画库，利用二阶阻尼弹簧解析解生成 CSS `linear(...)` 曲线并结合 Web Animations API：

| 预设档位 | 参数 `(response, bounce)` | 典型时长 | 适用交互 |
| --- | --- | --- | --- |
| `snap` | `(0.28, 0.12)` | 229 ms | 按压回弹、弹窗入场、角标切态 |
| `glide` | `(0.42, 0)` | 497 ms | FLIP 换位、手风琴展开、原位放大 `morphClip` |
| `flow` | `(0.50, 0)` | 592 ms | 叠卡飞出、扇形展开、梯形上滑、环形 3D 轮播 |

核心辅助原语：`measure()` + `flip()`（布局无跳变重排）、`morphClip()`（从触发卡片坐标无缝扩展到展开态）、`lerp()`（跑马灯悬停阻尼刹车至 `0.22×` 速度）、`rubber()`（拖拽过界橡皮筋阻尼）。

## 三、12 种交互图卡场景速查

| 编号 | 场景 | 核心机制与关键细节 |
| --- | --- | --- |
| 01 | **叠卡滑走** | 顶卡拖拽/按钮左右抛物线滑出，同时即时标记 `data-pos="leaving"` 并联动底卡视差上浮，附带 `ARCHIVE` / `KEEP` 印章与超时解锁兜底 |
| 02 | **3D 梯形透视上滑卡** | `perspective: 620px` 下上方预留半张卡片沿 `rotateX(-38deg)` 向后仰成梯形，支持垂直指针拖拽、滚轮与上下按钮循环切换 |
| 03 | **手风琴横向展开** | 点击节点卡用 `measure() + flip()` 顺滑挤压展开细节栏，不抖动文字 |
| 04 | **翻转卡片 · 带扫光** | `rotateY(180deg)` 3D 翻转叠加斜向高光扫过，正面展示架构图、背面实时显示当前皮肤 WCAG 令牌 |
| 05 | **扇形展开** | `25ms` 错峰扇形弧度展开 5 张图型卡，点击任一张提升至主视觉位 |
| 06 | **章节滚动叠放** | 滚轮与点击逐层压栈，下层卡片缩至 `0.94 / 0.89` 形成景深 |
| 07 | **环形 3D 轮播** | 5 张图型卡围绕 Y 轴构成环形 3D 旋转舞台，支持前后步进 |
| 08 | **卡片原位展开** | `morphClip` 以源卡片矩形为裁剪起点顺滑展开详情并支持反向收回（附 `Promise.race` 兜底） |
| 09 | **径向极性扩散** | 记录点击精确坐标 `(X%, Y%)`，以 `clip-path: circle(0% → 150% at X% Y%)` 切换明暗双层图谱 |
| 10 | **3D 折页掀开** | 顶部铰链 `transform-origin: top` 配合 `rotateX(-86deg → 0deg)` 逐节掀开推文式卡片 |
| 11 | **节点抽屉与锚点菜单** | 底部滑入详情抽屉 + 角落锚定气泡菜单，支持 `Escape` 关闭与焦点回归 |
| 12 | **数据绘制与通知堆叠** | WAAPI `strokeDashoffset: 100 → 0` 绘制折线 + 5 顶点错峰浮现 + 3 周期（`Week / Month / Peak`）柱条弹簧缩放 + 滚动等宽 KPI + 3 层景深压栈通知 |

配套全局微交互：
- **FLOW 连线控制**：支持 `Dashed`（虚线流动）/ `Solid`（实线脉冲）/ `Dotted`（点线）三种线型，以及 `Forward →` / `← Reverse` / `⇄ Bidir`（利用 SVG2 `marker-start` + `orient="auto-start-reverse"` 实现真正双向箭头）。
- **平滑刹车跑马灯**：横排无缝循环，悬停时减速至约 `0.22×`，键盘聚焦时暂停并允许横向滚动，点击卡片直接跳转并打开对应真实图型。
- **高斯磁吸 Dock**：指针水平移动时按高斯衰减曲线放大邻近图标，触摸设备自动退回静态稳定态。

## 四、DaisyUI v5 · 68 组件视觉图鉴

`scripts/daisy68_catalog.py` 内置官方 7 大类全部 **68 个组件** 的主题联动 SVG 预览图（`viewBox="0 0 220 124"`），按需绑定 `var(--well-card)`、`var(--well-accent)`、`var(--well-on-accent)` 与 `var(--cat-1..8)`，且所有内部 `<defs>` ID 全局唯一：

- **Actions（6）**：Button、Dropdown、FAB / Speed Dial、Modal、Swap、Theme Controller
- **Data Display（19）**：Accordion、Avatar、Aura、Badge、Card、Carousel、Chat bubble、Collapse、Countdown、Diff、Hover 3D card、Hover Gallery、Kbd、List、Stat、Status、Table、Text Rotate、Timeline
- **Navigation（9）**：Breadcrumbs、Dock、Link、Megamenu、Menu、Navbar、Pagination、Steps、Tab
- **Feedback（7）**：Alert、Loading、Progress、Radial progress、Skeleton、Toast、Tooltip
- **Data Input（15）**：Calendar、Checkbox、Fieldset、File Input、Filter、Label、OTP、Radio、Range、Rating、Select、Input field、Textarea、Toggle、Validator
- **Layout（8）**：Divider、Drawer sidebar、Footer、Hero、Indicator、Join、Mask、Stack
- **Mockup（4）**：Browser mockup、Code mockup、Phone mockup、Window mockup

增改任意组件缩略图后，运行 `<python> "<SKILL_DIR>/scripts/daisy68_catalog.py"` 校验分类、元数据、XML、画布与引用，再运行 `<python> "<SKILL_DIR>/scripts/build_studio.py"` 同步 `assets/index.html` 的生成块，最后加 `--check` 做只读复验。组件代码是使用示意，工作台的矢量预览无需安装 DaisyUI。

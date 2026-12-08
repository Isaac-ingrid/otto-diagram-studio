# 52 图型选型与布局参考

本文档用于「静态图谱生成」模式下的图型决策、模板选用与 SVG 排版底线。每次只选 1 个主图型，不把多套模型强塞在同一张画布里。

## 一、快速选型矩阵（按问题意图）

| 用户意图 | 优先主图型 | 起始模板 | 对应示例 |
| --- | --- | --- | --- |
| 服务边界、组件拓扑、云上部署 | `01 Architecture` / `02 Architecture delta` / `03 IT current-state` | `assets/templates/template.html` | `assets/examples/example-architecture.html` |
| 条件分支、审批状态、调用时序 | `04 Flowchart` / `05 Sequence` / `06 State` / `09 Swimlane` | `assets/templates/template.html` | `assets/examples/example-flowchart.html` |
| 数据实体、事件流、领域建模 | `07 ER` / `32 Data flow` / `42 UML class` / `44 Database schema` / `48 Event modeling` | `assets/templates/template.html` | `assets/examples/example-er.html` |
| 层级拆解、组织、分层、三维爆炸 | `14 Nested` / `15 Tree` / `16 Org chart` / `17 Layers` / `18 Exploded axonometric` | `assets/templates/template.html` | `assets/examples/example-exploded.html` |
| 空间平面、硬件拆解、流程队列动画 | `19 Axonometric plan` / `40 Deployment` / `49 Steps` | `assets/templates/template-motion.html` | `assets/examples/example-queue-animated.html` |
| 分布、对比、趋势、占比统计图表 | `22 Bar` / `23 Waterfall` / `24 Treemap` / `25 Heatmap` / `26 Line` / `28 Scatter` / `35 Sankey` | `assets/templates/template.html` | `assets/examples/example-sankey.html` |
| 排期、演进、战略、Git 分支 | `08 Timeline` / `27 Gantt` / `37 Wardley map` / `51 Schedule network` / `52 Git graph` | `assets/templates/template.html` | `assets/examples/example-git-graph.html` |

## 二、完整 52 类视觉图型总表

下表全部 52 类图型均在 `assets/examples/example-<slug>.html` 提供可运行示例（带 `★` 项在 `assets/examples/` 额外提供 `*-animated.html` 语义动画版）：

| 编号 | 英文图型 | 文件 slug | 核心适用场景 |
| --- | --- | --- | --- |
| 01 | Architecture ★ | `architecture` | 系统组件、边界与请求链路 |
| 02 | Architecture delta | `architecture-delta` | 架构改造前后（Before / After）对照 |
| 03 | IT current-state | `it-state` | 现网异构系统盘点与痛点标示 |
| 04 | Flowchart ★ | `flowchart` | 条件分支、审批与策略决策流 |
| 05 | Sequence | `sequence` | 跨参与者时序消息与协议握手 |
| 06 | State | `state` | 有限状态机转移与守卫条件 |
| 07 | ER | `er` | 实体关系与外键基数建模 |
| 08 | Timeline | `timeline` | 里程碑、演进与发布时间轴 |
| 09 | Swimlane | `swimlane` | 跨角色/跨部门职责泳道流 |
| 10 | Quadrant | `quadrant` | 二维象限评估与优先级矩阵 |
| 11 | Radar | `radar` | 多维能力剖面对比 |
| 12 | Polar | `polar` | 周期性或极坐标幅度分布 |
| 13 | Loop | `loop` | 正负反馈闭环与飞轮机制 |
| 14 | Nested | `nested` | 同心圆或层级包含边界 |
| 15 | Tree | `tree` | 层级树状分解与目录结构 |
| 16 | Org chart | `org-chart` | 团队汇报线与职能划分 |
| 17 | Layers | `layers` | 技术栈分层架构与契约接口 |
| 18 | Exploded axonometric ★ | `exploded` | 三维轴测分层爆炸视图 |
| 19 | Axonometric plan ★ | `axonometric-plan` | 园区/门店/仓库三维空间平面 |
| 20 | Venn | `venn` | 集合交并补与能力重叠 |
| 21 | Pyramid | `pyramid` | 金字塔层级比例与优先级 |
| 22 | Bar | `bar` | 分类数值横向/纵向柱状对比 |
| 23 | Waterfall | `waterfall` | 指标从起点到终点的增量拆解 |
| 24 | Treemap | `treemap` | 层次面积占比与预算分配 |
| 25 | Heatmap | `heatmap` | 二维矩阵密度与相关性热力 |
| 26 | Line | `line` | 连续时间序列趋势走势 |
| 27 | Gantt | `gantt` | 项目排期、并行任务与里程碑 |
| 28 | Scatter | `scatter` | 双变量散点分布与聚类观察 |
| 29 | High-Level | `high-level` | 极简高阶概念与参数化总览 |
| 30 | Process | `process` | 阶段式端到端主干流程 |
| 31 | Medallion | `medallion` | 青铜/白银/黄金数仓分层 |
| 32 | Data flow | `data-flow` | 数据采集、清洗与存储流向 |
| 33 | DP integration | `dp-integration` | 数据平台多源集成与连接器拓扑 |
| 34 | DP security matrix | `dp-security-matrix` | 数据平台权限、分级与安全控制矩阵 |
| 35 | Sankey | `sankey` | 流量、转化与资金分流桑基图 |
| 36 | Fishbone | `fishbone` | 根因分析鱼骨图（石川图） |
| 37 | Wardley map | `wardley` | 价值链与技术演化成熟度地图 |
| 38 | Kanban | `kanban` | 在制品限制（WIP）与看板流转列 |
| 39 | User journey | `journey` | 用户旅程阶段与体验情绪曲线 |
| 40 | Deployment | `deployment` | 运行节点、容器与网络拓扑部署图 |
| 41 | Dependency graph | `dependency` | 模块/服务有向依赖与循环排查 |
| 42 | UML class | `uml-class` | 类继承、组合与接口契约建模 |
| 43 | Story map | `story-map` | 敏捷用户故事与版本切片规划 |
| 44 | Database schema | `db-schema` | 数据表字段、主外键与索引结构 |
| 45 | Service blueprint | `service-blueprint` | 前台触点、后台支撑与可见线 |
| 46 | SBGN | `sbgn` | 系统生物学与标准化过程记法 |
| 47 | Requirement traceability | `requirement-traceability` | 需求-设计-测试双向追溯链 |
| 48 | Event modeling | `event-modeling` | 命令、事件、读模型时间切片 |
| 49 | Steps | `steps` | 清晰编号的操作向导步骤图 |
| 50 | Unit Grid | `unit-grid` | 华夫饼/单元网格比例可视化 |
| 51 | Schedule network | `schedule-network` | 关键路径法（CPM）依赖网络 |
| 52 | Git graph | `git-graph` | 分支、提交、变基与合入历史 |

## 三、模板选择与静态优先铁律

- **5 套起始模板**（`assets/templates/`）：
  - `template.html`：默认浅色极简技术图谱（最常用）。
  - `template-dark.html`：深色高对比技术图谱。
  - `template-full.html`：带标题、副标、图例与注脚的完整杂志排版。
  - `template-motion.html`：带播放/暂停/步进键盘控件的语义动画图谱（无 JS 时默认呈现完整终态）。
  - `template-terminal.html`：零网络字体依赖的等宽终端风图谱。
- **单焦点与排版约束**：
  1. 整图只用 1–2 个 `accent` 高亮核心节点，其余使用 `paper` / `paper-2` 与 `rule-solid`，避免整屏彩虹噪音。
  2. 节点框与外层虚线分组容器之间留足 ≥ `28px` 间距，绝不让文字、箭头或虚线框交叉压字。
  3. 中文/全角字符按 `1em` 估算宽度，拉丁字符按 `0.62em` 估算，节点内左右各留 ≥ `12px` 内边距。
  4. 图标优先从 `assets/icons.html` 复制轻量内联 SVG，禁止在独立单图中引入远程脚本。

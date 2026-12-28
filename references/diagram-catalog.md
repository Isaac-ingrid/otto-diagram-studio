# 68 图型选型与布局参考

本文档用于「静态图谱生成」模式下的图型决策、模板选用与 SVG 排版底线。每次只选 1 个主图型，不把多套模型强塞在同一张画布里。

## 一、快速选型矩阵（按问题意图）

| 用户意图 | 优先主图型 | 起始模板 | 对应示例 |
| --- | --- | --- | --- |
| 服务边界、组件拓扑、云上部署 | `01 Architecture` / `02 Architecture delta` / `03 IT current-state` | `assets/templates/template.html` | `assets/examples/example-architecture.html` |
| 条件分支、审批状态、调用时序 | `04 Flowchart` / `05 Sequence` / `06 State` / `09 Swimlane` | `assets/templates/template.html` | `assets/examples/example-flowchart.html` |
| 数据实体、事件流、领域建模 | `07 ER` / `32 Data flow` / `42 UML class` / `44 Database schema` / `48 Event modeling` | `assets/templates/template.html` | `assets/examples/example-er.html` |
| 层级拆解、组织、分层、三维爆炸 | `14 Nested` / `15 Tree` / `16 Org chart` / `17 Layers` / `18 Exploded axonometric` | `assets/templates/template.html` | `assets/examples/example-exploded.html` |
| 空间平面、硬件拆解、流程队列动画 | `19 Axonometric plan` / `18 Exploded axonometric` / `32 Data flow` | `assets/templates/template-motion.html` | `assets/examples/example-queue-animated.html` |
| 分布、对比、趋势、占比统计图表 | `22 Bar` / `23 Waterfall` / `24 Treemap` / `25 Heatmap` / `26 Line` / `28 Scatter` / `35 Sankey` | `assets/templates/template.html` | `assets/examples/example-sankey.html` |
| 排期、演进、战略、Git 分支 | `08 Timeline` / `27 Gantt` / `37 Wardley map` / `51 Schedule network` / `52 Git graph` | `assets/templates/template.html` | `assets/examples/example-git-graph.html` |
| 检索与工具闭环，或模型内部的张量变换 | `53 RAG & AI agent` / `54 Transformer block` | `assets/templates/template-full.html` | `assets/examples/example-rag-agent.html` |
| 软件容器职责，或公私子网与出站策略 | `55 C4 container` / `56 Network topology` | `assets/templates/template-full.html` | `assets/examples/example-c4-container.html` |
| 协议位偏移，或进程地址与内存对齐 | `57 Packet layout` / `58 Memory layout` | `assets/templates/template-full.html` | `assets/examples/example-packet-layout.html` |
| 单请求耗时归因，或发布门禁与回滚 | `59 Trace waterfall` / `60 CI/CD pipeline` | `assets/templates/template-full.html` | `assets/examples/example-trace-waterfall.html` |
| 风险成立条件，或失控前后的屏障 | `61 Attack tree` / `62 Bowtie risk` | `assets/templates/template-full.html` | `assets/examples/example-attack-tree.html` |
| 发散联想、按条件分类、加权选型 | `63 Mind map` / `67 Decision tree` / `68 ADR comparison matrix` | `assets/templates/template-full.html` | `assets/examples/example-mind-map.html` |
| 同群流失、样本分布、多方互流 | `64 Conversion funnel` / `65 Box plot` / `66 Chord diagram` | `assets/templates/template-full.html` | `assets/examples/example-funnel.html` |

**相近图型的取舍**

- 看一次调用中哪段等待拖慢响应，选 `59` 并共用毫秒轴。看项目排期选 `27`，看增减项如何组成净值选 `23`。
- 同一批用户逐步流失选 `64`，标清每步分母。流量分叉汇合选 `35`，多个对等服务互相调用且要比较方向与量级选 `66`。
- 追问哪些条件共同导致风险选 `61`，围绕一个顶事件核查预防与恢复选 `62`。按观测值逐层作出判断选 `67`，按同一组权重比较候选方案选 `68`。

## 二、完整 68 类视觉图型总表

下表全部 68 类图型均在 `assets/examples/example-<slug>.html` 提供可运行示例（带 `★` 项还提供语义动画，具体文件名见表后清单）：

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
| 32 | Data flow ★ | `data-flow` | 数据采集、清洗与存储流向 |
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
| 53 | RAG & AI agent | `rag-agent` | 区分离线建库与在线召回、重排、工具回路及引用验证 |
| 54 | Transformer block | `neural-architecture` | 张量维度、注意力头、前馈扩展与残差加法 |
| 55 | C4 container | `c4-container` | 系统边界内的软件容器职责、技术及与人员和外部系统的关系 |
| 56 | Network topology | `network-topology` | VPC、CIDR 子网、入口和出站路由、访问控制边界 |
| 57 | Packet layout | `packet-layout` | 按位宽划分的协议头、字节偏移与标志位 |
| 58 | Memory layout | `memory-layout` | 虚拟地址段、增长方向与结构体字段对齐 |
| 59 | Trace waterfall | `trace-waterfall` | 同一请求中父子 Span、并行区间、等待与关键路径 |
| 60 | CI/CD pipeline | `cicd-pipeline` | 并行质量门禁、灰度流量阶梯、自动回滚 |
| 61 | Attack tree | `attack-tree` | 从风险目标拆解 AND/OR 条件，标出信任边界与防护措施 |
| 62 | Bowtie risk | `bowtie-risk` | 围绕失控事件区分预防屏障、恢复屏障与后果 |
| 63 | Mind map | `mind-map` | 以中心议题向两侧扩展联想分支，梳理产品探索问题 |
| 64 | Conversion funnel | `funnel` | 同一人群的逐步留存、相邻转化率与流失量 |
| 65 | Box plot | `box-plot` | 对比分位数、中位数、四分位距、须端与异常样本 |
| 66 | Chord diagram | `chord` | 环形排列实体，以弦带编码多对多双向交换量 |
| 67 | Decision tree | `decision-tree` | 按阈值分裂样本，追踪分支比例、叶节点结论 |
| 68 | ADR comparison matrix | `comparison-matrix` | 按加权标准比较备选方案、取舍和推荐结果 |

### 10 个动画变体

使用 `assets/examples/example-<slug>.html`，按下表替换完整 slug。编号前两位对应上方主图型。

- **01 Architecture** · `01c` → `paved-road-animated`
- **04 Flowchart** · `04c` → `policy-trace-animated`
- **18 Exploded axonometric** · `18e` → `exploded-phone-animated`、`18f` → `exploded-unboxing-animated`、`18g` → `exploded-ai-stack-animated`、`18h` → `exploded-keyboard-animated`
- **19 Axonometric plan** · `19d` → `axonometric-plan-campus-animated`、`19e` → `axonometric-plan-coffee-shop-animated`、`19f` → `axonometric-plan-warehouse-animated`
- **32 Data flow** · `32a` → `queue-animated`

## 三、模板选择与静态优先铁律

- **5 套默认离线的起始模板**（`assets/templates/`）：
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

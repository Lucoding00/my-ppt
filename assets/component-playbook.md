# 已选组件的 HTML 骨架

按原文替换示例数据。比较百分比时保留同一统计口径。

## BB 能力辐射图

从中心看四项并列能力，各节点可以附短说明。

```html
<div class="ppt-hub-spokes"><div class="ppt-hub-spokes__core">数据中台<small>统一数据服务</small></div><div class="ppt-hub-spokes__node"><div aria-hidden="true" class="ppt-icon ppt-icon--catalog ppt-icon--ink"></div><b>数据目录</b><small>检索数据资产</small><small>识别归属与责任人</small></div><div class="ppt-hub-spokes__node"><div aria-hidden="true" class="ppt-icon ppt-icon--share ppt-icon--ink"></div><b>共享服务</b><small>发布标准数据接口</small><small>复用已登记的数据服务</small></div><div class="ppt-hub-spokes__node"><div aria-hidden="true" class="ppt-icon ppt-icon--quality ppt-icon--ink"></div><b>质量规则</b><small>检查异常字段</small><small>定位问题与影响范围</small></div><div class="ppt-hub-spokes__node"><div aria-hidden="true" class="ppt-icon ppt-icon--policy ppt-icon--ink"></div><b>权限管理</b><small>审核数据访问申请</small><small>按授权范围开放资源</small></div></div>
```

## BC 前后双条图

在 0–100% 的统一尺度下逐项比较前后读数。

```html
<div class="ppt-paired-bars" style=""><div class="ppt-paired-bars__scale" style="">统一刻度 0–100%</div><div class="ppt-paired-bars__row" style=""><b><i aria-hidden="true" class="ppt-icon ppt-icon--clock"></i>按时办结率</b><div class="ppt-paired-bars__series" style=""><div class="ppt-paired-bars__value" data-value="62"><span>试点前</span></div><div class="ppt-paired-bars__value" data-value="84"><span>试点后</span></div></div></div><div class="ppt-paired-bars__row" style=""><b><i aria-hidden="true" class="ppt-icon ppt-icon--verified"></i>一次通过率</b><div class="ppt-paired-bars__series" style=""><div class="ppt-paired-bars__value" data-value="71"><span>试点前</span></div><div class="ppt-paired-bars__value" data-value="88"><span>试点后</span></div></div></div><div class="ppt-paired-bars__row" style=""><b><i aria-hidden="true" class="ppt-icon ppt-icon--return"></i>退回率</b><div class="ppt-paired-bars__series" style=""><div class="ppt-paired-bars__value" data-value="18"><span>试点前</span></div><div class="ppt-paired-bars__value" data-value="9"><span>试点后</span></div></div></div></div>
```

## AV 分层拆解图

按支撑关系拆开技术栈，在每一层旁边直接解释其作用。

```html
<div class="ppt-cutaway" style=""><div class="ppt-cutaway__tier" style=""><b>模型应用</b><span>企业级金融大模型进入业务场景，累计调用超 10 亿次。</span></div><div class="ppt-cutaway__tier" style=""><b>数据平台</b><span>企业级数据中台与大数据平台提供数据，多地多中心架构支持日内供给。</span></div><div class="ppt-cutaway__tier" style=""><b>计算与存储</b><span>千卡规模的自主可控 AI 算力云，配套数百 PB 级存储。</span></div></div>
```

## AX 双向交换图

两个角色共用一张主图，交付与反馈各走一条方向明确的线。

```html
<div class="ppt-exchange" style=""><div class="ppt-exchange__left" data-symbol="data" style="">数据管理方</div><div class="ppt-exchange__outbound" style="">发布数据集与字段说明</div><div class="ppt-exchange__inbound" style="">返回质量反馈与字段需求</div><div class="ppt-exchange__right" data-symbol="code" style="">应用开发方</div></div>
```

## AY 嵌套范围图

左侧逐级索引，右侧嵌套轮廓表达包含关系，页底注明范围。

```html
<div class="ppt-enclosure" style=""><div class="ppt-enclosure__ring" style=""><b>楼宇</b><div class="ppt-enclosure__ring" style=""><b>楼层</b><div class="ppt-enclosure__ring" style=""><b>机房</b></div></div></div></div>
```

## AS 并行依赖图

从一个起点分流，经并行处理后在共同门槛合流。

```html
<div class="ppt-dependency-map" style=""><div class="ppt-dependency-map__start" style="">发布申请</div><div class="ppt-dependency-map__tracks" style=""><div class="ppt-dependency-map__branch" style=""><div class="ppt-dependency-map__step" style="">接口联调</div><div class="ppt-dependency-map__step" style="">功能验收</div></div><div class="ppt-dependency-map__branch" style=""><div class="ppt-dependency-map__step" style="">迁移演练</div><div class="ppt-dependency-map__step" style="">回滚验证</div></div><div class="ppt-dependency-map__branch" style=""><div class="ppt-dependency-map__step" style="">巡检配置</div><div class="ppt-dependency-map__step" style="">告警验证</div></div></div><div class="ppt-dependency-map__gate" style="">三路通过后发布</div></div>
```

## AP 能力阶梯

按阶段展示形成的能力，适合技术演进与建设路径。

```html
<ol class="ppt-capability-steps">
<li class="ppt-capability-steps__step">
<strong class="ppt-capability-steps__stage">e-ICBC · 信息化</strong>
<span class="ppt-capability-steps__gain">将渠道与系统搬到线上</span>
</li>
<li class="ppt-capability-steps__step">
<strong class="ppt-capability-steps__stage">d-ICBC · 数字化</strong>
<span class="ppt-capability-steps__gain">形成数字工行生态体系</span>
</li>
<li class="ppt-capability-steps__step">
<strong class="ppt-capability-steps__stage">AI-ICBC · 智能化</strong>
<span class="ppt-capability-steps__gain">建设企业级千亿金融大模型</span>
</li>
</ol>
```

## AL 图文标注

用同一组编号连接主图节点与局部解读。

```html
<div class="ppt-figure-notes">
<div class="ppt-figure-notes__diagram">
<div class="ppt-callout"><span class="ppt-figure-notes__mark" data-ref="1">1</span> 设备直连　／　<span class="ppt-figure-notes__mark" data-ref="2">2</span> 网关代理</div></div><ol class="ppt-figure-notes__list">
<li class="ppt-figure-notes__note" data-ref="1">设备较少，且仅包含存储设备时，可使用直连。</li>
<li class="ppt-figure-notes__note" data-ref="2">设备较多，或包含服务器、虚拟化环境时，可使用网关代理。</li>
</ol>
</div>
```

## A 指标趋势环

突出一个指标的当前值及有依据的涨跌方向。

```html
<div class="ppt-metric-ring ppt-metric-ring--up">
<div class="ppt-metric-ring__dial">
<span class="ppt-metric-ring__label">对公客户</span>
<span class="ppt-metric-ring__value">1,560 万户</span>
</div>
<div class="ppt-metric-ring__caption">较上年末增加 60 万户</div>
</div>
```

## B 时间轴

按时间或明确的先后顺序展示阶段与里程碑。

```html
<div class="ppt-data-timeline ppt-data-timeline--h" style="flex:1;min-height:0;min-width:0;--tl-node:32px;--tl-gap:18px;"><div class="ppt-data-timeline__item" style="flex:1;min-height:0;"><span class="ppt-data-timeline__node">1</span><div class="ppt-data-timeline__body" style=""><div class="ppt-data-timeline__time" style="font-size:18px;">1984.01</div><div class="ppt-data-timeline__title" style="font-size:22px;">成立</div><div class="ppt-data-timeline__desc" style="font-size:16px;">国有大型商业银行起步</div></div></div><div class="ppt-data-timeline__item" style="flex:1;min-height:0;"><span class="ppt-data-timeline__node">2</span><div class="ppt-data-timeline__body" style=""><div class="ppt-data-timeline__time" style="font-size:18px;">2005.10</div><div class="ppt-data-timeline__title" style="font-size:22px;">股份制改制</div><div class="ppt-data-timeline__desc" style="font-size:16px;">整体改制为股份有限公司</div></div></div><div class="ppt-data-timeline__item" style="flex:1;min-height:0;"><span class="ppt-data-timeline__node">3</span><div class="ppt-data-timeline__body" style=""><div class="ppt-data-timeline__time" style="font-size:18px;">2006.10</div><div class="ppt-data-timeline__title" style="font-size:22px;">两地上市</div><div class="ppt-data-timeline__desc" style="font-size:16px;">A 股与 H 股同日挂牌</div></div></div></div>
```

## I 流程图

沿一条路径展示连续动作。

```html
<div class="ppt-flow" style="--flow-gap: 10pt;">
<div class="ppt-flow__node">
<span class="ppt-flow__step">1</span>
<div class="ppt-flow__title">示范分行以点带面</div>
<div class="ppt-flow__desc">围绕国家区域协调发展战略</div>
</div>
<div class="ppt-flow__node">
<span class="ppt-flow__step">2</span>
<div class="ppt-flow__title">数据中台运营中心</div>
<div class="ppt-flow__desc">组建金融科技生态拓展团队</div>
</div>
<div class="ppt-flow__node">
<span class="ppt-flow__step">3</span>
<div class="ppt-flow__title">生态拓展团队</div>
<div class="ppt-flow__desc">支撑业务拓展</div>
</div>
</div>
```

## J 架构分层图

把系统或组织按层拆开，每层列出所属模块。

```html
<div class="ppt-arch" style="--arch-label-w: 58pt;">
<div class="ppt-arch__main">
<div class="ppt-arch__layer">
<div class="ppt-arch__label">决策层</div>
<div class="ppt-arch__cells">
<div class="ppt-arch__cell">
<div class="ppt-arch__name">数字金融委员会</div>
<div class="ppt-arch__desc">行长任主任委员</div>
</div>
</div>
</div>
<div class="ppt-arch__layer">
<div class="ppt-arch__label">管控层</div>
<div class="ppt-arch__cells">
<div class="ppt-arch__cell">
<div class="ppt-arch__name">金融科技部</div>
<div class="ppt-arch__desc">IT 战略规划</div>
</div>
<div class="ppt-arch__cell">
<div class="ppt-arch__name">风险管理部</div>
<div class="ppt-arch__desc">全面风险管控</div>
</div>
<div class="ppt-arch__cell">
<div class="ppt-arch__name">数据管理部</div>
<div class="ppt-arch__desc">数据资产治理</div>
</div>
</div>
</div>
<div class="ppt-arch__layer">
<div class="ppt-arch__label">执行层</div>
<div class="ppt-arch__cells">
<div class="ppt-arch__cell">
<div class="ppt-arch__name">软件开发中心</div>
<div class="ppt-arch__desc">七地办公 7,300 人</div>
</div>
<div class="ppt-arch__cell">
<div class="ppt-arch__name">运营服务中心</div>
<div class="ppt-arch__desc">集中作业与客服</div>
</div>
<div class="ppt-arch__cell">
<div class="ppt-arch__name">各地分行</div>
<div class="ppt-arch__desc">属地经营与交付</div>
</div>
</div>
</div>
</div>
</div>
```

## N 树状图

用分支展示主体与所属单元之间的关系。

```html
<div class="ppt-tree">
<div class="ppt-tree__root">总行</div>
<div class="ppt-tree__stem"></div>
<div class="ppt-tree__branches">
<div class="ppt-tree__leaf">
<div class="ppt-tree__box ppt-tree__box--hi">
<div class="ppt-tree__name">公司金融部</div>
</div>
</div>
<div class="ppt-tree__leaf">
<div class="ppt-tree__box">
<div class="ppt-tree__name">个人金融业务部</div>
</div>
</div>
<div class="ppt-tree__leaf">
<div class="ppt-tree__box">
<div class="ppt-tree__name">普惠金融事业部</div>
</div>
</div>
</div>
</div>
```

## P 双侧对比

并排讲清两方差异，例如现状与目标。

```html
<div class="ppt-compare">
<div class="ppt-compare__side">
<div class="ppt-compare__head">2025 年末</div>
<div class="ppt-compare__body">
<div class="text-sm" style="font-weight:600;">1,500 万户</div>
<div class="text-xs">对公客户规模</div>
</div>
</div>
<div class="ppt-compare__badge">VS</div>
<div class="ppt-compare__side ppt-compare__side--hi">
<div class="ppt-compare__head">2026 年 6 月末</div>
<div class="ppt-compare__body">
<div class="text-sm" style="font-weight:600;color:#C00000;">1,560 万户</div>
<div class="text-xs">对公客户规模</div>
</div>
</div>
</div>
```

## V 闭环循环图

四个节点首尾相连，表达反馈或迭代。

```html
<div class="ppt-cycle" style="--cycle-size: 300pt;">
<div class="ppt-cycle__hub">经营闭环</div>
<div class="ppt-cycle__node ppt-cycle__node--top">
<div class="ppt-cycle__title">目标</div>
<div class="ppt-cycle__desc">定指标口径与目标值</div>
</div>
<div class="ppt-cycle__node ppt-cycle__node--right">
<div class="ppt-cycle__title">执行</div>
<div class="ppt-cycle__desc">按周推进重点举措</div>
</div>
<div class="ppt-cycle__node ppt-cycle__node--bottom ppt-cycle__node--hi">
<div class="ppt-cycle__title">复盘</div>
<div class="ppt-cycle__desc">对标偏差找原因</div>
</div>
<div class="ppt-cycle__node ppt-cycle__node--left">
<div class="ppt-cycle__title">改进</div>
<div class="ppt-cycle__desc">固化打法再迭代</div>
</div>
<span class="ppt-cycle__arrow ppt-cycle__arrow--tr"></span>
<span class="ppt-cycle__arrow ppt-cycle__arrow--br"></span>
<span class="ppt-cycle__arrow ppt-cycle__arrow--bl"></span>
<span class="ppt-cycle__arrow ppt-cycle__arrow--tl"></span>
</div>
```

## FW 飞轮图

五个环节沿环推进，每一转让下一环更容易，适合增长机制与客户经营。

```html
<div class="ppt-flywheel"><div class="ppt-flywheel__ring"></div><div class="ppt-flywheel__center"><b>增长飞轮</b><span>每转一圈，优势叠加</span></div><div class="ppt-flywheel__node ppt-flywheel__node--1"><b>客户更多</b><span>触达面扩大</span></div><div class="ppt-flywheel__node ppt-flywheel__node--2"><b>数据更全</b><span>画像更完整</span></div><div class="ppt-flywheel__node ppt-flywheel__node--3"><b>服务更准</b><span>推荐命中提升</span></div><div class="ppt-flywheel__node ppt-flywheel__node--4"><b>体验更好</b><span>满意度上升</span></div><div class="ppt-flywheel__node ppt-flywheel__node--5"><b>口碑更强</b><span>转介绍增加</span></div></div>
```

## AD 诊断推理链

展示问题如何进入分析引擎，借助知识库形成处置动作。

```html
<div class="ppt-diagnosis"><div class="ppt-diagnosis__inputs"><span>配置与性能问题</span><span>其他局点已知问题</span><span>第三方未知问题</span></div><div class="ppt-diagnosis__engine"><strong>分析引擎</strong><span>规则分析 · 故障树分析</span><div class="ppt-diagnosis__library">案例库 · 专家经验 · 故障树模型库</div></div><div class="ppt-diagnosis__action"><strong>问题处理</strong><span>工程师执行方案</span><span>远程热补丁升级</span></div></div>
```

## BD 重叠关系图

两侧各放一个主体和一句说明，中间放双方共同承担的任务。

```html
<div class="ppt-overlap"><b>业务团队<small>定义业务目标</small></b><strong>共同制定<br>验收口径</strong><b>科技团队<small>实现与验证</small></b></div>
```

## BI 鱼骨归因图

按列填写原因，最后写共同结果。增删原因后自动排布。

```html
<div class="ppt-fishbone"><div><b>材料</b><small>缺件反复补交</small></div><div><b>人员</b><small>高峰人手不足</small></div><div><b>流程</b><small>复核节点排队</small></div><div><b>规则</b><small>例外口径待定</small></div><div><b>系统</b><small>状态同步滞后</small></div><div><b>协作</b><small>跨组交接超时</small></div><strong>审批周期拉长</strong></div>
```

## BE 泳道图

横向是环节，纵向是团队。根节点用 `--swim-stages` 写环节数（2–6）；每条泳道放一个 b 团队名和若干任务，任务用 `--at` 指定所在列（从 1 起），没有任务的格子留空即可。

```html
<div class="ppt-swimlane" style="--swim-stages: 4"><div class="ppt-swimlane__head"><b>环节</b><span>提出</span><span>复核</span><span>审批</span><span>放款</span></div><div class="ppt-swimlane__lane"><b>业务团队</b><span class="ppt-swimlane__task" style="--at:1">提交申请<small>线上表单 + 材料清单</small></span><span class="ppt-swimlane__task" style="--at:2">补充材料</span><span class="ppt-swimlane__task" style="--at:4">确认放款</span></div><div class="ppt-swimlane__lane"><b>审批部门</b><span class="ppt-swimlane__task" style="--at:2">合规复核</span><span class="ppt-swimlane__task" style="--at:3">额度审批</span></div><div class="ppt-swimlane__lane"><b>科技团队</b><span class="ppt-swimlane__task" style="--at:3">系统校验</span><span class="ppt-swimlane__task" style="--at:4">放款记账</span></div></div>
```

## BQ 战略屋

屋顶写愿景，中间 `__pillars` 容器里放 2–4 根支柱，各写 1–4 条举措；底座写 1–3 项支撑体系。支柱等宽等高，举措直接用 span 列出。

```html
<div class="ppt-house"><div class="ppt-house__roof"><b>成为区域领先的综合金融服务商</b><small>愿景 · 2026</small></div><div class="ppt-house__pillars"><div class="ppt-house__pillar"><b>客户经营</b><span>分层经营与名单制</span><span>对公 + 零售联动</span></div><div class="ppt-house__pillar"><b>产品创新</b><span>场景化产品组合</span><span>线上化审批</span></div><div class="ppt-house__pillar"><b>渠道协同</b><span>网点 + 线上双入口</span><span>跨渠道一致体验</span></div></div><div class="ppt-house__base"><b>支撑体系</b><span>科技与数据</span><span>组织与机制</span></div></div>
```

## BR 冰山图

水面上写显性内容（2–4 项），水面下写隐性成因（2–6 项）。三个区必须按 `__above` → `__water` → `__below` 的顺序排列，每个区里的条目用 span。

```html
<div class="ppt-iceberg"><div class="ppt-iceberg__above"><b>水面之上 · 看得见</b><div class="ppt-iceberg__items"><span>流程制度</span><span>数据报表</span></div></div><div class="ppt-iceberg__water"><span>水面</span></div><div class="ppt-iceberg__below"><b>水面之下 · 看不见</b><div class="ppt-iceberg__items"><span>协作习惯</span><span>激励导向</span><span>心智模式</span><span>隐性规则</span></div></div></div>
```

## BT 商业模式画布

固定九格，格子位置由修饰类决定，九个修饰类缺一不可。每格写一个 b 标题和 1–4 条 span，不要增删格子。

```html
<div class="ppt-canvas"><div class="ppt-canvas__cell ppt-canvas__cell--partners"><b>重要伙伴</b><span>科技厂商</span><span>区域分行</span></div><div class="ppt-canvas__cell ppt-canvas__cell--activities"><b>关键业务</b><span>客户拓展</span><span>产品运营</span></div><div class="ppt-canvas__cell ppt-canvas__cell--resources"><b>核心资源</b><span>数据资产</span><span>网点网络</span></div><div class="ppt-canvas__cell ppt-canvas__cell--value"><b>价值主张</b><span>一站式融资</span><span>快速响应</span></div><div class="ppt-canvas__cell ppt-canvas__cell--relations"><b>客户关系</b><span>专属经理</span><span>线上自助</span></div><div class="ppt-canvas__cell ppt-canvas__cell--channels"><b>渠道通路</b><span>营业网点</span><span>手机银行</span></div><div class="ppt-canvas__cell ppt-canvas__cell--segments"><b>客户细分</b><span>大中型企业</span><span>小微与零售</span></div><div class="ppt-canvas__cell ppt-canvas__cell--cost"><b>成本结构</b><span>人力与科技投入</span></div><div class="ppt-canvas__cell ppt-canvas__cell--revenue"><b>收入来源</b><span>利息 + 中间业务</span></div></div>
```

## PY 层级金字塔

从愿景到执行逐层加宽，3–4 层，`--1` 至 `--n` 由窄到宽；每层 b 层级名 + span 说明。

```html
<div class="ppt-pyramid"><div class="ppt-pyramid__level ppt-pyramid__level--1"><b>愿景与目标</b><span>三年再造一个线上分行</span></div><div class="ppt-pyramid__level ppt-pyramid__level--2"><b>战略支柱</b><span>客户、渠道、数据、组织</span></div><div class="ppt-pyramid__level ppt-pyramid__level--3"><b>能力体系</b><span>平台、名单、风控、队伍</span></div><div class="ppt-pyramid__level ppt-pyramid__level--4"><b>执行基础</b><span>系统、数据、流程、考核</span></div><div class="ppt-pyramid__note">越往下越接近执行，越往上越聚焦方向</div></div>
```

## BU 组成条

目标拆成几块已有来源，缺口单独用虚线块标出；`--w` 写各块占比，缺口块加 `--gap`。

```html
<div class="ppt-buildbar"><div class="ppt-buildbar__head"><b>目标 1,200 万户</b><span>现有 860 万 + 缺口 340 万</span></div><div class="ppt-buildbar__row"><div class="ppt-buildbar__block" style="--w:43%"><b>存量经营</b><span>520 万</span></div><div class="ppt-buildbar__block" style="--w:18%"><b>今年新客</b><span>210 万</span></div><div class="ppt-buildbar__block" style="--w:11%"><b>场景转化</b><span>130 万</span></div><div class="ppt-buildbar__block ppt-buildbar__block--gap" style="--w:28%"><b>缺口</b><span>340 万</span></div></div><div class="ppt-buildbar__note">缺口主要来自县域客群，需在 Q3 前补渠道与名单</div></div>
```

## DC 决策树

一个判断分出 2–4 条路径，每条一个 `__cond` 条件和一个 `__outcome` 结果；连线由 CSS 绘制。

```html
<div class="ppt-decision-tree"><div class="ppt-decision-tree__root">客户是否已持有我行账户？</div><div class="ppt-decision-tree__branches"><div class="ppt-decision-tree__branch"><div class="ppt-decision-tree__cond">已持有</div><div class="ppt-decision-tree__outcome"><b>推荐升级</b><span>理财 + 信贷，名单优先</span></div></div><div class="ppt-decision-tree__branch"><div class="ppt-decision-tree__cond">未持有</div><div class="ppt-decision-tree__outcome"><b>先开户</b><span>手机银行一键开户，柜面兜底</span></div></div><div class="ppt-decision-tree__branch"><div class="ppt-decision-tree__cond">不确定</div><div class="ppt-decision-tree__outcome"><b>先识别</b><span>外部数据 + 行内画像补标签</span></div></div></div></div>
```

## ST 构成条

一条 100% 横条讲清占比，`--w` 合计 100%；图例条目数与色段一致，口径写在 `__note`。

```html
<div class="ppt-stackbar"><div class="ppt-stackbar__head"><b>对公收入构成</b><span>2026 年上半年</span></div><div class="ppt-stackbar__bar"><div class="ppt-stackbar__seg ppt-stackbar__seg--1" style="--w:44%">44%</div><div class="ppt-stackbar__seg ppt-stackbar__seg--2" style="--w:26%">26%</div><div class="ppt-stackbar__seg ppt-stackbar__seg--3" style="--w:18%">18%</div><div class="ppt-stackbar__seg ppt-stackbar__seg--4" style="--w:12%">12%</div></div><div class="ppt-stackbar__legend"><span>利息净收入 44%</span><span>中间业务 26%</span><span>投资收益 18%</span><span>其他 12%</span></div><div class="ppt-stackbar__note">口径：集团口径，未剔除内部交易</div></div>
```

## SL 量表

把定性判断放到 3–5 级轨道上，正好 1 个 `__zone--on`；`__marker` 用 `--x` 标当前位置。

```html
<div class="ppt-scale"><div class="ppt-scale__head"><b>数字化成熟度</b><span>2026 年评估</span></div><div class="ppt-scale__zones"><div class="ppt-scale__zone"><b>L1 起步</b><small>单点试点</small></div><div class="ppt-scale__zone"><b>L2 规范</b><small>流程统一</small></div><div class="ppt-scale__zone ppt-scale__zone--on"><b>L3 优化</b><small>数据驱动</small></div><div class="ppt-scale__zone"><b>L4 引领</b><small>生态输出</small></div></div><div class="ppt-scale__marker" style="--x:68%"><b>当前 L3</b></div><div class="ppt-scale__note">评估口径：渠道、数据、组织、风控四项加权</div></div>
```

## WT 瀑布分解

从期初到期末逐项拆增减，3–7 列；首尾 `--edge`，中间按方向用 `--up` / `--down`，`--top` / `--h` 用同一基线换算。

```html
<div class="ppt-waterfall"><div class="ppt-waterfall__plot"><div class="ppt-waterfall__col"><div class="ppt-waterfall__bar ppt-waterfall__bar--edge" style="--top:23%;--h:77%"><b>100</b><span>期初</span></div></div><div class="ppt-waterfall__col"><div class="ppt-waterfall__bar ppt-waterfall__bar--up" style="--top:8%;--h:15%"><b>+20</b><span>新客</span></div></div><div class="ppt-waterfall__col"><div class="ppt-waterfall__bar ppt-waterfall__bar--up" style="--top:0;--h:8%"><b>+10</b><span>提额</span></div></div><div class="ppt-waterfall__col"><div class="ppt-waterfall__bar ppt-waterfall__bar--down" style="--top:0;--h:12%"><b>-15</b><span>流失</span></div></div><div class="ppt-waterfall__col"><div class="ppt-waterfall__bar ppt-waterfall__bar--edge" style="--top:12%;--h:88%"><b>115</b><span>期末</span></div></div></div><div class="ppt-waterfall__note">单位：万户；2026 年上半年对公客户净增</div></div>
```

## QA 问答卡

1–4 组问答，每组 `__q` 写问题、`__a` 写一句回答；Q / A 标记放在 b 里。

```html
<div class="ppt-qa"><div class="ppt-qa__item"><div class="ppt-qa__q"><b>Q</b><span>客户数据会不会被用于营销？</span></div><div class="ppt-qa__a"><b>A</b><span>不会。数据按最小必要授权，营销需单独同意。</span></div></div><div class="ppt-qa__item"><div class="ppt-qa__q"><b>Q</b><span>老年客户怎么办？</span></div><div class="ppt-qa__a"><b>A</b><span>保留柜面与电话渠道，提供大字版和人工协助。</span></div></div><div class="ppt-qa__item"><div class="ppt-qa__q"><b>Q</b><span>系统切换会不会中断？</span></div><div class="ppt-qa__a"><b>A</b><span>灰度切换，保留回滚，窗口安排在夜间。</span></div></div></div>
```

## FN 漏斗

2–5 层逐层收窄，每层 b 环节名 + span 数值 + em 占比；层间可加 `__step` 写转化率。

```html
<div class="ppt-funnel"><div class="ppt-funnel__layer ppt-funnel__layer--1" style="--w:100%"><b>触达客户</b><span>120,000 人</span><em>100%</em></div><div class="ppt-funnel__step">62% 进入访问</div><div class="ppt-funnel__layer ppt-funnel__layer--2" style="--w:82%"><b>访问产品</b><span>74,400 人</span><em>62%</em></div><div class="ppt-funnel__step">30% 留下资料</div><div class="ppt-funnel__layer ppt-funnel__layer--3" style="--w:64%"><b>留下资料</b><span>22,300 人</span><em>18.6%</em></div><div class="ppt-funnel__step">21.5% 完成成交</div><div class="ppt-funnel__layer ppt-funnel__layer--4" style="--w:46%"><b>完成成交</b><span>4,800 人</span><em>4.0%</em></div><div class="ppt-funnel__note">条形右侧为占总量比例，层间标注为逐层转化</div></div>
```

## GC 黄金圈

Why → How → What 三层同心，3 个环与 3 个标签一一对应；适合先讲为什么、再讲怎么做。

```html
<div class="ppt-golden-circle"><div class="ppt-golden-circle__canvas"><div class="ppt-golden-circle__ring ppt-golden-circle__ring--what"></div><div class="ppt-golden-circle__ring ppt-golden-circle__ring--how"></div><div class="ppt-golden-circle__ring ppt-golden-circle__ring--why"></div><div class="ppt-golden-circle__label ppt-golden-circle__label--what"><b>WHAT</b><span>产品、功能与参数</span></div><div class="ppt-golden-circle__label ppt-golden-circle__label--how"><b>HOW</b><span>方法、路径与差异</span></div><div class="ppt-golden-circle__label ppt-golden-circle__label--why"><b>WHY</b><span>为什么值得相信</span></div></div><div class="ppt-golden-circle__note">先讲 Why，再讲 How，最后落到 What</div></div>
```

## GT 甘特排期

按月份排任务，`__bar` 用 `--l` / `--w` 标起止，`__now` 用同一个 `--l` 标当前时点；支撑任务加 `--soft`。

```html
<div class="ppt-gantt"><div class="ppt-gantt__head"><b>手机银行贷款项目排期</b><span>2026 年 10 月 — 2027 年 3 月</span></div><div class="ppt-gantt__scale"><span class="ppt-gantt__spacer">工作流</span><span>10月</span><span>11月</span><span>12月</span><span>1月</span><span>2月</span><span>3月</span></div><div class="ppt-gantt__rows"><div class="ppt-gantt__row"><div class="ppt-gantt__label"><b>方案设计</b><span>产品部</span></div><div class="ppt-gantt__track"><div class="ppt-gantt__bar" style="--l:4%;--w:28%">10/08–11/05</div><div class="ppt-gantt__now" style="--l:33%"></div></div></div><div class="ppt-gantt__row"><div class="ppt-gantt__label"><b>名单与模型</b><span>科技部</span></div><div class="ppt-gantt__track"><div class="ppt-gantt__bar ppt-gantt__bar--soft" style="--l:22%;--w:30%">11/01–12/31</div><div class="ppt-gantt__now" style="--l:33%"></div></div></div><div class="ppt-gantt__row"><div class="ppt-gantt__label"><b>客户触达</b><span>零售部</span></div><div class="ppt-gantt__track"><div class="ppt-gantt__bar" style="--l:44%;--w:30%">12/15–02/20</div><div class="ppt-gantt__now" style="--l:33%"></div></div></div></div><div class="ppt-gantt__legend"><span><i></i>关键路径</span><span><i class="ppt-gantt__legend-dash"></i>当前时点</span></div></div>
```

## VC 价值链

4–6 个环节连成箭头链，最后一个加 `--end`，关键环节可加 `--key`；上方 `__support` 写 2–4 条支撑活动。

```html
<div class="ppt-valuechain"><div class="ppt-valuechain__head"><b>零售信贷价值链</b><span>主活动逐环增值，支撑活动贯穿全程</span></div><div class="ppt-valuechain__support"><span>科技与数据</span><span>风险与合规</span><span>组织与人才</span></div><div class="ppt-valuechain__chain"><div class="ppt-valuechain__link"><small>01</small><b>获客</b><span>名单与渠道</span></div><div class="ppt-valuechain__link ppt-valuechain__link--key"><small>02</small><b>授信</b><span>评分与定额</span></div><div class="ppt-valuechain__link"><small>03</small><b>用信</b><span>支用与放款</span></div><div class="ppt-valuechain__link"><small>04</small><b>留存</b><span>权益与频控</span></div><div class="ppt-valuechain__link ppt-valuechain__link--end"><small>05</small><b>增值</b><span>交叉销售</span></div></div></div>
```

## QD 象限定位图

两条轴把对象分成四个象限，标出优先象限。

```html
<div class="ppt-quadrant"> <div class="ppt-quadrant__body"> <div class="ppt-quadrant__y"><span>高</span><b>客户影响</b><span>低</span></div> <div class="ppt-quadrant__grid"> <div class="ppt-quadrant__row"> <div class="ppt-quadrant__cell ppt-quadrant__cell--hi"><b>优先推进</b><div class="ppt-quadrant__items"><span class="ppt-quadrant__item">分批改造</span><span class="ppt-quadrant__item">线上替代</span></div></div> <div class="ppt-quadrant__cell"><b>重点投入</b><div class="ppt-quadrant__items"><span class="ppt-quadrant__item">集中改造</span></div></div> </div> <div class="ppt-quadrant__row"> <div class="ppt-quadrant__cell"><b>暂缓</b><div class="ppt-quadrant__items"><span class="ppt-quadrant__item">维持现状</span></div></div> <div class="ppt-quadrant__cell"><b>谨慎评估</b><div class="ppt-quadrant__items"><span class="ppt-quadrant__item">全面升级</span></div></div> </div> </div> </div> <div class="ppt-quadrant__x"><span>低</span><b>投入强度</b><span>高</span></div> </div>
```

## DL 双循环

两条循环各自运转，靠两次交接咬合。

```html
<div class="ppt-dual-loop"> <div class="ppt-dual-loop__body"> <div class="ppt-dual-loop__loop"> <div class="ppt-dual-loop__title"><b>业务循环</b><span>从需求到复盘</span></div> <div class="ppt-dual-loop__nodes"> <div class="ppt-dual-loop__node"><b>提出需求</b><span>场景与口径</span></div> <div class="ppt-dual-loop__node"><b>验收上线</b><span>确认效果</span></div> <div class="ppt-dual-loop__node"><b>运营复盘</b><span>看转化与反馈</span></div> </div> <div class="ppt-dual-loop__return"><span>复盘结论进入下一轮需求</span></div> </div> <div class="ppt-dual-loop__link"> <div class="ppt-dual-loop__handoff"><b>需求输入</b><span>场景 · 口径 · 优先级</span></div> <div class="ppt-dual-loop__handoff"><b>能力输出</b><span>系统 · 数据 · 工具</span></div> </div> <div class="ppt-dual-loop__loop ppt-dual-loop__loop--tech"> <div class="ppt-dual-loop__title"><b>科技循环</b><span>从评审到优化</span></div> <div class="ppt-dual-loop__nodes"> <div class="ppt-dual-loop__node"><b>需求评审</b><span>排期与方案</span></div> <div class="ppt-dual-loop__node"><b>开发上线</b><span>交付可用能力</span></div> <div class="ppt-dual-loop__node"><b>运行优化</b><span>监控与迭代</span></div> </div> <div class="ppt-dual-loop__return"><span>运行数据反哺需求评审</span></div> </div> </div> </div>
```

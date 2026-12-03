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

<!-- 流程与决策组件（C82–C181，100 个）：与上面的正式组件同级，先按「适用 / 不适用」选型，再照抄骨架替换文字。 -->

## OC 责任链

每一步由谁负责、做什么动作、按什么标准完成。适用：流程职责不清、交接扯皮时；不适用：只讲顺序不讲责任（用流程图）、或一人包办全流程。

```html
<div class="ppt-owner-chain"><div class="ppt-owner-chain__head"><b>责任链</b><span>每步只认一个责任人，完成标准写在卡底</span></div><div class="ppt-owner-chain__row"><div class="ppt-owner-chain__step"><span class="ppt-owner-chain__role">客户经理</span><b>受理</b><span class="ppt-owner-chain__act">核对资料并录入</span><span class="ppt-owner-chain__pin">标准：2 小时内</span></div><div class="ppt-owner-chain__step"><span class="ppt-owner-chain__role">风险岗</span><b>审批</b><span class="ppt-owner-chain__act">出具合规意见</span><span class="ppt-owner-chain__pin">标准：1 个工作日</span></div><div class="ppt-owner-chain__step"><span class="ppt-owner-chain__role">运营岗</span><b>放款</b><span class="ppt-owner-chain__act">执行放款并登记</span><span class="ppt-owner-chain__pin">标准：当日</span></div><div class="ppt-owner-chain__step"><span class="ppt-owner-chain__role">客户经理</span><b>回访</b><span class="ppt-owner-chain__act">确认到账并归档</span><span class="ppt-owner-chain__pin">标准：3 日内</span></div></div><div class="ppt-owner-chain__foot"><b>交接规则</b><span>上一步完成并留痕后，下一步才能开始；超时由系统自动提醒。</span></div></div>
```

## TT 节拍条

每一步花多长时间、哪一步最慢。适用：流程提速、找出瓶颈环节时；不适用：需要精确排期（用甘特）、或各步耗时差异很小。变体：条长按耗时占比。

```html
<div class="ppt-takt-time"><div class="ppt-takt-time__head"><b>节拍</b><span>每步耗时按占比画条，最长的就是瓶颈</span></div><div class="ppt-takt-time__row"><div class="ppt-takt-time__step"><b>受理</b><span class="ppt-takt-time__time">0.5 天</span><div class="ppt-takt-time__bar"><i style="--w:13%"></i></div><span class="ppt-takt-time__act">资料齐全即可</span></div><div class="ppt-takt-time__step"><b>审批</b><span class="ppt-takt-time__time">2 天</span><div class="ppt-takt-time__bar"><i style="--w:50%"></i></div><span class="ppt-takt-time__act">含合规复核</span></div><div class="ppt-takt-time__step"><b>放款</b><span class="ppt-takt-time__time">0.5 天</span><div class="ppt-takt-time__bar"><i style="--w:13%"></i></div><span class="ppt-takt-time__act">系统自动执行</span></div><div class="ppt-takt-time__step"><b>回访</b><span class="ppt-takt-time__time">1 天</span><div class="ppt-takt-time__bar"><i style="--w:25%"></i></div><span class="ppt-takt-time__act">确认到账</span></div></div><div class="ppt-takt-time__foot"><b>合计 4 天</b><span>审批 2 天占一半；压到 1 天，全流程可缩短四分之一。</span></div></div>
```

## SY 系统落点

每一步落在哪个系统、跨系统断点在哪。适用：梳理系统边界、找重复录入时；不适用：系统与流程一一对应、没有断点时。

```html
<div class="ppt-system-touchpoints"><div class="ppt-system-touchpoints__head"><b>系统落点</b><span>每步只落在一个系统，跨系统切换就是断点</span></div><div class="ppt-system-touchpoints__row"><div class="ppt-system-touchpoints__step"><b>受理</b><span class="ppt-system-touchpoints__act">录入申请信息</span><span class="ppt-system-touchpoints__sys">CRM</span></div><div class="ppt-system-touchpoints__step"><b>审批</b><span class="ppt-system-touchpoints__act">调取征信与额度</span><span class="ppt-system-touchpoints__sys">信贷系统</span></div><div class="ppt-system-touchpoints__step"><b>放款</b><span class="ppt-system-touchpoints__act">生成借据并放款</span><span class="ppt-system-touchpoints__sys">核心系统</span></div><div class="ppt-system-touchpoints__step"><b>回访</b><span class="ppt-system-touchpoints__act">推送进度并回访</span><span class="ppt-system-touchpoints__sys">企业微信</span></div></div><div class="ppt-system-touchpoints__foot"><b>断点</b><span>跨系统重复录入 2 处，下一步合并到统一入口。</span></div></div>
```

## SC 进度链

流程走到哪一步、当前卡在哪。适用：汇报在途流程、定位卡点时；不适用：流程已全部完成（用结果页）、或步骤超过 6 个。变体：--done / --doing / --todo 三种状态。

```html
<div class="ppt-status-chain"><div class="ppt-status-chain__head"><b>进度</b><span>状态取自流程系统，卡点用红框标出</span></div><div class="ppt-status-chain__row"><div class="ppt-status-chain__step ppt-status-chain__step--done"><span class="ppt-status-chain__state">已完成</span><b>受理</b><span class="ppt-status-chain__act">资料齐全</span></div><div class="ppt-status-chain__step ppt-status-chain__step--doing"><span class="ppt-status-chain__state">进行中</span><b>审批</b><span class="ppt-status-chain__act">已到风险岗</span></div><div class="ppt-status-chain__step ppt-status-chain__step--todo"><span class="ppt-status-chain__state">未开始</span><b>放款</b><span class="ppt-status-chain__act">待审批通过</span></div><div class="ppt-status-chain__step ppt-status-chain__step--todo"><span class="ppt-status-chain__state">未开始</span><b>回访</b><span class="ppt-status-chain__act">放款后 3 日</span></div></div><div class="ppt-status-chain__foot"><b>当前卡点</b><span>审批已停留 1 天，超过 1 个工作日的时限。</span></div></div>
```

## IO 投入产出链

每一步的产出是什么、靠什么交接物串到下一步。适用：交接物不全、上下游对不上口径时；不适用：没有明确交付物（用责任链）、或交接物超过 3 种。

```html
<div class="ppt-io-chain"><div class="ppt-io-chain__head"><b>投入产出</b><span>每一步的产出就是下一步的输入</span></div><div class="ppt-io-chain__row"><div class="ppt-io-chain__step"><b>受理</b><span class="ppt-io-chain__act">核对资料</span></div><div class="ppt-io-chain__out"><b>申请单</b><span>交接物</span></div><div class="ppt-io-chain__step"><b>审批</b><span class="ppt-io-chain__act">合规判断</span></div><div class="ppt-io-chain__out"><b>审批意见</b><span>交接物</span></div><div class="ppt-io-chain__step"><b>放款</b><span class="ppt-io-chain__act">执行放款</span></div></div><div class="ppt-io-chain__foot"><b>最终产出</b><span>借据与回单，归档后进入回访。</span></div></div>
```

## TG 触发链

什么条件启动流程、流程走完落到什么状态。适用：流程启动条件模糊、结束状态没有定义时；不适用：流程已稳定运行、不需要解释起止（用流程图）。变体：触发条件可写 1–3 条。

```html
<div class="ppt-trigger-chain"><div class="ppt-trigger-chain__head"><b>触发条件</b><span>客户提交申请 · 资料齐全 · 额度有效</span></div><div class="ppt-trigger-chain__row"><div class="ppt-trigger-chain__step"><b>受理</b><span class="ppt-trigger-chain__act">录入并核对</span></div><div class="ppt-trigger-chain__step"><b>审批</b><span class="ppt-trigger-chain__act">合规与额度判断</span></div><div class="ppt-trigger-chain__step"><b>放款</b><span class="ppt-trigger-chain__act">执行并登记</span></div><div class="ppt-trigger-chain__step"><b>回访</b><span class="ppt-trigger-chain__act">确认到账</span></div></div><div class="ppt-trigger-chain__foot"><b>结束状态</b><span>贷款发放完成，档案归档，回访记录入库。</span></div></div>
```

## QC 质检链

在流程的哪几个交接点设质检、查什么。适用：质量问题总在下游被发现、需要前置拦截时；不适用：每一步都要质检（用检查清单）、或没有质检要求。

```html
<div class="ppt-qc-chain"><div class="ppt-qc-chain__head"><b>质检点</b><span>质检放在交接处，问题不带到下一步</span></div><div class="ppt-qc-chain__row"><div class="ppt-qc-chain__step"><b>受理</b><span class="ppt-qc-chain__act">录入申请</span></div><div class="ppt-qc-chain__qc"><b>质检 1</b><span>资料完整</span></div><div class="ppt-qc-chain__step"><b>审批</b><span class="ppt-qc-chain__act">合规判断</span></div><div class="ppt-qc-chain__qc"><b>质检 2</b><span>额度复核</span></div><div class="ppt-qc-chain__step"><b>放款</b><span class="ppt-qc-chain__act">执行放款</span></div></div><div class="ppt-qc-chain__foot"><b>不通过时</b><span>退回上一步重新处理，并记录退回原因。</span></div></div>
```

## EV 留痕链

每一步留下什么记录、能不能追溯到人和时间。适用：合规检查、审计准备、内控整改时；不适用：流程没有留痕要求、或留痕集中在最后一步。

```html
<div class="ppt-evidence-chain"><div class="ppt-evidence-chain__head"><b>4 处留痕</b><span>每一步的记录都能追溯到人和时间</span></div><div class="ppt-evidence-chain__row"><div class="ppt-evidence-chain__step"><b>受理</b><span class="ppt-evidence-chain__act">录入申请</span><span class="ppt-evidence-chain__doc">留痕：受理单</span></div><div class="ppt-evidence-chain__step"><b>审批</b><span class="ppt-evidence-chain__act">合规判断</span><span class="ppt-evidence-chain__doc">留痕：审批意见</span></div><div class="ppt-evidence-chain__step"><b>放款</b><span class="ppt-evidence-chain__act">执行放款</span><span class="ppt-evidence-chain__doc">留痕：放款凭证</span></div><div class="ppt-evidence-chain__step"><b>回访</b><span class="ppt-evidence-chain__act">确认到账</span><span class="ppt-evidence-chain__doc">留痕：回访记录</span></div></div><div class="ppt-evidence-chain__foot"><b>检查时</b><span>按步骤顺序调取留痕，不需要临时补材料。</span></div></div>
```

## AU 自动化覆盖

哪些步骤已经自动化、哪些还靠人工。适用：评估自动化空间、安排系统建设时；不适用：全流程都是人工（用责任链）、或自动化率不重要。变体：--auto 标自动化步骤。

```html
<div class="ppt-automation-coverage"><div class="ppt-automation-coverage__head"><b>自动化覆盖</b><span>红框为自动步骤，其余靠人工</span></div><div class="ppt-automation-coverage__row"><div class="ppt-automation-coverage__step ppt-automation-coverage__step--auto"><span class="ppt-automation-coverage__mode">自动</span><b>受理</b><span class="ppt-automation-coverage__act">系统录入并校验</span></div><div class="ppt-automation-coverage__step"><span class="ppt-automation-coverage__mode">人工</span><b>审批</b><span class="ppt-automation-coverage__act">风险岗判断</span></div><div class="ppt-automation-coverage__step ppt-automation-coverage__step--auto"><span class="ppt-automation-coverage__mode">自动</span><b>放款</b><span class="ppt-automation-coverage__act">系统执行并登记</span></div><div class="ppt-automation-coverage__step"><span class="ppt-automation-coverage__mode">人工</span><b>回访</b><span class="ppt-automation-coverage__act">客户经理回访</span></div></div><div class="ppt-automation-coverage__foot"><b>覆盖 2/4</b><span>人工环节集中在判断与回访，标准化后可继续下沉。</span></div></div>
```

## TJ 触点旅程

客户在每个触点做什么、我们怎么响应。适用：客户体验断点、渠道协同梳理时；不适用：只讲内部流程（用流程图）、或触点超过 6 个。

```html
<div class="ppt-touchpoint-journey"><div class="ppt-touchpoint-journey__head"><b>客户旅程</b><span>每个触点上排是客户动作，下排是我们的响应</span></div><div class="ppt-touchpoint-journey__row"><div class="ppt-touchpoint-journey__stage"><span class="ppt-touchpoint-journey__chan">线上</span><div class="ppt-touchpoint-journey__cust"><small>客户</small><b>提交申请</b></div><div class="ppt-touchpoint-journey__ours"><small>我们</small><b>系统校验并反馈</b></div></div><div class="ppt-touchpoint-journey__stage"><span class="ppt-touchpoint-journey__chan">网点</span><div class="ppt-touchpoint-journey__cust"><small>客户</small><b>补充资料</b></div><div class="ppt-touchpoint-journey__ours"><small>我们</small><b>客户经理协助</b></div></div><div class="ppt-touchpoint-journey__stage"><span class="ppt-touchpoint-journey__chan">手机银行</span><div class="ppt-touchpoint-journey__cust"><small>客户</small><b>查看进度</b></div><div class="ppt-touchpoint-journey__ours"><small>我们</small><b>推送节点提醒</b></div></div><div class="ppt-touchpoint-journey__stage"><span class="ppt-touchpoint-journey__chan">电话</span><div class="ppt-touchpoint-journey__cust"><small>客户</small><b>确认到账</b></div><div class="ppt-touchpoint-journey__ours"><small>我们</small><b>回访并归档</b></div></div></div><div class="ppt-touchpoint-journey__foot"><b>断点</b><span>网点补充资料耗时最长，可改为线上预审。</span></div></div>
```

## AH 审批链

一个事项要过几级审批、每级谁批、时限多长。适用：审批层级不清、授权边界模糊时；不适用：只有一级审批（用流程图）、或审批人不固定。变体：--wait 标待审节点。

```html
<div class="ppt-approval-chain"><div class="ppt-approval-chain__head"><b>审批链</b><span>金额越大，需要过的层级越多</span></div><div class="ppt-approval-chain__list"><div class="ppt-approval-chain__item"><span class="ppt-approval-chain__no">1</span><b>受理岗</b><span class="ppt-approval-chain__who">客户经理</span><span class="ppt-approval-chain__limit">2 小时内</span><span class="ppt-approval-chain__state">已通过</span></div><div class="ppt-approval-chain__item"><span class="ppt-approval-chain__no">2</span><b>风险岗</b><span class="ppt-approval-chain__who">风险经理</span><span class="ppt-approval-chain__limit">1 个工作日</span><span class="ppt-approval-chain__state ppt-approval-chain__state--wait">待审</span></div><div class="ppt-approval-chain__item"><span class="ppt-approval-chain__no">3</span><b>分管领导</b><span class="ppt-approval-chain__who">分管行长</span><span class="ppt-approval-chain__limit">2 个工作日</span><span class="ppt-approval-chain__state">未开始</span></div></div><div class="ppt-approval-chain__foot"><b>超时规则</b><span>任一节点超时，自动升级到上一级并提醒审批人。</span></div></div>
```

## EL 升级阶梯

问题多久没解决就升级、升到谁、时限怎么变。适用：问题处理没有升级机制、层层上报时；不适用：只有一级处理（用责任链）、或升级靠临时决定。变体：层级越高缩进越深。

```html
<div class="ppt-escalation-ladder"><div class="ppt-escalation-ladder__head"><b>升级阶梯</b><span>问题越久没解决，处理的层级越高</span></div><div class="ppt-escalation-ladder__list"><div class="ppt-escalation-ladder__item"><span class="ppt-escalation-ladder__lv">L1</span><b>班组自处理</b><span class="ppt-escalation-ladder__trig">触发：15 分钟内未响应</span><span class="ppt-escalation-ladder__who">值班经理</span><span class="ppt-escalation-ladder__limit">30 分钟</span></div><div class="ppt-escalation-ladder__item ppt-escalation-ladder__item--l2"><span class="ppt-escalation-ladder__lv">L2</span><b>部门协调</b><span class="ppt-escalation-ladder__trig">触发：30 分钟未解决</span><span class="ppt-escalation-ladder__who">部门负责人</span><span class="ppt-escalation-ladder__limit">2 小时</span></div><div class="ppt-escalation-ladder__item ppt-escalation-ladder__item--l3"><span class="ppt-escalation-ladder__lv">L3</span><b>专项处置</b><span class="ppt-escalation-ladder__trig">触发：2 小时未解决</span><span class="ppt-escalation-ladder__who">分管领导</span><span class="ppt-escalation-ladder__limit">当日</span></div></div><div class="ppt-escalation-ladder__foot"><b>升级后</b><span>原处理人继续跟进，直到问题关闭；升级记录留痕。</span></div></div>
```

## DG 决策日志

什么时候做了什么决定、依据是什么、谁拍的板。适用：决策过程需要留痕、后续要复盘时；不适用：决定还在讨论中（用方案对比）、或没有明确依据。

```html
<div class="ppt-decision-log"><div class="ppt-decision-log__head"><b>决策日志</b><span>每条写清依据和决策人，便于事后追溯</span></div><div class="ppt-decision-log__list"><div class="ppt-decision-log__item"><span class="ppt-decision-log__date">3 月 12 日</span><b>先做线上预审</b><span class="ppt-decision-log__basis">依据：试点数据</span><span class="ppt-decision-log__who">决策人：分管领导</span></div><div class="ppt-decision-log__item"><span class="ppt-decision-log__date">4 月 2 日</span><b>暂缓网点改造</b><span class="ppt-decision-log__basis">依据：预算评估</span><span class="ppt-decision-log__who">决策人：财务部</span></div><div class="ppt-decision-log__item"><span class="ppt-decision-log__date">5 月 20 日</span><b>扩大试点范围</b><span class="ppt-decision-log__basis">依据：复盘结论</span><span class="ppt-decision-log__who">决策人：分管领导</span></div></div><div class="ppt-decision-log__foot"><b>复盘</b><span>季度末回看每条决定是否仍然成立，失效的及时推翻。</span></div></div>
```

## AI 行动项

接下来要做什么、谁负责、什么时候完成。适用：会议或复盘后要落实具体动作时；不适用：动作还不明确（用议题清单）、或没有截止日。变体：--done 已完成；--late 逾期。

```html
<div class="ppt-action-items"><div class="ppt-action-items__head"><b>行动项</b><span>每条只有一个负责人和一个截止日</span></div><div class="ppt-action-items__list"><div class="ppt-action-items__item ppt-action-items__item--done"><span class="ppt-action-items__box">✓</span><b>上线预审功能</b><span class="ppt-action-items__who">产品组</span><span class="ppt-action-items__due">6 月 30 日</span><span class="ppt-action-items__state">已完成</span></div><div class="ppt-action-items__item ppt-action-items__item--late"><span class="ppt-action-items__box"></span><b>整理审批规则</b><span class="ppt-action-items__who">风险岗</span><span class="ppt-action-items__due">6 月 15 日</span><span class="ppt-action-items__state ppt-action-items__state--wait">逾期</span></div><div class="ppt-action-items__item"><span class="ppt-action-items__box"></span><b>培训网点人员</b><span class="ppt-action-items__who">运营岗</span><span class="ppt-action-items__due">7 月 10 日</span><span class="ppt-action-items__state">未开始</span></div></div><div class="ppt-action-items__foot"><b>跟踪</b><span>每周例会更新状态，逾期项单独说明原因和新的时间。</span></div></div>
```

## IL 问题清单

当前有哪些问题、多严重、谁在处理。适用：问题管理、例会通报、专项整改前盘点时；不适用：问题还在排查（用鱼骨图）、或没有负责人。变体：--high 高优先级；--mid 中优先级。

```html
<div class="ppt-issue-list"><div class="ppt-issue-list__head"><b>问题清单</b><span>按严重程度排序，高优先级先处理</span></div><div class="ppt-issue-list__list"><div class="ppt-issue-list__item ppt-issue-list__item--high"><span class="ppt-issue-list__sev">高</span><b>审批超时</b><span class="ppt-issue-list__desc">大额业务集中在月末</span><span class="ppt-issue-list__who">风险岗</span><span class="ppt-issue-list__state ppt-issue-list__state--wait">处理中</span></div><div class="ppt-issue-list__item ppt-issue-list__item--high"><span class="ppt-issue-list__sev">高</span><b>重复录入</b><span class="ppt-issue-list__desc">两套系统各录一次</span><span class="ppt-issue-list__who">产品组</span><span class="ppt-issue-list__state ppt-issue-list__state--wait">处理中</span></div><div class="ppt-issue-list__item ppt-issue-list__item--mid"><span class="ppt-issue-list__sev">中</span><b>回访不及时</b><span class="ppt-issue-list__desc">放款后 3 日未回访</span><span class="ppt-issue-list__who">运营岗</span><span class="ppt-issue-list__state">已解决</span></div></div><div class="ppt-issue-list__foot"><b>处理原则</b><span>高优先级问题 3 个工作日内给出方案，逾期进升级阶梯。</span></div></div>
```

## CR 变更请求

要改什么、影响多大、谁来批。适用：变更管理、发布评审、影响评估时；不适用：变更是常规小改动、或影响范围还不清楚。变体：--high / --mid / --low 三级影响。

```html
<div class="ppt-change-request"><div class="ppt-change-request__head"><b>变更请求</b><span>每条写清影响级别、范围和审批人</span></div><div class="ppt-change-request__list"><div class="ppt-change-request__item"><b>调整审批权限</b><span class="ppt-change-request__impact ppt-change-request__impact--high">影响：高</span><span class="ppt-change-request__scope">涉及 3 个系统</span><span class="ppt-change-request__who">审批人：科技部</span><span class="ppt-change-request__state ppt-change-request__state--wait">待审批</span></div><div class="ppt-change-request__item"><b>优化回访话术</b><span class="ppt-change-request__impact ppt-change-request__impact--low">影响：低</span><span class="ppt-change-request__scope">涉及 1 个流程</span><span class="ppt-change-request__who">审批人：运营部</span><span class="ppt-change-request__state">已批准</span></div><div class="ppt-change-request__item"><b>新增预审环节</b><span class="ppt-change-request__impact ppt-change-request__impact--mid">影响：中</span><span class="ppt-change-request__scope">涉及 2 个系统</span><span class="ppt-change-request__who">审批人：科技部</span><span class="ppt-change-request__state ppt-change-request__state--wait">待审批</span></div></div><div class="ppt-change-request__foot"><b>变更原则</b><span>影响高的变更必须同时给出回滚方案，才能进入审批。</span></div></div>
```

## RL 整改台账

查出了什么问题、怎么改、谁改、什么时候完成。适用：内控整改、审计反馈、监管要求的落实跟踪；不适用：问题原因还没查清（用鱼骨图）、或整改动作不可执行。变体：--wait 标整改中。

```html
<div class="ppt-remediation-ledger"><div class="ppt-remediation-ledger__head"><b>整改台账</b><span>每条写清整改动作、责任人和完成时间</span></div><div class="ppt-remediation-ledger__list"><div class="ppt-remediation-ledger__item"><div class="ppt-remediation-ledger__line"><b>审批未留痕</b><span class="ppt-remediation-ledger__who">运营岗</span><span class="ppt-remediation-ledger__due">6 月 30 日</span><span class="ppt-remediation-ledger__state">已整改</span></div><span class="ppt-remediation-ledger__act">整改：补录并上线自动留痕</span></div><div class="ppt-remediation-ledger__item"><div class="ppt-remediation-ledger__line"><b>回访记录不全</b><span class="ppt-remediation-ledger__who">客户经理</span><span class="ppt-remediation-ledger__due">7 月 15 日</span><span class="ppt-remediation-ledger__state ppt-remediation-ledger__state--wait">整改中</span></div><span class="ppt-remediation-ledger__act">整改：统一回访模板并抽查</span></div><div class="ppt-remediation-ledger__item"><div class="ppt-remediation-ledger__line"><b>权限未及时回收</b><span class="ppt-remediation-ledger__who">科技部</span><span class="ppt-remediation-ledger__due">7 月 31 日</span><span class="ppt-remediation-ledger__state">未开始</span></div><span class="ppt-remediation-ledger__act">整改：建立季度权限复核</span></div></div><div class="ppt-remediation-ledger__foot"><b>验证</b><span>整改完成后由内控岗复核证据，复核通过才能关闭。</span></div></div>
```

## BL 需求池

有哪些需求、优先级多高、现在什么状态。适用：需求评审、排期沟通、产研对齐时；不适用：需求还在收集（用议题清单）、或优先级没有共识。变体：--p0 / --p1 / --p2 三档优先级。

```html
<div class="ppt-backlog"><div class="ppt-backlog__head"><b>需求池</b><span>按优先级排序，P0 先排期</span></div><div class="ppt-backlog__list"><div class="ppt-backlog__item"><span class="ppt-backlog__pri ppt-backlog__pri--p0">P0</span><b>统一受理入口</b><span class="ppt-backlog__desc">合并两套系统的录入</span><span class="ppt-backlog__who">产品组</span><span class="ppt-backlog__state ppt-backlog__state--wait">评审中</span></div><div class="ppt-backlog__item"><span class="ppt-backlog__pri ppt-backlog__pri--p1">P1</span><b>自动留痕</b><span class="ppt-backlog__desc">审批后自动生成记录</span><span class="ppt-backlog__who">科技部</span><span class="ppt-backlog__state">排期中</span></div><div class="ppt-backlog__item"><span class="ppt-backlog__pri ppt-backlog__pri--p2">P2</span><b>回访模板</b><span class="ppt-backlog__desc">统一话术与记录项</span><span class="ppt-backlog__who">运营岗</span><span class="ppt-backlog__state">待评审</span></div></div><div class="ppt-backlog__foot"><b>排期规则</b><span>每两周评审一次；P0 需求当周进入排期，P2 视资源安排。</span></div></div>
```

## TF 工单流转

每张工单在哪个队列、还剩多少时间、会不会超时。适用：运营监控、超时预警、队列负载分析时；不适用：工单已全部完成（用结果页）、或没有时限要求。变体：--wait 标处理中或超时。

```html
<div class="ppt-ticket-flow"><div class="ppt-ticket-flow__head"><b>工单流转</b><span>每张工单只在一个队列里排队，条长是剩余时间</span></div><div class="ppt-ticket-flow__list"><div class="ppt-ticket-flow__item"><span class="ppt-ticket-flow__no">A102</span><b>额度调整</b><span class="ppt-ticket-flow__queue">风险队列</span><div class="ppt-ticket-flow__sla"><span>剩余 2 小时</span><div class="ppt-ticket-flow__bar"><i style="--w:40%"></i></div></div><span class="ppt-ticket-flow__state ppt-ticket-flow__state--wait">处理中</span></div><div class="ppt-ticket-flow__item"><span class="ppt-ticket-flow__no">A103</span><b>资料补录</b><span class="ppt-ticket-flow__queue">运营队列</span><div class="ppt-ticket-flow__sla"><span>剩余 6 小时</span><div class="ppt-ticket-flow__bar"><i style="--w:75%"></i></div></div><span class="ppt-ticket-flow__state ppt-ticket-flow__state--wait">处理中</span></div><div class="ppt-ticket-flow__item"><span class="ppt-ticket-flow__no">A104</span><b>利率变更</b><span class="ppt-ticket-flow__queue">风险队列</span><div class="ppt-ticket-flow__sla"><span>已超时 1 小时</span><div class="ppt-ticket-flow__bar"><i style="--w:100%"></i></div></div><span class="ppt-ticket-flow__state ppt-ticket-flow__state--wait">超时</span></div></div><div class="ppt-ticket-flow__foot"><b>超时处理</b><span>剩余不足 1 小时自动提醒处理人，超时后进入升级阶梯。</span></div></div>
```

## RR 风险登记

有哪些风险、可能性和影响多大、现在有什么控制。适用：风险盘点、方案评审、季度风险报告；不适用：风险还没识别（用鱼骨图）、或没有控制措施。变体：--high 标可能性或影响为高。

```html
<div class="ppt-risk-register"><div class="ppt-risk-register__head"><b>风险登记</b><span>每条写清可能性、影响和现有控制</span></div><div class="ppt-risk-register__list"><div class="ppt-risk-register__item"><b>审批集中月末</b><span class="ppt-risk-register__lv ppt-risk-register__lv--high">可能性：高</span><span class="ppt-risk-register__lv">影响：中</span><span class="ppt-risk-register__ctrl">控制：错峰排期</span><span class="ppt-risk-register__who">风险岗</span></div><div class="ppt-risk-register__item"><b>系统切换失败</b><span class="ppt-risk-register__lv">可能性：低</span><span class="ppt-risk-register__lv ppt-risk-register__lv--high">影响：高</span><span class="ppt-risk-register__ctrl">控制：双轨运行</span><span class="ppt-risk-register__who">科技部</span></div><div class="ppt-risk-register__item"><b>人员流动</b><span class="ppt-risk-register__lv">可能性：中</span><span class="ppt-risk-register__lv">影响：中</span><span class="ppt-risk-register__ctrl">控制：AB 角</span><span class="ppt-risk-register__who">人力部</span></div></div><div class="ppt-risk-register__foot"><b>更新频率</b><span>每月复核一次；触发后立即更新，并重新评估控制是否有效。</span></div></div>
```

## RM RACI 矩阵

每项活动由谁执行、谁负责、谁咨询、谁知情。适用：职责分工不清、多方协作的事项；不适用：只有一个人做的事（用责任链）、或角色超过 6 个。变体：A 标负责，R 标执行。

```html
<div class="ppt-raci-matrix"><div class="ppt-raci-matrix__head"><b>RACI</b><span>R 执行 · A 负责 · C 咨询 · I 知情</span></div><div class="ppt-raci-matrix__grid"><div class="ppt-raci-matrix__row ppt-raci-matrix__row--head"><span class="ppt-raci-matrix__corner">活动 / 角色</span><span class="ppt-raci-matrix__col">客户经理</span><span class="ppt-raci-matrix__col">风险岗</span><span class="ppt-raci-matrix__col">运营岗</span><span class="ppt-raci-matrix__col">分管领导</span></div><div class="ppt-raci-matrix__row"><b class="ppt-raci-matrix__name">受理</b><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--r">R</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--c">C</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span></div><div class="ppt-raci-matrix__row"><b class="ppt-raci-matrix__name">审批</b><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--c">C</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--a">A</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--c">C</span></div><div class="ppt-raci-matrix__row"><b class="ppt-raci-matrix__name">放款</b><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--c">C</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--r">R</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--a">A</span></div><div class="ppt-raci-matrix__row"><b class="ppt-raci-matrix__name">回访</b><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--r">R</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--c">C</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span></div></div><div class="ppt-raci-matrix__foot"><b>原则</b><span>每行只有一个 A；A 可以不等于 R，但必须只有一位。</span></div></div>
```

## DM 授权矩阵

每类事项在各层级能批多少、超限归谁。适用：授权管理、审批权限梳理、超限审批解释；不适用：权限只有一档（用审批链）、或事项无法量化。变体：--top 标最高层级；--none 标无权限。

```html
<div class="ppt-delegation-matrix"><div class="ppt-delegation-matrix__head"><b>授权矩阵</b><span>每类事项写清各层级的权限上限</span></div><div class="ppt-delegation-matrix__grid"><div class="ppt-delegation-matrix__row ppt-delegation-matrix__row--head"><span class="ppt-delegation-matrix__corner">事项 / 层级</span><span class="ppt-delegation-matrix__col">经办</span><span class="ppt-delegation-matrix__col">部门负责人</span><span class="ppt-delegation-matrix__col">分管领导</span><span class="ppt-delegation-matrix__col">委员会</span></div><div class="ppt-delegation-matrix__row"><b class="ppt-delegation-matrix__name">额度审批</b><span class="ppt-delegation-matrix__cell ppt-delegation-matrix__cell--none">—</span><span class="ppt-delegation-matrix__cell">≤50 万</span><span class="ppt-delegation-matrix__cell">≤500 万</span><span class="ppt-delegation-matrix__cell ppt-delegation-matrix__cell--top">＞500 万</span></div><div class="ppt-delegation-matrix__row"><b class="ppt-delegation-matrix__name">利率定价</b><span class="ppt-delegation-matrix__cell ppt-delegation-matrix__cell--none">—</span><span class="ppt-delegation-matrix__cell">≤1%</span><span class="ppt-delegation-matrix__cell">≤2%</span><span class="ppt-delegation-matrix__cell ppt-delegation-matrix__cell--top">＞2%</span></div><div class="ppt-delegation-matrix__row"><b class="ppt-delegation-matrix__name">费用减免</b><span class="ppt-delegation-matrix__cell">≤500 元</span><span class="ppt-delegation-matrix__cell">≤5000 元</span><span class="ppt-delegation-matrix__cell">≤2 万元</span><span class="ppt-delegation-matrix__cell ppt-delegation-matrix__cell--top">＞2 万元</span></div><div class="ppt-delegation-matrix__row"><b class="ppt-delegation-matrix__name">展期</b><span class="ppt-delegation-matrix__cell ppt-delegation-matrix__cell--none">—</span><span class="ppt-delegation-matrix__cell">≤3 个月</span><span class="ppt-delegation-matrix__cell">≤6 个月</span><span class="ppt-delegation-matrix__cell ppt-delegation-matrix__cell--top">＞6 个月</span></div></div><div class="ppt-delegation-matrix__foot"><b>超限规则</b><span>超限事项必须上一级审批，不得拆分金额规避。</span></div></div>
```

## CM 沟通矩阵

每类对象用哪个渠道、多久沟通一次。适用：沟通计划、通知渠道梳理、避免多头通知；不适用：只有一类对象（用沟通计划）、或渠道不固定。变体：--rt 标实时渠道；--none 标不使用。

```html
<div class="ppt-comms-matrix"><div class="ppt-comms-matrix__head"><b>沟通矩阵</b><span>每类对象用哪个渠道、多久一次</span></div><div class="ppt-comms-matrix__grid"><div class="ppt-comms-matrix__row ppt-comms-matrix__row--head"><span class="ppt-comms-matrix__corner">对象 / 渠道</span><span class="ppt-comms-matrix__col">APP 推送</span><span class="ppt-comms-matrix__col">邮件</span><span class="ppt-comms-matrix__col">例会</span><span class="ppt-comms-matrix__col">报告</span></div><div class="ppt-comms-matrix__row"><b class="ppt-comms-matrix__name">客户</b><span class="ppt-comms-matrix__cell ppt-comms-matrix__cell--rt">实时</span><span class="ppt-comms-matrix__cell ppt-comms-matrix__cell--none">—</span><span class="ppt-comms-matrix__cell ppt-comms-matrix__cell--none">—</span><span class="ppt-comms-matrix__cell">季度</span></div><div class="ppt-comms-matrix__row"><b class="ppt-comms-matrix__name">一线员工</b><span class="ppt-comms-matrix__cell ppt-comms-matrix__cell--rt">实时</span><span class="ppt-comms-matrix__cell">每周</span><span class="ppt-comms-matrix__cell">每周</span><span class="ppt-comms-matrix__cell ppt-comms-matrix__cell--none">—</span></div><div class="ppt-comms-matrix__row"><b class="ppt-comms-matrix__name">管理层</b><span class="ppt-comms-matrix__cell ppt-comms-matrix__cell--none">—</span><span class="ppt-comms-matrix__cell">每月</span><span class="ppt-comms-matrix__cell">每月</span><span class="ppt-comms-matrix__cell">每月</span></div><div class="ppt-comms-matrix__row"><b class="ppt-comms-matrix__name">监管</b><span class="ppt-comms-matrix__cell ppt-comms-matrix__cell--none">—</span><span class="ppt-comms-matrix__cell">季度</span><span class="ppt-comms-matrix__cell ppt-comms-matrix__cell--none">—</span><span class="ppt-comms-matrix__cell">季度</span></div></div><div class="ppt-comms-matrix__foot"><b>原则</b><span>同一件事只在一个渠道发，避免多头通知和口径不一。</span></div></div>
```

## DR 决策权限矩阵

每类决定由谁拍板、谁会签、谁建议、谁知情。适用：决策授权梳理、跨部门事项定责；不适用：决定只有一类（用决策树）、或没有会签要求。变体：--dec 决策；--sign 会签。

```html
<div class="ppt-decision-rights"><div class="ppt-decision-rights__head"><b>决策权限</b><span>每类决定写清谁决策、谁会签、谁建议</span></div><div class="ppt-decision-rights__grid"><div class="ppt-decision-rights__row ppt-decision-rights__row--head"><span class="ppt-decision-rights__corner">决定 / 角色</span><span class="ppt-decision-rights__col">业务部门</span><span class="ppt-decision-rights__col">科技部</span><span class="ppt-decision-rights__col">财务部</span><span class="ppt-decision-rights__col">分管领导</span></div><div class="ppt-decision-rights__row"><b class="ppt-decision-rights__name">流程调整</b><span class="ppt-decision-rights__cell ppt-decision-rights__cell--dec">决策</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--adv">建议</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--info">知情</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--info">知情</span></div><div class="ppt-decision-rights__row"><b class="ppt-decision-rights__name">系统上线</b><span class="ppt-decision-rights__cell ppt-decision-rights__cell--adv">建议</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--dec">决策</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--info">知情</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--info">知情</span></div><div class="ppt-decision-rights__row"><b class="ppt-decision-rights__name">预算追加</b><span class="ppt-decision-rights__cell ppt-decision-rights__cell--adv">建议</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--info">知情</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--dec">决策</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--sign">会签</span></div><div class="ppt-decision-rights__row"><b class="ppt-decision-rights__name">人员调整</b><span class="ppt-decision-rights__cell ppt-decision-rights__cell--adv">建议</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--info">知情</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--info">知情</span><span class="ppt-decision-rights__cell ppt-decision-rights__cell--dec">决策</span></div></div><div class="ppt-decision-rights__foot"><b>原则</b><span>决策人只有一个；会签方必须在决策前给出明确意见。</span></div></div>
```

## RH 风险矩阵

每条风险落在哪个可能性 × 影响的格子里。适用：风险盘点、风险排序、处置优先级判断；不适用：风险只有一两条（用风险登记）、或无法判断等级。变体：--hot 右上角；--warm 次高；--mid 中等。

```html
<div class="ppt-risk-heat"><div class="ppt-risk-heat__head"><b>风险矩阵</b><span>横轴是可能性，纵轴是影响，右上角最危险</span></div><div class="ppt-risk-heat__grid"><div class="ppt-risk-heat__row ppt-risk-heat__row--head"><span class="ppt-risk-heat__corner">影响 / 可能性</span><span class="ppt-risk-heat__col">可能性 低</span><span class="ppt-risk-heat__col">可能性 中</span><span class="ppt-risk-heat__col">可能性 高</span></div><div class="ppt-risk-heat__row"><b class="ppt-risk-heat__name">影响 高</b><span class="ppt-risk-heat__cell ppt-risk-heat__cell--cool">—</span><span class="ppt-risk-heat__cell ppt-risk-heat__cell--warm">系统切换</span><span class="ppt-risk-heat__cell ppt-risk-heat__cell--hot">审批集中</span></div><div class="ppt-risk-heat__row"><b class="ppt-risk-heat__name">影响 中</b><span class="ppt-risk-heat__cell ppt-risk-heat__cell--cool">—</span><span class="ppt-risk-heat__cell ppt-risk-heat__cell--mid">人员流动</span><span class="ppt-risk-heat__cell ppt-risk-heat__cell--warm">重复录入</span></div><div class="ppt-risk-heat__row"><b class="ppt-risk-heat__name">影响 低</b><span class="ppt-risk-heat__cell ppt-risk-heat__cell--cool">—</span><span class="ppt-risk-heat__cell ppt-risk-heat__cell--mid">回访延迟</span><span class="ppt-risk-heat__cell ppt-risk-heat__cell--cool">—</span></div></div><div class="ppt-risk-heat__foot"><b>处置</b><span>右上角的风险必须立即处置；左下角只需监控。</span></div></div>
```

## SM 方案评分矩阵

多个方案按同一组标准打分、加权后谁最高。适用：方案比选、评审会打分、投委会决策；不适用：只有两个方案（用双侧对比）、或标准无法打分。变体：--best 标每行最高分；--win 标总分最高。

```html
<div class="ppt-score-matrix"><div class="ppt-score-matrix__head"><b>评分口径</b><span>1 分最差、5 分最好，按权重加权后比较</span></div><div class="ppt-score-matrix__grid"><div class="ppt-score-matrix__row ppt-score-matrix__row--head"><span class="ppt-score-matrix__corner">标准 / 方案</span><span class="ppt-score-matrix__col">A 集中改造</span><span class="ppt-score-matrix__col">B 分批推进</span><span class="ppt-score-matrix__col">C 只做线上</span></div><div class="ppt-score-matrix__row"><b class="ppt-score-matrix__name">投入 30%</b><span class="ppt-score-matrix__cell">2</span><span class="ppt-score-matrix__cell">3</span><span class="ppt-score-matrix__cell ppt-score-matrix__cell--best">5</span></div><div class="ppt-score-matrix__row"><b class="ppt-score-matrix__name">周期 20%</b><span class="ppt-score-matrix__cell">2</span><span class="ppt-score-matrix__cell">4</span><span class="ppt-score-matrix__cell ppt-score-matrix__cell--best">5</span></div><div class="ppt-score-matrix__row"><b class="ppt-score-matrix__name">业务影响 40%</b><span class="ppt-score-matrix__cell ppt-score-matrix__cell--best">5</span><span class="ppt-score-matrix__cell">4</span><span class="ppt-score-matrix__cell">2</span></div><div class="ppt-score-matrix__row"><b class="ppt-score-matrix__name">风险 10%</b><span class="ppt-score-matrix__cell">2</span><span class="ppt-score-matrix__cell ppt-score-matrix__cell--best">4</span><span class="ppt-score-matrix__cell">3</span></div><div class="ppt-score-matrix__row ppt-score-matrix__row--total"><b class="ppt-score-matrix__name">加权总分</b><span class="ppt-score-matrix__cell ppt-score-matrix__cell--total">3.2</span><span class="ppt-score-matrix__cell ppt-score-matrix__cell--win">3.7</span><span class="ppt-score-matrix__cell ppt-score-matrix__cell--total">3.6</span></div></div><div class="ppt-score-matrix__foot"><b>结论</b><span>B 分批推进得分最高，建议优先；C 只做线上覆盖不全。</span></div></div>
```

## PM 优先级矩阵

每项举措的覆盖、影响、投入各是什么水平，最终定几档优先级。适用：举措排序、资源有限时的取舍；不适用：举措只有一两项（用方案卡）、或维度无法判断。变体：--high / --mid / --low；--p0 / --p1 / --p2。

```html
<div class="ppt-priority-matrix"><div class="ppt-priority-matrix__head"><b>优先级矩阵</b><span>按覆盖、影响、投入三项定优先级</span></div><div class="ppt-priority-matrix__grid"><div class="ppt-priority-matrix__row ppt-priority-matrix__row--head"><span class="ppt-priority-matrix__corner">举措 / 维度</span><span class="ppt-priority-matrix__col">覆盖</span><span class="ppt-priority-matrix__col">影响</span><span class="ppt-priority-matrix__col">投入</span><span class="ppt-priority-matrix__col">优先级</span></div><div class="ppt-priority-matrix__row"><b class="ppt-priority-matrix__name">统一受理入口</b><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--mid">中</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--p0">P0</span></div><div class="ppt-priority-matrix__row"><b class="ppt-priority-matrix__name">自动留痕</b><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--mid">中</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--low">低</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--p0">P0</span></div><div class="ppt-priority-matrix__row"><b class="ppt-priority-matrix__name">回访模板</b><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--low">低</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--low">低</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--p1">P1</span></div><div class="ppt-priority-matrix__row"><b class="ppt-priority-matrix__name">网点改造</b><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--mid">中</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--mid">中</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--p2">P2</span></div></div><div class="ppt-priority-matrix__foot"><b>规则</b><span>两项为高且投入不高记 P0；投入为高至少降一档。</span></div></div>
```

## SK 技能矩阵

每个人在各项技能上有多熟练、哪里有缺口。适用：排班、任务分派、培训需求识别；不适用：只有一两个人（用角色职责卡）、或技能无法分级。变体：--on 标已掌握的圆点。

```html
<div class="ppt-skill-matrix"><div class="ppt-skill-matrix__head"><b>技能矩阵</b><span>圆点越多越熟练，三点为精通</span></div><div class="ppt-skill-matrix__grid"><div class="ppt-skill-matrix__row ppt-skill-matrix__row--head"><span class="ppt-skill-matrix__corner">人员 / 技能</span><span class="ppt-skill-matrix__col">流程设计</span><span class="ppt-skill-matrix__col">数据分析</span><span class="ppt-skill-matrix__col">系统集成</span><span class="ppt-skill-matrix__col">项目管理</span></div><div class="ppt-skill-matrix__row"><b class="ppt-skill-matrix__name">张伟</b><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i><i class="ppt-skill-matrix__dot"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i></span></div><div class="ppt-skill-matrix__row"><b class="ppt-skill-matrix__name">李娜</b><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i><i class="ppt-skill-matrix__dot"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i><i class="ppt-skill-matrix__dot"></i></span></div><div class="ppt-skill-matrix__row"><b class="ppt-skill-matrix__name">王强</b><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i><i class="ppt-skill-matrix__dot"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i><i class="ppt-skill-matrix__dot"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i></span></div><div class="ppt-skill-matrix__row"><b class="ppt-skill-matrix__name">陈静</b><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot"></i></span><span class="ppt-skill-matrix__cell"><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i><i class="ppt-skill-matrix__dot ppt-skill-matrix__dot--on"></i></span></div></div><div class="ppt-skill-matrix__foot"><b>用法</b><span>按列看缺口，按行看一个人的长板；缺口大的技能要排培训。</span></div></div>
```

## CI 变更影响矩阵

一次变更会波及哪些系统、在哪些维度上影响最大。适用：变更评估、发布评审、上线准备；不适用：只涉及一个系统（用变更请求）、或影响无法判断。变体：--high 标高影响。

```html
<div class="ppt-change-impact"><div class="ppt-change-impact__head"><b>变更影响</b><span>按系统和影响维度评估这次变更的波及面</span></div><div class="ppt-change-impact__grid"><div class="ppt-change-impact__row ppt-change-impact__row--head"><span class="ppt-change-impact__corner">系统 / 维度</span><span class="ppt-change-impact__col">流程</span><span class="ppt-change-impact__col">数据</span><span class="ppt-change-impact__col">权限</span><span class="ppt-change-impact__col">培训</span></div><div class="ppt-change-impact__row"><b class="ppt-change-impact__name">CRM</b><span class="ppt-change-impact__cell ppt-change-impact__cell--high">高</span><span class="ppt-change-impact__cell ppt-change-impact__cell--mid">中</span><span class="ppt-change-impact__cell ppt-change-impact__cell--low">低</span><span class="ppt-change-impact__cell ppt-change-impact__cell--mid">中</span></div><div class="ppt-change-impact__row"><b class="ppt-change-impact__name">信贷系统</b><span class="ppt-change-impact__cell ppt-change-impact__cell--high">高</span><span class="ppt-change-impact__cell ppt-change-impact__cell--high">高</span><span class="ppt-change-impact__cell ppt-change-impact__cell--high">高</span><span class="ppt-change-impact__cell ppt-change-impact__cell--mid">中</span></div><div class="ppt-change-impact__row"><b class="ppt-change-impact__name">核心系统</b><span class="ppt-change-impact__cell ppt-change-impact__cell--low">低</span><span class="ppt-change-impact__cell ppt-change-impact__cell--mid">中</span><span class="ppt-change-impact__cell ppt-change-impact__cell--low">低</span><span class="ppt-change-impact__cell ppt-change-impact__cell--low">低</span></div><div class="ppt-change-impact__row"><b class="ppt-change-impact__name">企业微信</b><span class="ppt-change-impact__cell ppt-change-impact__cell--mid">中</span><span class="ppt-change-impact__cell ppt-change-impact__cell--low">低</span><span class="ppt-change-impact__cell ppt-change-impact__cell--low">低</span><span class="ppt-change-impact__cell ppt-change-impact__cell--high">高</span></div></div><div class="ppt-change-impact__foot"><b>结论</b><span>信贷系统四项里有三项为高，是本次变更的重点。</span></div></div>
```

## VS 供应商评估矩阵

几家供应商按同一组标准打分、谁的综合得分最高。适用：采购评审、供应商比选、年度评估；不适用：只有一家供应商（用角色职责卡）、或标准无法打分。变体：--best 标每行最高分；--win 标总分最高。

```html
<div class="ppt-vendor-scorecard"><div class="ppt-vendor-scorecard__head"><b>评分口径</b><span>1 分最差、5 分最好，按权重加权后比较</span></div><div class="ppt-vendor-scorecard__grid"><div class="ppt-vendor-scorecard__row ppt-vendor-scorecard__row--head"><span class="ppt-vendor-scorecard__corner">标准 / 供应商</span><span class="ppt-vendor-scorecard__col">甲公司</span><span class="ppt-vendor-scorecard__col">乙公司</span><span class="ppt-vendor-scorecard__col">丙公司</span></div><div class="ppt-vendor-scorecard__row"><b class="ppt-vendor-scorecard__name">交付能力 40%</b><span class="ppt-vendor-scorecard__cell">4</span><span class="ppt-vendor-scorecard__cell">3</span><span class="ppt-vendor-scorecard__cell ppt-vendor-scorecard__cell--best">5</span></div><div class="ppt-vendor-scorecard__row"><b class="ppt-vendor-scorecard__name">价格 30%</b><span class="ppt-vendor-scorecard__cell">3</span><span class="ppt-vendor-scorecard__cell ppt-vendor-scorecard__cell--best">5</span><span class="ppt-vendor-scorecard__cell">2</span></div><div class="ppt-vendor-scorecard__row"><b class="ppt-vendor-scorecard__name">服务响应 20%</b><span class="ppt-vendor-scorecard__cell ppt-vendor-scorecard__cell--best">4</span><span class="ppt-vendor-scorecard__cell">3</span><span class="ppt-vendor-scorecard__cell">3</span></div><div class="ppt-vendor-scorecard__row"><b class="ppt-vendor-scorecard__name">合规 10%</b><span class="ppt-vendor-scorecard__cell ppt-vendor-scorecard__cell--best">5</span><span class="ppt-vendor-scorecard__cell">4</span><span class="ppt-vendor-scorecard__cell">4</span></div><div class="ppt-vendor-scorecard__row ppt-vendor-scorecard__row--total"><b class="ppt-vendor-scorecard__name">加权总分</b><span class="ppt-vendor-scorecard__cell ppt-vendor-scorecard__cell--win">3.8</span><span class="ppt-vendor-scorecard__cell ppt-vendor-scorecard__cell--total">3.7</span><span class="ppt-vendor-scorecard__cell ppt-vendor-scorecard__cell--total">3.6</span></div></div><div class="ppt-vendor-scorecard__foot"><b>结论</b><span>甲公司综合最高，但价格不是最优，需要谈价。</span></div></div>
```

## GA 决策门

每个阶段结束时要过什么门、满足什么条件才能进下一阶段。适用：阶段推进缺少判断标准、评审流于形式时；不适用：没有阶段划分（用流程图）、或每道门条件相同。变体：--wait 待定。

```html
<div class="ppt-decision-gate"><div class="ppt-decision-gate__head"><b>决策门</b><span>每道门写清通过条件和决策人，不通过就退回</span></div><div class="ppt-decision-gate__list"><div class="ppt-decision-gate__item"><i class="ppt-decision-gate__dia"></i><b>方案评审</b><span class="ppt-decision-gate__cond">通过条件：方案完整 · 预算明确</span><span class="ppt-decision-gate__who">决策人：分管领导</span><span class="ppt-decision-gate__state">通过</span></div><div class="ppt-decision-gate__item"><i class="ppt-decision-gate__dia"></i><b>上线评审</b><span class="ppt-decision-gate__cond">通过条件：测试通过 · 回滚方案</span><span class="ppt-decision-gate__who">决策人：科技部</span><span class="ppt-decision-gate__state ppt-decision-gate__state--wait">待定</span></div><div class="ppt-decision-gate__item"><i class="ppt-decision-gate__dia"></i><b>投产决策</b><span class="ppt-decision-gate__cond">通过条件：验收完成 · 培训到位</span><span class="ppt-decision-gate__who">决策人：行长</span><span class="ppt-decision-gate__state">未开始</span></div></div><div class="ppt-decision-gate__foot"><b>规则</b><span>上一道门不通过，不得进入下一阶段。</span></div></div>
```

## CO 条件路由

一个判断点按条件分成几条分支、每条分支去哪里。适用：流程里有条件分支、需要把判断规则写清楚时；不适用：没有分支（用流程图）、或条件无法事先确定。

```html
<div class="ppt-conditional-route"><div class="ppt-conditional-route__head"><b>条件路由</b><span>同一个判断点，条件不同去向不同</span></div><div class="ppt-conditional-route__body"><div class="ppt-conditional-route__check"><b>判断</b><span>资料是否齐全？</span></div><div class="ppt-conditional-route__routes"><div class="ppt-conditional-route__route"><span class="ppt-conditional-route__if">齐全</span><b>自动审批</b><span class="ppt-conditional-route__then">系统直接进入放款</span></div><div class="ppt-conditional-route__route"><span class="ppt-conditional-route__if">缺 1 项</span><b>人工补录</b><span class="ppt-conditional-route__then">客户经理联系客户补齐</span></div><div class="ppt-conditional-route__route"><span class="ppt-conditional-route__if">缺 2 项以上</span><b>退回</b><span class="ppt-conditional-route__then">通知客户重新提交</span></div></div></div><div class="ppt-conditional-route__foot"><b>规则</b><span>条件必须互斥且穷尽，避免出现无法归类的中间状态。</span></div></div>
```

## EX 异常处理

正常流程之外有哪些异常、每种异常怎么处理。适用：流程异常没有标准动作、靠临时判断时；不适用：没有异常场景（用流程图）、或异常类型超过 6 种。变体：--warn 标异常分支。

```html
<div class="ppt-exception-handling"><div class="ppt-exception-handling__head"><b>异常处理</b><span>上排是正常路径，下排是三类异常的处理动作</span></div><div class="ppt-exception-handling__main"><span class="ppt-exception-handling__tag">正常</span><div class="ppt-exception-handling__step"><b>受理</b><span class="ppt-exception-handling__desc">录入申请</span></div><div class="ppt-exception-handling__step"><b>审批</b><span class="ppt-exception-handling__desc">合规判断</span></div><div class="ppt-exception-handling__step"><b>放款</b><span class="ppt-exception-handling__desc">执行放款</span></div></div><div class="ppt-exception-handling__exc"><span class="ppt-exception-handling__tag ppt-exception-handling__tag--warn">异常</span><div class="ppt-exception-handling__step ppt-exception-handling__step--warn"><b>审批超时</b><span class="ppt-exception-handling__desc">自动提醒并升级</span></div><div class="ppt-exception-handling__step ppt-exception-handling__step--warn"><b>资料不符</b><span class="ppt-exception-handling__desc">退回并记录原因</span></div><div class="ppt-exception-handling__step ppt-exception-handling__step--warn"><b>系统故障</b><span class="ppt-exception-handling__desc">切换备用通道</span></div></div><div class="ppt-exception-handling__foot"><b>原则</b><span>异常动作要提前写好，不能等出了问题再临时决定。</span></div></div>
```

## PA 并行审批

一份申请要同时送哪些部门会签、多久能汇齐。适用：多部门会签、并行审批、缩短串行等待时；不适用：只有一个部门审批（用审批链）、或必须串行。

```html
<div class="ppt-parallel-approval"><div class="ppt-parallel-approval__head"><b>并行审批</b><span>一次发起、同时会签，意见齐全后再汇总</span></div><div class="ppt-parallel-approval__body"><div class="ppt-parallel-approval__start"><b>发起申请</b><span>提交后同时送 3 个部门</span></div><div class="ppt-parallel-approval__lanes"><div class="ppt-parallel-approval__lane"><b>风险部</b><span>合规意见 · 2 个工作日</span></div><div class="ppt-parallel-approval__lane"><b>财务部</b><span>预算核对 · 1 个工作日</span></div><div class="ppt-parallel-approval__lane"><b>科技部</b><span>系统影响 · 3 个工作日</span></div></div><div class="ppt-parallel-approval__end"><b>汇总决策</b><span>三方意见齐全后进入审批</span></div></div><div class="ppt-parallel-approval__foot"><b>结论</b><span>并行会签把串行的 6 个工作日压到 3 个工作日。</span></div></div>
```

## TR 需求分流

入口处的需求按什么规则分到哪几个队列。适用：需求入口拥堵、优先级无人判定时；不适用：需求很少（用需求池）、或没有分流规则。

```html
<div class="ppt-triage"><div class="ppt-triage__head"><b>需求分流</b><span>入口不判断优先级，只按规则把需求分到队列</span></div><div class="ppt-triage__body"><div class="ppt-triage__in"><b>统一入口</b><span>4 条需求待分流</span></div><div class="ppt-triage__rules"><b>分流规则</b><span>按影响与投入分三类</span></div><div class="ppt-triage__queues"><div class="ppt-triage__q"><b>立即排期</b><span>2 条 · P0 需求</span></div><div class="ppt-triage__q"><b>本月排期</b><span>1 条 · P1 需求</span></div><div class="ppt-triage__q"><b>暂缓</b><span>1 条 · P2 需求</span></div></div></div><div class="ppt-triage__foot"><b>原则</b><span>分流规则固定，需求不会在入口处堆积等待判断。</span></div></div>
```

## DP 派单规则

什么条件下派给谁、时限多长。适用：派单靠人工判断、经常派错或超时；不适用：只有一条规则（用责任链）、或条件无法量化。变体：--wait 标当前积压的规则。

```html
<div class="ppt-dispatch-rules"><div class="ppt-dispatch-rules__head"><b>派单规则</b><span>条件写清楚，系统才能自动派单</span></div><div class="ppt-dispatch-rules__list"><div class="ppt-dispatch-rules__item"><span class="ppt-dispatch-rules__if">如果</span><b>金额 ≥ 500 万</b><span class="ppt-dispatch-rules__to">派给</span><span class="ppt-dispatch-rules__who">风险部</span><span class="ppt-dispatch-rules__limit">2 个工作日</span><span class="ppt-dispatch-rules__state">2 单</span></div><div class="ppt-dispatch-rules__item"><span class="ppt-dispatch-rules__if">如果</span><b>跨部门需求</b><span class="ppt-dispatch-rules__to">派给</span><span class="ppt-dispatch-rules__who">科技部</span><span class="ppt-dispatch-rules__limit">3 个工作日</span><span class="ppt-dispatch-rules__state ppt-dispatch-rules__state--wait">1 单</span></div><div class="ppt-dispatch-rules__item"><span class="ppt-dispatch-rules__if">如果</span><b>常规业务</b><span class="ppt-dispatch-rules__to">派给</span><span class="ppt-dispatch-rules__who">运营岗</span><span class="ppt-dispatch-rules__limit">1 个工作日</span><span class="ppt-dispatch-rules__state">5 单</span></div></div><div class="ppt-dispatch-rules__foot"><b>效果</b><span>规则明确后，派单不再靠人工判断，超时也能自动提醒。</span></div></div>
```

## CN 灰度发布

分几批放量、每批放多少、观察什么。适用：系统发布、策略上线、降低变更风险；不适用：一次性全量发布（用发布计划）、或无法分批。变体：条长按放量比例。

```html
<div class="ppt-canary-release"><div class="ppt-canary-release__head"><b>灰度发布</b><span>条长是放量比例，每批观察达标才放下一批</span></div><div class="ppt-canary-release__row"><div class="ppt-canary-release__step"><span class="ppt-canary-release__stage">灰度 1</span><div class="ppt-canary-release__main"><b class="ppt-canary-release__pct">1%</b><span class="ppt-canary-release__obs">观察：错误率 · 投诉量</span></div><div class="ppt-canary-release__bar"><i style="--w:1%"></i></div><span class="ppt-canary-release__pin">时长：2 天</span></div><div class="ppt-canary-release__step"><span class="ppt-canary-release__stage">灰度 2</span><div class="ppt-canary-release__main"><b class="ppt-canary-release__pct">10%</b><span class="ppt-canary-release__obs">观察：错误率 · 时延</span></div><div class="ppt-canary-release__bar"><i style="--w:10%"></i></div><span class="ppt-canary-release__pin">时长：2 天</span></div><div class="ppt-canary-release__step"><span class="ppt-canary-release__stage">灰度 3</span><div class="ppt-canary-release__main"><b class="ppt-canary-release__pct">50%</b><span class="ppt-canary-release__obs">观察：错误率 · 转化</span></div><div class="ppt-canary-release__bar"><i style="--w:50%"></i></div><span class="ppt-canary-release__pin">时长：3 天</span></div><div class="ppt-canary-release__step"><span class="ppt-canary-release__stage">全量</span><div class="ppt-canary-release__main"><b class="ppt-canary-release__pct">100%</b><span class="ppt-canary-release__obs">观察：全量监控</span></div><div class="ppt-canary-release__bar"><i style="--w:100%"></i></div><span class="ppt-canary-release__pin">时长：持续</span></div></div><div class="ppt-canary-release__foot"><b>放量规则</b><span>任一批指标不达标，立即停止放量并评估回滚。</span></div></div>
```

## RB 回滚路径

发布出了问题怎么退回去、什么条件触发回滚。适用：系统发布、策略变更、需要预案时；不适用：发布不可回滚（用发布计划）、或没有触发条件。变体：--warn 标回滚步骤。

```html
<div class="ppt-rollback-path"><div class="ppt-rollback-path__head"><b>回滚路径</b><span>左边是发布，右边是回滚，中间是触发条件</span></div><div class="ppt-rollback-path__body"><div class="ppt-rollback-path__lane"><span class="ppt-rollback-path__tag">发布</span><div class="ppt-rollback-path__step"><b>灰度</b><span class="ppt-rollback-path__desc">1% 用户</span></div><div class="ppt-rollback-path__step"><b>全量</b><span class="ppt-rollback-path__desc">全部用户</span></div><div class="ppt-rollback-path__step"><b>观察</b><span class="ppt-rollback-path__desc">2 天</span></div></div><div class="ppt-rollback-path__trig"><b>触发回滚</b><span>错误率 ＞ 1%</span><span>核心功能不可用</span></div><div class="ppt-rollback-path__lane"><span class="ppt-rollback-path__tag ppt-rollback-path__tag--warn">回滚</span><div class="ppt-rollback-path__step ppt-rollback-path__step--warn"><b>停止发布</b><span class="ppt-rollback-path__desc">冻结变更</span></div><div class="ppt-rollback-path__step ppt-rollback-path__step--warn"><b>恢复旧版</b><span class="ppt-rollback-path__desc">回退版本</span></div><div class="ppt-rollback-path__step ppt-rollback-path__step--warn"><b>验证</b><span class="ppt-rollback-path__desc">确认恢复</span></div></div></div><div class="ppt-rollback-path__foot"><b>原则</b><span>回滚路径和发布路径一样重要，触发条件必须提前写死。</span></div></div>
```

## FO 应急切换

主用不可用时切到哪里、什么条件触发、切换要多久。适用：系统故障预案、业务连续性、演练准备；不适用：没有备用方案（用回滚路径）、或切换是自动的。

```html
<div class="ppt-failover"><div class="ppt-failover__head"><b>应急切换</b><span>主用不可用时，按条件切到备用通道</span></div><div class="ppt-failover__body"><div class="ppt-failover__lane"><b>主用通道</b><span>核心系统</span><span>正常时使用</span></div><div class="ppt-failover__switch"><b>切换</b><span>触发：主用不可用</span><span>耗时：15 分钟</span></div><div class="ppt-failover__lane ppt-failover__lane--backup"><b>备用通道</b><span>手工流程</span><span>仅应急使用</span></div></div><div class="ppt-failover__foot"><b>恢复规则</b><span>主用恢复后，需人工确认数据一致再切回，不能自动切回。</span></div></div>
```

## FK 决策分叉

一个决策点有哪几个方案、每个方案带来什么结果。适用：方案比选、决策讨论、把结果摆到桌面上；不适用：方案已经选定（用方案推荐）、或结果不可比。

```html
<div class="ppt-decision-fork"><div class="ppt-decision-fork__head"><b>决策分叉</b><span>左边是决策点，中间是方案，右边是各自的结果</span></div><div class="ppt-decision-fork__body"><div class="ppt-decision-fork__root"><b>决策点</b><span>网点改造怎么推进</span></div><div class="ppt-decision-fork__opts"><div class="ppt-decision-fork__opt"><b>方案 A</b><span>集中改造</span></div><div class="ppt-decision-fork__opt"><b>方案 B</b><span>分批推进</span></div><div class="ppt-decision-fork__opt"><b>方案 C</b><span>只做线上</span></div></div><div class="ppt-decision-fork__outs"><div class="ppt-decision-fork__out"><b>效果最好</b><span>投入 900 万</span></div><div class="ppt-decision-fork__out"><b>投入可控</b><span>投入 450 万</span></div><div class="ppt-decision-fork__out"><b>最快见效</b><span>覆盖不全</span></div></div></div><div class="ppt-decision-fork__foot"><b>用法</b><span>把结果提前写清楚，讨论就不会停在方案本身。</span></div></div>
```

## MC 会议节奏

从日到季有哪些固定会议、谁参加、产出什么。适用：会议体系梳理、减少临时会议；不适用：没有固定节奏（用行动项）、或会议超过 6 类。

```html
<div class="ppt-meeting-cadence"><div class="ppt-meeting-cadence__head"><b>会议节奏</b><span>从日到季，四类会议各有参与人和产出</span></div><div class="ppt-meeting-cadence__axis"><div class="ppt-meeting-cadence__tick"><i class="ppt-meeting-cadence__dot"></i><span>每日 9:00</span></div><div class="ppt-meeting-cadence__tick"><i class="ppt-meeting-cadence__dot"></i><span>每周一</span></div><div class="ppt-meeting-cadence__tick"><i class="ppt-meeting-cadence__dot"></i><span>每月 5 日</span></div><div class="ppt-meeting-cadence__tick"><i class="ppt-meeting-cadence__dot"></i><span>每季度末</span></div></div><div class="ppt-meeting-cadence__row"><div class="ppt-meeting-cadence__node"><b>站会</b><span class="ppt-meeting-cadence__who">参与：一线班组</span><span class="ppt-meeting-cadence__out">产出：当日问题清单</span></div><div class="ppt-meeting-cadence__node"><b>周例会</b><span class="ppt-meeting-cadence__who">参与：部门全员</span><span class="ppt-meeting-cadence__out">产出：周进展与卡点</span></div><div class="ppt-meeting-cadence__node"><b>经营分析会</b><span class="ppt-meeting-cadence__who">参与：管理层</span><span class="ppt-meeting-cadence__out">产出：经营指标复盘</span></div><div class="ppt-meeting-cadence__node"><b>季度复盘</b><span class="ppt-meeting-cadence__who">参与：跨部门</span><span class="ppt-meeting-cadence__out">产出：改进项与决策</span></div></div><div class="ppt-meeting-cadence__foot"><b>原则</b><span>同一件事只在固定会议上讨论，避免临时拉会。</span></div></div>
```

## RC 发布日历

一段时间内有哪些版本发布、什么时候封网。适用：发布计划沟通、研发与业务对齐；不适用：没有固定发布节奏（用发布计划）、或版本超过 8 个。变体：--freeze 标封网期。

```html
<div class="ppt-release-calendar"><div class="ppt-release-calendar__head"><b>发布日历</b><span>版本、内容和封网期排在一张表上</span></div><div class="ppt-release-calendar__grid"><div class="ppt-release-calendar__cell"><span class="ppt-release-calendar__mon">1 月</span><b>v1.2</b><span class="ppt-release-calendar__what">统一受理入口</span></div><div class="ppt-release-calendar__cell ppt-release-calendar__cell--freeze"><span class="ppt-release-calendar__mon">2 月</span><b>封网</b><span class="ppt-release-calendar__what">只放紧急修复</span></div><div class="ppt-release-calendar__cell"><span class="ppt-release-calendar__mon">3 月</span><b>v1.3</b><span class="ppt-release-calendar__what">自动留痕</span></div><div class="ppt-release-calendar__cell"><span class="ppt-release-calendar__mon">4 月</span><b>v1.4</b><span class="ppt-release-calendar__what">回访模板</span></div><div class="ppt-release-calendar__cell ppt-release-calendar__cell--freeze"><span class="ppt-release-calendar__mon">5 月</span><b>封网</b><span class="ppt-release-calendar__what">只放紧急修复</span></div><div class="ppt-release-calendar__cell"><span class="ppt-release-calendar__mon">6 月</span><b>v2.0</b><span class="ppt-release-calendar__what">预审上线</span></div></div><div class="ppt-release-calendar__foot"><b>规则</b><span>封网期只允许紧急修复，不排常规版本。</span></div></div>
```

## CW 变更窗口

什么时候可以变更、什么窗口只放什么类型的变更。适用：变更管理、发布节奏、减少变更风险；不适用：随时可以变更（用变更请求）、或只有一种窗口。变体：--freeze 封网；--urgent 紧急。

```html
<div class="ppt-change-window"><div class="ppt-change-window__head"><b>变更窗口</b><span>不同窗口允许的变更范围不同</span></div><div class="ppt-change-window__row"><div class="ppt-change-window__seg"><div class="ppt-change-window__top"><b>常规窗口</b><span>每周二、周四</span></div><span class="ppt-change-window__allow">允许：常规变更</span></div><div class="ppt-change-window__seg ppt-change-window__seg--freeze"><div class="ppt-change-window__top"><b>封网期</b><span>月末最后 3 天</span></div><span class="ppt-change-window__allow">允许：只允许紧急修复</span></div><div class="ppt-change-window__seg ppt-change-window__seg--urgent"><div class="ppt-change-window__top"><b>紧急窗口</b><span>随时</span></div><span class="ppt-change-window__allow">允许：需分管领导审批</span></div><div class="ppt-change-window__seg ppt-change-window__seg--drill"><div class="ppt-change-window__top"><b>演练窗口</b><span>每季度 1 次</span></div><span class="ppt-change-window__allow">允许：切换与回滚演练</span></div></div><div class="ppt-change-window__foot"><b>规则</b><span>封网期内的常规变更一律顺延到下一个常规窗口。</span></div></div>
```

## OR 值班轮换

谁在哪一周值班、备份是谁、负责哪些系统。适用：值班安排、应急响应、避免单点依赖；不适用：只有一个人值班（用角色职责卡）、或轮换超过 6 周。变体：--alt 隔周底色。

```html
<div class="ppt-oncall-rotation"><div class="ppt-oncall-rotation__head"><b>值班轮换</b><span>每人一周，备份跟着轮换</span></div><div class="ppt-oncall-rotation__row"><div class="ppt-oncall-rotation__week"><span class="ppt-oncall-rotation__w">第 1 周</span><b>张伟</b><span class="ppt-oncall-rotation__backup">备份：李娜</span><span class="ppt-oncall-rotation__scope">范围：核心系统</span></div><div class="ppt-oncall-rotation__week ppt-oncall-rotation__week--alt"><span class="ppt-oncall-rotation__w">第 2 周</span><b>李娜</b><span class="ppt-oncall-rotation__backup">备份：王强</span><span class="ppt-oncall-rotation__scope">范围：信贷系统</span></div><div class="ppt-oncall-rotation__week"><span class="ppt-oncall-rotation__w">第 3 周</span><b>王强</b><span class="ppt-oncall-rotation__backup">备份：陈静</span><span class="ppt-oncall-rotation__scope">范围：核心系统</span></div><div class="ppt-oncall-rotation__week ppt-oncall-rotation__week--alt"><span class="ppt-oncall-rotation__w">第 4 周</span><b>陈静</b><span class="ppt-oncall-rotation__backup">备份：张伟</span><span class="ppt-oncall-rotation__scope">范围：全部系统</span></div></div><div class="ppt-oncall-rotation__foot"><b>交接要求</b><span>每周一 9:00 交接，未关闭问题必须当面说明。</span></div></div>
```

## RW 推广波次

分几波推广、每波覆盖多少、什么条件才能开下一波。适用：试点推广、方案落地、风险控制；不适用：一次性全量推广（用发布计划）、或没有准入条件。变体：条长按覆盖范围。

```html
<div class="ppt-rollout-waves"><div class="ppt-rollout-waves__head"><b>推广波次</b><span>条长是覆盖范围，每波达标才开下一波</span></div><div class="ppt-rollout-waves__list"><div class="ppt-rollout-waves__item"><span class="ppt-rollout-waves__wave">第 1 波</span><div class="ppt-rollout-waves__track"><i style="--w:20%"></i></div><b>2 家分行</b><span class="ppt-rollout-waves__when">3 月</span><span class="ppt-rollout-waves__gate">准入：试点达标</span></div><div class="ppt-rollout-waves__item"><span class="ppt-rollout-waves__wave">第 2 波</span><div class="ppt-rollout-waves__track"><i style="--w:50%"></i></div><b>10 家分行</b><span class="ppt-rollout-waves__when">5 月</span><span class="ppt-rollout-waves__gate">准入：第 1 波无重大问题</span></div><div class="ppt-rollout-waves__item"><span class="ppt-rollout-waves__wave">第 3 波</span><div class="ppt-rollout-waves__track"><i style="--w:100%"></i></div><b>全部 30 家</b><span class="ppt-rollout-waves__when">8 月</span><span class="ppt-rollout-waves__gate">准入：第 2 波达标</span></div></div><div class="ppt-rollout-waves__foot"><b>规则</b><span>任一波出现重大问题，暂停后续波次并复盘。</span></div></div>
```

## PP 试点计划

试点分几个检查点推进、每个点做什么、产出什么。适用：试点管理、阶段性汇报、推广决策依据；不适用：没有检查点（用推广波次）、或试点周期超过 6 个月。

```html
<div class="ppt-pilot-plan"><div class="ppt-pilot-plan__head"><b>试点计划</b><span>每个检查点写清动作和产出</span></div><div class="ppt-pilot-plan__list"><div class="ppt-pilot-plan__item"><span class="ppt-pilot-plan__when">第 1 周</span><i class="ppt-pilot-plan__dot"></i><b>启动试点</b><span class="ppt-pilot-plan__what">2 家分行上线</span><span class="ppt-pilot-plan__out">产出：试点方案</span></div><div class="ppt-pilot-plan__item"><span class="ppt-pilot-plan__when">第 3 周</span><i class="ppt-pilot-plan__dot"></i><b>中期检查</b><span class="ppt-pilot-plan__what">核对指标与问题</span><span class="ppt-pilot-plan__out">产出：中期报告</span></div><div class="ppt-pilot-plan__item"><span class="ppt-pilot-plan__when">第 6 周</span><i class="ppt-pilot-plan__dot"></i><b>试点评估</b><span class="ppt-pilot-plan__what">对照目标逐项评估</span><span class="ppt-pilot-plan__out">产出：评估结论</span></div><div class="ppt-pilot-plan__item"><span class="ppt-pilot-plan__when">第 8 周</span><i class="ppt-pilot-plan__dot"></i><b>推广决策</b><span class="ppt-pilot-plan__what">决定是否推广</span><span class="ppt-pilot-plan__out">产出：推广方案</span></div></div><div class="ppt-pilot-plan__foot"><b>决策</b><span>第 8 周根据评估结论决定是否推广。</span></div></div>
```

## TS 培训排期

一周里哪天讲什么、给谁讲、什么时间。适用：培训组织、 rollout 配套、考核安排；不适用：培训周期超过一周（用时间轴）、或每天超过 3 场。

```html
<div class="ppt-training-schedule"><div class="ppt-training-schedule__head"><b>培训排期</b><span>按天排课，每场写清时间和对象</span></div><div class="ppt-training-schedule__row"><div class="ppt-training-schedule__day"><span class="ppt-training-schedule__d">周一</span><div class="ppt-training-schedule__sess"><div class="ppt-training-schedule__s"><b>流程宣导</b><span>9:00 · 全员</span></div><div class="ppt-training-schedule__s"><b>系统操作</b><span>14:00 · 客户经理</span></div></div></div><div class="ppt-training-schedule__day"><span class="ppt-training-schedule__d">周二</span><div class="ppt-training-schedule__sess"><div class="ppt-training-schedule__s"><b>审批规则</b><span>9:00 · 风险岗</span></div></div></div><div class="ppt-training-schedule__day"><span class="ppt-training-schedule__d">周三</span><div class="ppt-training-schedule__sess"><span class="ppt-training-schedule__none">无安排</span></div></div><div class="ppt-training-schedule__day"><span class="ppt-training-schedule__d">周四</span><div class="ppt-training-schedule__sess"><div class="ppt-training-schedule__s"><b>回访话术</b><span>9:00 · 运营岗</span></div><div class="ppt-training-schedule__s"><b>案例研讨</b><span>15:00 · 全员</span></div></div></div><div class="ppt-training-schedule__day"><span class="ppt-training-schedule__d">周五</span><div class="ppt-training-schedule__sess"><div class="ppt-training-schedule__s"><b>考核</b><span>9:00 · 全员</span></div></div></div></div><div class="ppt-training-schedule__foot"><b>规则</b><span>培训后当周考核，未通过者补训。</span></div></div>
```

## AT 审计计划

一年里每个季度做哪些审计、什么时候做。适用：年度审计计划、内控与合规安排；不适用：审计只有一次（用行动项）、或没有时间安排。

```html
<div class="ppt-audit-plan"><div class="ppt-audit-plan__head"><b>审计计划</b><span>按季度排审计，每项写清时间</span></div><div class="ppt-audit-plan__row"><div class="ppt-audit-plan__q"><span class="ppt-audit-plan__qt">一季度</span><div class="ppt-audit-plan__a"><b>内控审计</b><span>2 月</span></div><div class="ppt-audit-plan__a"><b>科技审计</b><span>3 月</span></div></div><div class="ppt-audit-plan__q"><span class="ppt-audit-plan__qt">二季度</span><div class="ppt-audit-plan__a"><b>合规审计</b><span>5 月</span></div></div><div class="ppt-audit-plan__q"><span class="ppt-audit-plan__qt">三季度</span><div class="ppt-audit-plan__a"><b>专项审计</b><span>8 月</span></div><div class="ppt-audit-plan__a"><b>内控审计</b><span>9 月</span></div></div><div class="ppt-audit-plan__q"><span class="ppt-audit-plan__qt">四季度</span><div class="ppt-audit-plan__a"><b>年度审计</b><span>11 月</span></div></div></div><div class="ppt-audit-plan__foot"><b>原则</b><span>内控审计每年两次，专项审计按监管要求安排。</span></div></div>
```

## BG 预算周期

预算从编制到调整分几个阶段、每个阶段谁负责。适用：预算管理、财务流程、年中调整；不适用：没有周期（用行动项）、或阶段超过 6 个。

```html
<div class="ppt-budget-cycle"><div class="ppt-budget-cycle__head"><b>预算周期</b><span>每年一轮，五个阶段首尾相接</span></div><div class="ppt-budget-cycle__row"><div class="ppt-budget-cycle__phase"><b>编制</b><span class="ppt-budget-cycle__when">9 月</span><span class="ppt-budget-cycle__who">各部门</span></div><div class="ppt-budget-cycle__phase"><b>评审</b><span class="ppt-budget-cycle__when">10 月</span><span class="ppt-budget-cycle__who">财务部</span></div><div class="ppt-budget-cycle__phase"><b>批复</b><span class="ppt-budget-cycle__when">11 月</span><span class="ppt-budget-cycle__who">管理层</span></div><div class="ppt-budget-cycle__phase"><b>执行</b><span class="ppt-budget-cycle__when">全年</span><span class="ppt-budget-cycle__who">各部门</span></div><div class="ppt-budget-cycle__phase"><b>调整</b><span class="ppt-budget-cycle__when">年中</span><span class="ppt-budget-cycle__who">财务部</span></div></div><div class="ppt-budget-cycle__back"><span>下一年度</span></div><div class="ppt-budget-cycle__foot"><b>调整规则</b><span>年中调整只针对重大变化，需重新评审。</span></div></div>
```

## PC 绩效周期

绩效管理一年分几个阶段、每个阶段谁做什么。适用：绩效管理、目标对齐、年度安排；不适用：没有周期（用行动项）、或阶段超过 5 个。

```html
<div class="ppt-performance-cycle"><div class="ppt-performance-cycle__head"><b>绩效周期</b><span>目标、辅导、评估、应用四个阶段首尾相接</span></div><div class="ppt-performance-cycle__body"><div class="ppt-performance-cycle__list"><div class="ppt-performance-cycle__item"><span class="ppt-performance-cycle__no">1</span><b>目标设定</b><span class="ppt-performance-cycle__when">1 月</span><span class="ppt-performance-cycle__who">上级与本人</span><span class="ppt-performance-cycle__act">对齐目标与权重</span></div><div class="ppt-performance-cycle__item"><span class="ppt-performance-cycle__no">2</span><b>过程辅导</b><span class="ppt-performance-cycle__when">全年</span><span class="ppt-performance-cycle__who">上级</span><span class="ppt-performance-cycle__act">季度沟通与纠偏</span></div><div class="ppt-performance-cycle__item"><span class="ppt-performance-cycle__no">3</span><b>评估</b><span class="ppt-performance-cycle__when">12 月</span><span class="ppt-performance-cycle__who">评估组</span><span class="ppt-performance-cycle__act">按目标逐项评分</span></div><div class="ppt-performance-cycle__item"><span class="ppt-performance-cycle__no">4</span><b>结果应用</b><span class="ppt-performance-cycle__when">1 月</span><span class="ppt-performance-cycle__who">人力部</span><span class="ppt-performance-cycle__act">兑现激励与改进项</span></div></div><div class="ppt-performance-cycle__loop"><span>下一周期</span></div></div><div class="ppt-performance-cycle__foot"><b>衔接</b><span>下一周期的目标要承接上一周期的评估结果。</span></div></div>
```

## PD PDCA 循环

改进按计划、执行、检查、处理四步循环，每步产出什么。适用：持续改进、质量管理、专项改善；不适用：只有一次性动作（用行动项）、或步骤不是四步。

```html
<div class="ppt-pdca"><div class="ppt-pdca__head"><b>PDCA 循环</b><span>计划 → 执行 → 检查 → 处理，顺时针转一圈</span></div><div class="ppt-pdca__grid"><div class="ppt-pdca__q ppt-pdca__q--tl"><b>P · 计划</b><span class="ppt-pdca__act">分析现状，定目标与方案</span><span class="ppt-pdca__out">产出：改进方案</span></div><div class="ppt-pdca__q ppt-pdca__q--tr"><b>D · 执行</b><span class="ppt-pdca__act">按方案实施并记录数据</span><span class="ppt-pdca__out">产出：实施记录</span></div><div class="ppt-pdca__q ppt-pdca__q--bl"><b>A · 处理</b><span class="ppt-pdca__act">标准化成功做法，转入下一轮</span><span class="ppt-pdca__out">产出：标准文件</span></div><div class="ppt-pdca__q ppt-pdca__q--br"><b>C · 检查</b><span class="ppt-pdca__act">对照目标核对结果</span><span class="ppt-pdca__out">产出：检查报告</span></div></div><div class="ppt-pdca__foot"><b>原则</b><span>处理阶段必须把有效做法标准化，否则下一轮会重复同样的问题。</span></div></div>
```

## OO OODA 循环

应急处置按观察、判断、决策、行动四步快速循环。适用：应急处置、快速决策、危机管理；不适用：流程稳定、不需要快速调整（用 PDCA）。

```html
<div class="ppt-ooda"><div class="ppt-ooda__head"><b>OODA 循环</b><span>四步一轮，行动结果直接成为下一轮的观察输入</span></div><div class="ppt-ooda__row"><div class="ppt-ooda__step"><b>观察</b><span class="ppt-ooda__desc">收集现场信息与数据</span><span class="ppt-ooda__out">产出：信息清单</span></div><div class="ppt-ooda__step"><b>判断</b><span class="ppt-ooda__desc">分析原因与影响</span><span class="ppt-ooda__out">产出：判断结论</span></div><div class="ppt-ooda__step"><b>决策</b><span class="ppt-ooda__desc">选择方案并明确责任</span><span class="ppt-ooda__out">产出：决策记录</span></div><div class="ppt-ooda__step"><b>行动</b><span class="ppt-ooda__desc">执行并反馈结果</span><span class="ppt-ooda__out">产出：执行结果</span></div></div><div class="ppt-ooda__back"><span>行动结果成为新的观察输入</span></div><div class="ppt-ooda__foot"><b>原则</b><span>循环要快，一轮走完再调整，不要在判断阶段停留过久。</span></div></div>
```

## FB 反馈闭环

客户反馈怎么进来、我们怎么分析改进、改进后怎么回到客户。适用：客户体验管理、产品迭代、投诉处理；不适用：只有单向推送（用触点旅程）、或反馈没有归口。

```html
<div class="ppt-feedback-loop"><div class="ppt-feedback-loop__head"><b>反馈闭环</b><span>上排是客户，下排是我们，四步连成闭环</span></div><div class="ppt-feedback-loop__loop"><div class="ppt-feedback-loop__lane"><span class="ppt-feedback-loop__tag">客户</span><div class="ppt-feedback-loop__step"><b>体验新流程</b><span class="ppt-feedback-loop__desc">收到改进后的版本</span></div><div class="ppt-feedback-loop__step"><b>提出反馈</b><span class="ppt-feedback-loop__desc">APP、网点、电话</span></div></div><div class="ppt-feedback-loop__lane"><span class="ppt-feedback-loop__tag ppt-feedback-loop__tag--ours">我们</span><div class="ppt-feedback-loop__step"><b>产品改进</b><span class="ppt-feedback-loop__desc">排期并交付</span></div><div class="ppt-feedback-loop__step"><b>分析归类</b><span class="ppt-feedback-loop__desc">按问题类型归并</span></div></div></div><div class="ppt-feedback-loop__foot"><b>原则</b><span>每条反馈都要有去向，没有进入改进的反馈要说明原因。</span></div></div>
```

## IR 事故复盘循环

事故发生后多久复盘、多久整改、多久验证。适用：事故管理、应急预案维护、监管报送；不适用：没有时限要求（用 PDCA）、或事故还在处置中。

```html
<div class="ppt-incident-review"><div class="ppt-incident-review__head"><b>事故复盘</b><span>每一步都有时限，超期要说明原因</span></div><div class="ppt-incident-review__row"><div class="ppt-incident-review__step"><b>事件</b><span class="ppt-incident-review__desc">发生并记录</span><span class="ppt-incident-review__due">时限：24 小时内</span></div><div class="ppt-incident-review__step"><b>复盘</b><span class="ppt-incident-review__desc">查原因与影响</span><span class="ppt-incident-review__due">时限：3 个工作日</span></div><div class="ppt-incident-review__step"><b>整改</b><span class="ppt-incident-review__desc">落实改进措施</span><span class="ppt-incident-review__due">时限：30 日内</span></div><div class="ppt-incident-review__step"><b>验证</b><span class="ppt-incident-review__desc">确认措施有效</span><span class="ppt-incident-review__due">时限：60 日内</span></div></div><div class="ppt-incident-review__back"><span>验证通过后进入预案</span></div><div class="ppt-incident-review__foot"><b>原则</b><span>复盘不追责个人，追的是流程和系统缺口。</span></div></div>
```

## KZ 改进阶梯

从问题到标准，一轮改进分几级台阶、每级做什么。适用：改善活动、专项攻坚、经验推广；不适用：没有递进关系（用流程图）、或台阶超过 5 级。

```html
<div class="ppt-kaizen-steps"><div class="ppt-kaizen-steps__head"><b>改进阶梯</b><span>从问题到标准，一级一级往上走</span></div><div class="ppt-kaizen-steps__row"><div class="ppt-kaizen-steps__step ppt-kaizen-steps__step--s1"><b>问题</b><span class="ppt-kaizen-steps__desc">现状与差距</span></div><div class="ppt-kaizen-steps__step ppt-kaizen-steps__step--s2"><b>原因</b><span class="ppt-kaizen-steps__desc">找到根因</span></div><div class="ppt-kaizen-steps__step ppt-kaizen-steps__step--s3"><b>对策</b><span class="ppt-kaizen-steps__desc">实施改进</span></div><div class="ppt-kaizen-steps__step ppt-kaizen-steps__step--s4"><b>标准</b><span class="ppt-kaizen-steps__desc">固化做法</span></div></div><div class="ppt-kaizen-steps__foot"><b>原则</b><span>每轮改进都要落到标准，否则台阶会退回去。</span></div></div>
```

## SP 迭代周期条

一轮迭代固定多少天、每个阶段占几天。适用：研发节奏、敏捷迭代、交付节拍；不适用：没有固定周期（用流程图）、或阶段超过 5 个。

```html
<div class="ppt-sprint-cycle"><div class="ppt-sprint-cycle__head"><b>迭代周期</b><span>条长按天数，固定 10 个工作日一轮</span></div><div class="ppt-sprint-cycle__bar"><div class="ppt-sprint-cycle__seg" style="flex: 20 1 0"><b>规划</b><span>2 天</span></div><div class="ppt-sprint-cycle__seg" style="flex: 60 1 0"><b>开发</b><span>6 天</span></div><div class="ppt-sprint-cycle__seg" style="flex: 10 1 0"><b>评审</b><span>1 天</span></div><div class="ppt-sprint-cycle__seg" style="flex: 10 1 0"><b>回顾</b><span>1 天</span></div></div><div class="ppt-sprint-cycle__back"><span>下一轮迭代</span></div><div class="ppt-sprint-cycle__foot"><b>原则</b><span>周期固定，范围可以调整；不要为了塞内容而延长周期。</span></div></div>
```

## RQ 决策请求卡

一个待决策事项的背景、选项、建议和时限。适用：向领导或委员会请求决策、评审会材料；不适用：事项还在讨论（用议题清单）、或没有可选项。变体：--rec 标建议方案。

```html
<div class="ppt-decision-request"><div class="ppt-decision-request__head"><b>决策请求</b><span>一页写清背景、选项、建议和时限</span></div><div class="ppt-decision-request__body"><div class="ppt-decision-request__col"><b>背景</b><p class="ppt-decision-request__text">大额业务集中在月末审批，风险岗长期超时，客户投诉上升。</p><ul class="ppt-decision-request__pts"><li>月末 3 天占全月审批量 46%</li><li>超时工单 60% 来自大额审批</li></ul></div><div class="ppt-decision-request__col ppt-decision-request__col--wide"><b>选项</b><div class="ppt-decision-request__opt ppt-decision-request__opt--rec"><b>方案 A</b><span class="ppt-decision-request__desc">先在 2 家分行试点 8 周</span><span class="ppt-decision-request__rec">建议</span></div><div class="ppt-decision-request__opt"><b>方案 B</b><span class="ppt-decision-request__desc">全量上线</span></div><div class="ppt-decision-request__opt"><b>方案 C</b><span class="ppt-decision-request__desc">暂缓改造</span></div></div><div class="ppt-decision-request__col"><b>决策</b><div class="ppt-decision-request__kv"><span>决策人</span><b>分管行长</b></div><div class="ppt-decision-request__kv"><span>最迟</span><b>6 月 20 日</b></div><div class="ppt-decision-request__kv"><span>状态</span><b>待决策</b></div></div></div><div class="ppt-decision-request__foot"><b>逾期处理</b><span>逾期未决策，按建议方案先行试点，事后补决策。</span></div></div>
```

## OT 方案取舍卡

采纳了哪个方案、放弃了哪些、为什么。适用：决策说明、方案评审、向上汇报取舍逻辑；不适用：只有一条路可走（用决策请求卡）、或方案还没成型。变体：--no 标放弃。

```html
<div class="ppt-option-tradeoff"><div class="ppt-option-tradeoff__head"><b>方案取舍</b><span>采纳的写理由，放弃的写原因</span></div><div class="ppt-option-tradeoff__pick"><span class="ppt-option-tradeoff__badge">采纳</span><b>方案 A</b><div class="ppt-option-tradeoff__main"><span class="ppt-option-tradeoff__what">先在 2 家分行试点 8 周</span><span class="ppt-option-tradeoff__why">理由：风险可控，8 周内可验证效果</span></div><span class="ppt-option-tradeoff__cond">条件：试点期间不扩大范围</span></div><div class="ppt-option-tradeoff__drops"><div class="ppt-option-tradeoff__drop"><span class="ppt-option-tradeoff__badge ppt-option-tradeoff__badge--no">放弃</span><b>方案 B</b><span class="ppt-option-tradeoff__what">全量上线</span><span class="ppt-option-tradeoff__why">原因：一次性铺开，失败代价高</span></div><div class="ppt-option-tradeoff__drop"><span class="ppt-option-tradeoff__badge ppt-option-tradeoff__badge--no">放弃</span><b>方案 C</b><span class="ppt-option-tradeoff__what">暂缓改造</span><span class="ppt-option-tradeoff__why">原因：现状问题继续累积</span></div><div class="ppt-option-tradeoff__drop"><span class="ppt-option-tradeoff__badge ppt-option-tradeoff__badge--no">放弃</span><b>方案 D</b><span class="ppt-option-tradeoff__what">只改审批环节</span><span class="ppt-option-tradeoff__why">原因：解决不了录入重复的问题</span></div></div><div class="ppt-option-tradeoff__foot"><b>复核</b><span>条件变化时重新比较，不默认沿用上次结论。</span></div></div>
```

## AK 前提假设卡

这个决定依赖哪些假设、怎么验证、验证不了会怎样。适用：方案评审前排查前提、防止决策建立在未验证的假设上；不适用：假设已经全部验证（用决策请求卡）、或没有可验证的方法。变体：--risk 标影响大的未验证假设。

```html
<div class="ppt-assumption-check"><div class="ppt-assumption-check__head"><b>前提假设</b><span>每条假设都要有验证方式和验证不了的影响</span></div><div class="ppt-assumption-check__list"><div class="ppt-assumption-check__item"><b>月末审批量可被错峰分流</b><span class="ppt-assumption-check__how">验证：抽取近 6 个月数据</span><span class="ppt-assumption-check__state">已验证</span><span class="ppt-assumption-check__impact">影响：成立则方案 A 可行</span></div><div class="ppt-assumption-check__item"><b>试点分行具备系统条件</b><span class="ppt-assumption-check__how">验证：现场核查 2 家分行</span><span class="ppt-assumption-check__state ppt-assumption-check__state--wait">验证中</span><span class="ppt-assumption-check__impact">影响：不成立需更换试点</span></div><div class="ppt-assumption-check__item ppt-assumption-check__item--risk"><b>客户接受线上预审</b><span class="ppt-assumption-check__how">验证：访谈 20 位客户</span><span class="ppt-assumption-check__state">未验证</span><span class="ppt-assumption-check__impact">影响：不成立需保留线下通道</span></div></div><div class="ppt-assumption-check__foot"><b>原则</b><span>未验证的假设不能作为决策的唯一依据，要同时准备备选方案。</span></div></div>
```

## DS 决策时限表

每类决策多久必须拍板、谁拍板、超时怎么办。适用：建立决策时限、减少议而不决；不适用：决策没有时限要求（用决策日志）、或决策人不明确。

```html
<div class="ppt-decision-sla"><div class="ppt-decision-sla__head"><b>决策时限</b><span>每类决策都有时限和超时处理</span></div><div class="ppt-decision-sla__list"><div class="ppt-decision-sla__item"><b>常规事项</b><span class="ppt-decision-sla__limit">2 个工作日</span><span class="ppt-decision-sla__who">部门负责人</span><span class="ppt-decision-sla__over">超时：自动提醒一次</span></div><div class="ppt-decision-sla__item"><b>重大事项</b><span class="ppt-decision-sla__limit">5 个工作日</span><span class="ppt-decision-sla__who">分管领导</span><span class="ppt-decision-sla__over">超时：升级到上一级</span></div><div class="ppt-decision-sla__item"><b>紧急事项</b><span class="ppt-decision-sla__limit">4 小时内</span><span class="ppt-decision-sla__who">值班领导</span><span class="ppt-decision-sla__over">超时：先口头后补录</span></div><div class="ppt-decision-sla__item"><b>制度豁免</b><span class="ppt-decision-sla__limit">10 个工作日</span><span class="ppt-decision-sla__who">委员会</span><span class="ppt-decision-sla__over">超时：视为不批准</span></div></div><div class="ppt-decision-sla__foot"><b>计时规则</b><span>从材料齐备时起算；补充材料的时间不计入时限。</span></div></div>
```

## RV 决策复盘四问

一个决定做完后，按四个问题复盘：怎么想的、发生了什么、偏差在哪、下次怎么改。适用：决策复盘、试点总结、经验沉淀；不适用：决策还没执行完（用行动项）、或没有可对照的预期。

```html
<div class="ppt-decision-review"><div class="ppt-decision-review__head"><b>决策复盘</b><span>按顺序回答四个问题，不跳过偏差</span></div><div class="ppt-decision-review__grid"><div class="ppt-decision-review__q"><span class="ppt-decision-review__no">1</span><div class="ppt-decision-review__qa"><b>当时怎么想的</b><span class="ppt-decision-review__a">假设错峰能把月末审批量削掉一半，试点 8 周足够验证。</span></div></div><div class="ppt-decision-review__q"><span class="ppt-decision-review__no">2</span><div class="ppt-decision-review__qa"><b>实际发生了什么</b><span class="ppt-decision-review__a">错峰后月末占比从 46% 降到 31%，但大额审批仍有 18% 超时。</span></div></div><div class="ppt-decision-review__q"><span class="ppt-decision-review__no">3</span><div class="ppt-decision-review__qa"><b>偏差在哪里</b><span class="ppt-decision-review__a">低估了大额审批的复杂度，试点分行的样本偏少。</span></div></div><div class="ppt-decision-review__q"><span class="ppt-decision-review__no">4</span><div class="ppt-decision-review__qa"><b>下次怎么改</b><span class="ppt-decision-review__a">试点样本要覆盖大额业务，验证指标拆到金额分档。</span></div></div></div><div class="ppt-decision-review__foot"><b>沉淀方式</b><span>复盘结论写进决策日志，并更新下一次的验证指标。</span></div></div>
```

## CB 意见分布条

各相关方对方案的支持、中立、反对比例。适用：方案共识评估、评审会前摸底、争议处理；不适用：只有定性意见（用分歧裁决卡）、或样本太少。

```html
<div class="ppt-consensus-bar"><div class="ppt-consensus-bar__head"><b>意见分布</b><span>红是支持，灰是中立，浅色是反对</span></div><div class="ppt-consensus-bar__list"><div class="ppt-consensus-bar__item"><b>业务部门</b><div class="ppt-consensus-bar__bar"><i class="ppt-consensus-bar__seg ppt-consensus-bar__seg--yes" style="width:70%"></i><i class="ppt-consensus-bar__seg ppt-consensus-bar__seg--mid" style="width:20%"></i><i class="ppt-consensus-bar__seg ppt-consensus-bar__seg--no" style="width:10%"></i></div><span class="ppt-consensus-bar__cnt">支持 70% · 中立 20% · 反对 10%</span><span class="ppt-consensus-bar__n">14 人</span></div><div class="ppt-consensus-bar__item"><b>风险部门</b><div class="ppt-consensus-bar__bar"><i class="ppt-consensus-bar__seg ppt-consensus-bar__seg--yes" style="width:40%"></i><i class="ppt-consensus-bar__seg ppt-consensus-bar__seg--mid" style="width:40%"></i><i class="ppt-consensus-bar__seg ppt-consensus-bar__seg--no" style="width:20%"></i></div><span class="ppt-consensus-bar__cnt">支持 40% · 中立 40% · 反对 20%</span><span class="ppt-consensus-bar__n">10 人</span></div><div class="ppt-consensus-bar__item"><b>科技部门</b><div class="ppt-consensus-bar__bar"><i class="ppt-consensus-bar__seg ppt-consensus-bar__seg--yes" style="width:60%"></i><i class="ppt-consensus-bar__seg ppt-consensus-bar__seg--mid" style="width:30%"></i><i class="ppt-consensus-bar__seg ppt-consensus-bar__seg--no" style="width:10%"></i></div><span class="ppt-consensus-bar__cnt">支持 60% · 中立 30% · 反对 10%</span><span class="ppt-consensus-bar__n">8 人</span></div></div><div class="ppt-consensus-bar__foot"><b>处理原则</b><span>反对比例超过 20% 的相关方，会前单独沟通并记录诉求。</span></div></div>
```

## DI 决策信息清单

做这个决定需要哪些信息、从哪来、谁负责提供。适用：决策前准备材料、避免信息不全就上会；不适用：信息已经齐备（用决策请求卡）、或决策人只看结论。变体：--wait 标待补信息。

```html
<div class="ppt-decision-info"><div class="ppt-decision-info__head"><b>决策信息</b><span>信息齐了再上会，不在会上临时找数据</span></div><div class="ppt-decision-info__list"><div class="ppt-decision-info__item"><b>是否扩大试点</b><span class="ppt-decision-info__need">信息：试点分行达标数据</span><span class="ppt-decision-info__src">来源：试点报告</span><span class="ppt-decision-info__who">运营岗</span><span class="ppt-decision-info__state">已齐备</span></div><div class="ppt-decision-info__item"><b>是否调整审批权限</b><span class="ppt-decision-info__need">信息：各层级审批量分布</span><span class="ppt-decision-info__src">来源：系统导出</span><span class="ppt-decision-info__who">风险岗</span><span class="ppt-decision-info__state ppt-decision-info__state--wait">待补</span></div><div class="ppt-decision-info__item"><b>是否全量上线</b><span class="ppt-decision-info__need">信息：回访满意度与投诉量</span><span class="ppt-decision-info__src">来源：客服系统</span><span class="ppt-decision-info__who">客服部</span><span class="ppt-decision-info__state">已齐备</span></div></div><div class="ppt-decision-info__foot"><b>补齐规则</b><span>待补信息由责任人在上会前 1 个工作日提供，否则议题顺延。</span></div></div>
```

## DU 分歧裁决卡

分歧点是什么、各方主张和依据、最后怎么裁决。适用：跨部门争议、评审会分歧、升级裁决；不适用：没有明确分歧（用方案取舍卡）、或裁决人无权裁决。

```html
<div class="ppt-dispute-ruling"><div class="ppt-dispute-ruling__head"><b>分歧裁决</b><span>先写清各方主张和依据，再给裁决</span></div><div class="ppt-dispute-ruling__issue"><b>分歧点</b><span>大额审批权限是上收还是下放</span></div><div class="ppt-dispute-ruling__sides"><div class="ppt-dispute-ruling__side"><span class="ppt-dispute-ruling__who">风险部门</span><b>上收</b><span class="ppt-dispute-ruling__arg">依据：大额业务风险集中，审批质量难保证</span></div><div class="ppt-dispute-ruling__side"><span class="ppt-dispute-ruling__who">业务部门</span><b>下放</b><span class="ppt-dispute-ruling__arg">依据：上收后审批周期拉长，客户体验下降</span></div></div><div class="ppt-dispute-ruling__ruling"><span class="ppt-dispute-ruling__badge">裁决</span><b>分档授权</b><span class="ppt-dispute-ruling__what">500 万以下下放，以上上收</span><span class="ppt-dispute-ruling__by">裁决人：分管领导</span><span class="ppt-dispute-ruling__basis">依据：近两年不良率与审批时效数据</span></div><div class="ppt-dispute-ruling__foot"><b>执行</b><span>裁决结论写入决策日志，双方按结论执行，异议通过正式渠道提出。</span></div></div>
```

## HT 假设验证卡

提出了什么假设、怎么验证、结果是什么、成立不成立。适用：试点评估、方案验证、避免凭感觉下结论；不适用：假设还没验证（用前提假设卡）、或没有对照数据。变体：--no 标不成立的假设。

```html
<div class="ppt-hypothesis-test"><div class="ppt-hypothesis-test__head"><b>假设验证</b><span>每条假设都要有方法、结果和明确结论</span></div><div class="ppt-hypothesis-test__list"><div class="ppt-hypothesis-test__item"><b>错峰能削减月末审批量</b><span class="ppt-hypothesis-test__how">方法：抽取 6 个月数据对比</span><span class="ppt-hypothesis-test__res">结果：月末占比 46% → 31%</span><span class="ppt-hypothesis-test__verdict">成立</span></div><div class="ppt-hypothesis-test__item"><b>客户愿意线上预审</b><span class="ppt-hypothesis-test__how">方法：访谈 20 位客户</span><span class="ppt-hypothesis-test__res">结果：17 位接受</span><span class="ppt-hypothesis-test__verdict">成立</span></div><div class="ppt-hypothesis-test__item"><b>大额审批也能提速</b><span class="ppt-hypothesis-test__how">方法：试点分行对照</span><span class="ppt-hypothesis-test__res">结果：超时率仅降 5 个点</span><span class="ppt-hypothesis-test__verdict ppt-hypothesis-test__verdict--no">不成立</span></div></div><div class="ppt-hypothesis-test__foot"><b>后续动作</b><span>不成立的假设要写清原因，并调整方案中对应的部分。</span></div></div>
```

## DQ 待决队列

哪些事在等决策、等了多久、卡在哪里。适用：决策积压清理、周例会盯办、防止议而不决；不适用：决策已全部做出（用决策日志）、或没有截止日。变体：条长按等待天数；--over 标已超期。

```html
<div class="ppt-decision-queue"><div class="ppt-decision-queue__head"><b>待决队列</b><span>按等待时间排序，条越长等得越久</span></div><div class="ppt-decision-queue__list"><div class="ppt-decision-queue__item ppt-decision-queue__item--over"><b>审批权限分档方案</b><div class="ppt-decision-queue__wait"><span>已等 12 天</span><div class="ppt-decision-queue__bar"><i style="--w:100%"></i></div></div><span class="ppt-decision-queue__who">分管领导</span><span class="ppt-decision-queue__due">6 月 20 日</span><span class="ppt-decision-queue__block">阻塞：试点数据已齐</span></div><div class="ppt-decision-queue__item"><b>扩大试点范围</b><div class="ppt-decision-queue__wait"><span>已等 7 天</span><div class="ppt-decision-queue__bar"><i style="--w:58%"></i></div></div><span class="ppt-decision-queue__who">分管领导</span><span class="ppt-decision-queue__due">6 月 25 日</span><span class="ppt-decision-queue__block">阻塞：等第 1 波评估</span></div><div class="ppt-decision-queue__item"><b>回访模板上线</b><div class="ppt-decision-queue__wait"><span>已等 3 天</span><div class="ppt-decision-queue__bar"><i style="--w:25%"></i></div></div><span class="ppt-decision-queue__who">运营部</span><span class="ppt-decision-queue__due">6 月 30 日</span><span class="ppt-decision-queue__block">阻塞：无</span></div></div><div class="ppt-decision-queue__foot"><b>清理规则</b><span>等待超过 10 天的事项单独说明原因，并在周例会上优先处理。</span></div></div>
```

## SO 标准作业卡

一个流程有哪几步、每步做什么、做到什么标准、要多久。适用：新人培训、作业标准化、流程写实；不适用：步骤之间有分支（用流程图）、或标准还不统一。

```html
<div class="ppt-sop-steps"><div class="ppt-sop-steps__head"><b>标准作业</b><span>每步写清动作、标准和耗时</span></div><div class="ppt-sop-steps__list"><div class="ppt-sop-steps__item"><span class="ppt-sop-steps__no">1</span><b>受理</b><span class="ppt-sop-steps__act">核对资料并录入</span><span class="ppt-sop-steps__std">标准：资料齐全、字段无空缺</span><span class="ppt-sop-steps__time">5 分钟</span></div><div class="ppt-sop-steps__item"><span class="ppt-sop-steps__no">2</span><b>预审</b><span class="ppt-sop-steps__act">系统校验额度与规则</span><span class="ppt-sop-steps__std">标准：预审通过率 ≥ 95%</span><span class="ppt-sop-steps__time">10 分钟</span></div><div class="ppt-sop-steps__item"><span class="ppt-sop-steps__no">3</span><b>审批</b><span class="ppt-sop-steps__act">按权限分档送审</span><span class="ppt-sop-steps__std">标准：审批意见完整</span><span class="ppt-sop-steps__time">2 小时</span></div><div class="ppt-sop-steps__item"><span class="ppt-sop-steps__no">4</span><b>放款</b><span class="ppt-sop-steps__act">生成合同并放款</span><span class="ppt-sop-steps__std">标准：合同与审批一致</span><span class="ppt-sop-steps__time">15 分钟</span></div><div class="ppt-sop-steps__item"><span class="ppt-sop-steps__no">5</span><b>回访</b><span class="ppt-sop-steps__act">3 日内电话回访</span><span class="ppt-sop-steps__std">标准：回访记录完整</span><span class="ppt-sop-steps__time">3 日</span></div></div><div class="ppt-sop-steps__foot"><b>执行要求</b><span>标准达不到就停下来，不带着问题往下走。</span></div></div>
```

## BN 瓶颈定位

哪个环节最慢、慢多少、它卡住了什么。适用：流程优化、产能提升、时效改进；不适用：各环节耗时接近（用耗时构成）、或没有耗时数据。变体：--bn 标瓶颈。

```html
<div class="ppt-bottleneck"><div class="ppt-bottleneck__head"><b>瓶颈定位</b><span>条长是单笔耗时，最长的环节决定整体速度</span></div><div class="ppt-bottleneck__row"><div class="ppt-bottleneck__step"><b>受理</b><span class="ppt-bottleneck__time">5 分钟</span><div class="ppt-bottleneck__bar"><i style="--w:12%"></i></div><span class="ppt-bottleneck__tag ppt-bottleneck__tag--none">—</span></div><div class="ppt-bottleneck__step"><b>预审</b><span class="ppt-bottleneck__time">10 分钟</span><div class="ppt-bottleneck__bar"><i style="--w:24%"></i></div><span class="ppt-bottleneck__tag ppt-bottleneck__tag--none">—</span></div><div class="ppt-bottleneck__step ppt-bottleneck__step--bn"><b>审批</b><span class="ppt-bottleneck__time">45 分钟</span><div class="ppt-bottleneck__bar"><i style="--w:100%"></i></div><span class="ppt-bottleneck__tag">瓶颈</span></div><div class="ppt-bottleneck__step"><b>放款</b><span class="ppt-bottleneck__time">15 分钟</span><div class="ppt-bottleneck__bar"><i style="--w:36%"></i></div><span class="ppt-bottleneck__tag ppt-bottleneck__tag--none">—</span></div><div class="ppt-bottleneck__step"><b>回访</b><span class="ppt-bottleneck__time">5 分钟</span><div class="ppt-bottleneck__bar"><i style="--w:12%"></i></div><span class="ppt-bottleneck__tag ppt-bottleneck__tag--none">—</span></div></div><div class="ppt-bottleneck__foot"><b>优化方向</b><span>先给审批环节加人或分档，再看其他环节。</span></div></div>
```

## WR 等待原因分布

流程里时间都等在哪里、每种等待占多少。适用：时效改进、找出等待大户、压缩周期；不适用：没有等待（用耗时构成）、或等待原因没统计。变体：条长按占比。

```html
<div class="ppt-wait-reasons"><div class="ppt-wait-reasons__head"><b>等待原因</b><span>按占比排序，前两项通常占一半以上</span></div><div class="ppt-wait-reasons__list"><div class="ppt-wait-reasons__item"><span class="ppt-wait-reasons__rank">1</span><b>等审批人处理</b><div class="ppt-wait-reasons__bar"><i style="--w:42%"></i></div><span class="ppt-wait-reasons__pct">42%</span><span class="ppt-wait-reasons__cum">累计 42%</span></div><div class="ppt-wait-reasons__item"><span class="ppt-wait-reasons__rank">2</span><b>等资料补齐</b><div class="ppt-wait-reasons__bar"><i style="--w:27%"></i></div><span class="ppt-wait-reasons__pct">27%</span><span class="ppt-wait-reasons__cum">累计 69%</span></div><div class="ppt-wait-reasons__item"><span class="ppt-wait-reasons__rank">3</span><b>等系统批处理</b><div class="ppt-wait-reasons__bar"><i style="--w:18%"></i></div><span class="ppt-wait-reasons__pct">18%</span><span class="ppt-wait-reasons__cum">累计 87%</span></div><div class="ppt-wait-reasons__item"><span class="ppt-wait-reasons__rank">4</span><b>等跨部门确认</b><div class="ppt-wait-reasons__bar"><i style="--w:13%"></i></div><span class="ppt-wait-reasons__pct">13%</span><span class="ppt-wait-reasons__cum">累计 100%</span></div></div><div class="ppt-wait-reasons__foot"><b>改进顺序</b><span>先解决占比最大的两类，其余按季度滚动处理。</span></div></div>
```

## TB 耗时构成

一笔业务从进来到出去，时间花在处理、等待还是交接。适用：周期压缩、流程诊断、时效汇报；不适用：各环节耗时（用瓶颈定位）、或没有分段数据。变体：--wait 等待段标红。

```html
<div class="ppt-time-breakdown"><div class="ppt-time-breakdown__head"><b>耗时构成</b><span>整条是单笔总耗时，红是处理、灰是等待</span></div><div class="ppt-time-breakdown__bar"><i class="ppt-time-breakdown__seg ppt-time-breakdown__seg--yes" style="width:27%"></i><i class="ppt-time-breakdown__seg ppt-time-breakdown__seg--wait" style="width:62%"></i><i class="ppt-time-breakdown__seg ppt-time-breakdown__seg--hand" style="width:11%"></i></div><div class="ppt-time-breakdown__legend"><div class="ppt-time-breakdown__item"><i class="ppt-time-breakdown__sw ppt-time-breakdown__sw--yes"></i><b>处理</b><span class="ppt-time-breakdown__min">35 分钟</span><span class="ppt-time-breakdown__pct">27%</span></div><div class="ppt-time-breakdown__item"><i class="ppt-time-breakdown__sw ppt-time-breakdown__sw--wait"></i><b>等待</b><span class="ppt-time-breakdown__min">80 分钟</span><span class="ppt-time-breakdown__pct">62%</span></div><div class="ppt-time-breakdown__item"><i class="ppt-time-breakdown__sw ppt-time-breakdown__sw--hand"></i><b>交接</b><span class="ppt-time-breakdown__min">15 分钟</span><span class="ppt-time-breakdown__pct">11%</span></div></div><div class="ppt-time-breakdown__foot"><b>改进方向</b><span>等待占六成，压缩周期先从等待入手，而不是逼大家加快处理。</span></div></div>
```

## CP 控制点分布

流程里在哪些环节设了控制点、是什么类型、多久做一次。适用：内控设计、流程评审、合规检查；不适用：只有审批没有控制点（用审批链）、或控制点没有证据。变体：--det 标发现型控制。

```html
<div class="ppt-control-points"><div class="ppt-control-points__head"><b>控制点</b><span>预防型在事前拦，发现型在事后查</span></div><div class="ppt-control-points__list"><div class="ppt-control-points__item"><b>受理</b><span class="ppt-control-points__ctrl">资料完整性校验</span><span class="ppt-control-points__type">预防型</span><span class="ppt-control-points__freq">每笔</span><span class="ppt-control-points__ev">证据：系统校验记录</span></div><div class="ppt-control-points__item"><b>审批</b><span class="ppt-control-points__ctrl">权限与额度核对</span><span class="ppt-control-points__type">预防型</span><span class="ppt-control-points__freq">每笔</span><span class="ppt-control-points__ev">证据：审批留痕</span></div><div class="ppt-control-points__item"><b>放款</b><span class="ppt-control-points__ctrl">合同与审批一致性复核</span><span class="ppt-control-points__type ppt-control-points__type--det">发现型</span><span class="ppt-control-points__freq">每笔</span><span class="ppt-control-points__ev">证据：复核记录</span></div><div class="ppt-control-points__item"><b>回访</b><span class="ppt-control-points__ctrl">回访记录抽查</span><span class="ppt-control-points__type ppt-control-points__type--det">发现型</span><span class="ppt-control-points__freq">每周 20 笔</span><span class="ppt-control-points__ev">证据：抽查台账</span></div></div><div class="ppt-control-points__foot"><b>设计原则</b><span>每个控制点都要有证据留痕；没有证据的控制点等于没有。</span></div></div>
```

## PK 流程指标卡

流程的关键指标是什么、目标多少、现在多少、达标没有。适用：流程例会、月度复盘、改进效果跟踪；不适用：指标没有目标值（用指标趋势环）、或数据不可靠。变体：--wait 标未达标。

```html
<div class="ppt-process-kpi"><div class="ppt-process-kpi__head"><b>流程指标</b><span>目标、当前值和趋势放在一起看</span></div><div class="ppt-process-kpi__list"><div class="ppt-process-kpi__item"><b>审批时效</b><span class="ppt-process-kpi__target">目标 ≤ 4 小时</span><span class="ppt-process-kpi__cur">5.2 小时</span><span class="ppt-process-kpi__trend">↑</span><span class="ppt-process-kpi__state ppt-process-kpi__state--wait">未达标</span></div><div class="ppt-process-kpi__item"><b>一次通过率</b><span class="ppt-process-kpi__target">目标 ≥ 90%</span><span class="ppt-process-kpi__cur">92%</span><span class="ppt-process-kpi__trend">↑</span><span class="ppt-process-kpi__state">达标</span></div><div class="ppt-process-kpi__item"><b>回访及时率</b><span class="ppt-process-kpi__target">目标 ≥ 95%</span><span class="ppt-process-kpi__cur">88%</span><span class="ppt-process-kpi__trend">↓</span><span class="ppt-process-kpi__state ppt-process-kpi__state--wait">未达标</span></div><div class="ppt-process-kpi__item"><b>差错率</b><span class="ppt-process-kpi__target">目标 ≤ 1%</span><span class="ppt-process-kpi__cur">0.6%</span><span class="ppt-process-kpi__trend">↓</span><span class="ppt-process-kpi__state">达标</span></div></div><div class="ppt-process-kpi__foot"><b>更新频率</b><span>每月更新一次；连续两个月未达标的指标要进整改台账。</span></div></div>
```

## RT 留痕清单

流程会产生哪些记录、谁产生、存多久、存在哪。适用：合规检查、档案管理、内控验收；不适用：记录要求还没定（用控制点分布）、或没有存放位置。

```html
<div class="ppt-record-trail"><div class="ppt-record-trail__head"><b>留痕清单</b><span>每条记录写清谁产生、存多久、存在哪</span></div><div class="ppt-record-trail__list"><div class="ppt-record-trail__item"><b>受理登记</b><span class="ppt-record-trail__step">环节：受理</span><span class="ppt-record-trail__who">客户经理</span><span class="ppt-record-trail__keep">5 年</span><span class="ppt-record-trail__where">存放：业务系统</span></div><div class="ppt-record-trail__item"><b>审批意见</b><span class="ppt-record-trail__step">环节：审批</span><span class="ppt-record-trail__who">审批人</span><span class="ppt-record-trail__keep">5 年</span><span class="ppt-record-trail__where">存放：审批系统</span></div><div class="ppt-record-trail__item"><b>合同文本</b><span class="ppt-record-trail__step">环节：放款</span><span class="ppt-record-trail__who">运营岗</span><span class="ppt-record-trail__keep">10 年</span><span class="ppt-record-trail__where">存放：影像系统</span></div><div class="ppt-record-trail__item"><b>回访记录</b><span class="ppt-record-trail__step">环节：回访</span><span class="ppt-record-trail__who">客户经理</span><span class="ppt-record-trail__keep">3 年</span><span class="ppt-record-trail__where">存放：客服系统</span></div></div><div class="ppt-record-trail__foot"><b>检查方式</b><span>内控岗每季度抽查 20 笔，核对记录是否齐全、可追溯。</span></div></div>
```

## PV 流程版本记录

流程改过几版、每版改了什么、谁批的、现在用哪版。适用：流程变更说明、审计追溯、版本对齐；不适用：流程没改过（用流程图）、或变化没有记录。变体：--cur 标现行版本。

```html
<div class="ppt-process-version"><div class="ppt-process-version__head"><b>版本记录</b><span>从旧到新排列，最上面是现行版本</span></div><div class="ppt-process-version__list"><div class="ppt-process-version__item ppt-process-version__item--cur"><span class="ppt-process-version__ver">v2.1</span><span class="ppt-process-version__date">2026-01-01</span><span class="ppt-process-version__chg">变化：增加预审环节</span><span class="ppt-process-version__who">审批：分管领导</span><span class="ppt-process-version__state ppt-process-version__state--wait">现行</span></div><div class="ppt-process-version__item"><span class="ppt-process-version__ver">v2.0</span><span class="ppt-process-version__date">2025-07-01</span><span class="ppt-process-version__chg">变化：审批权限分档</span><span class="ppt-process-version__who">审批：分管领导</span><span class="ppt-process-version__state">已替代</span></div><div class="ppt-process-version__item"><span class="ppt-process-version__ver">v1.5</span><span class="ppt-process-version__date">2024-12-01</span><span class="ppt-process-version__chg">变化：统一受理入口</span><span class="ppt-process-version__who">审批：部门负责人</span><span class="ppt-process-version__state">已替代</span></div></div><div class="ppt-process-version__foot"><b>切换规则</b><span>新版本生效后旧版本停用；在途业务按原版本走完。</span></div></div>
```

## TL 流程裁剪表

不同场景走哪个流程版本、裁掉或增加哪些环节、谁批。适用：流程裁剪、避免一刀切、差异化作业；不适用：所有场景走同一流程（用标准作业卡）、或裁剪没有审批。变体：--add 标增加的环节。

```html
<div class="ppt-process-tailoring"><div class="ppt-process-tailoring__head"><b>流程裁剪</b><span>同一套流程，按场景裁掉或增加环节</span></div><div class="ppt-process-tailoring__list"><div class="ppt-process-tailoring__item"><b>常规大额业务</b><span class="ppt-process-tailoring__proc">标准流程</span><span class="ppt-process-tailoring__cut">无裁剪</span><span class="ppt-process-tailoring__who">审批：—</span></div><div class="ppt-process-tailoring__item"><b>小额低风险</b><span class="ppt-process-tailoring__proc">简化流程</span><span class="ppt-process-tailoring__cut">免预审、审批一级</span><span class="ppt-process-tailoring__who">审批：部门负责人</span></div><div class="ppt-process-tailoring__item"><b>紧急业务</b><span class="ppt-process-tailoring__proc">加急流程</span><span class="ppt-process-tailoring__cut">先审批后补录</span><span class="ppt-process-tailoring__who">审批：值班领导</span></div><div class="ppt-process-tailoring__item"><b>新客户首笔</b><span class="ppt-process-tailoring__proc">增强流程</span><span class="ppt-process-tailoring__cut ppt-process-tailoring__cut--add">增加实地核查</span><span class="ppt-process-tailoring__who">审批：风险岗</span></div></div><div class="ppt-process-tailoring__foot"><b>裁剪原则</b><span>只能裁剪环节，不能裁掉控制点；裁剪必须留审批记录。</span></div></div>
```

## SV 服务水平卡

对客户或内部承诺了什么水平、怎么测量、没做到怎么办。适用：服务承诺、流程绩效沟通、内部服务水平约定；不适用：没有对外承诺（用流程指标卡）、或测量方式不可靠。

```html
<div class="ppt-sla-card"><div class="ppt-sla-card__head"><b>服务水平</b><span>每项承诺都写清怎么测量和没做到怎么办</span></div><div class="ppt-sla-card__row"><div class="ppt-sla-card__svc"><b>审批时效</b><span class="ppt-sla-card__target">4 小时</span><span class="ppt-sla-card__measure">测量：系统时间戳</span><span class="ppt-sla-card__breach">未达标：超时自动提醒并升级</span></div><div class="ppt-sla-card__svc"><b>回访及时</b><span class="ppt-sla-card__target">3 日</span><span class="ppt-sla-card__measure">测量：回访记录时间</span><span class="ppt-sla-card__breach">未达标：超时纳入月度考核</span></div><div class="ppt-sla-card__svc"><b>差错处理</b><span class="ppt-sla-card__target">2 个工作日</span><span class="ppt-sla-card__measure">测量：工单闭环时间</span><span class="ppt-sla-card__breach">未达标：超时由部门负责人说明</span></div><div class="ppt-sla-card__svc"><b>投诉响应</b><span class="ppt-sla-card__target">1 小时</span><span class="ppt-sla-card__measure">测量：客服接单时间</span><span class="ppt-sla-card__breach">未达标：超时直接升级到分管领导</span></div></div><div class="ppt-sla-card__foot"><b>复核</b><span>每半年复核一次承诺水平，连续三个月轻松达标的可适当收紧。</span></div></div>
```

## MP 流程迁移计划

从旧流程换到新流程分几个阶段、每个阶段新旧各做什么、怎么切。适用：流程改造、系统切换、过渡期安排；不适用：一次性切换没有过渡（用发布日历）、或新旧流程没有并行。

```html
<div class="ppt-migration-plan"><div class="ppt-migration-plan__head"><b>迁移计划</b><span>三个阶段，旧流程逐步退出</span></div><div class="ppt-migration-plan__row"><div class="ppt-migration-plan__phase"><b>准备</b><div class="ppt-migration-plan__pair"><span class="ppt-migration-plan__old">旧：旧流程照常运行</span><span class="ppt-migration-plan__new">新：新流程在 2 家分行试运行</span></div><span class="ppt-migration-plan__how">切换方式：双轨并行</span><span class="ppt-migration-plan__who">负责人：运营岗</span></div><div class="ppt-migration-plan__phase"><b>切换</b><div class="ppt-migration-plan__pair"><span class="ppt-migration-plan__old">旧：旧流程停收新业务</span><span class="ppt-migration-plan__new">新：新流程承接全部新业务</span></div><span class="ppt-migration-plan__how">切换方式：分批切换</span><span class="ppt-migration-plan__who">负责人：科技部</span></div><div class="ppt-migration-plan__phase"><b>收尾</b><div class="ppt-migration-plan__pair"><span class="ppt-migration-plan__old">旧：旧流程只处理在途业务</span><span class="ppt-migration-plan__new">新：新流程独立运行</span></div><span class="ppt-migration-plan__how">切换方式：旧流程下线</span><span class="ppt-migration-plan__who">负责人：运营岗</span></div></div><div class="ppt-migration-plan__foot"><b>回退条件</b><span>切换后 1 周内出现重大问题，退回上一阶段并复盘。</span></div></div>
```

## CL 产能负荷

每个环节每天能处理多少、实际要处理多少、负荷多高。适用：产能规划、旺季预案、瓶颈预判；不适用：没有产能数据（用瓶颈定位）、或需求波动太大。变体：条长按负荷；--over 标超负荷。

```html
<div class="ppt-capacity-load"><div class="ppt-capacity-load__head"><b>产能负荷</b><span>负荷 = 需求 ÷ 产能，超过 100% 就是超负荷</span></div><div class="ppt-capacity-load__list"><div class="ppt-capacity-load__item"><b>受理</b><span class="ppt-capacity-load__cap">产能 120 笔/日</span><span class="ppt-capacity-load__dem">需求 100 笔/日</span><div class="ppt-capacity-load__load"><div class="ppt-capacity-load__bar"><i style="--w:83%"></i></div><span>83%</span></div><span class="ppt-capacity-load__state">正常</span></div><div class="ppt-capacity-load__item"><b>预审</b><span class="ppt-capacity-load__cap">产能 100 笔/日</span><span class="ppt-capacity-load__dem">需求 100 笔/日</span><div class="ppt-capacity-load__load"><div class="ppt-capacity-load__bar"><i style="--w:100%"></i></div><span>100%</span></div><span class="ppt-capacity-load__state ppt-capacity-load__state--wait">满负荷</span></div><div class="ppt-capacity-load__item ppt-capacity-load__item--over"><b>审批</b><span class="ppt-capacity-load__cap">产能 60 笔/日</span><span class="ppt-capacity-load__dem">需求 95 笔/日</span><div class="ppt-capacity-load__load"><div class="ppt-capacity-load__bar"><i style="--w:100%"></i></div><span>100%</span></div><span class="ppt-capacity-load__state ppt-capacity-load__state--bad">超负荷</span></div><div class="ppt-capacity-load__item"><b>放款</b><span class="ppt-capacity-load__cap">产能 90 笔/日</span><span class="ppt-capacity-load__dem">需求 95 笔/日</span><div class="ppt-capacity-load__load"><div class="ppt-capacity-load__bar"><i style="--w:100%"></i></div><span>100%</span></div><span class="ppt-capacity-load__state ppt-capacity-load__state--wait">略超</span></div></div><div class="ppt-capacity-load__foot"><b>应对</b><span>审批环节长期超负荷，先做错峰和分档，再考虑加人。</span></div></div>
```

## SB 情景预案卡

出现某种情况时怎么判断、怎么处理、什么时候算恢复。适用：应急预案、值班手册、桌面演练；不适用：流程稳定无异常（用异常处理）、或触发信号不明确。

```html
<div class="ppt-scenario-playbook"><div class="ppt-scenario-playbook__head"><b>情景预案</b><span>触发信号写具体，不用“视情况而定”</span></div><div class="ppt-scenario-playbook__grid"><div class="ppt-scenario-playbook__scene"><b>系统不可用</b><span class="ppt-scenario-playbook__trig">触发：核心系统连续 30 分钟无响应</span><span class="ppt-scenario-playbook__act">处置：切换手工受理通道</span><span class="ppt-scenario-playbook__rec">恢复：系统恢复且数据核对一致</span></div><div class="ppt-scenario-playbook__scene"><b>审批人缺位</b><span class="ppt-scenario-playbook__trig">触发：值班审批人 1 小时未响应</span><span class="ppt-scenario-playbook__act">处置：启用备份审批人</span><span class="ppt-scenario-playbook__rec">恢复：原审批人恢复在岗</span></div><div class="ppt-scenario-playbook__scene"><b>数据差错</b><span class="ppt-scenario-playbook__trig">触发：抽查发现 3 笔以上同类差错</span><span class="ppt-scenario-playbook__act">处置：暂停批量处理并回溯</span><span class="ppt-scenario-playbook__rec">恢复：差错全部更正并复核</span></div><div class="ppt-scenario-playbook__scene"><b>集中投诉</b><span class="ppt-scenario-playbook__trig">触发：同类投诉 1 小时内超过 10 起</span><span class="ppt-scenario-playbook__act">处置：启动统一口径并升级</span><span class="ppt-scenario-playbook__rec">恢复：投诉量回落且口径发布</span></div></div><div class="ppt-scenario-playbook__foot"><b>演练</b><span>每半年演练一次，演练后更新触发信号和处置动作。</span></div></div>
```

## WA 协作约定卡

跨部门协作时大家约定怎么做、谁负责、什么时候生效、多久复核。适用：跨部门协作、减少扯皮、明确工作方式；不适用：只有单方承诺（用服务水平卡）、或约定没有复核。

```html
<div class="ppt-working-agreement"><div class="ppt-working-agreement__head"><b>协作约定</b><span>每条约定只由一个部门负责</span></div><div class="ppt-working-agreement__list"><div class="ppt-working-agreement__item"><span class="ppt-working-agreement__no">1</span><b>需求变更提前 3 个工作日提出</b><span class="ppt-working-agreement__dept">责任：业务部门</span><span class="ppt-working-agreement__from">生效：2026-01-01</span><span class="ppt-working-agreement__rev">复核：每季度</span></div><div class="ppt-working-agreement__item"><span class="ppt-working-agreement__no">2</span><b>审批意见 1 个工作日内给出</b><span class="ppt-working-agreement__dept">责任：风险岗</span><span class="ppt-working-agreement__from">生效：2026-01-01</span><span class="ppt-working-agreement__rev">复核：每季度</span></div><div class="ppt-working-agreement__item"><span class="ppt-working-agreement__no">3</span><b>上线窗口固定为周二、周四</b><span class="ppt-working-agreement__dept">责任：科技部</span><span class="ppt-working-agreement__from">生效：2026-03-01</span><span class="ppt-working-agreement__rev">复核：每半年</span></div><div class="ppt-working-agreement__item"><span class="ppt-working-agreement__no">4</span><b>异常 30 分钟内同步相关方</b><span class="ppt-working-agreement__dept">责任：运营岗</span><span class="ppt-working-agreement__from">生效：2026-03-01</span><span class="ppt-working-agreement__rev">复核：每半年</span></div></div><div class="ppt-working-agreement__foot"><b>变更方式</b><span>约定变更需双方部门负责人同意，并在例会上说明。</span></div></div>
```

## PW 制度豁免卡

哪件事暂时不按制度办、依据哪条、为什么、谁批的、什么时候到期。适用：制度豁免管理、临时变通、到期提醒；不适用：长期不按制度办（用制度修订）、或豁免没有期限。变体：--soon 标即将到期的豁免。

```html
<div class="ppt-policy-waiver"><div class="ppt-policy-waiver__head"><b>制度豁免</b><span>每条豁免都有条款、理由、审批人和到期日</span></div><div class="ppt-policy-waiver__list"><div class="ppt-policy-waiver__item"><b>小额业务免预审</b><span class="ppt-policy-waiver__clause">条款：预审管理办法第 8 条</span><span class="ppt-policy-waiver__why">理由：风险可控且量小</span><span class="ppt-policy-waiver__who">审批：分管领导</span><span class="ppt-policy-waiver__exp">到期：2026-12-31</span></div><div class="ppt-policy-waiver__item ppt-policy-waiver__item--soon"><b>夜间批量处理</b><span class="ppt-policy-waiver__clause">条款：变更管理办法第 5 条</span><span class="ppt-policy-waiver__why">理由：不影响客户</span><span class="ppt-policy-waiver__who">审批：科技部负责人</span><span class="ppt-policy-waiver__exp">到期：2026-06-30</span></div><div class="ppt-policy-waiver__item"><b>老客户沿用旧合同</b><span class="ppt-policy-waiver__clause">条款：合同管理办法第 12 条</span><span class="ppt-policy-waiver__why">理由：避免重签成本</span><span class="ppt-policy-waiver__who">审批：分管领导</span><span class="ppt-policy-waiver__exp">到期：2026-09-30</span></div></div><div class="ppt-policy-waiver__foot"><b>到期处理</b><span>到期前 30 天提醒；不续期的豁免自动失效，恢复按制度执行。</span></div></div>
```

## PT 流程分级表

流程按重要性怎么分级、谁负责、多久复核、文档要求是什么。适用：流程盘点、分级管理、确定管理投入；不适用：流程还没盘点（用流程指标卡）、或分级没有标准。变体：--core 核心 / --imp 重要 / --gen 一般。

```html
<div class="ppt-process-tier"><div class="ppt-process-tier__head"><b>流程分级</b><span>级别决定管理投入：复核频率和文档要求</span></div><div class="ppt-process-tier__list"><div class="ppt-process-tier__item"><span class="ppt-process-tier__tier ppt-process-tier__tier--core">核心</span><b>信贷审批</b><span class="ppt-process-tier__owner">分管领导</span><span class="ppt-process-tier__rev">复核：每季度</span><span class="ppt-process-tier__doc">文档：流程说明 + 作业指导书</span></div><div class="ppt-process-tier__item"><span class="ppt-process-tier__tier ppt-process-tier__tier--imp">重要</span><b>客户回访</b><span class="ppt-process-tier__owner">运营部</span><span class="ppt-process-tier__rev">复核：每半年</span><span class="ppt-process-tier__doc">文档：作业指导书</span></div><div class="ppt-process-tier__item"><span class="ppt-process-tier__tier ppt-process-tier__tier--gen">一般</span><b>资料补录</b><span class="ppt-process-tier__owner">运营岗</span><span class="ppt-process-tier__rev">复核：每年</span><span class="ppt-process-tier__doc">文档：操作手册</span></div></div><div class="ppt-process-tier__foot"><b>分级标准</b><span>直接面向客户或涉及资金风险的为核心流程，其余按影响范围定级。</span></div></div>
```

## RG 监管要求跟踪

监管提出了哪些要求、什么时候生效、涉及哪些流程、落实了没有。适用：合规管理、监管报送、整改跟踪；不适用：要求还没明确（用审计计划）、或没有对应流程。变体：--wait 标落实中。

```html
<div class="ppt-regulatory-tracker"><div class="ppt-regulatory-tracker__head"><b>监管要求</b><span>按生效日期排序，快到期的排在前面</span></div><div class="ppt-regulatory-tracker__list"><div class="ppt-regulatory-tracker__item"><b>大额交易报告</b><span class="ppt-regulatory-tracker__eff">生效：2026-01-01</span><span class="ppt-regulatory-tracker__proc">涉及：受理、审批</span><span class="ppt-regulatory-tracker__who">风险岗</span><span class="ppt-regulatory-tracker__state">已落实</span></div><div class="ppt-regulatory-tracker__item"><b>客户回访留痕</b><span class="ppt-regulatory-tracker__eff">生效：2026-07-01</span><span class="ppt-regulatory-tracker__proc">涉及：回访</span><span class="ppt-regulatory-tracker__who">运营岗</span><span class="ppt-regulatory-tracker__state ppt-regulatory-tracker__state--wait">落实中</span></div><div class="ppt-regulatory-tracker__item"><b>权限季度复核</b><span class="ppt-regulatory-tracker__eff">生效：2026-04-01</span><span class="ppt-regulatory-tracker__proc">涉及：审批</span><span class="ppt-regulatory-tracker__who">科技部</span><span class="ppt-regulatory-tracker__state">已落实</span></div></div><div class="ppt-regulatory-tracker__foot"><b>报送</b><span>落实情况每季度报送一次；生效前 60 天仍未落实的单独说明。</span></div></div>
```

## CC 决策委员会卡

一个委员会管什么、谁参加、怎么开、怎么表决。适用：委员会章程说明、决策授权、议事规则沟通；不适用：没有固定委员会（用决策请求卡）、或决策范围不清。

```html
<div class="ppt-committee-charter"><div class="ppt-committee-charter__head"><b>决策委员会</b><span>范围、成员、规则、方式四件事写清楚</span></div><div class="ppt-committee-charter__scope"><b>决策范围</b><span class="ppt-committee-charter__chip">500 万以上大额业务</span><span class="ppt-committee-charter__chip">制度豁免</span><span class="ppt-committee-charter__chip">跨部门资源协调</span></div><div class="ppt-committee-charter__row"><div class="ppt-committee-charter__card"><b>成员</b><div class="ppt-committee-charter__kv"><span>主任</span><b>分管行长</b></div><div class="ppt-committee-charter__kv"><span>成员</span><b>风险、运营、科技负责人</b></div><div class="ppt-committee-charter__kv"><span>列席</span><b>内控岗</b></div></div><div class="ppt-committee-charter__card"><b>议事规则</b><div class="ppt-committee-charter__kv"><span>频率</span><b>每月一次</b></div><div class="ppt-committee-charter__kv"><span>法定人数</span><b>2/3 以上</b></div><div class="ppt-committee-charter__kv"><span>材料</span><b>会前 3 个工作日送达</b></div></div><div class="ppt-committee-charter__card"><b>决策方式</b><div class="ppt-committee-charter__kv"><span>方式</span><b>记名表决</b></div><div class="ppt-committee-charter__kv"><span>回避</span><b>涉及本人事项回避</b></div><div class="ppt-committee-charter__kv"><span>留痕</span><b>纪要 + 决策日志</b></div></div></div><div class="ppt-committee-charter__foot"><b>生效</b><span>章程经委员会表决通过后生效，修订需重新表决。</span></div></div>
```

## TD 临时授权卡

谁把什么权限临时交给了谁、范围多大、期限多长。适用：休假代理、临时授权、权限交接；不适用：长期授权（用授权矩阵）、或授权没有期限。变体：--wait 标生效中。

```html
<div class="ppt-temp-delegation"><div class="ppt-temp-delegation__head"><b>临时授权</b><span>授权必须有范围和期限，到期自动回收</span></div><div class="ppt-temp-delegation__list"><div class="ppt-temp-delegation__item"><b>分管行长</b><span class="ppt-temp-delegation__arrow">→</span><b class="ppt-temp-delegation__to">风险部负责人</b><span class="ppt-temp-delegation__scope">范围：500 万以下审批</span><span class="ppt-temp-delegation__period">6 月 1 日 – 6 月 30 日</span><span class="ppt-temp-delegation__state ppt-temp-delegation__state--wait">生效中</span></div><div class="ppt-temp-delegation__item"><b>部门负责人</b><span class="ppt-temp-delegation__arrow">→</span><b class="ppt-temp-delegation__to">运营主管</b><span class="ppt-temp-delegation__scope">范围：回访模板审批</span><span class="ppt-temp-delegation__period">7 月 1 日 – 7 月 15 日</span><span class="ppt-temp-delegation__state">未生效</span></div><div class="ppt-temp-delegation__item"><b>分管行长</b><span class="ppt-temp-delegation__arrow">→</span><b class="ppt-temp-delegation__to">风险部负责人</b><span class="ppt-temp-delegation__scope">范围：制度豁免初审</span><span class="ppt-temp-delegation__period">1 月 1 日 – 3 月 31 日</span><span class="ppt-temp-delegation__state">已到期</span></div></div><div class="ppt-temp-delegation__foot"><b>回收</b><span>到期当天权限自动收回；需要延长的要重新走授权流程。</span></div></div>
```

## TH 授权额度阶梯

不同金额区间由谁审批、金额越大层级越高。适用：授权制度说明、审批权限沟通、额度调整；不适用：按事项类型而不是金额授权（用授权矩阵）、或只有一档。变体：条长按金额上限；--top 标最高档。

```html
<div class="ppt-approval-threshold"><div class="ppt-approval-threshold__head"><b>授权额度</b><span>条长是金额上限，金额越大审批层级越高</span></div><div class="ppt-approval-threshold__list"><div class="ppt-approval-threshold__item"><b>≤ 50 万</b><div class="ppt-approval-threshold__bar"><i style="--w:8%"></i></div><span class="ppt-approval-threshold__who">审批人：受理岗 + 风险岗</span></div><div class="ppt-approval-threshold__item"><b>50–200 万</b><div class="ppt-approval-threshold__bar"><i style="--w:28%"></i></div><span class="ppt-approval-threshold__who">审批人：部门负责人</span></div><div class="ppt-approval-threshold__item"><b>200–500 万</b><div class="ppt-approval-threshold__bar"><i style="--w:66%"></i></div><span class="ppt-approval-threshold__who">审批人：分管领导</span></div><div class="ppt-approval-threshold__item ppt-approval-threshold__item--top"><b>> 500 万</b><div class="ppt-approval-threshold__bar"><i style="--w:100%"></i></div><span class="ppt-approval-threshold__who">审批人：决策委员会</span></div></div><div class="ppt-approval-threshold__foot"><b>调整</b><span>额度调整需重新评估风险，并同步更新系统里的权限配置。</span></div></div>
```

## PS 范围边界卡

这次改造管什么、不管什么、边界怎么算。适用：项目范围说明、改造启动、避免范围蔓延；不适用：范围还没定（用议题清单）、或边界规则不明确。变体：--in 范围内 / --out 范围外。

```html
<div class="ppt-process-scope"><div class="ppt-process-scope__head"><b>范围边界</b><span>先写清楚不管什么，再写管什么</span></div><div class="ppt-process-scope__row"><div class="ppt-process-scope__col ppt-process-scope__col--in"><b>范围内</b><ul class="ppt-process-scope__list"><li class="ppt-process-scope__li"><i class="ppt-process-scope__mk ppt-process-scope__mk--yes"></i><span>50 万以上大额业务</span></li><li class="ppt-process-scope__li"><i class="ppt-process-scope__mk ppt-process-scope__mk--yes"></i><span>境内对公客户</span></li><li class="ppt-process-scope__li"><i class="ppt-process-scope__mk ppt-process-scope__mk--yes"></i><span>受理到放款全流程</span></li></ul></div><div class="ppt-process-scope__col ppt-process-scope__col--out"><b>范围外</b><ul class="ppt-process-scope__list"><li class="ppt-process-scope__li"><i class="ppt-process-scope__mk ppt-process-scope__mk--no"></i><span>50 万以下小额业务</span></li><li class="ppt-process-scope__li"><i class="ppt-process-scope__mk ppt-process-scope__mk--no"></i><span>境外业务</span></li><li class="ppt-process-scope__li"><i class="ppt-process-scope__mk ppt-process-scope__mk--no"></i><span>贷后管理与催收</span></li></ul></div></div><div class="ppt-process-scope__bound"><b>边界</b><span>金额以审批申请金额为准；一笔业务跨档时按高档处理。</span></div><div class="ppt-process-scope__foot"><b>变更</b><span>范围变更需重新评估影响，并同步更新进度与资源。</span></div></div>
```

## FL 表单清单

流程里要填哪些表单、谁填、必填多少项、归档到哪。适用：流程写实、系统建设、档案检查；不适用：表单还没设计（用标准作业卡）、或没有归档位置。

```html
<div class="ppt-form-list"><div class="ppt-form-list__head"><b>表单清单</b><span>每张表单写清谁填、填多少、存哪里</span></div><div class="ppt-form-list__list"><div class="ppt-form-list__item"><b>受理登记表</b><span class="ppt-form-list__step">环节：受理</span><span class="ppt-form-list__who">客户经理</span><span class="ppt-form-list__req">必填 12 项</span><span class="ppt-form-list__where">归档：业务系统</span></div><div class="ppt-form-list__item"><b>预审结论单</b><span class="ppt-form-list__step">环节：预审</span><span class="ppt-form-list__who">系统生成</span><span class="ppt-form-list__req">必填 8 项</span><span class="ppt-form-list__where">归档：审批系统</span></div><div class="ppt-form-list__item"><b>审批意见表</b><span class="ppt-form-list__step">环节：审批</span><span class="ppt-form-list__who">审批人</span><span class="ppt-form-list__req">必填 6 项</span><span class="ppt-form-list__where">归档：审批系统</span></div><div class="ppt-form-list__item"><b>回访记录表</b><span class="ppt-form-list__step">环节：回访</span><span class="ppt-form-list__who">客户经理</span><span class="ppt-form-list__req">必填 10 项</span><span class="ppt-form-list__where">归档：客服系统</span></div></div><div class="ppt-form-list__foot"><b>精简原则</b><span>能由系统带出的字段不让人填；必填项只保留判断必需的内容。</span></div></div>
```

## IF 接口清单

上下游之间交接什么、谁交给谁、多久内交。适用：跨岗位协作、交接标准、时效约定；不适用：同一岗位内部流转（用标准作业卡）、或没有交付物。

```html
<div class="ppt-interface-list"><div class="ppt-interface-list__head"><b>接口清单</b><span>每个接口写清交付物和时限</span></div><div class="ppt-interface-list__list"><div class="ppt-interface-list__item"><b>受理 → 预审</b><span class="ppt-interface-list__up">上游：受理岗</span><span class="ppt-interface-list__down">下游：风险岗</span><span class="ppt-interface-list__item2">交付物：业务资料包</span><span class="ppt-interface-list__limit">10 分钟</span></div><div class="ppt-interface-list__item"><b>预审 → 审批</b><span class="ppt-interface-list__up">上游：风险岗</span><span class="ppt-interface-list__down">下游：审批人</span><span class="ppt-interface-list__item2">交付物：预审结论</span><span class="ppt-interface-list__limit">即时</span></div><div class="ppt-interface-list__item"><b>审批 → 放款</b><span class="ppt-interface-list__up">上游：审批人</span><span class="ppt-interface-list__down">下游：运营岗</span><span class="ppt-interface-list__item2">交付物：审批意见</span><span class="ppt-interface-list__limit">2 小时</span></div><div class="ppt-interface-list__item"><b>放款 → 回访</b><span class="ppt-interface-list__up">上游：运营岗</span><span class="ppt-interface-list__down">下游：客户经理</span><span class="ppt-interface-list__item2">交付物：放款信息</span><span class="ppt-interface-list__limit">当日</span></div></div><div class="ppt-interface-list__foot"><b>交接要求</b><span>交付物不齐全，下游有权拒收并记录；拒收记录纳入月度分析。</span></div></div>
```

## AC 流程验收卡

新流程上线前要验哪些项、标准是什么、谁验、结果如何。适用：上线验收、改造结项、推广前确认；不适用：还在开发中（用行动项）、或验收标准不明确。变体：--wait 标未通过。

```html
<div class="ppt-process-acceptance"><div class="ppt-process-acceptance__head"><b>流程验收</b><span>每项验收都要有标准、方式和验收人</span></div><div class="ppt-process-acceptance__list"><div class="ppt-process-acceptance__item"><b>功能完整</b><span class="ppt-process-acceptance__std">标准：预审规则覆盖全部场景</span><span class="ppt-process-acceptance__how">方式：测试用例通过</span><span class="ppt-process-acceptance__who">产品组</span><span class="ppt-process-acceptance__state">通过</span></div><div class="ppt-process-acceptance__item"><b>时效达标</b><span class="ppt-process-acceptance__std">标准：单笔审批 ≤ 4 小时</span><span class="ppt-process-acceptance__how">方式：试运行数据</span><span class="ppt-process-acceptance__who">运营岗</span><span class="ppt-process-acceptance__state ppt-process-acceptance__state--wait">未通过</span></div><div class="ppt-process-acceptance__item"><b>留痕齐全</b><span class="ppt-process-acceptance__std">标准：每笔都有审批记录</span><span class="ppt-process-acceptance__how">方式：抽查 50 笔</span><span class="ppt-process-acceptance__who">内控岗</span><span class="ppt-process-acceptance__state">通过</span></div><div class="ppt-process-acceptance__item"><b>培训完成</b><span class="ppt-process-acceptance__std">标准：100% 人员通过考核</span><span class="ppt-process-acceptance__how">方式：考核记录</span><span class="ppt-process-acceptance__who">人力部</span><span class="ppt-process-acceptance__state">通过</span></div></div><div class="ppt-process-acceptance__foot"><b>放行规则</b><span>任一项未通过不得推广；整改后重新验收，不做口头放行。</span></div></div>
```

## CS 流程成本卡

跑这个流程一年要花多少钱、花在哪、单笔摊多少。适用：流程成本核算、改造收益评估、预算沟通；不适用：没有成本数据（用耗时构成）、或成本口径不一致。

```html
<div class="ppt-cost-cards"><div class="ppt-cost-cards__head"><b>流程成本</b><span>单笔成本 = 年成本 ÷ 年业务量</span></div><div class="ppt-cost-cards__row"><div class="ppt-cost-cards__cost"><b>人力</b><span class="ppt-cost-cards__amt">38 万元/年</span><span class="ppt-cost-cards__per">单笔 19 元/笔</span><span class="ppt-cost-cards__share">占 61%</span></div><div class="ppt-cost-cards__cost"><b>系统</b><span class="ppt-cost-cards__amt">12 万元/年</span><span class="ppt-cost-cards__per">单笔 6 元/笔</span><span class="ppt-cost-cards__share">占 19%</span></div><div class="ppt-cost-cards__cost"><b>差错处理</b><span class="ppt-cost-cards__amt">8 万元/年</span><span class="ppt-cost-cards__per">单笔 4 元/笔</span><span class="ppt-cost-cards__share">占 13%</span></div><div class="ppt-cost-cards__cost"><b>其他</b><span class="ppt-cost-cards__amt">4 万元/年</span><span class="ppt-cost-cards__per">单笔 2 元/笔</span><span class="ppt-cost-cards__share">占 7%</span></div></div><div class="ppt-cost-cards__foot"><b>口径</b><span>人力按投入工时折算，系统按年费与运维计，差错按返工与补偿计。</span></div></div>
```

## DO 流程文档清单

这个流程有哪些文档、谁维护、多久更新、放在哪。适用：文档管理、审计准备、新人上手；不适用：文档还没建立（用流程版本记录）、或没有责任人。变体：--old 标超过更新周期的文档。

```html
<div class="ppt-process-docs"><div class="ppt-process-docs__head"><b>文档清单</b><span>每份文档都要有责任人和更新频率</span></div><div class="ppt-process-docs__list"><div class="ppt-process-docs__item"><b>流程说明</b><span class="ppt-process-docs__owner">运营岗</span><span class="ppt-process-docs__freq">每半年</span><span class="ppt-process-docs__last">最近：2026-01</span><span class="ppt-process-docs__where">位置：知识库</span></div><div class="ppt-process-docs__item"><b>作业指导书</b><span class="ppt-process-docs__owner">运营岗</span><span class="ppt-process-docs__freq">每季度</span><span class="ppt-process-docs__last">最近：2026-03</span><span class="ppt-process-docs__where">位置：知识库</span></div><div class="ppt-process-docs__item"><b>操作手册</b><span class="ppt-process-docs__owner">科技部</span><span class="ppt-process-docs__freq">随版本</span><span class="ppt-process-docs__last">最近：2026-05</span><span class="ppt-process-docs__where">位置：系统帮助</span></div><div class="ppt-process-docs__item ppt-process-docs__item--old"><b>培训材料</b><span class="ppt-process-docs__owner">人力部</span><span class="ppt-process-docs__freq">每半年</span><span class="ppt-process-docs__last">最近：2025-12</span><span class="ppt-process-docs__where">位置：学习平台</span></div></div><div class="ppt-process-docs__foot"><b>更新规则</b><span>流程版本变化时同步更新文档；超过更新周期未更新的要说明原因。</span></div></div>
```

## CF 协作冲突点

哪些地方最容易出现分歧、涉及谁、什么表现、怎么解决。适用：跨部门协作改进、流程优化、减少扯皮；不适用：冲突已经发生（用分歧裁决卡）、或没有解决机制。

```html
<div class="ppt-conflict-points"><div class="ppt-conflict-points__head"><b>冲突点</b><span>把容易扯皮的地方提前写出来</span></div><div class="ppt-conflict-points__list"><div class="ppt-conflict-points__item"><b>需求变更时点</b><span class="ppt-conflict-points__dept">业务部门 × 科技部</span><span class="ppt-conflict-points__show">表现：上线前 1 天才提变更</span><span class="ppt-conflict-points__fix">机制：变更提前 3 个工作日</span></div><div class="ppt-conflict-points__item"><b>审批口径</b><span class="ppt-conflict-points__dept">风险岗 × 业务部门</span><span class="ppt-conflict-points__show">表现：同一业务两种判断</span><span class="ppt-conflict-points__fix">机制：统一预审规则并定期对齐</span></div><div class="ppt-conflict-points__item"><b>数据口径</b><span class="ppt-conflict-points__dept">运营岗 × 财务部</span><span class="ppt-conflict-points__show">表现：报表数字对不上</span><span class="ppt-conflict-points__fix">机制：统一指标定义与取数口径</span></div></div><div class="ppt-conflict-points__foot"><b>预防</b><span>每个冲突点都要有机制，机制失效时回到分歧裁决流程。</span></div></div>
```

## ED 外部依赖卡

流程依赖哪些外部系统或机构、响应多快、断了怎么办。适用：风险评估、应急预案、供应商管理；不适用：内部系统依赖（用系统触点）、或没有替代方案。

```html
<div class="ppt-external-dependency"><div class="ppt-external-dependency__head"><b>外部依赖</b><span>每项依赖都要有替代方案</span></div><div class="ppt-external-dependency__list"><div class="ppt-external-dependency__item"><b>征信系统</b><span class="ppt-external-dependency__what">依赖：客户征信查询</span><span class="ppt-external-dependency__resp">实时</span><span class="ppt-external-dependency__alt">替代：人工核查</span><span class="ppt-external-dependency__risk">风险：查询失败则转人工</span></div><div class="ppt-external-dependency__item"><b>短信平台</b><span class="ppt-external-dependency__what">依赖：审批结果通知</span><span class="ppt-external-dependency__resp">5 分钟</span><span class="ppt-external-dependency__alt">替代：电话通知</span><span class="ppt-external-dependency__risk">风险：延迟影响客户体验</span></div><div class="ppt-external-dependency__item"><b>影像系统</b><span class="ppt-external-dependency__what">依赖：合同归档</span><span class="ppt-external-dependency__resp">当日</span><span class="ppt-external-dependency__alt">替代：本地暂存</span><span class="ppt-external-dependency__risk">风险：归档延迟影响留痕</span></div></div><div class="ppt-external-dependency__foot"><b>监控</b><span>每月统计外部依赖的可用率，低于约定水平的要约谈供应商。</span></div></div>
```

## SN 相关方诉求卡

各相关方想要什么、担心什么、我们怎么回应。适用：方案沟通、变革管理、争取支持；不适用：诉求已经统一（用共识分布条）、或没有回应。

```html
<div class="ppt-stakeholder-needs"><div class="ppt-stakeholder-needs__head"><b>相关方诉求</b><span>诉求和顾虑要一起写，回应要具体</span></div><div class="ppt-stakeholder-needs__list"><div class="ppt-stakeholder-needs__item"><b>业务部门</b><span class="ppt-stakeholder-needs__need">诉求：审批更快</span><span class="ppt-stakeholder-needs__worry">顾虑：权限下放后风险失控</span><span class="ppt-stakeholder-needs__reply">回应：分档授权 + 事后抽查</span></div><div class="ppt-stakeholder-needs__item"><b>风险部门</b><span class="ppt-stakeholder-needs__need">诉求：风险可控</span><span class="ppt-stakeholder-needs__worry">顾虑：提速导致审核变浅</span><span class="ppt-stakeholder-needs__reply">回应：预审规则前置</span></div><div class="ppt-stakeholder-needs__item"><b>客户</b><span class="ppt-stakeholder-needs__need">诉求：少跑一次</span><span class="ppt-stakeholder-needs__worry">顾虑：线上信息不安全</span><span class="ppt-stakeholder-needs__reply">回应：明确信息用途与留存期限</span></div><div class="ppt-stakeholder-needs__item"><b>科技部</b><span class="ppt-stakeholder-needs__need">诉求：改动可控</span><span class="ppt-stakeholder-needs__worry">顾虑：频繁变更影响稳定</span><span class="ppt-stakeholder-needs__reply">回应：固定上线窗口</span></div></div><div class="ppt-stakeholder-needs__foot"><b>沟通</b><span>回应内容要写进方案，并在评审会上逐条确认。</span></div></div>
```

## LL 经验教训卡

过去踩过什么坑、怎么应对、已经用在了哪里。适用：复盘沉淀、方案制定、避免重复踩坑；不适用：教训还没提炼（用决策复盘）、或没有落到具体方案。

```html
<div class="ppt-lessons-learned"><div class="ppt-lessons-learned__head"><b>经验教训</b><span>每条教训都要落到具体方案上</span></div><div class="ppt-lessons-learned__list"><div class="ppt-lessons-learned__item"><b>试点样本不能只选配合度高的</b><span class="ppt-lessons-learned__src">来源：试点复盘</span><span class="ppt-lessons-learned__act">应对：样本覆盖大额与新客户</span><span class="ppt-lessons-learned__used">已用于：第 2 波推广方案</span></div><div class="ppt-lessons-learned__item"><b>上线前必须验证回滚</b><span class="ppt-lessons-learned__src">来源：故障复盘</span><span class="ppt-lessons-learned__act">应对：回滚演练纳入上线检查</span><span class="ppt-lessons-learned__used">已用于：发布检查清单</span></div><div class="ppt-lessons-learned__item"><b>口径不统一会拖慢审批</b><span class="ppt-lessons-learned__src">来源：超时分析</span><span class="ppt-lessons-learned__act">应对：预审规则统一并公示</span><span class="ppt-lessons-learned__used">已用于：预审规则 v2</span></div></div><div class="ppt-lessons-learned__foot"><b>沉淀方式</b><span>教训进入知识库；新方案立项时逐条对照，适用的直接采用。</span></div></div>
```

## CE 易错点卡

每个环节最容易错在哪、错了会怎样、怎么预防。适用：新人培训、质量管理、流程防错；不适用：错误已经发生（用问题清单）、或预防手段不可执行。

```html
<div class="ppt-common-errors"><div class="ppt-common-errors__head"><b>易错点</b><span>每个环节只写最容易犯的那一个错</span></div><div class="ppt-common-errors__row"><div class="ppt-common-errors__err"><b>受理</b><span class="ppt-common-errors__what">资料未核对就录入</span><span class="ppt-common-errors__res">后果：后续审批全部返工</span><span class="ppt-common-errors__prev">预防：受理清单逐项核对 + 系统必填校验</span></div><div class="ppt-common-errors__err"><b>审批</b><span class="ppt-common-errors__what">意见只写“同意”</span><span class="ppt-common-errors__res">后果：无法追溯判断依据</span><span class="ppt-common-errors__prev">预防：意见模板必填理由 + 月度抽查</span></div><div class="ppt-common-errors__err"><b>回访</b><span class="ppt-common-errors__what">回访超期</span><span class="ppt-common-errors__res">后果：客户投诉与合规风险</span><span class="ppt-common-errors__prev">预防：到期自动提醒 + 周报通报</span></div></div><div class="ppt-common-errors__foot"><b>检查</b><span>预防手段每月抽查一次，失效的及时调整。</span></div></div>
```

## RN 资源需求卡

推进这件事需要什么资源、用来做什么、要多少、什么时候到位。适用：项目启动、资源协调、预算沟通；不适用：资源已经到位（用行动项）、或需求还没测算。变体：--wait 标待协调。

```html
<div class="ppt-resource-needs"><div class="ppt-resource-needs__head"><b>资源需求</b><span>每项资源写清用途、数量和到位时间</span></div><div class="ppt-resource-needs__list"><div class="ppt-resource-needs__item"><b>开发人力</b><span class="ppt-resource-needs__use">用途：预审规则开发</span><span class="ppt-resource-needs__qty">2 人 × 4 周</span><span class="ppt-resource-needs__by">到位：7 月 1 日</span><span class="ppt-resource-needs__state">已确认</span></div><div class="ppt-resource-needs__item"><b>测试环境</b><span class="ppt-resource-needs__use">用途：规则验证</span><span class="ppt-resource-needs__qty">1 套</span><span class="ppt-resource-needs__by">到位：6 月 20 日</span><span class="ppt-resource-needs__state ppt-resource-needs__state--wait">待协调</span></div><div class="ppt-resource-needs__item"><b>培训场地</b><span class="ppt-resource-needs__use">用途：全员培训</span><span class="ppt-resource-needs__qty">2 场</span><span class="ppt-resource-needs__by">到位：7 月 15 日</span><span class="ppt-resource-needs__state">已确认</span></div></div><div class="ppt-resource-needs__foot"><b>协调</b><span>待协调的资源在周例会上盯办，到位时间变了要同步更新进度。</span></div></div>
```

## SE 敏感因素卡

哪些前提一变结论就跟着变、变多少、决策还稳不稳。适用：决策稳健性检验、方案压力测试、预案准备；不适用：前提已经验证（用假设验证卡）、或没有可比较的变化。变体：--high 标敏感因素。

```html
<div class="ppt-sensitivity"><div class="ppt-sensitivity__head"><b>敏感因素</b><span>先看前提变化会不会推翻结论</span></div><div class="ppt-sensitivity__list"><div class="ppt-sensitivity__item"><b>试点达标率</b><span class="ppt-sensitivity__chg">变化：从 90% 降到 70%</span><span class="ppt-sensitivity__impact">影响：扩大试点的前提不成立</span><span class="ppt-sensitivity__rob ppt-sensitivity__rob--high">敏感</span></div><div class="ppt-sensitivity__item"><b>大额业务占比</b><span class="ppt-sensitivity__chg">变化：从 20% 升到 35%</span><span class="ppt-sensitivity__impact">影响：分档线需要上调</span><span class="ppt-sensitivity__rob ppt-sensitivity__rob--high">敏感</span></div><div class="ppt-sensitivity__item"><b>系统改造工期</b><span class="ppt-sensitivity__chg">变化：从 4 周延到 8 周</span><span class="ppt-sensitivity__impact">影响：上线顺延，不影响结论</span><span class="ppt-sensitivity__rob">不敏感</span></div><div class="ppt-sensitivity__item"><b>培训成本</b><span class="ppt-sensitivity__chg">变化：增加 30%</span><span class="ppt-sensitivity__impact">影响：收益下降，不改变方向</span><span class="ppt-sensitivity__rob">不敏感</span></div></div><div class="ppt-sensitivity__foot"><b>应对</b><span>敏感因素要设监控指标，触及阈值时重新评估决策。</span></div></div>
```

## KB 关键岗位备份

关键岗位有没有备份人、交叉培训做没做、是不是单点。适用：人员风险排查、休假安排、连续性管理；不适用：岗位不关键（用技能矩阵）、或备份人已确认。变体：--single 标单点岗位。

```html
<div class="ppt-key-role-backup"><div class="ppt-key-role-backup__head"><b>关键岗位备份</b><span>没有备份人的岗位就是单点</span></div><div class="ppt-key-role-backup__list"><div class="ppt-key-role-backup__item"><b>审批岗</b><span class="ppt-key-role-backup__main">主岗：张伟</span><span class="ppt-key-role-backup__backup">备份：李娜</span><span class="ppt-key-role-backup__train">交叉培训：已完成</span><span class="ppt-key-role-backup__state">已备份</span></div><div class="ppt-key-role-backup__item ppt-key-role-backup__item--single"><b>预审规则维护</b><span class="ppt-key-role-backup__main">主岗：王强</span><span class="ppt-key-role-backup__backup">备份：—</span><span class="ppt-key-role-backup__train">交叉培训：未安排</span><span class="ppt-key-role-backup__state ppt-key-role-backup__state--wait">单点</span></div><div class="ppt-key-role-backup__item"><b>回访主管</b><span class="ppt-key-role-backup__main">主岗：陈静</span><span class="ppt-key-role-backup__backup">备份：赵敏</span><span class="ppt-key-role-backup__train">交叉培训：进行中</span><span class="ppt-key-role-backup__state ppt-key-role-backup__state--wait">培训中</span></div></div><div class="ppt-key-role-backup__foot"><b>要求</b><span>关键岗位必须有备份人并完成交叉培训；单点岗位限期整改。</span></div></div>
```

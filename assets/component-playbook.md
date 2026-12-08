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

突出一个指标的当前数值及有依据的涨跌方向。上方为红色数值，↑ / ↓ 自动紧跟在数值右侧，留少量间距；下方为深色指标名。圆环、数值与标签不随方向翻转，不添加额外 SVG 或箭头节点。

```html
<div class="ppt-metric-ring ppt-metric-ring--down">
<div class="ppt-metric-ring__dial">
<span class="ppt-metric-ring__label">不良贷款率</span>
<span class="ppt-metric-ring__value">约1.3%</span>
</div>
<div class="ppt-metric-ring__caption">不良贷款率稳步下降</div>
</div>
```

上升时改为 `ppt-metric-ring--up`，并同步比较说明。`__value` 只填数值及必要的单位、约数修饰，指标名称只填在 `__label`；保留真实口径，不因箭头挤占空间删掉“约”或改换单位。箭头位置与间距由库 CSS 统一负责。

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

变体：份额条 —— 段宽 `--w` 写数值（35 = 35%），图例写「名称 + 数值」，合计 100%。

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

<!-- 流程与决策组件（C82–C181 中保留的 19 个）：与上面的正式组件同级，先按「适用 / 不适用」选型，再照抄骨架替换文字。 -->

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

## IO 投入产出链

每一步的产出是什么、靠什么交接物串到下一步。适用：交接物不全、上下游对不上口径时；不适用：没有明确交付物（用责任链）、或交接物超过 3 种。

```html
<div class="ppt-io-chain"><div class="ppt-io-chain__head"><b>投入产出</b><span>每一步的产出就是下一步的输入</span></div><div class="ppt-io-chain__row"><div class="ppt-io-chain__step"><b>受理</b><span class="ppt-io-chain__act">核对资料</span></div><div class="ppt-io-chain__out"><b>申请单</b><span>交接物</span></div><div class="ppt-io-chain__step"><b>审批</b><span class="ppt-io-chain__act">合规判断</span></div><div class="ppt-io-chain__out"><b>审批意见</b><span>交接物</span></div><div class="ppt-io-chain__step"><b>放款</b><span class="ppt-io-chain__act">执行放款</span></div></div><div class="ppt-io-chain__foot"><b>最终产出</b><span>借据与回单，归档后进入回访。</span></div></div>
```

## AH 审批链

一个事项要过几级审批、每级谁批、时限多长。适用：审批层级不清、授权边界模糊时；不适用：只有一级审批（用流程图）、或审批人不固定。变体：--wait 标待审节点。

```html
<div class="ppt-approval-chain"><div class="ppt-approval-chain__head"><b>审批链</b><span>金额越大，需要过的层级越多</span></div><div class="ppt-approval-chain__list"><div class="ppt-approval-chain__item"><span class="ppt-approval-chain__no">1</span><b>受理岗</b><span class="ppt-approval-chain__who">客户经理</span><span class="ppt-approval-chain__limit">2 小时内</span><span class="ppt-approval-chain__state">已通过</span></div><div class="ppt-approval-chain__item"><span class="ppt-approval-chain__no">2</span><b>风险岗</b><span class="ppt-approval-chain__who">风险经理</span><span class="ppt-approval-chain__limit">1 个工作日</span><span class="ppt-approval-chain__state ppt-approval-chain__state--wait">待审</span></div><div class="ppt-approval-chain__item"><span class="ppt-approval-chain__no">3</span><b>分管领导</b><span class="ppt-approval-chain__who">分管行长</span><span class="ppt-approval-chain__limit">2 个工作日</span><span class="ppt-approval-chain__state">未开始</span></div></div><div class="ppt-approval-chain__foot"><b>超时规则</b><span>任一节点超时，自动升级到上一级并提醒审批人。</span></div></div>
```

## IL 问题清单

当前有哪些问题、多严重、谁在处理。适用：问题管理、例会通报、专项整改前盘点时；不适用：问题还在排查（用鱼骨图）、或没有负责人。变体：--high 高优先级；--mid 中优先级。

```html
<div class="ppt-issue-list"><div class="ppt-issue-list__head"><b>问题清单</b><span>按严重程度排序，高优先级先处理</span></div><div class="ppt-issue-list__list"><div class="ppt-issue-list__item ppt-issue-list__item--high"><span class="ppt-issue-list__sev">高</span><b>审批超时</b><span class="ppt-issue-list__desc">大额业务集中在月末</span><span class="ppt-issue-list__who">风险岗</span><span class="ppt-issue-list__state ppt-issue-list__state--wait">处理中</span></div><div class="ppt-issue-list__item ppt-issue-list__item--high"><span class="ppt-issue-list__sev">高</span><b>重复录入</b><span class="ppt-issue-list__desc">两套系统各录一次</span><span class="ppt-issue-list__who">产品组</span><span class="ppt-issue-list__state ppt-issue-list__state--wait">处理中</span></div><div class="ppt-issue-list__item ppt-issue-list__item--mid"><span class="ppt-issue-list__sev">中</span><b>回访不及时</b><span class="ppt-issue-list__desc">放款后 3 日未回访</span><span class="ppt-issue-list__who">运营岗</span><span class="ppt-issue-list__state">已解决</span></div></div><div class="ppt-issue-list__foot"><b>处理原则</b><span>高优先级问题 3 个工作日内给出方案，逾期进升级阶梯。</span></div></div>
```

## TF 工单流转

每张工单在哪个队列、还剩多少时间、会不会超时。适用：运营监控、超时预警、队列负载分析时；不适用：工单已全部完成（用结果页）、或没有时限要求。变体：--wait 标处理中或超时。

```html
<div class="ppt-ticket-flow"><div class="ppt-ticket-flow__head"><b>工单流转</b><span>每张工单只在一个队列里排队，条长是剩余时间</span></div><div class="ppt-ticket-flow__list"><div class="ppt-ticket-flow__item"><span class="ppt-ticket-flow__no">A102</span><b>额度调整</b><span class="ppt-ticket-flow__queue">风险队列</span><div class="ppt-ticket-flow__sla"><span>剩余 2 小时</span><div class="ppt-ticket-flow__bar"><i style="--w:40%"></i></div></div><span class="ppt-ticket-flow__state ppt-ticket-flow__state--wait">处理中</span></div><div class="ppt-ticket-flow__item"><span class="ppt-ticket-flow__no">A103</span><b>资料补录</b><span class="ppt-ticket-flow__queue">运营队列</span><div class="ppt-ticket-flow__sla"><span>剩余 6 小时</span><div class="ppt-ticket-flow__bar"><i style="--w:75%"></i></div></div><span class="ppt-ticket-flow__state ppt-ticket-flow__state--wait">处理中</span></div><div class="ppt-ticket-flow__item"><span class="ppt-ticket-flow__no">A104</span><b>利率变更</b><span class="ppt-ticket-flow__queue">风险队列</span><div class="ppt-ticket-flow__sla"><span>已超时 1 小时</span><div class="ppt-ticket-flow__bar"><i style="--w:100%"></i></div></div><span class="ppt-ticket-flow__state ppt-ticket-flow__state--wait">超时</span></div></div><div class="ppt-ticket-flow__foot"><b>超时处理</b><span>剩余不足 1 小时自动提醒处理人，超时后进入升级阶梯。</span></div></div>
```

## RM RACI 矩阵

每项活动由谁执行、谁负责、谁咨询、谁知情。适用：职责分工不清、多方协作的事项；不适用：只有一个人做的事（用责任链）、或角色超过 6 个。变体：A 标负责，R 标执行。

```html
<div class="ppt-raci-matrix"><div class="ppt-raci-matrix__head"><b>RACI</b><span>R 执行 · A 负责 · C 咨询 · I 知情</span></div><div class="ppt-raci-matrix__grid"><div class="ppt-raci-matrix__row ppt-raci-matrix__row--head"><span class="ppt-raci-matrix__corner">活动 / 角色</span><span class="ppt-raci-matrix__col">客户经理</span><span class="ppt-raci-matrix__col">风险岗</span><span class="ppt-raci-matrix__col">运营岗</span><span class="ppt-raci-matrix__col">分管领导</span></div><div class="ppt-raci-matrix__row"><b class="ppt-raci-matrix__name">受理</b><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--r">R</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--c">C</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--a">A</span></div><div class="ppt-raci-matrix__row"><b class="ppt-raci-matrix__name">审批</b><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--c">C</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--r">R</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--a">A</span></div><div class="ppt-raci-matrix__row"><b class="ppt-raci-matrix__name">放款</b><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--c">C</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--r">R</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--a">A</span></div><div class="ppt-raci-matrix__row"><b class="ppt-raci-matrix__name">回访</b><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--r">R</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--i">I</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--c">C</span><span class="ppt-raci-matrix__cell ppt-raci-matrix__cell--a">A</span></div></div><div class="ppt-raci-matrix__foot"><b>原则</b><span>每行只有一个 A；A 可以不等于 R，但必须只有一位。</span></div></div>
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
<div class="ppt-priority-matrix"><div class="ppt-priority-matrix__head"><b>优先级矩阵</b><span>按覆盖、影响、投入三项定优先级</span></div><div class="ppt-priority-matrix__grid"><div class="ppt-priority-matrix__row ppt-priority-matrix__row--head"><span class="ppt-priority-matrix__corner">举措 / 维度</span><span class="ppt-priority-matrix__col">覆盖</span><span class="ppt-priority-matrix__col">影响</span><span class="ppt-priority-matrix__col">投入</span><span class="ppt-priority-matrix__col">优先级</span></div><div class="ppt-priority-matrix__row"><b class="ppt-priority-matrix__name">统一受理入口</b><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--mid">中</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--p0">P0</span></div><div class="ppt-priority-matrix__row"><b class="ppt-priority-matrix__name">自动留痕</b><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--mid">中</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--low">低</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--p1">P1</span></div><div class="ppt-priority-matrix__row"><b class="ppt-priority-matrix__name">回访模板</b><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--low">低</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--low">低</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--p1">P1</span></div><div class="ppt-priority-matrix__row"><b class="ppt-priority-matrix__name">网点改造</b><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--mid">中</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--mid">中</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--high">高</span><span class="ppt-priority-matrix__cell ppt-priority-matrix__cell--p2">P2</span></div></div><div class="ppt-priority-matrix__foot"><b>规则</b><span>两项为高且投入不高记 P0；投入为高至少降一档。</span></div></div>
```

## CO 条件路由

一个判断点按条件分成几条分支、每条分支去哪里。适用：流程里有条件分支、需要把判断规则写清楚时；不适用：没有分支（用流程图）、或条件无法事先确定。

```html
<div class="ppt-conditional-route"><div class="ppt-conditional-route__head"><b>条件路由</b><span>同一个判断点，条件不同去向不同</span></div><div class="ppt-conditional-route__body"><div class="ppt-conditional-route__check"><b>判断</b><span>资料是否齐全？</span></div><div class="ppt-conditional-route__routes"><div class="ppt-conditional-route__route"><span class="ppt-conditional-route__if">齐全</span><b>自动审批</b><span class="ppt-conditional-route__then">系统直接进入放款</span></div><div class="ppt-conditional-route__route"><span class="ppt-conditional-route__if">缺 1 项</span><b>人工补录</b><span class="ppt-conditional-route__then">客户经理联系客户补齐</span></div><div class="ppt-conditional-route__route"><span class="ppt-conditional-route__if">缺 2 项以上</span><b>退回</b><span class="ppt-conditional-route__then">通知客户重新提交</span></div></div></div><div class="ppt-conditional-route__foot"><b>规则</b><span>条件必须互斥且穷尽，避免出现无法归类的中间状态。</span></div></div>
```

## PA 并行审批

一份申请要同时送哪些部门会签、多久能汇齐。适用：多部门会签、并行审批、缩短串行等待时；不适用：只有一个部门审批（用审批链）、或必须串行。

```html
<div class="ppt-parallel-approval"><div class="ppt-parallel-approval__head"><b>并行审批</b><span>一次发起、同时会签，意见齐全后再汇总</span></div><div class="ppt-parallel-approval__body"><div class="ppt-parallel-approval__start"><b>发起申请</b><span>提交后同时送 3 个部门</span></div><div class="ppt-parallel-approval__lanes"><div class="ppt-parallel-approval__lane"><b>风险部</b><span>合规意见 · 2 个工作日</span></div><div class="ppt-parallel-approval__lane"><b>财务部</b><span>预算核对 · 1 个工作日</span></div><div class="ppt-parallel-approval__lane"><b>科技部</b><span>系统影响 · 3 个工作日</span></div></div><div class="ppt-parallel-approval__end"><b>汇总决策</b><span>三方意见齐全后进入审批</span></div></div><div class="ppt-parallel-approval__foot"><b>结论</b><span>并行会签把串行的 6 个工作日压到 3 个工作日。</span></div></div>
```

## CN 灰度发布

分几批放量、每批放多少、观察什么。适用：系统发布、策略上线、降低变更风险；不适用：一次性全量发布（用发布计划）、或无法分批。变体：条长按放量比例。

```html
<div class="ppt-canary-release"><div class="ppt-canary-release__head"><b>灰度发布</b><span>条长是放量比例，每批观察达标才放下一批</span></div><div class="ppt-canary-release__row"><div class="ppt-canary-release__step"><span class="ppt-canary-release__stage">灰度 1</span><div class="ppt-canary-release__main"><b class="ppt-canary-release__pct">1%</b><span class="ppt-canary-release__obs">观察：错误率 · 投诉量</span></div><div class="ppt-canary-release__bar"><i style="--w:1%"></i></div><span class="ppt-canary-release__pin">时长：2 天</span></div><div class="ppt-canary-release__step"><span class="ppt-canary-release__stage">灰度 2</span><div class="ppt-canary-release__main"><b class="ppt-canary-release__pct">10%</b><span class="ppt-canary-release__obs">观察：错误率 · 时延</span></div><div class="ppt-canary-release__bar"><i style="--w:10%"></i></div><span class="ppt-canary-release__pin">时长：2 天</span></div><div class="ppt-canary-release__step"><span class="ppt-canary-release__stage">灰度 3</span><div class="ppt-canary-release__main"><b class="ppt-canary-release__pct">50%</b><span class="ppt-canary-release__obs">观察：错误率 · 转化</span></div><div class="ppt-canary-release__bar"><i style="--w:50%"></i></div><span class="ppt-canary-release__pin">时长：3 天</span></div><div class="ppt-canary-release__step"><span class="ppt-canary-release__stage">全量</span><div class="ppt-canary-release__main"><b class="ppt-canary-release__pct">100%</b><span class="ppt-canary-release__obs">观察：全量监控</span></div><div class="ppt-canary-release__bar"><i style="--w:100%"></i></div><span class="ppt-canary-release__pin">时长：持续</span></div></div><div class="ppt-canary-release__foot"><b>放量规则</b><span>任一批指标不达标，立即停止放量并评估回滚。</span></div></div>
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

## PK 流程指标卡

流程的关键指标是什么、目标多少、现在多少、达标没有。适用：流程例会、月度复盘、改进效果跟踪；不适用：指标没有目标值（用指标趋势环）、或数据不可靠。变体：--wait 标未达标。

```html
<div class="ppt-process-kpi"><div class="ppt-process-kpi__head"><b>流程指标</b><span>目标、当前值和趋势放在一起看</span></div><div class="ppt-process-kpi__list"><div class="ppt-process-kpi__item"><b>审批时效</b><span class="ppt-process-kpi__target">目标 ≤ 4 小时</span><span class="ppt-process-kpi__cur">5.2 小时</span><span class="ppt-process-kpi__trend">↑</span><span class="ppt-process-kpi__state ppt-process-kpi__state--wait">未达标</span></div><div class="ppt-process-kpi__item"><b>一次通过率</b><span class="ppt-process-kpi__target">目标 ≥ 90%</span><span class="ppt-process-kpi__cur">92%</span><span class="ppt-process-kpi__trend">↑</span><span class="ppt-process-kpi__state">达标</span></div><div class="ppt-process-kpi__item"><b>回访及时率</b><span class="ppt-process-kpi__target">目标 ≥ 95%</span><span class="ppt-process-kpi__cur">88%</span><span class="ppt-process-kpi__trend">↓</span><span class="ppt-process-kpi__state ppt-process-kpi__state--wait">未达标</span></div><div class="ppt-process-kpi__item"><b>差错率</b><span class="ppt-process-kpi__target">目标 ≤ 1%</span><span class="ppt-process-kpi__cur">0.6%</span><span class="ppt-process-kpi__trend">↓</span><span class="ppt-process-kpi__state">达标</span></div></div><div class="ppt-process-kpi__foot"><b>更新频率</b><span>每月更新一次；连续两个月未达标的指标要进整改台账。</span></div></div>
```

<!-- 数据与结构组件（C192 等 12 个，2026-12-03 入库）：与上面的正式组件同级。 -->

## GO 目标达成条

目标定在哪、实际到哪、差多少。适用：看指标达成时；不适用：没有明确目标值。

```html
<div class="ppt-goal-attain"><div class="ppt-goal-attain__head"><b>目标达成条</b><span>红条：实际；竖线：目标；粗体：达成率</span></div><div class="ppt-goal-attain__main"><div class="ppt-goal-attain__item"><b>自动化率</b><div class="ppt-goal-attain__bar"><i style="--w:70%"></i><em class="ppt-goal-attain__tgt" style="--t:90%"></em></div><span class="ppt-goal-attain__v">78%</span><span class="ppt-goal-attain__m">70% / 90% · 差20pt</span></div><div class="ppt-goal-attain__item"><b>及时率</b><div class="ppt-goal-attain__bar"><i style="--w:55%"></i><em class="ppt-goal-attain__tgt" style="--t:95%"></em></div><span class="ppt-goal-attain__v">58%</span><span class="ppt-goal-attain__m">55% / 95% · 差40pt</span></div><div class="ppt-goal-attain__item"><b>线上占比</b><div class="ppt-goal-attain__bar"><i style="--w:12%"></i><em class="ppt-goal-attain__tgt" style="--t:100%"></em></div><span class="ppt-goal-attain__v">12%</span><span class="ppt-goal-attain__m">12% / 100% · 差88pt</span></div><div class="ppt-goal-attain__item"><b>覆盖率</b><div class="ppt-goal-attain__bar"><i style="--w:40%"></i><em class="ppt-goal-attain__tgt" style="--t:80%"></em></div><span class="ppt-goal-attain__v">50%</span><span class="ppt-goal-attain__m">40% / 80% · 差40pt</span></div></div><div class="ppt-goal-attain__foot"><b>规则</b><span>末列为实际 / 目标，差值用百分点；达成率四舍五入。</span></div></div>
```

## GS 目标分解条

总目标怎么分到各分项。适用：目标横向分解时；不适用：目标只有一层。

```html
<div class="ppt-goal-split"><div class="ppt-goal-split__head"><b>目标分解条</b><span>示意：红字为目标，末列为实际与范围</span></div><div class="ppt-goal-split__main"><div class="ppt-goal-split__root"><b>总目标</b><span class="ppt-goal-split__d">合计 3,125 件</span></div><div class="ppt-goal-split__branches"><div class="ppt-goal-split__item"><b>一组</b><span class="ppt-goal-split__v">510 件</span><span class="ppt-goal-split__d">实际 460 件 · 东区</span></div><div class="ppt-goal-split__item"><b>二组</b><span class="ppt-goal-split__v">430 件</span><span class="ppt-goal-split__d">实际 400 件 · 南区</span></div><div class="ppt-goal-split__item"><b>三组</b><span class="ppt-goal-split__v">1,280 件</span><span class="ppt-goal-split__d">实际 1,100 件 · 西区</span></div><div class="ppt-goal-split__item"><b>四组</b><span class="ppt-goal-split__v">905 件</span><span class="ppt-goal-split__d">实际 800 件 · 北区</span></div></div></div><div class="ppt-goal-split__foot"><b>规则</b><span>分项目标加总应等于总目标，口径保持一致。</span></div></div>
```

## VR 数值排名条

谁高谁低、差多少。适用：按数值排名时；不适用：只比较序位、不需要数值。

```html
<div class="ppt-value-rank"><div class="ppt-value-rank__head"><b>数值排名条</b><span>读法：谁高谁低、差多少</span></div><div class="ppt-value-rank__main"><div class="ppt-value-rank__item"><span class="ppt-value-rank__n">1</span><b>战略规划部</b><div class="ppt-value-rank__bar"><i style="--w:100%"></i></div><span class="ppt-value-rank__v">1,120</span></div><div class="ppt-value-rank__item"><span class="ppt-value-rank__n">2</span><b>审计部</b><div class="ppt-value-rank__bar"><i style="--w:86%"></i></div><span class="ppt-value-rank__v">960</span></div><div class="ppt-value-rank__item"><span class="ppt-value-rank__n">3</span><b>运营管理部</b><div class="ppt-value-rank__bar"><i style="--w:81%"></i></div><span class="ppt-value-rank__v">905</span></div><div class="ppt-value-rank__item"><span class="ppt-value-rank__n">4</span><b>财务会计部</b><div class="ppt-value-rank__bar"><i style="--w:73%"></i></div><span class="ppt-value-rank__v">820</span></div><div class="ppt-value-rank__item"><span class="ppt-value-rank__n">5</span><b>数据管理部</b><div class="ppt-value-rank__bar"><i style="--w:26%"></i></div><span class="ppt-value-rank__v">290</span></div></div><div class="ppt-value-rank__foot"><b>规则</b><span>排名只看同一口径、同一时点的数值。</span></div></div>
```

## GP 差距条

比基准高还是低、差多少。适用：与基准比较差距时；不适用：没有基准值。

```html
<div class="ppt-gap-bar"><div class="ppt-gap-bar__head"><b>差距条</b><span>读法：比基准高还是低、差多少</span></div><div class="ppt-gap-bar__main"><div class="ppt-gap-bar__item"><b>净息差</b><div class="ppt-gap-bar__bar"><i class="ppt-gap-bar__neg" style="--w:30"></i></div><span class="ppt-gap-bar__v">−15%</span><span class="ppt-gap-bar__m">基准 2.0%</span></div><div class="ppt-gap-bar__item"><b>成本收入比</b><div class="ppt-gap-bar__bar"><i class="ppt-gap-bar__pos" style="--w:44"></i></div><span class="ppt-gap-bar__v">+22%</span><span class="ppt-gap-bar__m">基准 35%</span></div><div class="ppt-gap-bar__item"><b>不良率</b><div class="ppt-gap-bar__bar"><i class="ppt-gap-bar__pos" style="--w:4"></i></div><span class="ppt-gap-bar__v">+2%</span><span class="ppt-gap-bar__m">基准 1.5%</span></div><div class="ppt-gap-bar__item"><b>资本充足率</b><div class="ppt-gap-bar__bar"><i class="ppt-gap-bar__neg" style="--w:6"></i></div><span class="ppt-gap-bar__v">−3%</span><span class="ppt-gap-bar__m">基准 10%</span></div><div class="ppt-gap-bar__item"><b>拨备覆盖率</b><div class="ppt-gap-bar__bar"><i class="ppt-gap-bar__neg" style="--w:16"></i></div><span class="ppt-gap-bar__v">−8%</span><span class="ppt-gap-bar__m">基准 150%</span></div></div><div class="ppt-gap-bar__foot"><b>规则</b><span>差距要标明基准对象与基准时点。</span></div></div>
```

## RD 区间分布条

变体：波动区间带 —— 删掉两个 `__pt`（最小/最大值点），只留 `__box` 上下限带与 `__med` 均值竖线。

数值分布有多宽、中位在哪。适用：看离散程度时；不适用：输入已给出图表数据（保留图表占位）。

```html
<div class="ppt-range-dist"><div class="ppt-range-dist__head"><b>区间分布条</b><span>统一尺度 0–100%；竖线为中位数</span></div><div class="ppt-range-dist__main"><div class="ppt-range-dist__item"><b>准确率</b><div class="ppt-range-dist__track"><i class="ppt-range-dist__box" style="--l:35.0;--w:35.0"></i><span class="ppt-range-dist__pt" style="--x:20.0"></span><span class="ppt-range-dist__pt" style="--x:90.0"></span><em class="ppt-range-dist__med" style="--x:52.0"></em></div><span class="ppt-range-dist__v">52%</span><span class="ppt-range-dist__m">20–90% · 样本 310</span></div><div class="ppt-range-dist__item"><b>线上占比</b><div class="ppt-range-dist__track"><i class="ppt-range-dist__box" style="--l:22.0;--w:36.0"></i><span class="ppt-range-dist__pt" style="--x:8.0"></span><span class="ppt-range-dist__pt" style="--x:82.0"></span><em class="ppt-range-dist__med" style="--x:40.0"></em></div><span class="ppt-range-dist__v">40%</span><span class="ppt-range-dist__m">8–82% · 样本 320</span></div><div class="ppt-range-dist__item"><b>留存率</b><div class="ppt-range-dist__track"><i class="ppt-range-dist__box" style="--l:30.0;--w:36.0"></i><span class="ppt-range-dist__pt" style="--x:12.0"></span><span class="ppt-range-dist__pt" style="--x:88.0"></span><em class="ppt-range-dist__med" style="--x:48.0"></em></div><span class="ppt-range-dist__v">48%</span><span class="ppt-range-dist__m">12–88% · 样本 260</span></div><div class="ppt-range-dist__item"><b>活跃率</b><div class="ppt-range-dist__track"><i class="ppt-range-dist__box" style="--l:25.0;--w:50.0"></i><span class="ppt-range-dist__pt" style="--x:5.0"></span><span class="ppt-range-dist__pt" style="--x:95.0"></span><em class="ppt-range-dist__med" style="--x:50.0"></em></div><span class="ppt-range-dist__v">50%</span><span class="ppt-range-dist__m">5–95% · 样本 280</span></div></div><div class="ppt-range-dist__foot"><b>规则</b><span>圆点为最小 / 最大，框为四分位区间；末列写范围与样本数。</span></div></div>
```

## MT 构成树

总量由哪些部分构成。适用：看层级构成时；不适用：只有一层构成。

```html
<div class="ppt-mix-tree"><div class="ppt-mix-tree__head"><b>构成树</b><span>读法：总量由哪些部分构成</span></div><div class="ppt-mix-tree__main"><div class="ppt-mix-tree__root"><b>贷款余额</b><span class="ppt-mix-tree__d">合计 3,200 万</span></div><div class="ppt-mix-tree__branches"><div class="ppt-mix-tree__item"><b>存款产品</b><span class="ppt-mix-tree__v">49%</span><span class="ppt-mix-tree__d">规模最大</span></div><div class="ppt-mix-tree__item"><b>零售贷款</b><span class="ppt-mix-tree__v">25%</span><span class="ppt-mix-tree__d">增速最快</span></div><div class="ppt-mix-tree__item"><b>对公贷款</b><span class="ppt-mix-tree__v">14%</span><span class="ppt-mix-tree__d">同比持平</span></div><div class="ppt-mix-tree__item"><b>信用卡</b><span class="ppt-mix-tree__v">12%</span><span class="ppt-mix-tree__d">需重点关注</span></div></div></div><div class="ppt-mix-tree__foot"><b>规则</b><span>层级构成的各层加总应等于上一层。</span></div></div>
```

## DH 变化率热力格

各指标各期变化有多大。适用：看变化率矩阵时；不适用：只有一期数据。

```html
<div class="ppt-delta-heat"><div class="ppt-delta-heat__head"><b>变化率热力格</b><span>读法：各指标各期变化有多大</span></div><div class="ppt-delta-heat__main"><div class="ppt-delta-heat__row ppt-delta-heat__row--head"><span class="ppt-delta-heat__corner"></span><span class="ppt-delta-heat__col">Q1</span><span class="ppt-delta-heat__col">Q2</span><span class="ppt-delta-heat__col">Q3</span><span class="ppt-delta-heat__col">Q4</span></div><div class="ppt-delta-heat__row"><b class="ppt-delta-heat__name">留存率</b><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">+5%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">+2%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h3">−20%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">−3%</span></div><div class="ppt-delta-heat__row"><b class="ppt-delta-heat__name">及时率</b><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">+9%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">+5%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h2">+12%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h3">+22%</span></div><div class="ppt-delta-heat__row"><b class="ppt-delta-heat__name">贷款余额</b><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">−8%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">−8%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">−4%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">−9%</span></div><div class="ppt-delta-heat__row"><b class="ppt-delta-heat__name">准确率</b><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">+9%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">+9%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h1">−8%</span><span class="ppt-delta-heat__cell ppt-delta-heat__cell--h2">−11%</span></div></div><div class="ppt-delta-heat__foot"><b>规则</b><span>变化率统一用同一基期，正负号方向一致。</span></div></div>
```

## LC 生命周期卡

各阶段有什么数值特征。适用：讲生命周期阶段时；不适用：没有阶段划分。

```html
<div class="ppt-lifecycle-card"><div class="ppt-lifecycle-card__head"><b>生命周期卡</b><span>读法：各阶段有什么数值特征</span></div><div class="ppt-lifecycle-card__main"><div class="ppt-lifecycle-card__item"><span class="ppt-lifecycle-card__c">导入期</span><b>客户增速</b><span class="ppt-lifecycle-card__v">12.5%</span><span class="ppt-lifecycle-card__d">关注首批客户</span></div><div class="ppt-lifecycle-card__item"><span class="ppt-lifecycle-card__c">成长期</span><b>活跃率</b><span class="ppt-lifecycle-card__v">8.4%</span><span class="ppt-lifecycle-card__d">关注日常使用</span></div><div class="ppt-lifecycle-card__item"><span class="ppt-lifecycle-card__c">成熟期</span><b>渗透率</b><span class="ppt-lifecycle-card__v">6.2%</span><span class="ppt-lifecycle-card__d">关注覆盖范围</span></div><div class="ppt-lifecycle-card__item"><span class="ppt-lifecycle-card__c">衰退期</span><b>流失率</b><span class="ppt-lifecycle-card__v">9.8%</span><span class="ppt-lifecycle-card__d">关注留存与回访</span></div></div><div class="ppt-lifecycle-card__foot"><b>规则</b><span>示意：实际划分时须补充阶段进入与退出标准。</span></div></div>
```

## DF 数据流图

一份数据流向哪里。适用：讲数据分发时；不适用：只有一个去向。

```html
<div class="ppt-data-flow"><div class="ppt-data-flow__head"><b>数据流图</b><span>读法：一份数据流向哪里</span></div><div class="ppt-data-flow__main"><div class="ppt-data-flow__src"><b>营销数据</b><span class="ppt-data-flow__d">脱敏客户标签</span></div><div class="ppt-data-flow__br"><div class="ppt-data-flow__item"><b>客户经营</b><span class="ppt-data-flow__d">按授权推送名单</span></div><div class="ppt-data-flow__item"><b>营销分析</b><span class="ppt-data-flow__d">汇总活动触达</span></div><div class="ppt-data-flow__item"><b>效果评估</b><span class="ppt-data-flow__d">跟踪转化指标</span></div><div class="ppt-data-flow__item"><b>权限审计</b><span class="ppt-data-flow__d">记录访问日志</span></div></div></div><div class="ppt-data-flow__foot"><b>规则</b><span>共享前先核对来源、口径和授权范围。</span></div></div>
```

## DV 数据汇聚图

多路数据汇到哪里。适用：讲数据汇聚时；不适用：只有一个来源。

```html
<div class="ppt-data-converge"><div class="ppt-data-converge__head"><b>数据汇聚图</b><span>读法：多路数据汇到哪里</span></div><div class="ppt-data-converge__main"><div class="ppt-data-converge__br"><div class="ppt-data-converge__item"><b>财务报表</b><span class="ppt-data-converge__d">来源于风控系统</span></div><div class="ppt-data-converge__item"><b>绩效数据</b><span class="ppt-data-converge__d">经灾备方案加工</span></div><div class="ppt-data-converge__item"><b>征信数据</b><span class="ppt-data-converge__d">脱敏后共享</span></div><div class="ppt-data-converge__item"><b>营销数据</b><span class="ppt-data-converge__d">实时写入</span></div></div><div class="ppt-data-converge__src"><b>授信信息</b><span class="ppt-data-converge__d">支撑自助设备接入</span></div></div><div class="ppt-data-converge__foot"><b>规则</b><span>每条数据流都要写清来源、加工和消费方。</span></div></div>
```

## PL 数据加工链路

数据从来源到消费经过哪些加工。适用：讲数据链路时；不适用：没有加工环节。

```html
<div class="ppt-data-pipeline"><div class="ppt-data-pipeline__head"><b>数据加工链路</b><span>读法：数据从来源到消费经过哪些加工</span></div><div class="ppt-data-pipeline__main"><div class="ppt-data-pipeline__item"><span class="ppt-data-pipeline__c">采集</span><b>接入源系统数据</b><span class="ppt-data-pipeline__d">产出：原始数据层</span></div><div class="ppt-data-pipeline__item"><span class="ppt-data-pipeline__c">清洗</span><b>统一口径与格式</b><span class="ppt-data-pipeline__d">产出：明细数据层</span></div><div class="ppt-data-pipeline__item"><span class="ppt-data-pipeline__c">加工</span><b>加工汇总指标</b><span class="ppt-data-pipeline__d">产出：汇总数据层</span></div><div class="ppt-data-pipeline__item"><span class="ppt-data-pipeline__c">供数</span><b>对外提供服务</b><span class="ppt-data-pipeline__d">产出：数据服务</span></div></div><div class="ppt-data-pipeline__foot"><b>规则</b><span>加工链路每一步都要有校验，失败可重跑。</span></div></div>
```

## CH 渠道伙伴图

各渠道伙伴覆盖哪些环节。适用：看渠道覆盖时；不适用：只有一个渠道。

```html
<div class="ppt-channel-partner"><div class="ppt-channel-partner__head"><b>渠道伙伴图</b><span>读法：各渠道伙伴覆盖哪些环节</span></div><div class="ppt-channel-partner__main"><div class="ppt-channel-partner__row ppt-channel-partner__row--head"><span class="ppt-channel-partner__corner">渠道 / 环节</span><span class="ppt-channel-partner__col">获客</span><span class="ppt-channel-partner__col">签约</span><span class="ppt-channel-partner__col">服务</span><span class="ppt-channel-partner__col">留存</span></div><div class="ppt-channel-partner__row"><b class="ppt-channel-partner__lane">手机银行</b><span class="ppt-channel-partner__stage ppt-channel-partner__stage--on">产品浏览</span><span class="ppt-channel-partner__stage ppt-channel-partner__stage--on">线上签约</span><span class="ppt-channel-partner__stage">—</span><span class="ppt-channel-partner__stage">—</span></div><div class="ppt-channel-partner__row"><b class="ppt-channel-partner__lane">微信银行</b><span class="ppt-channel-partner__stage">—</span><span class="ppt-channel-partner__stage ppt-channel-partner__stage--on">电子签约</span><span class="ppt-channel-partner__stage ppt-channel-partner__stage--on">账单提醒</span><span class="ppt-channel-partner__stage">—</span></div><div class="ppt-channel-partner__row"><b class="ppt-channel-partner__lane">网点</b><span class="ppt-channel-partner__stage">—</span><span class="ppt-channel-partner__stage">—</span><span class="ppt-channel-partner__stage ppt-channel-partner__stage--on">账户查询</span><span class="ppt-channel-partner__stage ppt-channel-partner__stage--on">客户回访</span></div></div><div class="ppt-channel-partner__foot"><b>规则</b><span>示意：红框表示覆盖，— 表示未覆盖；实际范围须核实。</span></div></div>
```

## DN 对比差异标注

两组读数并排，中间那条差异带直接写出差值和方向，读者不用自己做减法。结构：`__head` + `__rows`（2–3 个 `__row`，每个 `__row` 内依次 `__item` + `__gap` + `__item`）+ `__foot`；`__gap` 加 `--up` 表示向上或改善、`--down` 表示向下或恶化、`--flat` 表示持平。适用：讲「差多少」「朝哪个方向变」时——目标缺口、同比环比、与同行或基准的差距。不适用：只有绝对值、没有第二个对照读数（用 VR 数值排名条）；或三组以上多标准打分（用 SM 方案评分矩阵）。

```html
<div class="ppt-delta-note"><div class="ppt-delta-note__head"><b>对比差异标注</b><span>读法：中间是差值，箭头指方向，两端为比较读数</span></div><div class="ppt-delta-note__rows"><div class="ppt-delta-note__row"><div class="ppt-delta-note__item"><em>现状</em><b>62%</b><span>2026 年 6 月末</span></div><div class="ppt-delta-note__gap ppt-delta-note__gap--up"><b>+6pt</b><u></u><span>需提升</span></div><div class="ppt-delta-note__item ppt-delta-note__item--to"><em>目标</em><b>68%</b><span>2026 年末</span></div></div><div class="ppt-delta-note__row"><div class="ppt-delta-note__item"><em>上年同期</em><b>1.43%</b><span>不良率</span></div><div class="ppt-delta-note__gap ppt-delta-note__gap--down"><b>−0.12pt</b><u></u><span>已改善</span></div><div class="ppt-delta-note__item ppt-delta-note__item--to"><em>本期</em><b>1.31%</b><span>不良率</span></div></div></div><div class="ppt-delta-note__foot"><b>结论</b><span>示意：渗透率距目标 6pt，不良率同比下降 0.12pt。</span></div></div>
```

## SF 状态机（带回退）

状态机：一个对象在几个状态之间走，正向推进之外还画得出退回与回滚。结构：`__head` + `__stage`（`__node` 与 `__arrow` 交替，`--c` 指定列号，1/3/5/7/9 是状态、2/4/6/8 是箭头）+ `__foot`；`__back` 用 `--c:起/止` 横跨若干列，画红虚线回退带，线中间写触发条件。`__node--done` 绿顶表示已完成，`__node--end` 灰底表示终态。适用：讲订单、工单、审批件、账号这类「会往回退」的生命周期时。不适用：单向推进、没有退回的动作链（用 I 流程图）；一个判断点分岔到多条路（用 CO 条件路由）。**异常不需要另外加方框**：退回与回滚本身就是异常分支，回退带上写清「退到哪 + 为什么退」就够；在同一行里再挂一个「拒绝 / 撤回」的小框会和回退带重复，只留回退带。

```html
<div class="ppt-state-machine"><div class="ppt-state-machine__head"><b>状态机</b><span>读法：上面一行是正向流转，下面两条红虚线是回退——退到哪个状态、为什么退，都写在线下</span></div><div class="ppt-state-machine__stage"><div class="ppt-state-machine__node" style="--c:1"><b>待提交</b><span>0.4 天</span><em>客户 · 5%</em></div><i class="ppt-state-machine__arrow" style="--c:2"><em>提交</em></i><div class="ppt-state-machine__node" style="--c:3"><b>待审</b><span>1.2 天</span><em>客户经理 · 24%</em></div><i class="ppt-state-machine__arrow" style="--c:4"><em>受理</em></i><div class="ppt-state-machine__node" style="--c:5"><b>审批中</b><span>2.1 天</span><em>风险岗 · 41%</em></div><i class="ppt-state-machine__arrow" style="--c:6"><em>通过</em></i><div class="ppt-state-machine__node ppt-state-machine__node--done" style="--c:7"><b>已通过</b><span>0.3 天</span><em>系统 · 18%</em></div><i class="ppt-state-machine__arrow" style="--c:8"><em>放款</em></i><div class="ppt-state-machine__node ppt-state-machine__node--end" style="--c:9"><b>已放款</b><span>终态</span><em>核心 · 12%</em></div><div class="ppt-state-machine__back" style="--c:3/6"><span>资料不全 · 退回补件</span></div><div class="ppt-state-machine__back" style="--c:7/10"><span>放款失败 · 回滚重试</span></div></div><div class="ppt-state-machine__foot"><b>规则</b><span>8.4% 的订单至少回退一次，每次回退平均多耗 2.6 天；回退超过 2 次转人工，不再自动重试。</span></div></div>
```

## AG 积压账龄分布带

每行是一个队列的在办总量，分段长度表示各账龄区间的件数，队列之间使用同一刻度，右侧可显示超时风险。适用：比较多个队列的积压规模、账龄构成和超时情况；不适用：只有一个构成条（用 ST）、只有单张工单的处理时限（用 TF），或缺少可复算的分段数量。结构：`__head` + `__legend` + `__body`（`__axis` 和 3–5 个 `__row`）+ `__foot`；每行 3–5 个 `__segment`，与图例顺序及颜色逐一一致。

```html
<div class="ppt-queue-aging" data-scale-max="120" data-risk-from="c">
  <div class="ppt-queue-aging__head"><b>队列积压账龄</b><span>每段长度表示该账龄的在办件数；各队列使用同一刻度</span></div>
  <div class="ppt-queue-aging__legend">
    <span>账龄：</span>
    <span class="ppt-queue-aging__legend-item"><i class="ppt-queue-aging__swatch ppt-queue-aging__swatch--a"></i>0–1 天</span>
    <span class="ppt-queue-aging__legend-item"><i class="ppt-queue-aging__swatch ppt-queue-aging__swatch--b"></i>2–3 天</span>
    <span class="ppt-queue-aging__legend-item"><i class="ppt-queue-aging__swatch ppt-queue-aging__swatch--c"></i>4–7 天</span>
    <span class="ppt-queue-aging__legend-item"><i class="ppt-queue-aging__swatch ppt-queue-aging__swatch--d"></i>超过 7 天</span>
    <span class="ppt-queue-aging__legend-note">超过 3 天计入风险</span>
  </div>
  <div class="ppt-queue-aging__body">
    <div class="ppt-queue-aging__axis"><span>处理队列 / 总量</span><div class="ppt-queue-aging__scale"><span>0</span><span>60 件</span><span>120 件</span></div><span>超 3 天</span></div>
    <div class="ppt-queue-aging__row">
      <div class="ppt-queue-aging__queue"><b>线上审核</b><span>120 件在办</span></div>
      <div class="ppt-queue-aging__track">
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--a" style="--w:45%">54</span>
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--b" style="--w:26.6667%">32</span>
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--c" style="--w:18.3333%">22</span>
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--d" style="--w:10%">12</span>
      </div>
      <div class="ppt-queue-aging__risk"><b>34 件</b><span>28% 在办量</span></div>
    </div>
    <div class="ppt-queue-aging__row">
      <div class="ppt-queue-aging__queue"><b>跨系统核验</b><span>75 件在办</span></div>
      <div class="ppt-queue-aging__track">
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--a" style="--w:16.6667%">20</span>
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--b" style="--w:22.5%">27</span>
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--c" style="--w:15%">18</span>
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--d" style="--w:8.3333%">10</span>
      </div>
      <div class="ppt-queue-aging__risk"><b>28 件</b><span>37% 在办量</span></div>
    </div>
    <div class="ppt-queue-aging__row">
      <div class="ppt-queue-aging__queue"><b>合规复核</b><span>48 件在办</span></div>
      <div class="ppt-queue-aging__track">
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--a" style="--w:15%">18</span>
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--b" style="--w:11.6667%">14</span>
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--c" style="--w:8.3333%">10</span>
        <span class="ppt-queue-aging__segment ppt-queue-aging__segment--d" style="--w:5%">6</span>
      </div>
      <div class="ppt-queue-aging__risk"><b>16 件</b><span>33% 在办量</span></div>
    </div>
  </div>
  <div class="ppt-queue-aging__foot"><b>读数</b><span>共 243 件在办，78 件已超过 3 天；跨系统核验的超时占比最高，优先清理该队列。</span></div>
</div>
```

- 根节点 `data-scale-max` 写全页同一件数上限（必须大于 0，且不小于任何队列总量）；轴上依次写 0、上限一半、上限，并保留单位。每段 `--w = 该段件数 / 上限 × 100%`，所有队列共用该上限，不能把每行各自拉满；非整百分比至少保留两位小数，极小的非零值需保留更多位；R42 将绝对误差限在约 0.005 个百分点内，同时限制相对误差不超过 1%。
- 每行依次放 `__queue`、`__track`、可选 `__risk`、可选 `__detail`。行名和总量写在 `__queue`；每个 `__segment` 只写非负整数，单位统一写在轴或读法中。图例按账龄从短到长，依次用 `__swatch--a` 到 `--e`，各行对应 `__segment--a` 到 `--e`。
- SLA 阈值已知且与账龄分段边界对齐时，根节点 `data-risk-from` 写首个超时段的字母（如 `c`），`__risk` 的 b 是该段及之后的件数之和、span 是超时件数 ÷ 队列总量，按显示精度四舍五入；零总量的占比写 `—`。不能仅凭颜色猜超时，须明确写出阈值。
- 没有明确 SLA 阈值时，根节点改为 `ppt-queue-aging ppt-queue-aging--no-risk`，不写 `data-risk-from`，删除图例风险说明、轴末尾的风险标题和各行的 `__risk`，不编造超时值；色段只表示账龄顺序，颜色本身不等同 SLA。
- 零值或某段过窄而放不下数字时：保持真实 `--w`，加 `__segment--tiny`，写数字到 `data-value` 并留空色段；同一 `__row` 增加 `__detail`，内含 `<span class="ppt-queue-aging__detail-item" data-bucket="a">0–1 天：<b>0</b> 件</span>`，字母对应图例及色段。其余过窄段照此处理；空间不足应拆页或使用更宽槽，不得人为拉宽。
- 账龄区间需互不重叠、覆盖同一统计对象与时点；数据缺项不得编造。除色段的 `--w` 外不写组件内联样式；自行添加的无障碍描述也须随数据同步。R42 能核对数值和结构，无法判断自然语言中的区间边界、SLA 与素材是否一致，须人工复核。输入明确给出 `【本页图表数据】` 时仍须按图表规范出图，AG 不替代图表占位。


## BF 平衡反馈环

偏离触发纠偏，纠偏反过来抑制原有偏离。适用：四个变量构成可确认的平衡反馈回路；不适用：只讲循环步骤（用 V），或关系方向与抑制作用没有依据。

```html
<div class="ppt-balance-loop">
  <div class="ppt-balance-loop__head"><b>平衡反馈环</b><span>偏离触发纠偏，纠偏反过来抑制偏离</span></div>
  <div class="ppt-balance-loop__stage" role="img" aria-label="示意：积压量上升使等待压力上升，等待压力推动增派人手，增派人手提升处理能力，处理能力增加抑制积压量；实际关系需核验。">
    <div class="ppt-balance-loop__node ppt-balance-loop__node--tl"><b>积压量</b><span>目标偏离</span></div>
    <div class="ppt-balance-loop__node ppt-balance-loop__node--tr"><b>等待压力</b><span>随积压增强</span></div>
    <div class="ppt-balance-loop__node ppt-balance-loop__node--br"><b>增派人手</b><span>纠偏动作</span></div>
    <div class="ppt-balance-loop__node ppt-balance-loop__node--bl"><b>处理能力</b><span>反馈作用</span></div>
    <i class="ppt-balance-loop__edge ppt-balance-loop__edge--top" aria-hidden="true"></i>
    <i class="ppt-balance-loop__edge ppt-balance-loop__edge--right" aria-hidden="true"></i>
    <i class="ppt-balance-loop__edge ppt-balance-loop__edge--bottom" aria-hidden="true"></i>
    <i class="ppt-balance-loop__edge ppt-balance-loop__edge--left ppt-balance-loop__edge--inhibit" aria-hidden="true"></i>
    <div class="ppt-balance-loop__core"><b>B</b><span>平衡回路</span></div>
    <span class="ppt-balance-loop__sign">－ 抑制</span>
  </div>
  <div class="ppt-balance-loop__foot"><b>读法</b><span>＋ 表示同向作用，红色短竖线表示抑制；图示关系需核验。</span></div>
</div>
```

四个节点按左上 → 右上 → 右下 → 左下排列；前三条为同向作用，左侧红色短竖线为抑制。中心固定 B。`aria-label` 随节点与路径内容更新；示例为假设，必须根据素材核对每条边与方向。只讲步骤回环时使用 V，不把图当作因果证明。


## IP 直接与间接影响

同一变化通过直接及中介路径汇合，继而影响结果。适用：素材明确描述两条路径及汇合关系；不适用：只有单一路径或只有相关性而无关系依据。

```html
<div class="ppt-impact-paths">
  <div class="ppt-impact-paths__head"><b>直接与间接影响</b><span>同一变化经直接及中介路径汇合后影响结果</span></div>
  <div class="ppt-impact-paths__stage" role="img" aria-label="示意：政策变化通过费用调整直接影响综合影响；也可能通过客户行为、使用变化间接影响综合影响，再指向业务结果。实际关系需核验。">
    <div class="ppt-impact-paths__node ppt-impact-paths__node--start"><b>政策变化</b><span>起点</span></div>
    <div class="ppt-impact-paths__node ppt-impact-paths__node--direct"><b>费用调整</b><span>直接路径</span></div>
    <div class="ppt-impact-paths__node ppt-impact-paths__node--mediator"><b>客户行为</b><span>传导机制</span></div>
    <div class="ppt-impact-paths__node ppt-impact-paths__node--indirect"><b>使用变化</b><span>间接路径</span></div>
    <div class="ppt-impact-paths__node ppt-impact-paths__node--combine"><b>综合影响</b><span>两路汇合</span></div>
    <div class="ppt-impact-paths__node ppt-impact-paths__node--outcome"><b>业务结果</b><span>待核验</span></div>
    <i class="ppt-impact-paths__edge ppt-impact-paths__edge--start-direct" aria-hidden="true"></i>
    <i class="ppt-impact-paths__edge ppt-impact-paths__edge--start-mediator" aria-hidden="true"></i>
    <i class="ppt-impact-paths__edge ppt-impact-paths__edge--direct-combine" aria-hidden="true"></i>
    <i class="ppt-impact-paths__edge ppt-impact-paths__edge--mediator-indirect" aria-hidden="true"></i>
    <i class="ppt-impact-paths__edge ppt-impact-paths__edge--indirect-combine" aria-hidden="true"></i>
    <i class="ppt-impact-paths__edge ppt-impact-paths__edge--combine-outcome" aria-hidden="true"></i>
  </div>
  <div class="ppt-impact-paths__foot"><b>读法</b><span>线表示关系方向，不代表强度或时间；相关不等于因果。</span></div>
</div>
```

六个节点与六条固定方向的连线见骨架：起点 → 直接路径 → 汇合 → 结果；起点 → 传导机制 → 间接路径 → 汇合 → 结果。标注为假设或待验证时不得改写成已证明因果。线长与位置不表示数值或时间；`aria-label` 应包含全部节点及两条路径。


## TC 干预与对照

先核验分组可比，再按统一口径观察并比较两组结果。适用：讲干预组与对照组的比较设计；不适用：没有对照组或分组、观察口径无法说明。

```html
<div class="ppt-treatment-control">
  <div class="ppt-treatment-control__head"><b>干预与对照</b><span>先核验分组可比，再观察和比较两组结果</span></div>
  <div class="ppt-treatment-control__stage" role="img" aria-label="示意：先核验可比性；干预组实施行动后观察结果一，对照组不实施并观察结果二，再比较差异观察；差异本身不能证明因果。">
    <div class="ppt-treatment-control__node ppt-treatment-control__node--check"><b>可比性</b><span>先核验</span></div>
    <div class="ppt-treatment-control__node ppt-treatment-control__node--treatment"><b>干预组</b><span>实施行动</span></div>
    <div class="ppt-treatment-control__node ppt-treatment-control__node--control"><b>对照组</b><span>不实施</span></div>
    <div class="ppt-treatment-control__node ppt-treatment-control__node--treated-result"><b>结果一</b><span>统一口径</span></div>
    <div class="ppt-treatment-control__node ppt-treatment-control__node--control-result"><b>结果二</b><span>统一口径</span></div>
    <div class="ppt-treatment-control__node ppt-treatment-control__node--comparison"><b>差异观察</b><span>待分析</span></div>
    <i class="ppt-treatment-control__edge ppt-treatment-control__edge--check-treatment" aria-hidden="true"></i>
    <i class="ppt-treatment-control__edge ppt-treatment-control__edge--check-control" aria-hidden="true"></i>
    <i class="ppt-treatment-control__edge ppt-treatment-control__edge--treatment-result" aria-hidden="true"></i>
    <i class="ppt-treatment-control__edge ppt-treatment-control__edge--control-result" aria-hidden="true"></i>
    <i class="ppt-treatment-control__edge ppt-treatment-control__edge--treated-comparison" aria-hidden="true"></i>
    <i class="ppt-treatment-control__edge ppt-treatment-control__edge--control-comparison" aria-hidden="true"></i>
  </div>
  <div class="ppt-treatment-control__foot"><b>读法</b><span>同口径比较；组间可比是前提，观察到的差异不等于已证明因果。</span></div>
</div>
```

固定为可比性 → 干预组 / 对照组 → 各自结果 → 差异观察。结果须保留同一指标、时点与单位；可比性是前提而不是因果证明，混杂、选择偏差等应据素材交代。缺少证据时用待核验，不能把组间差异写成确定的因果效果。`aria-label` 需随节点和路径更新。

## SW 战略分析

四个象限固定为优势 / 劣势 / 机会 / 威胁：S/W 是内部因素，O/T 是外部因素；优势与机会使用红色左边框，劣势与威胁使用深色左边框。

```html
<div class="ppt-swot"><div class="ppt-swot__cell ppt-swot__cell--s" data-code="S 优势"><b>内部优势</b><span>数据目录已覆盖 92% 业务域</span><span>数据服务复用率 68%</span></div><div class="ppt-swot__cell ppt-swot__cell--w" data-code="W 劣势"><b>内部劣势</b><span>指标口径分散在 6 套系统</span><span>实时链路覆盖率不足 30%</span></div><div class="ppt-swot__cell ppt-swot__cell--o" data-code="O 机会"><b>外部机会</b><span>数据要素流通试点落地</span><span>同业开放平台尚未成规模</span></div><div class="ppt-swot__cell ppt-swot__cell--t" data-code="T 威胁"><b>外部威胁</b><span>合规审查频次提高</span><span>互联网机构切入垂直场景</span></div></div>
```

## PF 波特五力

中心固定为行业竞争，四力分别固定在东、南、西、北四个位置。

```html
<div class="ppt-five-forces"><div class="ppt-five-forces__force ppt-five-forces__force--top"><b>新进入者威胁</b><span>持牌门槛高，短期压力有限</span></div><div class="ppt-five-forces__force ppt-five-forces__force--left"><b>供应商议价能力</b><span>算力与数据采购集中</span></div><div class="ppt-five-forces__force ppt-five-forces__force--center"><b>行业竞争</b><span>同类产品 5 家，价格战初现</span></div><div class="ppt-five-forces__force ppt-five-forces__force--right"><b>购买者议价能力</b><span>分行可自主选择，转换成本低</span></div><div class="ppt-five-forces__force ppt-five-forces__force--bottom"><b>替代品威胁</b><span>轻量报表分流基础需求</span></div></div>
```

## SC 多主体对标表

3–5 个对象 × 3–5 个维度，逐格写短文本；每行最多 1 个最优格，未披露写「—」。

```html
<div class="ppt-bench" style="--cols:3"><div class="ppt-bench__h"></div><div class="ppt-bench__h ppt-bench__h--own">我行</div><div class="ppt-bench__h">A 行</div><div class="ppt-bench__h">B 行</div><div class="ppt-bench__k">数据目录覆盖</div><div class="ppt-bench__v ppt-bench__v--best">92%</div><div class="ppt-bench__v">78%</div><div class="ppt-bench__v">85%</div><div class="ppt-bench__k">实时链路覆盖</div><div class="ppt-bench__v ppt-bench__v--weak">30%</div><div class="ppt-bench__v">45%</div><div class="ppt-bench__v ppt-bench__v--weak">22%</div><div class="ppt-bench__k">已发布口径</div><div class="ppt-bench__v">186 条</div><div class="ppt-bench__v">120 条</div><div class="ppt-bench__v ppt-bench__v--best">210 条</div></div>
```

类名：`ppt-bench`、`__h`、`__k`、`__v`；修饰 `__h--own`（本方表头，红字）、`__v--best`（最优格，红底红字，**每行至多 1 个**）、`__v--weak`（明显落后，灰字）。
变量：`--cols`（主体列数，3–5，**必写**）。
约束：维度 3–5 行；表头 = 1 个空格 + `--cols` 个主体；数据单元 = 行数 × `--cols`；不得出现其它子类。R44 检查列数、行数、单元数与最优格数量。
不适用：只有两方对比用 P；表达占比用 ST；排名用 VR；数值差距用 DN。


## PE PEST 宏观环境

四列固定 P / E / S / T，每列 2–4 条，条目只写有出处的事实。

```html
<div class="ppt-pest"><div class="ppt-pest__col" data-code="P"><b>政策</b><span>数据要素市场化配置改革推进</span><span>金融数据安全分级要求明确</span></div><div class="ppt-pest__col" data-code="E"><b>经济</b><span>行业息差收窄，成本管控加强</span><span>示例：成本与收益待核验</span></div><div class="ppt-pest__col" data-code="S"><b>社会</b><span>线上化办理占比升至 87%</span><span>示例：线上使用偏好待核验</span></div><div class="ppt-pest__col" data-code="T"><b>技术</b><span>大模型推理成本一年下降七成</span><span>湖仓一体成为主流架构</span></div></div>
```

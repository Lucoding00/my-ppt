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

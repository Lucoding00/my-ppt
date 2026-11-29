# 附录 · 从素材到主组件

写 HTML 前，先在内部回答三个问题。页面要回答读者的哪一个问题？哪几条原文建立了关系？哪一个组件能直接表达这组关系？再按主组件所需宽度和剩余事实选版式。只输出 HTML，内部选择不写进页面。

以下片段是已注册组件的槽内骨架。生成时保留结构，事实和数值只取自当前输入。示例版式只是自动选型候选，明确指定版式时以实际槽位协议为准。继续遵守 §1.3 的指定图表和 §4.1 的组件总量要求。

## 两条路径怎样接入同一平台？

- **素材证据**：原文明说「设备直连」和「经客户端代理」指向同一个平台，并说明各自的接入动作。两路各自的适用条件有依据时，可加编号标注。
- **选择**：AG 的两个箭头指向同一个中心，表示路径汇入。AL 用同一组编号把节点和图外解读配对。只说明拓扑时用 AG，主要回答如何按条件选路径时可用 AO。
- **槽位**：主图和编号解读一起放进 focus 的 main。若还有两组独立的部署细节，可把 AG 放进 overview 的通栏，下方两区各放一组。适用条件只写一次。

```html
<div class="ppt-figure-notes">
  <div class="ppt-figure-notes__diagram">
    <div class="ppt-ingress">
      <div class="ppt-ingress__direct">
        <strong><span class="ppt-figure-notes__mark" data-ref="1">1</span> 设备直连</strong>
        <span>在 DeviceManager 配置接入</span>
      </div>
      <div class="ppt-ingress__hub">iMasterCloud DME IQ</div>
      <div class="ppt-ingress__proxy">
        <div class="ppt-ingress__gateway"><span class="ppt-figure-notes__mark" data-ref="2">2</span> DME IQ Client 网关</div>
        <span>本地部署客户端并接入云端</span>
      </div>
    </div>
  </div>
  <ol class="ppt-figure-notes__list">
    <li class="ppt-figure-notes__note" data-ref="1">设备较少，且仅有存储设备。</li>
    <li class="ppt-figure-notes__note" data-ref="2">设备较多，或包含服务器、虚拟化环境。</li>
  </ol>
</div>
```

这一组合声明 AG=yes AL=yes。只有一条明确路径时，按原文展示该路径即可。

## 同一个指标在两个时点之间如何变化？

- **素材证据**：对象、单位和统计口径一致，原文同时给出期初值、净变化、期末值。只有当前值时用数字图元。
- **选择**：AH 沿一条线读「期初 → 净变化 → 期末」。不同客群即使在同一句里，也分别统计。
- **槽位**：有服务范围和统计口径时可用 ledger，增量桥放 movement，范围和口径分别放 scope、basis。只有变化和少量说明时用 focus 的 main。若原文明确要求同一组数据的另一种图表，按 §1.3 优先画指定图。

```html
<div class="ppt-bridge">
  <div class="ppt-bridge__start"><small>2025 年末</small><strong>1,500</strong><span>万户</span></div>
  <div class="ppt-bridge__change"><small>半年净增</small><strong>+60</strong><span>万户</span></div>
  <div class="ppt-bridge__end"><small>2026 年 6 月末</small><strong>1,560</strong><span>万户</span></div>
</div>
```

这一组件声明 AH=yes。个人客户规模若值得保留，作为独立说明放在桥图之外。

## 只有序位和量级，怎样讲清资金投向？

- **素材证据**：原文给出「最大项、次大项、中等项、较小项」和用途，各项金额和精确百分比缺失。
- **选择**：AJ 用行序和序位词表示优先级。「近半」原样写在对应行，不能推算百分比或比例条。
- **槽位**：若还给出总预算与出处，可用 register，投向表放 ranking，总预算放 budget，出处放 basis。只有排序与用途时可用 focus 的 main。

```html
<div class="ppt-priority">
  <div class="ppt-priority__heading">预算投向</div>
  <div class="ppt-priority__rows">
    <div><small>最大项 · 近半</small><strong>金融科技</strong><span>科技建设与智能机具</span></div>
    <div><small>次大项</small><strong>渠道建设</strong><span>网点布局与改造</span></div>
    <div><small>中等项</small><strong>基础设施</strong><span>用房购建与保障性维修</span></div>
    <div><small>较小项</small><strong>专项预算</strong><span>含西部数据中心等项目</span></div>
  </div>
</div>
```

这一组件声明 AJ=yes。原文要求「只表序位」时，该组件可作为 §1.3 所需的无量纲序位图。

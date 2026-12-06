# 输入格式（v2）：一页一个 pXX.md

```md
---
page: 7                 # 页码（仅记录）
total: 10               # 总页数
kicker: 科技强行         # 页眉小标（红字）
title: 沿 e-ICBC 三步演进至 AI-ICBC
summary: 安全、高效、领先  # 标题下一行灰色导读，取自「一句话总结」
layout: overview        # 必须存在于 myppt/layouts.py 的 LAYOUTS
rows: 0.9, 2.4          # 可选：行高权重，压缩内容少的通栏行
arch_label: 52pt        # 可选：arch 组件的层标签宽度
---

## 小标题 [slot=overview comp=steps]
- 阶段 | 名称 | 说明
```

## 可用 comp

| comp | 行格式 | 用途 |
|---|---|---|
| `numwall` | `数值 | 单位 | 说明` | 数字墙，整块随容器拉伸 |
| `numwall:strip` | 同上 | 数字带，固定高度（briefing 的 metrics 必须是它） |
| `numlist` | `名称 | 说明` | 编号清单 |
| `numlist:rail` | `名称 | 说明` | 横向 rail，名称加大，宜窄栏 |
| `timeline` | `时间 | 标题 | 说明` | 纵向时间轴（组件 B） |
| `hub` | 首行 `核心 | 副标题`，其后 `图标类 | 名称 | 说明1 | 说明2` | 能力辐射（组件 BB） |
| `steps` | `阶段 | 名称 | 说明` | 能力阶梯（组件 AP） |
| `arch` | `层 | 模块 | 说明`（同层重复写） | 架构分层（组件 J） |
| `tree` | 首行是根；其后 `名称 | 说明`，`*` 前缀表示高亮 | 树状图（组件 N） |
| `chart:bar` | `名称 | 数值`，`@source \| 来源说明` 为脚注 | ECharts 横向条形图（自动生成 `chart-dom` + `window.charts.push`）；离线时用 CSS 条形兜底 |
| `note` | 一行文字 | 面板底部口径 / 来源小注，`margin-top:auto` 压到底 |

- 同一页可以给**同一个 slot 写多段**，按出现顺序堆进同一个面板（如 p09 的 tree + numwall:strip）。
- slot 名必须与该版式在 `myppt/layouts.py` 里定义的一致，`compose` 会校验。
- 页面上禁止 `justify-content: center`（验证器 R11），生成器已规避。
- 页面禁止 inline `height`（R02），`flex:1` 必须带 `min-height:0`（R03），图表必须有 `数据来源` 文字（R23）。

## 重跑

```powershell
.venv\Scripts\python.exe -m tools.gen_from_inputs              # 读 inputs/v2 → out/composed
.venv\Scripts\python.exe -m tools.gen_from_inputs --in inputs/v2 --out out/demo
```

# my-ppt

## [打开正式版式库 · 37 种纯占位版式](formal-layouts.html)

> **只看布局，不填组件。** 默认展示全部 37 种正式版式，可搜索、分类和点击放大。
>
> HTML 已放在仓库根目录：**`formal-layouts.html`**。克隆仓库或下载此文件后，用浏览器打开即可离线查看，不需要启动服务。
> [文档站点副本](docs/site/formal-layouts.html)由同一生成器同步更新，内容完全一致。

---

把「大纲 markdown」转成 1280×720 单页 HTML 幻灯片的资产与工具集。
**一次一页**生成，生成即校验，校验不过就把错误回喂重试。

## 目录

```
formal-layouts.html     正式版式库：37 种纯占位版式，双击离线打开
assets/prompt-v2.md      系统提示词（贴进 system message）
assets/component-playbook.md  素材证据、组件 HTML 骨架及槽位示例
assets/components-v2.css 组件 + 图元 + 装饰件样式（注入 <style>）
assets/deco/             从公司胶片 pptx 提取的图标 / 遮罩 / 折角原始素材
tools/validate.py        结构与数值校验器 R01~R43
tools/check_env.py       环境自检（依赖 + 资产齐不齐）
tools/selection_board.py 组件库选拔台：76 个正式组件按样式分族，供勾选去重
tools/build_wall.py     正式组件总览墙：把每个组件的一张真实样例拼成一页，可按族筛选
tools/test_r36.py        已注册骨架的 R36 正负回归
tools/test_queue_aging.py AG 数值与结构回归
tools/test_queue_aging_render.py AG focus/sidebar 渲染与比例回归
tools/test_pipeline_queue_aging.py AG 流水线模拟生成与返修回归
tools/test_formal_catalog.py 正式库注册、候选状态与静态副本一致性回归
tools/test_candidate_status_render.py 候选总览与评审册状态、勾选交互回归
tools/sync_site_catalog.py 生成 docs/site 的自包含选型册
tools/build_information_review.py 用候选截图重建信息组件评审页
tools/build_selected_review.py 重新渲染 BF / IP / TC 并生成本批结果页
tools/test_causal_components.py 因果组件的结构、状态与渲染回归
tools/build_layout_lab.py 生成版式候选及可替换组件的自包含评审页
tools/test_layout_lab.py 版式契约、适配矩阵与交互回归
myppt/client.py          DeepSeek 调用接口（骨架，读环境变量）
examples/body-p01.html   参考样例（body 片段，ERROR 0 / WARN 0）
inputs/source-10pages.md 输入素材样例（10 页，一整份）
inputs/p01..p10.md       输入素材样例（单页，喂 1:1 流水线用）
pyproject.toml           项目元数据 + 全部依赖（唯一来源）
out/                     生成的页面
```

## 版式与组件

[打开组件选型册](examples/component-catalog.html)。新增候选前先对照正式选型册，已选组件直接复用，不再作为新候选生成。**正式组件共 77 个**：

- 原有 36 个：**BQ、BR、BT、BE、BI、BD、BB、BC、AV、AX、AY、AS、AP、AL、A、B、I、J、N、P、V、FW、AD、PY、BU、DC、ST、SL、WT、QA、FN、GC、GT、VC、QD、DL**（按选定顺序）。
- 流程与决策 19 个（2026-12-03 从第三批 100 个里按组件库选拔台去重保留）：**AH、IL、PK、AK、DS、OC、TT、RM、PM、TF、SY、IO、CO、PA、PD、RH、SM、OO、CN**。
- 结构组件 1 个（2026-12-03 入库）：**SF** 状态机（带回退）—— 状态框 + 正向箭头 + 红虚线回退带，回退线中写触发条件，一页可放 3–5 个状态、1–2 条回退；补的是「退回去」这个方向，现有的 I 流程图 / CO 条件路由 / PA 并行会签都只能单向推进。校验器新增 R41。
- 表达层 1 个：**DN** 对比差异标注，展示两组读数之间的差值与方向。
- 信息展示 1 个（2026-12-03 入库）：**AG 积压账龄分布带**（C443）—— 3–5 个队列、3–5 个账龄段，按共同件数刻度比较；SLA 明确时计算超时件数及占比，无阈值时不显示风险列。R42 检查结构、刻度、段宽和风险算术；账龄边界与 SLA 的业务口径仍需人工核对。
- 数据与结构 12 个（2026-12-03 从第四批候选入库）：**GO** 目标达成条、**GS** 目标分解条、**VR** 数值排名条、**GP** 差距条、**RD** 区间分布条、**MT** 构成树、**DH** 变化率热力格、**LC** 生命周期卡、**DF** 数据流图、**DV** 数据汇聚图、**PL** 数据加工链路、**CH** 渠道伙伴图。
- 因果与反馈 3 个：**BF 平衡反馈环**（C474）、**IP 直接与间接影响**（C475）、**TC 干预与对照**（C476）。三者使用固定方向的节点与连线；R43 检查拓扑与无障碍标签，关系本身和分组可比性仍需按素材核验。
- 对照 1 个（2026-12-06 入库）：**SC 多主体对标表** —— 3–5 个对象 × 3–5 个维度逐格对标，本方表头红字、最优格红底（每行至多 1 个）；R44 检查列数、行数、单元数与最优格数量。

同一套骨架只留一个代表，其余写成变体：C213 份额条并入 **ST**（段宽写数值、图例写「名称 + 数值」），C236 波动区间带并入 **RD**（去掉最小/最大值点，只留上下限带与均值线）。第三批其余 81 个、第四批其余 158 个候选已删除，根类在 `tools/validate.py` 的 `DEPRECATED` 里登记。

另有一页 [正式组件总览墙](examples/component-wall.html)，76 个组件按关系族筛选，适合一次看完整个正式库（`python -m tools.build_wall` 重建）。2026-12-03 入库一个表达层组件：**DN 对比差异标注** —— 两端各一个读数、中间一条箭头差异带，直接写出差值和方向，用于目标缺口、同比环比、与同行或基准的差距。

**S1 视觉权重三档（不是组件，是全页规则）**：`ppt-wt` 配 `--primary` / `--secondary` / `--tertiary`，把块分成深底反白、左红条、灰字分隔线三档，一页最多 1 个主块；校验器 R40 会把「主块超过 1 个」和「一个块两个档位」判为错误，规则写在 `assets/prompt-v2.md` §3.6。

结构方向 C427 网状关系图、C428 带宽流量图、C431 影响圈层仍在候选池，C430 已入库为 SF（候选契约留作对照）。信息展示方向中，C443 已入库为 AG，C444 到期资金阶梯图、C445 事件—指标滞后对照带、C446 多源指标核对桥仍待评；详见[信息组件评审页](docs/site/information-components.html)。

C447–C546 这一批按用户选择，**C474、C475、C476 已入库，其余 97 项已删除**；[查看选择结果及两种版式](docs/site/batch100-components.html)。目前保留 21 份组件契约：6 份已入库留档、15 份旧候选待评；C444–C446 未改。

重建选择结果页需 PyYAML、Playwright 和 Chromium（不调用模型；不要用 `--publish` 覆盖旧总览快照）。先安装可选依赖及浏览器，再在仓库根目录运行：

```bash
python -m pip install -e ".[review]"
python -m playwright install chromium
python -m tools.build_selected_review
python -m tools.test_causal_components
```

### 版式组合实验室：可替换组件

[打开版式与组件组合实验室](docs/site/layout-candidates.html)。**L32–L43 已按选择入库**，加上 2026-12-06 补齐的 8 类新骨架（split-contrast 通高对切、timeline-rail 纵向时间轴、data-table 数据表、axis-matrix 带轴矩阵、radial-fan 中心放射、bleed-editorial 杂志式、five-step 五段流程、long-list 长清单），连同原有版式共 37 个正式版式；新增 **20 个待评候选 L44–L63**，默认先展示这一批，覆盖流程、风险、指标、数据、对照和战略等组合。每个新候选默认含至少两个正式组件。槽位可替换通过样例检查的正式组件或辅助图元：按 R07，单页最多 3 类组件、其中最多 2 类主结构组件；实验室还要求至少保留一个组件、不重复使用同一组件。

可切换实稿 / 分区图、放大、搜索组件、勾选收藏、下载示意页或复制 HTML。示例彼此独立，辅助文字仅作占位，不能直接作为业务结论。76 个正式组件的 Playbook 样例都至少在一个实验室槽位通过了检查，但不是每个组件都适合每个槽位。单槽测试时其余槽是短占位，没有穷举多个槽位的组合，通过检查也不保证替换后视觉密度相同；真实素材仍需核验语义、数值、来源、字号及溢出。L32–L43 或其正式 key 可传给流水线 `--layout`；L44–L63 仍只供评审，下载的候选示意页可离线预览。

重建与测试（需要 review 依赖、Playwright / Chromium）：

```bash
python -m tools.build_layout_lab
python -m tools.test_layout_lab
```

兼容矩阵保存在 `examples/candidates/layout-compatibility.json`；候选契约在 `examples/candidates/layouts/`，截图与交互数据内嵌于评审页。生成器用 Chromium 和构建环境的系统字体检查 1280×720 渲染、组件示例结构、BF / IP / TC 和 AG 的部分几何，以及短标签、矩阵行和 SF / BF / AG 的部分可读性；不同浏览器或字体可能影响排版，这不是所有视觉细节或业务语义的穷举检查。

运行 `python -m tools.layout_gallery` 可重建根目录的 [37 种正式版式纯占位展示册](formal-layouts.html)，同时更新文档站点副本。默认显示全部正式版式，只有标题、正文分区和槽位名称，不填充组件，离线可用。去重与挑选用 [组件库选拔台](examples/component-collection.html)（`python -m tools.selection_board` 重建）：76 个正式组件按相近关系与骨架分成 24 族，每张卡是 1280×720 的真实渲染，勾选可保留、复制或导出代号清单。

AG 的回归命令（不调用模型）：

```bash
python -m tools.test_queue_aging
python -m tools.test_pipeline_queue_aging
python -m tools.test_formal_catalog
python tools/test_r36.py
# 可选：安装 Playwright / Chromium 后检查实际渲染与候选状态交互
python -m tools.test_queue_aging_render
python -m tools.test_candidate_status_render
```

用 `myppt.pipeline` 从单页素材生成可预览的 HTML：

```powershell
.venv\Scripts\python.exe -m myppt.pipeline inputs/p01.md --layout sidebar --out out/composed
```

打开 `out/composed/page-p01.html` 查看成品。同目录的 `body-p01.html` 是正文片段，`p01.report.json` 记录所选版式和各轮校验结果。

默认 `--layout auto` 让模型按素材选择正式版式，也可以指定下表中的名称。通用版式的内容区可组合现有组件和图元；`layer-cutaway`、`exchange-brief`、`scope-atlas`、`dependency-review` 是保留原行为的签名版式，主槽仍绑定指定组件。`briefing` 的指标带仍要求指定图元。页头、结论条和图表脚本沿用原有规则。

| 名称 | 内容区 | 适合的组合示例 |
|---|---|---|
| layer-cutaway | 分层拆解主图、并列依据底栏 | 从应用层向下解释支撑能力 |
| exchange-brief | 去回主图、三栏交付说明 | 解释两角色互相传递的内容 |
| scope-atlas | 范围索引、嵌套主图、适用边界底栏 | 逐级缩小到目标空间或对象 |
| dependency-review | 顶部启动条件、中间分流合流图、下方门槛与例外 | 多路检查共同决定能否继续 |
| focus | 单个通栏 | 贯穿全页的流程或架构图 |
| compare | 左右等宽 | 两组并列业务及其指标 |
| sidebar | 左右约 2∶1 | 左侧时间轴，右侧指标环和说明 |
| overview | 上方通栏，下方等宽双栏 | 上方流程，下方两组细节 |
| briefing | 顶部指标带，下方宽窄两栏 | 指标对照、业务分类、发展沿革 |
| feature | 左侧主视觉通高，右侧上下两区 | 头条数字与两段注解 |
| panorama | 通栏总览，下方三列 | 演进路径与三项支撑 |
| bands | 三条横向通栏 | 三级治理职责 |
| quadrants | 两行两列 | 四项同级议题 |
| hub | 窄、宽、窄三栏 | 主体与两翼说明 |
| evidence | 双栏正文，紧凑数据底栏 | 两条主线与共同依据 |
| triptych | 等宽三栏 | 三项战略支柱 |
| sixup | 两行三列 | 六大业务板块 |
| L32 / answer-visual-action | 结论、主图与侧注、行动 | 判断、依据与下一步 |
| L33 / guide-right-visual | 左侧两项引导、右侧主图 | 先交代背景和边界，再读主体 |
| L34 / proofs-then-map | 三项依据、底部主图 | 并列依据汇总到总体解释 |
| L35 / alternating-comparison | 交错主次双行 | 两组内容分别配说明 |
| L36 / feature-notes-action | 主图、双注、底部行动 | 关系、条件与下一步 |
| L37 / center-four-supports | 中轴主图、四角支撑 | 主体及四方面说明 |
| L38 / map-side-two-proofs | 主图侧注、下方双依据 | 主体、边界和两项依据 |
| L39 / two-proofs-one-map | 双证据、下方主图 | 先观察，再汇总解释 |
| L40 / answer-three-action | 结论、三项展开、行动 | 一项判断分三方面展开 |
| L41 / main-weighted-supports | 主图、非等宽三项支撑 | 三项支撑突出中间重点 |
| L42 / two-main-three | 双提示、主图、三项收束 | 前提、主体和后续事项 |
| L43 / main-three-rail | 宽主图、三级侧栏 | 主体配背景、边界及下一步 |

运行 `.venv\Scripts\python.exe -m tools.layout_gallery` 可重建[正式版式纯占位展示册](formal-layouts.html)。**一个 HTML 覆盖全部 37 种正式版式，只显示占位，不填充组件或业务文案**。包含新增的 8 种骨架，不混入 L44–L63 待评候选。支持分类与搜索、点击放大、收藏和复制正式 key；不再提供“内容示例”切换。所有占位结构与样式已内嵌，不携带组件 CSS 或图表运行库，复制此文件即可离线打开。行列、槽位和权重读取正式注册表；内容自适应短带由占位标签自然撑开，实际内容仍会影响高度。占位预览不会更改 4 个签名版式及 briefing 在实际生成时的组件约束。默认发布根目录 `formal-layouts.html`，并同步更新内容完全一致的 `docs/site/formal-layouts.html`，保留文档站入口；加 `--export-pages` 才会额外导出 `out/layout-placeholders/` 的逐版式占位页。

回归：`.venv\Scripts\python.exe -m unittest tools.test_layout_gallery -v`。

`briefing` 适用于有多个指标和分组说明的素材。指标带借鉴 IVS1800 第 4 页的等宽列和共用底线，横向条目借鉴 DME IQ 第 6 页的关键词与说明行，分类栏目借鉴 ICT 人才生态第 4 页的并列服务目录。三种外观分别通过 `ppt-numwall--strip`、`ppt-numlist--rail` 和 `ppt-cards--catalog` 复用，在其他版式中也可独立使用。

版式在 `myppt/layouts.py` 中定义。模型为每个槽位输出带 `data-slot` 的内容，Python 按版式组装 Flex 行列，再对整页运行原有校验器。槽位缺失或重复也会进入修正流程。

## 环境准备（Windows，一次性）

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -e .
.venv\Scripts\python.exe tools\check_env.py   # 期望最后一行 RESULT   READY
```

装好后，本项目所有命令都用 `.venv\Scripts\python.exe`，不要用全局 python。

> 依赖只写在 `pyproject.toml`（TOML 强制 UTF-8，中文注释不会踩 GBK 解码的坑）。
> 原先那份 `requirements.txt` 已删除，避免两处维护漂移。

## 接入三步（顺序不可反）

1. **先注入 CSS**：把 `assets/components-v2.css` 塞进页面的 `<style>`。
2. **再给提示词**：将 `assets/prompt-v2.md` 和 `assets/component-playbook.md` 合并为 system message。流水线会自动合并并附上当前版式协议。
3. **最后跑校验**：生成结果交给 `tools/validate.py`。

顺序反了会出现「提示词里的类名在 CSS 里不存在」，全线 R09 报错。

## 输入素材样例

`inputs/` 下是这 10 页的输入素材：`source-10pages.md` 是整份，
`p01.md`…`p10.md` 是按页拆好的单页版——**一页输入对应一页输出**，喂单页更贴近真实用法。

```powershell
Get-Content inputs\p01.md -Raw | .venv\Scripts\python.exe -m myppt.client
```

文字均取自已交付的成品页，未做补写；若你有原始素材原文，直接覆盖这三个位置即可。

## 校验

```bash
.venv\Scripts\python.exe tools\validate.py out\p01.html
```

期望 `ERROR 0`。`WARN` 允许存在，但每一条都要能说出为什么。
依赖已在 `pyproject.toml` 声明（`beautifulsoup4` 纯 Python），装在 `.venv` 里，不动全局环境。

## DeepSeek

密钥只放在项目根的 `.env` 里，不进代码、不进版本库：

```powershell
Copy-Item .env.example .env      # 然后编辑 .env，把 key 填到等号后面
```

```ini
DEEPSEEK_API_KEY=sk-你的key
```

`.env` 已在 `.gitignore` 里排除；`tools\check_env.py` 会显示打码后的 key（`sk-…abcd 长度 35`），
从不打印原值。优先级：**真实环境变量 > `.env`**，所以临时用 `$env:DEEPSEEK_API_KEY=` 覆盖依然有效。

```bash
python -c "from myppt.client import DeepSeek; print(DeepSeek().ping())"
```

`myppt/client.py` 只做三件事：读 key、构造 `ChatDeepSeek`、把 `AIMessage` 还原成纯文本。
**不含**提示词拼装和分页逻辑——那部分等你定了生成流程再写。

入口点（和 `python -m myppt.client` 等价）：

```powershell
.venv\Scripts\myppt-client.exe --ping
.venv\Scripts\myppt-client.exe --ping --thinking --effort=max
.venv\Scripts\myppt-client.exe --pro --no-thinking   # 换 v4-pro，关思考
```

调用本身全交给 `langchain-deepseek`：`base_url`（`https://api.deepseek.com/v1`）、
重试退避、流式解析、消息类型转换都是它自带，`client.py` 里没有一行手写 HTTP。
换模型只改 `model` 参数：`deepseek-flash`（默认，快）/ `deepseek-v4-pro`（`--pro`）。

思考模式（2026-11 现状，官方文档）：

| 参数 | 取值 | 说明 |
|---|---|---|
| `thinking` | `True` / `False` / `None` | 对应 `{"thinking":{"type":"enabled"/"disabled"}}`；`None` = 跟服务端默认（当前默认开） |
| `reasoning_effort` | `low` / `high` / `max` | `low`、`medium` 等价 high；`xhigh` 等价 max |

思考文本不进 `content`，回在 `reasoning_content`；LangChain 把它放进
`AIMessage.additional_kwargs["reasoning_content"]`，`client.py` 摘到 `ds.last_reasoning`。
要一次拿两样用 `chat_with_reasoning()`，流式用 `stream(include_reasoning=True)`。

两条官方明写的坑：

1. **思考 token 和最终答案共享 `max_tokens`** — 预算给小了会「想完了没答案」，
   本项目生成整页 HTML 时至少留 4096，长页留 8192。
2. **请求里带 `tools` 时必须回传历次 `reasoning_content`**，漏一个就 HTTP 400；
   不带 tools 时它被忽略，可以丢。本项目当前不带 tools。

## 约定

- 输入：一页一个 `## 标题` 块，以 `【第 N 页 / 共 N 页】` 结尾（见提示词 §1）。
- 输出：`<body>…</body></html>` 片段，不含 `<style>`，CSS 由外部注入。
- 量级数据（近半 / 次大 / 数万亿）一律走 `ppt-rankbar`，不许画成柱高或饼块。


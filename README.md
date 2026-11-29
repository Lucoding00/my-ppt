# my-ppt

把「大纲 markdown」转成 1280×720 单页 HTML 幻灯片的资产与工具集。
**一次一页**生成，生成即校验，校验不过就把错误回喂重试。

## 目录

```
assets/prompt-v2.md      系统提示词（贴进 system message）
assets/component-playbook.md  素材证据、组件 HTML 骨架及槽位示例
assets/components-v2.css 组件 + 图元 + 装饰件样式（注入 <style>）
assets/deco/             从公司胶片 pptx 提取的图标 / 遮罩 / 折角原始素材
tools/validate.py        结构校验器 R01~R33
tools/check_env.py       环境自检（依赖 + 资产齐不齐）
myppt/client.py          DeepSeek 调用接口（骨架，读环境变量）
examples/body-p01.html   参考样例（body 片段，ERROR 0 / WARN 0）
inputs/source-10pages.md 输入素材样例（10 页，一整份）
inputs/p01..p10.md       输入素材样例（单页，喂 1:1 流水线用）
pyproject.toml           项目元数据 + 全部依赖（唯一来源）
out/                     生成的页面
```

## 版式与组件

[查看四种独立组件的 HTML 实拍图](examples/component-previews/overview.jpg)。在项目根目录运行 `python tools/layout_gallery.py` 可重建通栏与侧栏 HTML。

[打开组件选型册](examples/component-catalog.html)。现有 43 个入库组件，另有 70 个选型候选（P01–P70）。本批新增 AZ 同日时间窗、BA 验收状态链、BB 能力辐射图、BC 前后双条图。每项有 HTML 示例，可筛选、搜索、勾选并复制代号。

[查看 AL–AN 组件预览](examples/components-relationships.html)。AL 将图中编号和局部解读绑定，AM 按共同维度比较多列对象，AN 绘制并行分支汇向同一目标的关系。

[查看 AA–AG 组件预览](examples/components-new.html)。其中 DME IQ 客户版的四个组件分别来自第 12 页诊断推理链、第 13 页特性兼容矩阵、第 14 页案例成效行、第 16 页双路径接入图。

用 `myppt.pipeline` 从单页素材生成可预览的 HTML：

```powershell
.venv\Scripts\python.exe -m myppt.pipeline inputs/p01.md --layout sidebar --out out/composed
```

打开 `out/composed/page-p01.html` 查看成品。同目录的 `body-p01.html` 是正文片段，`p01.report.json` 记录所选版式和各轮校验结果。

默认 `--layout auto` 让模型按素材选择版式，也可以指定下表中的名称。每个内容区可独立组合现有组件和图元，页头、结论条和图表脚本沿用原有规则。

| 名称 | 内容区 | 适合的组合示例 |
|---|---|---|
| layer-cutaway | 分层拆解主图、并列依据底栏 | 从应用层向下解释支撑能力 |
| share-study | 百点占比与口径、通高背景栏 | 突出一项占比及其分母 |
| exchange-brief | 去回主图、三栏交付说明 | 解释两角色互相传递的内容 |
| scope-atlas | 范围索引、嵌套主图、适用边界底栏 | 逐级缩小到目标空间或对象 |
| process-audit | 通高阅读窄栏、上方大图、下方复核横条 | 多个角色按共同阶段对齐，用 AQ 泳道图读交接与并行 |
| range-review | 左侧区间图、右侧异常解读、底部口径 | 同单位项目的实际读数与各自参考区间 |
| dependency-review | 顶部启动条件、中间分流合流图、下方门槛与例外 | 多路检查共同决定能否继续 |
| evidence-review | 顶部问题、下方三栏，中间放证据图 | 阅读结论、依据、边界和下一步 |
| transition-review | 左侧迁移矩阵、右侧两组解读、底部统计范围 | 跟踪同一批对象的期初期末流向 |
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

运行 `.venv\Scripts\python.exe tools\layout_gallery.py` 可重建[版式选型册](out/layout-gallery/index.html)。点击缩略图放大，用左右方向键切换。“版式结构”显示实际分区。可勾选并复制版式代号，每个代号可直接传给 `--layout`。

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


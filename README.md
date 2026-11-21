# my-ppt

把「大纲 markdown」转成 1280×720 单页 HTML 幻灯片的资产与工具集。
**一次一页**生成，生成即校验，校验不过就把错误回喂重试。

## 目录

```
assets/prompt-v2.md      系统提示词（贴进 system message）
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
2. **再给提示词**：`assets/prompt-v2.md` 全文作为 system message。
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


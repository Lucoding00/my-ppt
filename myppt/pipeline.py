#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一页输入 → 一页输出：生成 → 校验 → 失败回喂。

    python -m myppt.pipeline inputs/p01.md
    python -m myppt.pipeline inputs/p01.md --rounds=4 --thinking
    python -m myppt.pipeline --all                      # inputs/p01..p10 全跑
    python -m myppt.pipeline inputs/p01.md --out=out --model=deepseek-v4-pro
    python -m myppt.pipeline --all --no-rhythm           # 关掉跨页节奏提示

默认 deepseek-flash + 关闭思考（思考 token 与答案共享 max_tokens 预算，长页容易被截断）。
一次跑多页时，前几页用过的版式与组件会作为「跨页节奏」注入下一页的 user message；
若某页与前面某页的版式+组件+图元完全相同，report.json 的 rhythm.repeat_of_earlier_page 为 true。
产物：out/body-pNN.html + out/pNN.report.json（每轮的错误数与耗时都在里面）。
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

from .client import DeepSeek, DeepSeekError
from .layouts import LAYOUTS, compose, layout_contract, resolve_layout
from .rhythm import deck_hint, is_repeat, parse_page

ROOT = Path(__file__).resolve().parent.parent
PROMPT_PATH = ROOT / "assets" / "prompt-v2.md"
COMPONENT_PLAYBOOK_PATH = ROOT / "assets" / "component-playbook.md"
VALIDATOR = ROOT / "tools" / "validate.py"
DEFAULT_OUT = ROOT / "out"

MAX_TOKENS = 8192
FENCE_RE = re.compile(r"```[a-zA-Z0-9_+-]*")

FEEDBACK = """上一轮输出被结构校验器判为不通过，错误如下：

{errors}

请逐条修正，重新输出完整的一页：以 <body> 开头、以 </body></html> 结尾。
只输出 HTML，不要解释、不要代码围栏、不要 <style>。"""


# ------------------------------------------------------------------ 装配
def load_system_prompt() -> str:
    return "\n\n".join(
        path.read_text(encoding="utf-8").strip()
        for path in (PROMPT_PATH, COMPONENT_PLAYBOOK_PATH)
    )


def build_user_message(page_md: str, hint: str = "") -> str:
    """素材 + 可选的跨页节奏提示；hint 为空时输出与旧版逐字相同。"""
    message = (
        "下面是一页素材。严格按系统提示词只生成**这一页**的 body 片段："
        "不合并、不拆分、不跨页取材。\n\n"
        "<素材>\n" + page_md.strip() + "\n</素材>"
    )
    if hint.strip():
        message += "\n\n" + hint.strip()
    return message


def extract_body(text: str) -> str:
    """剥掉代码围栏，从 <body 起截到 </html>（没有就截到 </body>）。"""
    cleaned = FENCE_RE.sub("", text).replace("```", "").strip()
    start = cleaned.find("<body")
    if start == -1:
        return cleaned  # 交给校验器报错，不在这里猜
    body = cleaned[start:]
    for closer in ("</html>", "</body>"):
        end = body.rfind(closer)
        if end != -1:
            return body[: end + len(closer)].strip()
    return body.strip()


# ------------------------------------------------------------------ 校验
def run_validator(body: str) -> tuple[int, list[str], dict]:
    """跑 tools/validate.py --json，返回 (错误数, 错误清单, 原始报告)。

    必须给子进程加 -X utf8：Windows 下 python 的 stdin 默认按 cp936 解码，
    中文一路被打碎成乱码再送进校验器，会误报一堆 R09/R20。
    """
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(VALIDATOR), "--json", "-"],
        input=body, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        tail = (proc.stdout or "")[-300:] + (proc.stderr or "")[-300:]
        return 999, [f"校验器输出无法解析：{tail.strip()}"], {}
    errors = [
        f"[{it.get('rule', '??')}] {it.get('msg', '')}"
        for it in data.get("items", [])
        if it.get("level") == "ERROR"
    ]
    return int(data.get("errors", len(errors))), errors, data


# ------------------------------------------------------------------ 主循环
def generate_page(page_md: str, ds: DeepSeek, *, rounds: int = 3, verbose: bool = True,
                  layout: str = "auto", history: str = ""):
    messages = [
        {"role": "system", "content": load_system_prompt() + "\n" + layout_contract(layout)},
        {"role": "user", "content": build_user_message(page_md, history)},
    ]
    record: dict = {"model": ds.model, "thinking": ds.thinking, "rounds": [], "ok": False,
                    "history": bool(history.strip())}
    body = ""

    for i in range(1, rounds + 1):
        started = time.perf_counter()
        raw = ds.chat(messages, max_tokens=MAX_TOKENS)
        body = extract_body(raw)
        cost_ms = int((time.perf_counter() - started) * 1000)
        try:
            body, selected_layout = compose(body, layout)
        except ValueError as exc:
            errors, items = 1, [str(exc)]
        else:
            record["layout"] = selected_layout
            errors, items, _ = run_validator(body)
        record["rounds"].append({
            "round": i, "errors": errors, "error_items": items[:20],
            "chars": len(body), "latency_ms": cost_ms,
        })
        if verbose:
            print(f"  第 {i} 轮：{len(body)} 字符，ERROR {errors}，{cost_ms} ms", flush=True)
            for item in items[:8]:
                print(f"      ✗ {item}", flush=True)
        if errors == 0:
            record["ok"] = True
            break
        if i < rounds:
            messages.append({"role": "assistant", "content": raw})
            messages.append({
                "role": "user",
                "content": FEEDBACK.format(errors="\n".join(f"- {x}" for x in items[:30])),
            })

    record["usage"] = dict(ds._session_usage)
    return body, record


# ------------------------------------------------------------------ CLI
def parse_args(argv: list[str]) -> dict:
    opts = {"paths": [], "all": False, "rounds": 3, "out": DEFAULT_OUT,
            "model": "deepseek-flash", "thinking": False, "quiet": False, "layout": "auto",
            "rhythm": True}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--all":
            opts["all"] = True
        elif a == "--thinking":
            opts["thinking"] = True
        elif a == "--quiet":
            opts["quiet"] = True
        elif a == "--no-rhythm":
            opts["rhythm"] = False
        elif a == "--layout" or a.startswith("--layout="):
            if a == "--layout" and i + 1 >= len(argv):
                raise ValueError("--layout 需要指定版式名")
            opts["layout"] = resolve_layout(a.split("=", 1)[1] if "=" in a else argv[i + 1])
            if opts["layout"] not in ("auto", *LAYOUTS):
                raise ValueError("可选版式：" + ", ".join(("auto", *LAYOUTS)) + "；L32–L43 也可作别名")
            i += 0 if "=" in a else 1
        elif a == "--rounds" or a.startswith("--rounds="):
            opts["rounds"] = int(a.split("=", 1)[1] if "=" in a else argv[i + 1])
            i += 0 if "=" in a else 1
        elif a == "--out" or a.startswith("--out="):
            opts["out"] = Path(a.split("=", 1)[1] if "=" in a else argv[i + 1])
            i += 0 if "=" in a else 1
        elif a == "--model" or a.startswith("--model="):
            opts["model"] = a.split("=", 1)[1] if "=" in a else argv[i + 1]
            i += 0 if "=" in a else 1
        elif not a.startswith("--"):
            opts["paths"].append(Path(a))
        i += 1
    if opts["all"] or not opts["paths"]:
        opts["paths"] = sorted((ROOT / "inputs").glob("p[0-9][0-9].md"))
    return opts


def main(argv: list[str] | None = None) -> int:
    # Windows 控制台默认 GBK，打印 ✗ 之类字符会直接崩；统一改 UTF-8。
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    try:
        opts = parse_args(list(sys.argv[1:] if argv is None else argv))
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 2
    if not opts["paths"]:
        print("没有输入文件。例：python -m myppt.pipeline inputs/p01.md", file=sys.stderr)
        return 2

    try:
        ds = DeepSeek(model=opts["model"], thinking=opts["thinking"])
    except DeepSeekError as exc:
        print(f"[未就绪] {exc}", file=sys.stderr)
        return 2

    out_dir: Path = opts["out"]
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"模型 {opts['model']} · 思考 {'开' if opts['thinking'] else '关'} · "
          f"每页最多 {opts['rounds']} 轮 · 共 {len(opts['paths'])} 页", flush=True)

    failed = []
    pages: list[dict] = []
    for path in opts["paths"]:
        page_md = Path(path).read_text(encoding="utf-8")
        name = Path(path).stem
        hint = deck_hint(pages) if opts["rhythm"] else ""
        print(f"\n[{name}] {Path(path).name}" + ("（已注入跨页节奏）" if hint else ""), flush=True)
        try:
            body, record = generate_page(page_md, ds, rounds=opts["rounds"],
                                        verbose=not opts["quiet"], layout=opts["layout"],
                                        history=hint)
        except DeepSeekError as exc:
            print(f"  [失败] {exc}", file=sys.stderr, flush=True)
            failed.append(name)
            continue

        page = parse_page(body)
        record["rhythm"] = {
            "index": len(pages) + 1,
            "hint": bool(hint),
            "layout": page["layout"],
            "components": page["components"],
            "repeat_of_earlier_page": is_repeat(page, pages),
        }
        (out_dir / f"body-{name}.html").write_text(body, encoding="utf-8")
        (out_dir / f"{name}.report.json").write_text(
            json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        pages.append(page)
        if record["rhythm"]["repeat_of_earlier_page"]:
            print("  提示：本页的版式+组件+图元与前面某页完全相同，可换版式重跑", flush=True)
        verdict = "通过" if record["ok"] else f"未通过（{len(record['rounds'])} 轮后放弃）"
        print(f"  → {verdict}；{out_dir / f'body-{name}.html'}", flush=True)
        if not record["ok"]:
            failed.append(name)
        else:
            subprocess.run([sys.executable, str(ROOT / "tools" / "wrap_page.py"),
                            str(out_dir / f"body-{name}.html")], check=True)

    print(f"\n累计 usage：{ds._session_usage}", flush=True)
    if failed:
        print(f"未通过：{', '.join(failed)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

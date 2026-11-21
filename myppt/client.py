#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DeepSeek 调用接口（LangChain 薄壳）。

只做四件事：读 key、构造 ChatDeepSeek、把 AIMessage 还原成纯文本、把
reasoning_content 单独摘出来。base_url、重试退避、流式解析、消息类型转换
全交给 langchain-deepseek。

模型（2026-11 现状）：
    deepseek-flash     快，默认；现由 V4.1-Flash 提供服务
    deepseek-v4-pro    更强，贵，复杂任务用

思考模式：
    thinking         True=开 / False=关 / None=跟服务端默认（当前默认就是开）
    reasoning_effort low / high / max（low、medium 等价于 high；xhigh 等价于 max）
    思考文本回在 message.reasoning_content，LangChain 放进 additional_kwargs。

两个坑（官方文档明写）：
    1. 思考 token 与最终答案共享 max_tokens 预算——预算给小了会「想完了没答案」。
    2. 请求里带 tools 时，历次 reasoning_content 必须原样回传，漏了直接 HTTP 400；
       不带 tools 时它会被忽略，可以丢。

用法：
    $env:DEEPSEEK_API_KEY="sk-..."
    python -m myppt.client --ping                    # 连通性自检
    python -m myppt.client --effort max < p01.md     # 单轮对话，最高思考档
"""
from __future__ import annotations

import json
import os
import sys
import time
from dataclasses import dataclass, field
from typing import Iterable, Sequence

from langchain_core.messages import BaseMessage, convert_to_messages
from langchain_deepseek import ChatDeepSeek

try:
    from .env import load_env          # python -m myppt.client / 入口点
except ImportError:                     # 直接跑 myppt\client.py 时没有包上下文
    from env import load_env

DEFAULT_MODEL = "deepseek-flash"
PRO_MODEL = "deepseek-v4-pro"
ENV_KEY = "DEEPSEEK_API_KEY"
EFFORTS = ("low", "high", "max")

_KEY_HINT = (
    "未设置 DEEPSEEK_API_KEY。\n"
    "  首选：把 key 写进项目根的 .env 文件里（DEEPSEEK_API_KEY=sk-...），\n"
    "        该文件已在 .gitignore 中排除，不会进版本库。\n"
    '  临时：Windows PowerShell  $env:DEEPSEEK_API_KEY="sk-..."\n'
    "        macOS / Linux       export DEEPSEEK_API_KEY=sk-..."
)


class DeepSeekError(RuntimeError):
    """调用失败（缺少 key、鉴权、限流、网络、返回体异常）。"""


@dataclass
class DeepSeek:
    model: str = DEFAULT_MODEL
    temperature: float = 0.2
    max_retries: int = 3
    request_timeout: float = 180.0
    thinking: bool | None = False         # 项目默认关；None = 不表态，跟服务端默认（当前默认开）
    reasoning_effort: str | None = None   # low / high / max
    api_key: str | None = None
    last_reasoning: str = field(default="", init=False, repr=False)
    _session_usage: dict = field(default_factory=dict, repr=False)
    _chat: ChatDeepSeek = field(init=False, repr=False)

    def __post_init__(self) -> None:
        load_env()  # 有 .env 就读；真实环境变量优先，不会被覆盖
        key = (self.api_key or os.environ.get(ENV_KEY, "")).strip()
        if not key:
            raise DeepSeekError(_KEY_HINT)
        if self.reasoning_effort and self.reasoning_effort not in EFFORTS:
            raise DeepSeekError(f"reasoning_effort 只能是 {EFFORTS}，收到 {self.reasoning_effort!r}")
        # ChatDeepSeek 自带 base_url / max_retries / 流式；key 只在内存里传，不落盘
        self._chat = ChatDeepSeek(
            model=self.model,
            temperature=self.temperature,
            max_retries=self.max_retries,
            request_timeout=self.request_timeout,
            api_key=key,
            **self._thinking_kwargs(self.thinking, self.reasoning_effort),
        )

    # ---------------------------------------------------------------- 核心
    def chat(
        self,
        messages: Sequence[dict] | Sequence[BaseMessage],
        *,
        temperature: float | None = None,
        max_tokens: int | None = None,
        json_mode: bool = False,
        thinking: bool | None = None,
        reasoning_effort: str | None = None,
        extra: dict | None = None,
    ) -> str:
        """单轮请求，返回 assistant 的纯文本。

        思考文本不混进返回值，放到 self.last_reasoning；
        需要同时拿到两者时用 chat_with_reasoning()。
        """
        text, self.last_reasoning = self.chat_with_reasoning(
            messages, temperature=temperature, max_tokens=max_tokens,
            json_mode=json_mode, thinking=thinking,
            reasoning_effort=reasoning_effort, extra=extra,
        )
        return text

    def chat_with_reasoning(self, messages, **kwargs) -> tuple[str, str]:
        """返回 (答案, 思考过程)。思考关闭时第二项为空串。"""
        runnable = self._bind(**kwargs)
        ai = self._invoke(runnable, convert_to_messages(list(messages)))
        self._record_usage(ai)
        reasoning = str(ai.additional_kwargs.get("reasoning_content") or "")
        text = ai.content if isinstance(ai.content, str) else str(ai.content)
        if not text.strip():
            raise DeepSeekError(
                "assistant content 为空（可能是 max_tokens 被思考过程吃完，或被安全策略拦截）"
            )
        return text, reasoning

    def chat_messages(self, system: str, user: str, **kw) -> str:
        """便捷封装：system + 单条 user。"""
        return self.chat(
            [{"role": "system", "content": system}, {"role": "user", "content": user}], **kw
        )

    def stream(self, messages, *, include_reasoning: bool = False, **kw) -> Iterable:
        """流式输出。include_reasoning=True 时 yield ("reasoning"|"answer", 片段)。"""
        runnable = self._bind(**kw)
        try:
            for chunk in runnable.stream(convert_to_messages(list(messages))):
                piece = chunk.content if isinstance(chunk.content, str) else str(chunk.content)
                if piece:
                    yield ("answer", piece) if include_reasoning else piece
                thought = chunk.additional_kwargs.get("reasoning_content")
                if include_reasoning and thought:
                    yield ("reasoning", str(thought))
        except Exception as exc:  # noqa: BLE001 - 统一收敛成 DeepSeekError
            raise DeepSeekError(f"{type(exc).__name__}: {str(exc)[:500]}") from exc

    # ---------------------------------------------------------------- 自检
    def ping(self, max_tokens: int = 256) -> dict:
        """最小请求，验证 key 与网络。返回模型回显、思考开关与累计用量。"""
        started = time.perf_counter()
        text, reasoning = self.chat_with_reasoning(
            [{"role": "user", "content": "只回复两个字：就绪"}],
            temperature=0, max_tokens=max_tokens,
        )
        return {
            "ok": True,
            "model": self.model,
            "base_url": str(getattr(self._chat, "api_base", "")),
            "thinking": self.thinking,
            "reasoning_effort": self.reasoning_effort,
            "reply": text.strip(),
            "reasoning_chars": len(reasoning),
            "latency_ms": int((time.perf_counter() - started) * 1000),
            "usage": self._session_usage,
        }

    # ---------------------------------------------------------------- 内部
    @staticmethod
    def _thinking_kwargs(thinking: bool | None, effort: str | None) -> dict:
        kw: dict = {}
        if thinking is not None:
            kw["extra_body"] = {"thinking": {"type": "enabled" if thinking else "disabled"}}
        if effort:
            kw["reasoning_effort"] = effort
        return kw

    def _bind(self, *, temperature=None, max_tokens=None, json_mode=False,
              thinking=None, reasoning_effort=None, extra=None):
        kw: dict = {}
        if temperature is not None:
            kw["temperature"] = temperature
        if max_tokens is not None:
            kw["max_tokens"] = max_tokens
        if json_mode:
            kw["response_format"] = {"type": "json_object"}
        kw.update(self._thinking_kwargs(thinking, reasoning_effort))
        if extra:
            kw.update(extra)
        return self._chat.bind(**kw) if kw else self._chat

    @staticmethod
    def _invoke(runnable, messages: list[BaseMessage]):
        try:
            return runnable.invoke(messages)
        except Exception as exc:  # noqa: BLE001
            raise DeepSeekError(f"{type(exc).__name__}: {str(exc)[:500]}") from exc

    def _record_usage(self, ai) -> None:
        usage = getattr(ai, "usage_metadata", None) or {}
        for k, v in usage.items():
            if isinstance(v, int):
                self._session_usage[k] = self._session_usage.get(k, 0) + v


def main(argv: list[str] | None = None) -> int:
    if argv is None:  # 作为 console_scripts 入口点被调用时不带参数
        argv = sys.argv[1:]

    model = PRO_MODEL if "--pro" in argv else DEFAULT_MODEL
    thinking: bool | None = None
    if "--no-thinking" in argv:
        thinking = False
    elif "--thinking" in argv:
        thinking = True
    effort = None
    for flag in EFFORTS:
        if f"--effort={flag}" in argv or flag in argv:
            effort = flag

    try:
        ds = DeepSeek(model=model, thinking=thinking, reasoning_effort=effort)
    except DeepSeekError as exc:
        print(f"[未就绪] {exc}", file=sys.stderr)
        return 2

    try:
        if "--ping" in argv:
            print(json.dumps(ds.ping(), ensure_ascii=False, indent=1))
            return 0

        text = sys.stdin.read().strip() or "用一句中文说明你是什么模型。"
        answer, reasoning = ds.chat_with_reasoning(
            [{"role": "user", "content": text}], max_tokens=4096
        )
        if reasoning:
            print(f"[思考 {len(reasoning)} 字]", file=sys.stderr)
        print(answer)
        print(f"\n[usage] {ds._session_usage}", file=sys.stderr)
        return 0
    except DeepSeekError as exc:
        print(f"[失败] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

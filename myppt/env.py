"""极简 .env 读取（纯标准库，不引入 python-dotenv）。

支持写法：
    DEEPSEEK_API_KEY=sk-xxxx
    export DEEPSEEK_API_KEY=sk-xxxx
    # 整行注释
    值用单/双引号包裹（此时不解析行内 #）；未加引号时，值后面的 ` # 注释` 会被剥掉

规则：已经存在的 os.environ 不会被覆盖——命令行里临时设的变量优先级最高。
"""
from __future__ import annotations

import os
from pathlib import Path

ENV_NAME = ".env"


def project_root() -> Path:
    """myppt/ 的上一级，即项目根。"""
    return Path(__file__).resolve().parent.parent


def find_env_file(start: Path | None = None) -> Path | None:
    """从 start（默认当前目录）逐级向上找 .env，找不到再看项目根。"""
    here = (start or Path.cwd()).resolve()
    for base in (here, *here.parents):
        candidate = base / ENV_NAME
        if candidate.is_file():
            return candidate
    root_env = project_root() / ENV_NAME
    return root_env if root_env.is_file() else None


def parse_env_text(text: str) -> dict[str, str]:
    data: dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip().lstrip("\ufeff")
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        if "=" not in line:
            continue
        name, _, value = line.partition("=")
        name = name.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]
        elif " #" in value:
            value = value.split(" #", 1)[0].rstrip()
        if name:
            data[name] = value
    return data


def load_env(path: Path | None = None, *, override: bool = False) -> Path | None:
    """把 .env 注入 os.environ，返回实际读到的文件（没找到返回 None）。"""
    env_path = Path(path) if path else find_env_file()
    if not env_path or not env_path.is_file():
        return None
    text = env_path.read_text(encoding="utf-8", errors="replace")
    for name, value in parse_env_text(text).items():
        if override or name not in os.environ:
            os.environ[name] = value
    return env_path

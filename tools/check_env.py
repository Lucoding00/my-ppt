r"""环境自检：依赖 / 资产 / .env 里的 key。

用法（在 my-ppt 目录下）:
    .venv\Scripts\python.exe tools\check_env.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myppt.env import find_env_file, load_env  # noqa: E402

KEY_NAME = "DEEPSEEK_API_KEY"


def mask(value: str) -> str:
    value = value.strip()
    if not value:
        return "(空)"
    if len(value) <= 10:
        return "*" * len(value)
    return f"{value[:3]}…{value[-4:]}  长度 {len(value)}"


def main() -> int:
    print(f"python   {sys.version.split()[0]}  ({sys.executable})")
    ok = True
    try:
        import bs4
        print(f"bs4      {bs4.__version__}")
    except ImportError:
        print("bs4      MISSING  ->  .venv\\Scripts\\python.exe -m pip install -e .")
        ok = False

    # 可选依赖：主流程要接模型时才有意义，缺了不算 NOT READY
    for mod in ("langchain", "langchain_core", "langchain_deepseek"):
        try:
            m = __import__(mod)
            print(f"{mod:<8} {getattr(m, '__version__', 'installed')}")
        except ImportError:
            print(f"{mod:<8} not installed (optional)")
    try:
        from langchain_deepseek import ChatDeepSeek  # noqa: F401
        print("ChatDeepSeek  importable")
    except Exception as exc:
        print(f"ChatDeepSeek  MISSING ({type(exc).__name__})")

    for rel in ("assets/prompt-v2.md", "assets/component-playbook.md",
                "assets/components-v2.css", "tools/validate.py"):
        p = ROOT / rel
        print(f"{'ok  ' if p.is_file() else 'MISS'}     {rel}  {p.stat().st_size if p.is_file() else 0} B")
        ok = ok and p.is_file()

    # 密钥只显示打码后的形态，绝不打印原值
    env_path = find_env_file(ROOT)
    load_env(env_path)
    print(f".env     {env_path if env_path else '未找到（把 .env.example 复制成 .env）'}")
    from os import environ
    key = environ.get(KEY_NAME, "")
    print(f"key      {mask(key)}  ← {KEY_NAME}")

    print("RESULT   " + ("READY" if ok else "NOT READY"))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())


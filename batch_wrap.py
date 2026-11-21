
import sys
sys.path.insert(0, 'D:/Code/MyCode/PythonProject/my-ppt/tools')
from wrap_page import wrap
from pathlib import Path

root = Path('D:/Code/MyCode/PythonProject/my-ppt')
base_shell = (root / 'assets' / 'base-shell.css').read_text(encoding='utf-8')
components = (root / 'assets' / 'components-v2.css').read_text(encoding='utf-8')
css = base_shell + "\n" + components

out_dir = root / 'out'
for i in range(1, 11):
    body_path = out_dir / f'body-p{i:02d}.html'
    page_path = out_dir / f'page-p{i:02d}.html'
    body = body_path.read_text(encoding='utf-8')
    page = wrap(body, css)
    page_path.write_text(page, encoding='utf-8')
    print(f'{body_path.name} -> {page_path.name} ({len(page)} 字符)')

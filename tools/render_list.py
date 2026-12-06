#!/opt/venv/bin/python
"""レジストリのリスト(module:attr)を順にレンダリングする。 例: render_list.py scenes.astro.reg_x2:CH_X2 [--fps 30]"""
import importlib, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
from render import render  # noqa
spec = sys.argv[1]
mod, attr = spec.split(":")
lst = getattr(importlib.import_module(mod), attr)
a, b = (sys.argv[2].split(":") if len(sys.argv) > 2 else ("", ""))
lst = lst[int(a or 0):int(b) if b else None]
for f, c in lst:
    render(f, c, 30)
print("LIST DONE", spec)

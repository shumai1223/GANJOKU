#!/opt/venv/bin/python
"""docs/answers_audit_chem.md の表を model から生成する（先頭の「食い違い」節は手書きで残す）。"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from model.chem_answers import rows

out = ROOT / "docs" / "answers_audit_chem.md"
txt = out.read_text() if out.exists() else ""
head = txt.split("<!--TABLE-->")[0] if "<!--TABLE-->" in txt else txt
t = "| 問題番号 | 式 | 答え | 資料 |\n|---|---|---|---|\n" + "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows())
out.write_text(head.rstrip() + "\n\n<!--TABLE-->\n" + t + "\n")
print("wrote", out, len(rows()), "rows")

#!/opt/venv/bin/python
"""章 N の mp4 の長さと QA（layout/motion）の合計を docs/PROGRESS_chem.md に追記する。  使い方: progress_chem.py N"""
import json, subprocess, sys, datetime
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from scenes.chem.registry import CHAPTERS

n = int(sys.argv[1])
ch = CHAPTERS[n - 1]
mp4 = ROOT / "out" / "chapters" / f"chem_{n:02d}.mp4"
d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)]).decode())
lay = mot = 0
rows = []
for f, c in ch["scenes"]:
    q = json.load(open(ROOT / "out" / "scenes" / f"{c}.qa.json"))
    lay += len(q["layout"]); mot += len(q["motion"])
    rows.append(f"{c} {q['duration']:.0f}s")
out = ROOT / "docs" / "PROGRESS_chem.md"
if not out.exists():
    out.write_text("# 化学 PROGRESS\n\n章ごとのビルド結果（1920x1080 30fps・実音声）。QA = layout_issues / motion_issues の合計。\n\n")
with open(out, "a") as fh:
    fh.write(f"## {ch['title']}\n- mp4: `{mp4.relative_to(ROOT)}`\n- 長さ: {d:.0f} 秒（{d/60:.1f} 分）\n- QA: layout_issues={lay} motion_issues={mot}\n- シーン: {' / '.join(rows)}\n- 記録: {datetime.datetime.now():%Y-%m-%d %H:%M}\n\n")
print(n, f"{d:.0f}s", lay, mot)

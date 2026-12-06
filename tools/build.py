#!/opt/venv/bin/python
"""章のシーンをレンダリング（キャッシュ）して連結し、チャプター付きの mp4 を out/ に出す。

  /opt/venv/bin/python tools/build.py physics|chem|astro [--jobs 1] [--only 1,2] [--fps 30]

scenes/<domain>/registry.py の CHAPTERS = [{"title": "...", "scenes": [(file, ClassName), ...]}, ...] を読む。
章ごとの mp4 も out/chapters/ に出す。
"""
import argparse, importlib, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
from render import render  # noqa

NAMES = {"physics": "理科1_物理", "chem": "理科1_化学", "astro": "理科2_天体"}


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).decode())


def concat(files, out: Path, chapters=None):
    out.parent.mkdir(parents=True, exist_ok=True)
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{Path(f).resolve()}'\n" for f in files))
    meta = out.with_suffix(".meta")
    if chapters:
        s = ";FFMETADATA1\n"
        for title, t0, t1 in chapters:
            s += f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(t0*1000)}\nEND={int(t1*1000)}\ntitle={title}\n"
        meta.write_text(s)
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(meta),
               "-map_metadata", "1", "-map_chapters", "1", "-c", "copy", "-movflags", "+faststart", str(out)]
    else:
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
               "-movflags", "+faststart", str(out)]
    subprocess.check_call(cmd)
    lst.unlink(); 
    if chapters: meta.unlink()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("domain"); ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--only", default=""); ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()
    reg = importlib.import_module(f"scenes.{a.domain}.registry")
    chs = reg.CHAPTERS
    only = {int(x) for x in a.only.split(",") if x} if a.only else None
    jobs = [(f, s) for i, c in enumerate(chs, 1) if (only is None or i in only) for f, s in c["scenes"]]
    with ThreadPoolExecutor(a.jobs) as ex:
        res = dict(zip([s for _, s in jobs], ex.map(lambda j: render(j[0], j[1], a.fps), jobs)))
    allfiles, chapters, t = [], [], 0.0
    for i, c in enumerate(chs, 1):
        if only is not None and i not in only:
            continue
        files = [res[s] for _, s in c["scenes"]]
        d = sum(dur(f) for f in files)
        concat(files, ROOT / "out" / "chapters" / f"{a.domain}_{i:02d}.mp4")
        chapters.append((c["title"], t, t + d)); t += d; allfiles += files
    if only is None:
        concat(allfiles, ROOT / "out" / f"{NAMES[a.domain]}.mp4", chapters)
        print("built", NAMES[a.domain], f"{t/60:.1f} min")
    else:
        print("built chapters", sorted(only))


if __name__ == "__main__":
    main()

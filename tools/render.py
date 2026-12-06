#!/opt/venv/bin/python
"""1シーン（Scene クラス1つ）をレンダリングして、ナレーションを合成した mp4 を out/scenes/ に出す。

  /opt/venv/bin/python tools/render.py scenes/physics/p01_work.py P01Work [--fps 30] [--res 1920x1080] [--force]

- キャッシュ: シーンのソース＋lib/＋model/＋data/ のハッシュが変わらなければ再レンダリングしない。
- 出力: out/scenes/<Scene>.mp4（音声込み）, <Scene>.qa.json（レイアウト・動きの検査結果）, <Scene>.audio.json
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = "/opt/venv/bin/python"
MANIM = "/opt/venv/bin/manim"


def src_hash(scene_file: Path, extra_dirs=("lib", "model"), fps=30, res="1920x1080"):
    h = hashlib.sha1()
    h.update(f"{fps}|{res}".encode())
    h.update(scene_file.read_bytes())
    in_physics = "/physics/" in str(scene_file).replace("\\", "/")
    for d in extra_dirs:
        for p in sorted((ROOT / d).rglob("*.py")):
            # 物理担当の部品（lib/phys_*.py, model/physics*.py）は物理以外のシーンのキャッシュに影響させない
            if not in_physics and (p.name.startswith("phys_") or p.name.startswith("physics")):
                continue
            h.update(p.read_bytes())
    for p in sorted((ROOT / "data").glob("*.json")) + sorted((ROOT / "data").glob("*.npy")):
        h.update(p.name.encode()); h.update(str(p.stat().st_size).encode())
    return h.hexdigest()[:16]


def mux_audio(video: Path, audio_json: Path, out: Path):
    """audio.json の各クリップを開始時刻に置いた音声トラックを作り、映像と合成する。"""
    from pydub import AudioSegment
    meta = json.loads(audio_json.read_text())
    total_ms = int(meta["duration"] * 1000) + 500
    track = AudioSegment.silent(duration=total_ms, frame_rate=48000)
    for c in meta["clips"]:
        if not c.get("mp3"):
            continue
        seg = AudioSegment.from_file(c["mp3"]).set_frame_rate(48000).set_channels(2)
        track = track.overlay(seg, position=int(c["t"] * 1000))
    track = track.set_channels(2)
    wav = out.with_suffix(".wav")
    track.export(wav, format="wav")
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(wav),
                           "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                           "-shortest", str(out)])
    wav.unlink()


def render(scene_file: str, scene: str, fps=30, res="1920x1080", force=False, quiet=True):
    sf = (ROOT / scene_file).resolve()
    outdir = ROOT / "out" / "scenes"
    outdir.mkdir(parents=True, exist_ok=True)
    final = outdir / f"{scene}.mp4"
    stamp = outdir / f"{scene}.hash"
    hsh = src_hash(sf, fps=fps, res=res)
    if not force and final.exists() and stamp.exists() and stamp.read_text() == hsh:
        print(f"[cache] {scene}")
        return final
    w, h = res.split("x")
    media = ROOT / "cache" / "media" / scene
    if media.exists():
        shutil.rmtree(media)
    env = dict(os.environ, SCI_OUT=str(outdir), PYTHONPATH=str(ROOT))
    cmd = [MANIM, "render", "-r", f"{w},{h}", "--fps", str(fps), "--disable_caching",
           "--media_dir", str(media), "--encoder-option", "crf=17", "--encoder-option", "preset=veryfast",
           str(sf), scene]
    t0 = time.time()
    p = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if p.returncode != 0:
        print(p.stdout[-3000:], p.stderr[-4000:])
        raise SystemExit(f"render failed: {scene}")
    cand = list(media.rglob(f"{scene}.mp4"))
    if not cand:
        raise SystemExit(f"no output for {scene}")
    silent = cand[0]
    mux_audio(silent, outdir / f"{scene}.audio.json", final)
    stamp.write_text(hsh)
    shutil.rmtree(media, ignore_errors=True)
    qa = json.loads((outdir / f"{scene}.qa.json").read_text())
    print(f"[done] {scene}  {qa['duration']:.1f}s  render {time.time()-t0:.0f}s  "
          f"layout_issues={len(qa['layout'])} motion_issues={len(qa['motion'])}")
    return final


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("scene")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--res", default="1920x1080")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    render(a.file, a.scene, a.fps, a.res, a.force)

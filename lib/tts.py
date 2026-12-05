"""日本語ナレーション（edge-tts, ja-JP-NanamiNeural）。文章のハッシュでキャッシュする。

プロキシの CA を certifi に足した束を使う（TLS 検証は無効にしていない）。
"""
import asyncio, hashlib, json, os, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "cache" / "tts"
VOICE = "ja-JP-NanamiNeural"
RATE = "-4%"
_BUNDLE = ROOT / "cache" / "combined_ca.pem"


def _ensure_bundle():
    import certifi
    if not _BUNDLE.exists():
        extra = Path("/root/.ccr/ca-bundle.crt")
        data = Path(certifi.where()).read_bytes()
        if extra.exists():
            data += b"\n" + extra.read_bytes()
        _BUNDLE.parent.mkdir(parents=True, exist_ok=True)
        _BUNDLE.write_bytes(data)
    certifi.where = lambda: str(_BUNDLE)


def _duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(out.decode().strip())


def synth(text: str, voice: str = VOICE, rate: str = RATE):
    """text を読み上げた mp3 のパスと長さ(秒)を返す。"""
    CACHE.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha1(f"{voice}|{rate}|{text}".encode()).hexdigest()[:20]
    mp3 = CACHE / f"{key}.mp3"
    meta = CACHE / f"{key}.json"
    if mp3.exists() and meta.exists():
        return mp3, json.loads(meta.read_text())["dur"]
    if os.environ.get("SCI_NO_TTS"):
        # テスト用: 1文字0.15秒の無音を仮定
        return None, max(0.5, 0.15 * len(text))
    _ensure_bundle()
    import edge_tts

    async def run():
        c = edge_tts.Communicate(text, voice, rate=rate)
        await c.save(str(mp3))

    last = None
    for _ in range(4):
        try:
            asyncio.run(run())
            if mp3.exists() and mp3.stat().st_size > 1000:
                break
        except Exception as e:  # ネットワークの一時失敗
            last = e
    else:
        raise RuntimeError(f"TTS failed: {last}")
    d = _duration(mp3)
    meta.write_text(json.dumps({"dur": d, "text": text}, ensure_ascii=False))
    return mp3, d

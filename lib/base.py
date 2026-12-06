"""全シーン共通の土台。字幕・ナレーション同期・「考える間」・レイアウト検査・動きの検査を一手に引き受ける。

使い方（概略）:
    class MyScene(SciScene):
        def construct(self):
            self.say("今日のゴールは、仕事の求め方です。")   # 字幕を出し、音声の開始時刻を記録（ノンブロッキング）
            self.play(FadeIn(title))                          # 音声と同時に進む
            self.sync()                                       # 音声が終わるまで待つ
"""
import json, os, re
from pathlib import Path
from manim import (Scene, VGroup, Rectangle, Text, Circle, Arc, FadeIn, FadeOut, Create, UpdateFromAlphaFunc,
                   linear, DOWN, UP, LEFT, RIGHT, ORIGIN, PI, TAU, ValueTracker, smooth, config)
import numpy as np
from . import theme as th
from .text import T, M, Title
from .tts import synth
from .audit import Audit
from . import qa as qamod

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = Path(os.environ.get("SCI_OUT", ROOT / "out" / "scenes"))


def _wrap_sub(text: str) -> str:
    """字幕を最大2行・1行24字以内に折る。折れないときは ValueError。"""
    n = len(text.replace(" ", ""))
    if n <= th.SUB_MAX_CHARS_PER_LINE:
        return text
    if n > th.SUB_MAX_CHARS_PER_LINE * th.SUB_MAX_LINES:
        raise ValueError(f"字幕が長すぎる({n}字>48字)。say を分けること: {text!r}")
    # 句読点で折る候補のうち、中央に近く、両方が24字以内のもの
    best, bestd = None, 99
    for m in re.finditer(r"[、。，,」）)]", text):
        i = m.end()
        a, b = len(text[:i]), len(text[i:])
        if 0 < a <= th.SUB_MAX_CHARS_PER_LINE and 0 < b <= th.SUB_MAX_CHARS_PER_LINE:
            d = abs(a - b)
            if d < bestd:
                best, bestd = i, d
    if best is None:
        # 句読点で折れない: 均等割り（助詞の前を優先）
        half = (len(text) + 1) // 2
        best = half
        for k in range(half, max(half - 6, 1), -1):
            if text[k] in "をがはにでとのもへ" and k <= th.SUB_MAX_CHARS_PER_LINE:
                best = k
                break
        if len(text[:best]) > 24 or len(text[best:]) > 24:
            raise ValueError(f"字幕を2行に折れない: {text!r}")
    return text[:best] + "\n" + text[best:]


class SciScene(Scene):
    """2D シーンの基底。3D が要る章は lib/gl3d の 3D 画面を ImageMobject として重ねる。"""

    def setup(self):
        self.camera.background_color = th.BG
        self._audio = []
        self._audio_end = 0.0
        self._sub = None
        self._sub_min_end = 0.0
        self.qa_log = []
        self._qa_seen = set()
        self.audit = Audit()
        self._audit_hooked = False
        self.qa_enabled = True

    # ---------------- ナレーション・字幕 ----------------
    def say(self, text: str, reading: str | None = None, show: bool = True):
        """ナレーションを今この瞬間から鳴らし、字幕を出す。ノンブロッキング。長さ(秒)を返す。"""
        wrapped = _wrap_sub(text)
        mp3, dur = synth(reading or text)
        t0 = self.time
        self._audio.append({"t": round(t0, 4), "mp3": str(mp3) if mp3 else None, "dur": dur, "text": text})
        self._audio_end = t0 + dur
        n = len(text.replace(" ", "").replace("\n", ""))
        self._sub_min_end = t0 + max(dur, th.SUB_MIN_SEC + th.SUB_SEC_PER_CHAR * n)
        self._set_sub(wrapped if show else None)
        return dur

    def _set_sub(self, wrapped):
        if self._sub is not None:
            self.remove(self._sub)
            self._sub = None
        if wrapped is None:
            return
        txt = T(wrapped, th.SIZE_BODY, th.TEXT, line_spacing=0.9)
        txt.move_to([0, -3.3, 0])
        bg = Rectangle(width=th.FRAME_W + 0.2, height=1.5, stroke_width=0, fill_color="#000000", fill_opacity=0.62)
        bg.move_to([0, -3.3, 0])
        bg.qa_skip = True
        grp = VGroup(bg, txt)
        txt.qa_sub = True
        self._sub = grp
        self.add(grp)

    def sync(self, pad: float = 0.3, keep_sub: bool = False, freeze: bool = False):
        """音声（と字幕の最低表示時間）が終わるまで待ち、字幕を消す。
        freeze=True: 動いていない画面なら updater を回さず1枚を繰り返す（レンダリングが大幅に速い）。"""
        end = max(self._audio_end, self._sub_min_end) + pad
        if end > self.time + 1e-6:
            if freeze:
                self.wait(end - self.time, frozen_frame=True)
            else:
                self.wait(end - self.time)
        if not keep_sub:
            self._set_sub(None)

    def speak(self, text: str, reading: str | None = None, *anims, run_time: float | None = None, pad: float = 0.3):
        """say → アニメ（音声と同時）→ sync を1回で。anims が空なら音声が終わるまで待つだけ。"""
        d = self.say(text, reading)
        if anims:
            self.play(*anims, run_time=run_time if run_time else min(d, 1.2))
        self.sync(pad)

    def pause(self, sec: float):
        if sec > 1e-6:
            self.wait(sec)

    def think(self, sec: float = 7.0, label: str = "考えてみよう", pos=(5.6, -1.55), prompt: str | None = None):
        """問題提示の後の「考える間」。円形タイマーが一周する。prompt があれば読み上げる。"""
        if prompt:
            self.say(prompt)
        ring_bg = Circle(radius=0.55, stroke_color=th.MUTED, stroke_width=6, stroke_opacity=0.5)
        ring = Arc(radius=0.55, start_angle=PI / 2, angle=-TAU * 0.9999, stroke_color=th.WARN, stroke_width=10)
        lab = T(label, th.SIZE_NOTE, th.WARN)
        grp = VGroup(ring_bg, ring)
        grp.move_to([pos[0], pos[1] + 0.25, 0])
        lab.next_to(grp, DOWN, buff=0.12)
        self.play(FadeIn(grp), FadeIn(lab), run_time=0.3)

        def upd(m, a):
            m.become(Arc(radius=0.55, start_angle=PI / 2, angle=-TAU * 0.9999 * (1 - a),
                         stroke_color=th.WARN, stroke_width=10).move_to(ring_bg.get_center()))
        self.play(UpdateFromAlphaFunc(ring, upd, rate_func=linear), run_time=sec)
        self.sync(0.0)
        self.play(FadeOut(grp), FadeOut(lab), run_time=0.3)

    # ---------------- 動きの検査 ----------------
    def track(self, name: str, tracker: ValueTracker, direction: str = "inc", tol: float = 1e-9):
        """物理量のトラッカーを登録。以後、毎フレーム値を記録し、宣言と逆向きに動いたら失敗にする。"""
        self.audit.register(name, tracker, direction, tol)
        if not self._audit_hooked:
            self.add_updater(lambda dt: self.audit.sample(self.time))
            self._audit_hooked = True

    # ---------------- レイアウト検査 ----------------
    def _qa(self, label):
        if not self.qa_enabled:
            return
        for v in qamod.check(self, label):
            key = (v["kind"], v.get("text"), v.get("a"), v.get("b"), v.get("shape"))
            if key in self._qa_seen:
                continue
            self._qa_seen.add(key)
            v["t"] = round(self.time, 2)
            self.qa_log.append(v)

    def play(self, *args, **kw):
        super().play(*args, **kw)
        self._qa(f"play")

    def wait(self, duration=1.0, *a, **kw):
        if duration <= 1e-6:
            return
        super().wait(duration, *a, **kw)
        self._qa("wait")

    def qa_now(self, label="manual"):
        self._qa(label)

    # ---------------- 後始末 ----------------
    def tear_down(self):
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        name = self.__class__.__name__
        self._qa("end")
        (OUT_DIR / f"{name}.audio.json").write_text(
            json.dumps({"duration": self.time, "clips": self._audio}, ensure_ascii=False, indent=1))
        (OUT_DIR / f"{name}.qa.json").write_text(json.dumps(
            {"layout": self.qa_log, "motion": self.audit.violations(), "tracks": self.audit.dump(),
             "duration": self.time}, ensure_ascii=False, indent=1))
        super().tear_down()

    # ---------------- よく使う場面 ----------------
    def chapter_card(self, kicker: str, title: str, goal: str | None = None, hold: float = 0.5, narration: str | None = None):
        """章の扉。kicker=「物理 第1章」など。goal=今日のゴール（1文）。"""
        k = T(kicker, th.SIZE_NOTE + 6, th.MUTED).move_to([0, 1.1, 0])
        t = T(title, 88, th.TEXT, weight="BOLD").move_to([0, 0.15, 0])
        bar = Rectangle(width=2.2, height=0.07, stroke_width=0, fill_color=th.HINT, fill_opacity=1).move_to([0, -0.55, 0])
        objs = [k, t, bar]
        if goal:
            g = T(goal, th.SIZE_BODY, th.TEXT).move_to([0, -1.35, 0])
            objs.append(g)
        if narration:
            self.say(narration)
        self.play(FadeIn(k, shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(t, shift=UP * 0.25), Create(bar), run_time=0.8)
        if goal:
            self.play(FadeIn(objs[-1], shift=UP * 0.2), run_time=0.6)
        self.sync(hold)
        self.play(*[FadeOut(o) for o in objs], run_time=0.5)

"""問題解説シーンの共通の流れ（問題提示 → 考える間 → 解説 → 答え）。
共有ファイル(base.py, problem.py …)は変更せず、継承して使う。

    class MyScene(AstroScene):
        def construct(self):
            self.open_chapter("天体 問題解説", "公転と星座", "今日のゴール：…", "ルール：…", narration="…")
            self.ask("練習問題 1", "p.185", ["1か月後の21時、…"], fig=fig, narr="…")
            self.step(T(...), "…")
            self.finish("答え  ウ", "答えは、ウです。")
            self.close_chapter("よくある間違い", ["×  …", "○  …"], "まとめ", "…", narr_x="…", narr_m="…")
"""
from __future__ import annotations
import re
import math
from manim import (VGroup, FadeIn, FadeOut, Write, Create, RoundedRectangle, Rectangle, UP, DOWN, LEFT, RIGHT, ORIGIN,
                   Indicate, ReplacementTransform, Transform)
import numpy as np
from . import theme as th
from .text import T, M, Tex, Title
from .base import SciScene
from .problem import ProblemKit, Column
from .astro2d_x1 import rd, pt


def split_narr(items, limit=46):
    """ナレーション（str または list）を、字幕に収まる長さ(<=limit字)に句読点で分ける"""
    if items is None:
        return []
    if isinstance(items, str):
        items = [items]
    out = []
    for t in items:
        if len(t) <= limit:
            out.append(t)
            continue
        parts = [x for x in re.split(r"(?<=。)", t) if x]
        buf = ""
        for sent in parts:
            if len(sent) > limit:
                if buf:
                    out.append(buf); buf = ""
                sub_ = [x for x in re.split(r"(?<=、)", sent) if x]
                b2 = ""
                for q in sub_:
                    if len(b2) + len(q) > limit:
                        out.append(b2); b2 = q
                    else:
                        b2 += q
                if b2:
                    out.append(b2)
            elif len(buf) + len(sent) > limit:
                out.append(buf); buf = sent
            else:
                buf += sent
        if buf:
            out.append(buf)
    return [c for o in out for c in _fit(o)]


def _fit(chunk):
    """字幕(2行・24字/行)に折れない塊は、中央に近い読点で2つに分ける"""
    from .base import _wrap_sub
    try:
        _wrap_sub(chunk)
        return [chunk]
    except ValueError:
        pass
    idx = [m.end() for m in re.finditer(r"[、。]", chunk) if 0 < m.end() < len(chunk)]
    if not idx:
        k = len(chunk) // 2
    else:
        k = min(idx, key=lambda i: abs(i - len(chunk) / 2))
    return _fit(chunk[:k]) + _fit(chunk[k:])


class AstroScene(SciScene, ProblemKit):
    THINK_POS = (-3.7, -1.55)
    COL_BOTTOM = -1.2

    def setup(self):
        super().setup()
        self._q_objs = []
        self._left = []
        self._ans = []
        self._wide = False
        self._chip = None
        self.col = None
        self._fig = None

    # ---------------------------------------------------------------- say / sync：長い文は字幕に収まるよう自動で分ける
    def say(self, text, reading=None, show=True):
        chunks = split_narr(text)
        if len(chunks) <= 1:
            return super().say(text, reading if reading is not None else rd(text), show)
        self._pending_say = list(chunks[1:])
        return super().say(chunks[0], rd(chunks[0]), show)

    def sync(self, pad=0.3, keep_sub=False, freeze=False):
        super().sync(pad, keep_sub=bool(getattr(self, "_pending_say", None)) or keep_sub, freeze=freeze)
        while getattr(self, "_pending_say", None):
            nxt = self._pending_say.pop(0)
            super().say(nxt, rd(nxt))
            super().sync(pad, keep_sub=bool(self._pending_say) or keep_sub, freeze=freeze)

    # ---------------------------------------------------------------- 音声つきの1行
    def s(self, text: str, reading: str | None = None, *anims, run_time: float | None = None, pad: float = 0.25):
        """say → アニメ(音声と同時) → sync。字幕は text、読み上げは reading（省略時は rd(text)）"""
        chunks = split_narr(text)
        for i, ch_ in enumerate(chunks):
            d = self.say(ch_, (reading or rd(ch_)) if len(chunks) == 1 else rd(ch_))
            if anims and i == 0:
                self.play(*anims, run_time=run_time if run_time else min(max(d * 0.6, 0.6), 1.4))
            self.sync(pad)

    # ---------------------------------------------------------------- 章の入口と出口
    def open_chapter(self, kicker, title, goal, rule, narration=None, narr_rule=None):
        """章の扉（今日のゴール）→ ルールを1行"""
        self.chapter_card(kicker, title, goal, narration=rd(narration) if narration else None)
        r = T(rule, th.SIZE_BODY, th.OK, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.2, width=min(r.width + 0.8, 13.4), height=r.height + 0.6,
                               stroke_color=th.OK, stroke_width=4, fill_color=th.BG, fill_opacity=0.9)
        r.move_to(box)
        g = VGroup(box, r).move_to([0, 0.4, 0])
        k = T("ルールはこの1行", th.SIZE_NOTE, th.MUTED).next_to(g, UP, buff=0.3)
        self.play(FadeIn(k), FadeIn(g, scale=0.95), run_time=0.7)
        self.s(narr_rule or rule, None)
        self.play(FadeOut(g), FadeOut(k), run_time=0.4)

    def close_chapter(self, wrong_lines, summary_lines, narr_x=None, narr_m=None):
        """よくある間違い（×の例）→ まとめ"""
        self.clear_q()
        head = T("よくある間違い", th.SIZE_TITLE, th.NG, weight="BOLD").move_to([0, 2.7, 0])
        rows = VGroup()
        for i, (bad, good) in enumerate(wrong_lines):
            a = T("×  " + bad, th.SIZE_BODY, th.NG)
            b = T("○  " + good, th.SIZE_BODY, th.OK)
            pair = VGroup(a, b).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            rows.add(pair)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, 0.2, 0])
        self.play(FadeIn(head), run_time=0.4)
        for i, pair in enumerate(rows):
            self.play(FadeIn(pair[0], shift=RIGHT * 0.2), run_time=0.5)
            self.play(FadeIn(pair[1], shift=RIGHT * 0.2), run_time=0.5)
        if narr_x:
            self.s(narr_x)
        else:
            self.wait(1.0)
        self.play(FadeOut(head), FadeOut(rows), run_time=0.4)
        mh = T("まとめ", th.SIZE_TITLE, th.HINT, weight="BOLD").move_to([0, 2.7, 0])
        ms = VGroup(*[T(s_, th.SIZE_BODY, th.TEXT) for s_ in summary_lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.5, 0])
        self.play(FadeIn(mh), FadeIn(ms, lag_ratio=0.3), run_time=1.0)
        if narr_m:
            self.s(narr_m)
        self.wait(0.8)
        self.play(FadeOut(mh), FadeOut(ms), run_time=0.4)

    # ---------------------------------------------------------------- 問題
    def clear_q(self, fade=True):
        objs = list(self._q_objs)
        if objs:
            if fade:
                self.play(*[FadeOut(o) for o in objs], run_time=0.4)
            else:
                self.remove(*objs)
        self._q_objs = []
        self._left = []
        self._ans = []
        self._chip = None
        self.col = None
        self._fig = None

    def ask(self, kind, page, qlines, fig=None, narr=None, think=6.0, prompt="では、少し考えてみましょう。", qpx=th.SIZE_BODY,
            think_label="考えてみよう", wide=None, recap=None):
        """問題提示：出典チップ・問題文（左カラム）・図（右）。読み上げ→考える間。fig が None なら全幅を使う。"""
        self.clear_q()
        label = T(f"{kind}" + (f"（{page}）" if page else ""), th.SIZE_NOTE, th.BG, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.12, width=label.width + 0.5, height=label.height + 0.3,
                               stroke_width=0, fill_color=th.HINT, fill_opacity=1)
        label.move_to(box)
        chip = VGroup(box, label).to_corner(UP + LEFT, buff=0.35)
        self._chip = chip
        wide = (fig is None) if wide is None else wide
        self._wide = wide
        self.col = Column(self, top=th.CONTENT_TOP - 0.3, bottom=self.COL_BOTTOM, width=(13.4 if wide else None))
        mobs = []
        for ln in qlines:
            m = ln if not isinstance(ln, str) else T(ln, qpx, th.TEXT)
            self.col.place(m)
            mobs.append(m)
        self._left = list(mobs)
        self._q_objs = [chip] + mobs + ([fig] if fig is not None else [])
        self._fig = fig
        narrs = split_narr(narr)
        if narrs:
            self.say(narrs[0], rd(narrs[0]))
        anims = [FadeIn(chip, shift=DOWN * 0.2)] + [FadeIn(m, shift=RIGHT * 0.2) for m in mobs]
        if fig is not None:
            anims.append(FadeIn(fig))
        self.play(*anims, run_time=0.9)
        self.sync(0.2)
        for n_ in narrs[1:]:
            self.s(n_)
        if think:
            self.think(think, label=think_label, pos=self.THINK_POS, prompt=prompt)
        if recap:
            self.sub(recap)
        return self.col

    def sub(self, qlines, narr=None, think=0.0, prompt="考えてみましょう。", qpx=th.SIZE_BODY, keep=0, recap=None):
        """小問に進む：左カラムを消して、小問の文を最上段に置く。図はそのまま。keep=残す行数（問題文の先頭から）。"""
        gone = self._left[keep:] + self._ans
        self._ans = []
        if gone:
            self.play(*[FadeOut(o) for o in gone], run_time=0.4)
        for o in gone:
            if o in self._q_objs:
                self._q_objs.remove(o)
        self._left = self._left[:keep]
        top = (min(o.get_bottom()[1] for o in self._left) - 0.28) if self._left else (th.CONTENT_TOP - 0.3)
        self.col = Column(self, top=top, bottom=self.COL_BOTTOM, width=(13.4 if self._wide else None))
        mobs = []
        for ln in qlines:
            m = ln if not isinstance(ln, str) else T(ln, qpx, th.TEXT)
            self.col.place(m)
            mobs.append(m)
        self._left += mobs
        self._q_objs += mobs
        narrs = split_narr(narr)
        if narrs:
            self.say(narrs[0], rd(narrs[0]))
        self.play(*[FadeIn(m, shift=RIGHT * 0.2) for m in mobs], run_time=0.7)
        self.sync(0.2)
        for n_ in narrs[1:]:
            self.s(n_)
        if think:
            self.think(think, pos=self.THINK_POS, prompt=prompt)
        if recap:
            return self.sub(recap)
        return mobs

    def push(self, mob, narr=None, reading=None, anims=(), indent=0.0, pad=0.25, run_time=0.8):
        """左カラムに1行積む（音声と同時に出す）"""
        self.col.place(mob, indent)
        self._q_objs.append(mob)
        self._left.append(mob)
        narrs = split_narr(narr)
        if narrs:
            self.say(narrs[0], reading or rd(narrs[0]))
        self.play(FadeIn(mob, shift=RIGHT * 0.25), *anims, run_time=run_time)
        if narrs:
            self.sync(pad)
        for n_ in narrs[1:]:
            self.s(n_)
        return mob

    def note(self, narr, *anims, reading=None, run_time=None):
        """図だけを動かして説明する（左カラムには積まない）"""
        self.s(narr, reading, *anims, run_time=run_time)

    def add_q(self, *mobs):
        """図に重ねた補助線などを登録（次の clear_q で消える）"""
        self._q_objs += list(mobs)

    def drop(self, *mobs):
        self.play(*[FadeOut(m) for m in mobs], run_time=0.4)
        for m in mobs:
            if m in self._q_objs:
                self._q_objs.remove(m)

    def finish(self, text, narr=None, markup=False, pos=None):
        ans = self.answer_box(text, markup=markup, pos=pos)
        self._q_objs.append(ans)
        self._ans.append(ans)
        narrs = split_narr(narr)
        for n_ in narrs:
            self.s(n_)
        if not narrs:
            self.wait(0.6)
        return ans

    def quick(self, kind, page, items, think=3.5, qpx=th.SIZE_BODY):
        """基本演習用：1問ずつ「問題→考える→答え」。items=[(問題文のリスト, 答え, 読み上げ(問題), 読み上げ(答え), 図 or None)]"""
        for qs, ans, nq, na, fig in items:
            self.ask(kind, page, qs, fig=fig, narr=nq, think=think, prompt="考えてみましょう。", qpx=qpx)
            self.finish(ans, na)
        self.clear_q()


    # ---------------------------------------------------------------- リング図の上で地球を公転させる（角度は累積・単調）
    _sweep_id = 0

    def sweep(self, ring, th0, dtheta, run_time=3.0, wedge=True, arrow_t=None, star_dir=None, label=True, color=th.EARTH,
              say=None, sun_ray=False):
        """地球を th0 から th0+dtheta まで反時計回りに動かす。扇形(動いた角)・角度の数字・(任意で)南向き矢印と星への線。
        戻り値: (tracker, 追加したMobject のリスト)。終わったら freeze(objs) で updater を止める。"""
        from manim import always_redraw, Sector, Circle, Arrow, DashedLine, ValueTracker, Dot
        AstroScene._sweep_id += 1
        tr = ValueTracker(th0)
        self.track(f"sweep_{AstroScene._sweep_id}", tr, "inc")
        cx, cy = ring.center
        R0 = ring.geom["orbit"][0]
        objs = []
        for k in ring.earth:
            ring.earth[k].set_opacity(0)
        if wedge:
            w = always_redraw(lambda: Sector(radius=R0, start_angle=math.radians(th0),
                                             angle=max(math.radians(tr.get_value() - th0), 1e-3),
                                             fill_color=color, fill_opacity=0.28, stroke_width=0).move_arc_center_to(pt(cx, cy)))
            objs.append(w)
        ed = always_redraw(lambda: Circle(radius=0.15, stroke_color=th.BG, stroke_width=2, fill_color=th.EARTH, fill_opacity=1).move_to(ring.at(tr.get_value())))
        objs.append(ed)
        if arrow_t is not None:
            def arrow():
                e = tr.get_value()
                a = math.radians(e + 15 * (arrow_t - 24))
                p0 = ring.at(e)
                return Arrow(p0, p0 + 0.95 * np.array([math.cos(a), math.sin(a), 0]), buff=0, color=th.OK, stroke_width=5,
                             max_tip_length_to_length_ratio=0.35)
            objs.append(always_redraw(arrow))
        if star_dir is not None:
            objs.append(always_redraw(lambda: DashedLine(ring.at(tr.get_value()), ring.at(star_dir, "star"), color=th.SUN, stroke_width=3)))
            objs.append(Dot(ring.at(star_dir, "star"), radius=0.1, color=th.SUN))
        if sun_ray:
            objs.append(always_redraw(lambda: DashedLine(ring.at(tr.get_value()), ring.at(tr.get_value() + 180.0, "star"), color=th.SUN, stroke_width=4)))
            objs.append(always_redraw(lambda: Dot(ring.at(tr.get_value() + 180.0, "star"), radius=0.14, color=th.SUN)))
        if label:
            def lab():
                v = tr.get_value() - th0
                a = math.radians(th0 + v / 2)
                return T(f"{int(round(v))}°", th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(pt(cx + 0.5 * R0 * math.cos(a), cy + 0.5 * R0 * math.sin(a)))
            objs.append(always_redraw(lab))
        self.add(*objs)
        self.add_q(*objs)
        if say:
            self.say(say, rd(say))
        self.play(tr.animate.set_value(th0 + dtheta), run_time=run_time)
        if say:
            self.sync(0.2)
        return tr, objs

    def freeze(self, objs):
        for m in objs:
            m.clear_updaters()

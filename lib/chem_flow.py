"""化学の章シーンの共通の土台（ChemScene）。問題1問ぶんの流れ（問題提示→考える間→途中式→答え）をデータで書ける。

使い方:
    class X(ChemScene):
        def construct(self):
            self.chip("基本演習①", "p.60")
            self.sub(tag="(1)", q=["青色リトマス紙を赤色に", "変える性質は？"], sq="…",
                     steps=[("m:酸性の水溶液の特徴", "…")], ans="酸性", sa="…")

行の書式: "文字" → T、"m:H<sub>2</sub>O" → M、"t:W=F\\times s" → Tex。("文字", 色) で色指定。
"""
import re
from manim import (VGroup, RoundedRectangle, FadeIn, FadeOut, RIGHT, LEFT, UP, DOWN, Rectangle, Create, Write)
from . import theme as th
from .base import SciScene
from .problem import ProblemKit, Column
from .text import T, M, Tex, Title

# ---- 読み上げ用の読み仮名（字幕は記号のまま、音声だけ置き換える）----
_READ = [
    ("Ba(OH)₂", "水酸化バリウム"), ("BaSO₄", "硫酸バリウム"), ("H₂SO₄", "硫酸"), ("HNO₃", "硝酸"),
    ("KNO₃", "硝酸カリウム"), ("NaCl", "塩化ナトリウム"), ("NaOH", "水酸化ナトリウム"), ("KOH", "水酸化カリウム"),
    ("HCl", "塩化水素"), ("SO₄²⁻", "硫酸イオン"), ("NO₃⁻", "硝酸イオン"), ("Ba²⁺", "バリウムイオン"),
    ("Mg²⁺", "マグネシウムイオン"), ("OH⁻", "水酸化物イオン"), ("H⁺", "水素イオン"), ("Na⁺", "ナトリウムイオン"),
    ("Cl⁻", "塩化物イオン"), ("K⁺", "カリウムイオン"), ("H₂O", "水"), ("H₂", "水素"), ("Mg", "マグネシウム"),
    ("BTB", "ビーティービー"), ("pH", "ピーエイチ"), ("cm³", "立方センチメートル"), ("→", "、"), ("＋", "プラス"),
    ("＝", "イコール"), ("℃", "度"), ("×", "かける"), ("÷", "わる"), ("−", "マイナス"), ("%", "パーセント"),
    ("1/2", "二分の一"), ("3/5", "五分の三"), ("1/3", "三分の一"), ("3/4", "四分の三"), ("5/4", "四分の五"),
    ("7/4", "四分の七"), ("14/3", "三分の十四"),
]


def auto_reading(text: str) -> str:
    s = text
    for a, b in _READ:
        s = s.replace(a, b)
    s = re.sub(r"(\d)\s*g\b", r"\1グラム", s)
    s = re.sub(r"\bn\b", "エヌ", s)
    s = re.sub(r"\b([A-E])\b", lambda m: {"A": "エー", "B": "ビー", "C": "シー", "D": "ディー", "E": "イー"}[m.group(1)], s)
    s = re.sub(r"\b([PQ])\b", lambda m: {"P": "ピー", "Q": "キュー"}[m.group(1)], s)
    return s


def chunks(text: str, n: int = 44):
    """長い文を、字幕の上限（48字）以内の句に分ける（句点・読点で）。"""
    parts = re.findall(r"[^。、]+[。、]?", text)
    out, cur = [], ""
    for p in parts:
        if len(cur) + len(p) <= n:
            cur += p
        else:
            if cur:
                out.append(cur)
            cur = p
    if cur:
        out.append(cur)
    return out


def mk(row, px=th.SIZE_BODY, color=th.TEXT):
    """行の書式（T / M / Tex）から Mobject を作る。"""
    if isinstance(row, tuple):
        row, color = row
    if row.startswith("m:"):
        return M(row[2:], px, color)
    if row.startswith("t:"):
        return Tex(row[2:], px, color)
    return T(row, px, color)


class ChemScene(SciScene, ProblemKit):
    FIG_X = 3.55      # 図の中心 x（右カラム）

    def setup(self):
        super().setup()
        self._chip = None
        self._col = None
        self._fig = None
        self._ans = None
        self._extras = []

    def extra(self, m):
        """次の問題に移るとき一緒に消す部品（強調の枠など）を登録して、そのまま返す。"""
        self._extras.append(m)
        return m

    def say(self, text, reading=None, show=True):
        from .base import _wrap_sub
        try:
            _wrap_sub(text)
        except ValueError:
            # 2行に折れない文は、句に分けて順に鳴らす（最後の句だけノンブロッキング）
            cs = None
            for n in (44, 36, 30, 24):
                cand = chunks(text, n)
                try:
                    for c in cand:
                        _wrap_sub(c)
                except ValueError:
                    continue
                if len(cand) >= 2:
                    cs = cand
                    break
            if cs is None:
                raise
            for c in cs[:-1]:
                super().say(c, auto_reading(c), show)
                self.sync(0.1)
            return super().say(cs[-1], auto_reading(cs[-1]), show)
        return super().say(text, reading or auto_reading(text), show)

    def say_first(self, text, reading=None):
        """長い文は先頭の句だけ鳴らし、残りの句のリストを返す（say_rest で続きを鳴らす）。"""
        cs = chunks(text)
        self.say(cs[0], reading if len(cs) == 1 else None)
        return cs[1:]

    def say_rest(self, rest):
        for r in rest:
            self.sync(0.1)
            self.say(r)

    # ---------------- 画面の片付け ----------------
    def wipe(self, run_time=0.5):
        objs = [m for m in self.mobjects if m is not self._sub]
        self._col, self._fig, self._ans, self._chip = None, None, None, None
        self._extras = []
        if objs:
            self.play(*[FadeOut(o) for o in objs], run_time=run_time)

    def title(self, text, color=th.TEXT):
        t = Title(text, color)
        self.play(FadeIn(t, shift=DOWN * 0.15), run_time=0.5)
        return t

    # ---------------- 問題チップ ----------------
    def chip(self, kind, page="", sub=""):
        label = T(kind + (f"（{page}）" if page else "") + (f" {sub}" if sub else ""), th.SIZE_NOTE, th.BG, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.12, width=label.width + 0.5, height=label.height + 0.3, stroke_width=0,
                               fill_color=th.HINT, fill_opacity=1)
        g = VGroup(box, label)
        label.move_to(box)
        g.to_corner(UP + LEFT, buff=0.3)
        if self._chip is None:
            self.play(FadeIn(g, shift=DOWN * 0.2), run_time=0.4)
        else:
            self.remove(self._chip)
            self.add(g)
        self._chip = g
        return g

    # ---------------- 左カラム ----------------
    def new_col(self, wide=False):
        w = 13.0 if wide else th.LEFT_X1 - th.LEFT_X0
        return Column(self, top=th.CONTENT_TOP - 0.45, width=w, gap=0.14)

    def push(self, col, row, anim=None, px=th.SIZE_BODY, color=th.TEXT, indent=0.0):
        m = row if hasattr(row, "get_center") else mk(row, px, color)
        try:
            col.place(m, indent)
        except ValueError as e:
            if "はみ出す" not in str(e):
                if isinstance(row, str):
                    raise ValueError(f"{e} 行={row!r} tag={getattr(self, '_curtag', '')}") from e
                raise
            # 溢れたら、問題文の行は残して、途中式の行だけ消して続きを積む
            import os
            with open(os.path.join(os.environ.get("SCI_OUT", "out/scenes"), "..", "overflow_warnings.txt"), "a") as fh:
                fh.write(f"{type(self).__name__} {getattr(self, '_curtag', '')} t={self.time:.1f}\n")
            keep = [it for it in getattr(col, "qkeep", []) if it in col.items.submobjects]
            drop = [it for it in col.items.submobjects if it not in keep]
            if drop:
                self.play(*[FadeOut(d) for d in drop], run_time=0.4)
            col.items = VGroup(*keep)
            col.y = (min(k.get_bottom()[1] for k in keep) - col.gap) if keep else col.y
            if not keep:
                col.y = th.CONTENT_TOP - 0.45
            col.place(m, indent)
        return m, (anim if anim is not None else FadeIn(m, shift=RIGHT * 0.25))

    # ---------------- 1問の流れ ----------------
    SUB_RANGE = (0, 10 ** 6)     # 長い問題を A/B に分けるとき、サブクラスで「何番目〜何番目の sub を扱うか」を指定する

    def sub(self, *a, **k):
        n = getattr(self, "_subn", 0)
        self._subn = n + 1
        lo, hi = self.SUB_RANGE
        if not (lo <= n < hi):
            return self._col
        return self._sub_impl(*a, **k)

    def _sub_impl(self, tag="", q=(), sq=None, fig=None, thk=6.0, steps=(), ans=None, sa=None, wide=False,
            think_prompt=None, think_pos=(-5.4, -1.55), keep=False, ans_color=th.OK, kind=None, page=None):
        """問題提示 → 考える間 → 途中式 → 答え。fig は fn(scene)->Mobject（右カラムに置く図）。"""
        self._curtag = tag
        olds = [m for m in (self._col.items if self._col else [])] + ([self._fig] if self._fig is not None else []) + (
            [self._ans] if self._ans is not None else []) + list(self._extras)
        self._extras = []
        if kind:
            self.chip(kind, page or "", tag)
        if olds and not keep:
            self.play(*[FadeOut(o) for o in olds], run_time=0.4)
        self._fig = self._ans = None
        col = self.new_col(wide=wide)
        self._col = col
        # 問題文
        anims = []
        for r in q:
            m, a = self.push(col, r)
            anims.append(a)
        col.qkeep = list(col.items.submobjects)
        figm = None
        if fig is not None:
            figm = fig(self)
            self._fig = figm
            anims.append(FadeIn(figm))
        rest = self.say_first(sq) if sq else []
        if anims:
            self.play(*anims, run_time=0.9)
        self.say_rest(rest)
        self.sync()
        if thk:
            self.think(thk, prompt=think_prompt, pos=think_pos)
        # 途中式
        for st in steps:
            row, say = st[0], st[1]
            fn = st[2] if len(st) > 2 else None
            rd = st[3] if len(st) > 3 else None
            ms = []
            an = []
            if row:
                m, a = self.push(col, row)
                an.append(a)
            rest = self.say_first(say, rd) if say else []
            if fn:
                an += list(fn(self, figm) or [])
            if an:
                self.play(*an, run_time=min(max(self._audio_end - self.time, 0.8), 1.4) if say else 0.9)
            self.say_rest(rest)
            self.sync()
        # 答え
        if ans:
            t = mk(ans, th.SIZE_BODY, ans_color) if not ans.startswith("m:") else M(ans[2:], th.SIZE_BODY, ans_color)
            box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.6, height=t.height + 0.35, stroke_color=ans_color,
                                   stroke_width=4, fill_color=th.BG, fill_opacity=0.9)
            t.move_to(box)
            g = VGroup(box, t)
            self.push(col, g)
            rest = self.say_first(sa) if sa else []
            self.play(FadeIn(g, scale=0.92), run_time=0.6)
            self._ans = g
            self.say_rest(rest)
            self.sync(0.6)
        return col

    # ---------------- 説明用の部品 ----------------
    def rule_screen(self, rows, say, kicker="ルール", px=th.SIZE_BODY, color=th.OK):
        """ルールを1画面で見せる（他は消す）。"""
        if self.mobjects:
            self.wipe()
        k = T(kicker, th.SIZE_NOTE, th.BG, weight="BOLD")
        kb = RoundedRectangle(corner_radius=0.12, width=k.width + 0.5, height=k.height + 0.28, stroke_width=0,
                              fill_color=th.HINT, fill_opacity=1)
        k.move_to(kb)
        kg = VGroup(kb, k).move_to([0, 2.0, 0])
        body = VGroup(*[mk(r, px, color) for r in rows]).arrange(DOWN, buff=0.35)
        body.move_to([0, 0.3, 0])
        frame = RoundedRectangle(corner_radius=0.2, width=min(body.width + 0.9, 13.4), height=body.height + 0.8,
                                 stroke_color=color, stroke_width=4, fill_opacity=0).move_to(body)
        self.say(say)
        self.play(FadeIn(kg, shift=DOWN * 0.15), Create(frame), run_time=0.6)
        self.play(*[FadeIn(b, shift=UP * 0.15) for b in body], run_time=0.8)
        self.sync(0.5)
        return VGroup(kg, frame, body)

    def goal_screen(self, kicker, title, goal, say):
        """章の扉（今日のゴール）。"""
        self.chapter_card(kicker, title, goal, narration=say)

    def xo(self, pairs, say, title_text="よくある間違い"):
        """よくある間違い：pairs=[(×の例, ○の正しい答え), ...] を1組ずつ見せる。"""
        if self.mobjects:
            self.wipe()
        t = Title(title_text, th.NG)
        self.play(FadeIn(t), run_time=0.4)
        self.say(say)
        y = 2.2
        for bad, good in pairs:
            b = VGroup(T("×", 56, th.NG, weight="BOLD"), mk(bad, th.SIZE_BODY, th.NG)).arrange(RIGHT, buff=0.3)
            g = VGroup(T("○", 56, th.OK, weight="BOLD"), mk(good, th.SIZE_BODY, th.OK)).arrange(RIGHT, buff=0.3)
            b.move_to([0, y, 0]).align_to([-6.2, 0, 0], LEFT)
            g.move_to([0, y - 0.8, 0]).align_to([-6.2, 0, 0], LEFT)
            self.play(FadeIn(b, shift=RIGHT * 0.2), run_time=0.5)
            self.wait(1.2)
            self.play(FadeIn(g, shift=RIGHT * 0.2), run_time=0.5)
            y -= 1.6
        self.sync(0.6)

    def summary_screen(self, rows, say, title_text="まとめ"):
        if self.mobjects:
            self.wipe()
        t = Title(title_text, th.OK)
        self.play(FadeIn(t), run_time=0.4)
        self.say(say)
        body = VGroup(*[mk(r, th.SIZE_BODY, th.TEXT) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        body.move_to([0, 0.2, 0])
        for b in body:
            self.play(FadeIn(b, shift=RIGHT * 0.2), run_time=0.6)
        self.sync(0.8)

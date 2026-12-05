"""問題解説の共通部品：問題チップ・左カラムの式の積み上げ・答えの箱。

典型の流れ（問題 → 考える間 → 解説）:
    class Q(SciScene, ProblemKit):
        def construct(self):
            self.problem_chip("練習問題 3", "p.62")
            col = self.column()                                # 左カラム
            self.play(col.push(T("2Nの力で3m動かした。仕事は？")))   # 問題文
            self.think(7, prompt="では、少し考えてみましょう。")
            self.play(col.push(Tex(r"W = F \\times s")))
            self.play(col.push(Tex(r"= 2 \\times 3 = 6\\,\\mathrm{J}")))
            self.answer_box("答え  6 J")
"""
from manim import (VGroup, RoundedRectangle, FadeIn, Write, DOWN, LEFT, UP, RIGHT, AnimationGroup, Succession)
from . import theme as th
from .text import T, M, Tex


class Column:
    """左カラム（x: LEFT_X0〜LEFT_X1）に行を上から積む。はみ出しそうなら ValueError。"""

    def __init__(self, scene, x0=th.LEFT_X0, top=th.CONTENT_TOP - 0.25, bottom=th.CONTENT_BOTTOM, gap=0.28, width=None):
        self.scene, self.x0, self.y, self.bottom, self.gap = scene, x0, top, bottom, gap
        self.width = width if width else (th.LEFT_X1 - th.LEFT_X0)
        self.items = VGroup()

    def place(self, mob, indent=0.0):
        mob.move_to([0, 0, 0])
        mob.align_to([self.x0 + indent, 0, 0], LEFT)
        mob.set_y(self.y - mob.height / 2)
        if mob.get_bottom()[1] < self.bottom:
            raise ValueError(f"左カラムからはみ出す（y={mob.get_bottom()[1]:.2f}<{self.bottom}）。clear() するか行を減らすこと")
        if mob.get_right()[0] > self.x0 + self.width + 0.6:
            raise ValueError(f"左カラムの幅を超える: {mob.get_right()[0]:.2f}")
        self.y = mob.get_bottom()[1] - self.gap
        self.items.add(mob)
        return mob

    def push(self, mob, indent=0.0, anim=None):
        """mob を次の行に置き、現れるアニメーションを返す（self.play(col.push(...)) と使う）。"""
        self.place(mob, indent)
        return anim if anim is not None else FadeIn(mob, shift=RIGHT * 0.25)

    def clear(self, fade=True):
        from manim import FadeOut
        old = self.items
        self.items = VGroup()
        self.y = th.CONTENT_TOP - 0.25
        return FadeOut(old) if fade else None


class ProblemKit:
    def problem_chip(self, kind: str, page: str = "", pos=None):
        """左上の「練習問題 3（p.62）」のような出典チップ。"""
        label = T(f"{kind}" + (f"（{page}）" if page else ""), th.SIZE_NOTE, th.BG, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.12, width=label.width + 0.5, height=label.height + 0.3,
                               stroke_width=0, fill_color=th.HINT, fill_opacity=1)
        grp = VGroup(box, label)
        label.move_to(box)
        grp.to_corner(UP + LEFT, buff=0.35)
        if pos is not None:
            grp.move_to(pos)
        self.play(FadeIn(grp, shift=DOWN * 0.2), run_time=0.5)
        self.chip = grp
        return grp

    def column(self, **kw) -> Column:
        return Column(self, **kw)

    def answer_box(self, text: str, px: float = th.SIZE_BODY, color: str = th.OK, pos=None, markup=False):
        """答えを緑の枠で示す。pos 省略時は左カラム下部。"""
        t = (M(text, px, color) if markup else T(text, px, color, weight="BOLD"))
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.6, height=t.height + 0.35,
                               stroke_color=color, stroke_width=4, fill_color=th.BG, fill_opacity=0.9)
        t.move_to(box)
        g = VGroup(box, t)
        if pos is None:
            g.move_to([th.LEFT_X0 + g.width / 2, th.CONTENT_BOTTOM + g.height / 2 + 0.05, 0])
        else:
            g.move_to(pos)
        self.play(FadeIn(g, scale=0.9), run_time=0.6)
        return g

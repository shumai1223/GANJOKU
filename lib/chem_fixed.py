"""ビーカーの中のイオンを「決まった場所（升目）」に置いて、反応を1組ずつ見せるための部品。

ions が動くのは「落ちてくる」「結びつく相手のすぐ隣へ寄る」だけにして、他のイオンの上を通らないようにする
（文字の重なりを避けるため）。個数はすべて model/chem.py の関数から決め、assert で突き合わせる。
"""
from manim import (VGroup, FadeIn, FadeOut, AnimationGroup, UP, DOWN, LEFT, RIGHT, np)
from .chem_parts import Beaker, ion


class Slots:
    """beaker の内側を ncols 列 × 行 の升目に区切る。c は左から、r は下から（0 が一番下）。"""

    def __init__(self, beaker: Beaker, ncols, pitch_y, scale=1.0, y_pad=0.7):
        self.b, self.n, self.sc = beaker, ncols, scale
        x0, x1, y0, _ = beaker.interior()
        self.px = (x1 - x0) / ncols
        self.x0, self.y0, self.py, self.pad = x0, y0, pitch_y, y_pad
        self.items = {}            # (c, r) -> ion

    def pos(self, c, r):
        return np.array([self.x0 + self.px * (c + 0.5), self.y0 + self.pad + self.py * r, 0.0])

    def put(self, kind, c, r):
        m = ion(kind, self.sc).move_to(self.pos(c, r))
        self.items[(c, r)] = m
        return m

    def fill(self, spec):
        """spec = [(kind, c, r), ...]。VGroup を返す。"""
        return VGroup(*[self.put(k, c, r) for k, c, r in spec])

    def drop(self, kind, c, r, h=1.6):
        """上から落ちてくるイオン。(イオン, アニメ) を返す。"""
        m = ion(kind, self.sc).move_to(self.pos(c, r))
        self.items[(c, r)] = m
        end = m.get_center().copy()
        m.shift(UP * h)
        m.set_opacity(0.0)
        return m, m.animate.move_to(end).set_opacity(1.0)

    def merge(self, c1, r1, c2, r2, product):
        """(c1,r1) と (c2,r2) のイオンが寄って product になる。(寄る, 結合) の2つのアニメと、できた product を返す。
        2つは隣り合う升目であること（間に他のイオンを置かない）。product は2つの中点に現れる。"""
        a, b = self.items.pop((c1, r1)), self.items.pop((c2, r2))
        mid = (a.get_center() + b.get_center()) / 2
        d = (b.get_center() - a.get_center())
        n = np.linalg.norm(d)
        u = d / n if n else np.array([1.0, 0, 0])
        w = ion(product, self.sc).move_to(mid)
        self.items[(c1, r1)] = w
        near = 0.95 * self.sc
        approach = AnimationGroup(a.animate.move_to(mid - u * near / 2), b.animate.move_to(mid + u * near / 2), run_time=0.9)
        fuse = AnimationGroup(FadeOut(a), FadeOut(b), FadeIn(w, scale=1.3), run_time=0.7)
        return approach, fuse, w

    def counts(self):
        d = {}
        for m in self.items.values():
            d[m.kind] = d.get(m.kind, 0) + 1
        return d

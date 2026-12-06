"""イオンの移動の実験装置（ろ紙・リトマス紙・電極）と、色が広がる／イオンが動くアニメーション。

極性は引数で決める。資料の図は多くが「左＝陰極(−)、右＝陽極(＋)」だが、
PDF 問99 の実験1 の図だけは「左＝陽極、右＝陰極」なので pole_left="anode" で描く。
色の広がり方：電圧を加えると 陽イオン(H⁺, Na⁺) は陰極へ、陰イオン(Cl⁻, OH⁻) は陽極へ進む。
  H⁺ が届いた所 → 酸性の色（青リトマス→赤、BTB→黄）。 OH⁻ が届いた所 → アルカリ性の色（赤リトマス→青、BTB→青）。
"""
from manim import (VGroup, Rectangle, RoundedRectangle, Line, Dot, UpdateFromAlphaFunc, AnimationGroup, FadeIn, linear,
                   smooth, RIGHT, LEFT, UP, DOWN, np)
from . import theme as th
from .text import T, M
from .chem_parts import ion

RED_LITMUS = "#E0605F"
BLUE_LITMUS = "#5C7FE8"
PH_GREEN = "#9BC97B"
BTB_GREEN = "#6FBF73"
BTB_YELLOW = "#F2D64B"
BTB_BLUE = "#4C7BEA"
PAPER = "#D9DEE8"
CATH_C = th.HINT        # 陰極(−)の文字色
ANOD_C = th.WARN        # 陽極(＋)の文字色


class Rig:
    """装置。ろ紙 W×H、中央の帯（酸/アルカリをしみこませたろ紙）、左右の電極、試験紙（strips）。"""

    def __init__(self, center=(0.0, 0.0), width=8.4, height=2.5, pole_left="cathode", strips=(), band_w=0.34,
                 band_color="#F4F0D8", label_poles=True, label_inset=0.0):
        cx, cy = center
        self.cx, self.cy, self.W, self.H, self.pole_left = cx, cy, width, height, pole_left
        self.paper = Rectangle(width=width, height=height, stroke_color=th.LINE, stroke_width=3,
                               fill_color=PAPER, fill_opacity=0.22).move_to([cx, cy, 0])
        self.band = Rectangle(width=band_w, height=height + 0.3, stroke_color="#CFC9A4", stroke_width=2,
                              fill_color=band_color, fill_opacity=0.95).move_to([cx, cy, 0])
        self.elec = VGroup()
        self.pole_labels = VGroup()
        for sx in (-1, 1):
            blk = Rectangle(width=0.22, height=height, stroke_color="#DDE3F0", stroke_width=2,
                            fill_color="#9AA6BF", fill_opacity=1).move_to([cx + sx * (width / 2 + 0.16), cy, 0])
            self.elec.add(blk)
            is_cath = (pole_left == "cathode") == (sx < 0)
            lab = T("陰極（−）" if is_cath else "陽極（＋）", th.SIZE_NOTE, CATH_C if is_cath else ANOD_C)
            lab.move_to([cx + sx * (width / 2 + 0.16 - label_inset), cy + height / 2 + 0.38, 0])
            lab.is_cathode = is_cath
            self.pole_labels.add(lab)
        for m in (self.paper, self.band, *self.elec):
            m.qa_allow = True          # イオンが上を通る（意図的な重なり）
        self.strips = {}
        self.overlays = {}
        self.group = VGroup(self.paper, self.band, self.elec)
        if label_poles:
            self.group.add(self.pole_labels)
        for s in strips:
            self.add_strip(**s)

    # 向き：左が陰極なら 陽イオンは左へ
    def x_cathode(self):
        return self.cx + (-1 if self.pole_left == "cathode" else 1) * self.W / 2

    def x_anode(self):
        return self.cx + (1 if self.pole_left == "cathode" else -1) * self.W / 2

    def add_strip(self, name, side, row_y, color, length=2.9, h=0.62, label=None, label_dy=None):
        """試験紙。side='L'/'R'、row_y は中心からの高さ。中央の帯の少し外側から length の長さ。"""
        gap = 0.32
        x0 = self.cx + (gap if side == "R" else -gap - length)
        r = Rectangle(width=length, height=h, stroke_color="#DDE3F0", stroke_width=2, fill_color=color,
                      fill_opacity=0.95).move_to([x0 + length / 2, self.cy + row_y, 0])
        r.length, r.side = length, side
        r.qa_allow = True
        self.strips[name] = r
        self.group.add(r)
        if label:
            dy = label_dy if label_dy is not None else (h / 2 + 0.3) * (1 if row_y >= 0 else -1)
            lab = T(label, th.SIZE_NOTE, th.TEXT).move_to([x0 + length / 2, self.cy + row_y + dy, 0])
            self.group.add(lab)
        return r

    def overlay(self, name, color):
        """試験紙 name の上に重ねる色変化の層（幅0から始める）。広がる向きは中央の帯から外側。"""
        s = self.strips[name]
        o = Rectangle(width=0.001, height=s.height - 0.04, stroke_width=0, fill_color=color, fill_opacity=0.98)
        o.move_to(s.get_center())
        o.strip, o.full = s, s.length
        o.qa_allow = True
        self.overlays[name] = o
        self.group.add(o)           # 試験紙の上に描かれるよう、同じグループの後ろに入れる
        return o

    def set_spread(self, name, frac):
        """アニメーションなしで overlay を frac まで広げた状態にする。"""
        a = self.spread_anim(name, frac, 1.0)
        a.interpolate_mobject(1.0)
        a.mobject.qa_allow = True
        return self

    def spread_anim(self, name, frac=1.0, run_time=3.0, frac0=0.0):
        """overlay を 中央の帯 → 外側 へ frac（0〜1）まで広げる。dt（時間）に比例して一定速度で広がる。"""
        o = self.overlays[name]
        s = o.strip
        side = s.side
        inner_x = s.get_left()[0] if side == "R" else s.get_right()[0]
        y = s.get_center()[1]
        full = o.full * frac

        full0 = o.full * frac0

        def f(m, a):
            w = max(full0 + (full - full0) * a, 0.001)
            m.stretch_to_fit_width(w)
            m.move_to([inner_x + (w / 2 if side == "R" else -w / 2), y, 0])
        return UpdateFromAlphaFunc(o, f, rate_func=linear, run_time=run_time)


def swarm(kind, n, rig: Rig, lane_y, to_x, spread=1.0, scale=0.85):
    """イオン n 個を中央の帯付近に作る。移動先 to_x まで一定速度で進むアニメーションも返す。"""
    ions = []
    for i in range(n):
        m = ion(kind, scale)
        off = (i - (n - 1) / 2) * 0.22 * spread
        m.move_to([rig.cx + off, rig.cy + lane_y, 0])
        ions.append(m)
    g = VGroup(*ions)
    g.set_opacity(0.0)          # 出発するまで見えない（move_anim が出発時に表示）
    return g


def move_anim(group, to_x, base_x, run_time=3.0, stagger=0.18, gap=0.8):
    """group の各イオンを base_x → to_x の向きへ、一定速度で動かす（端の電極の手前 0.9 で止める）。
    i 番目のイオンは stagger×i だけ遅れて出発する（出発前は見えない）。"""
    starts = [m.get_center().copy() for m in group]
    n = len(group)
    direction = 1 if to_x > base_x else -1
    dist = abs(to_x - base_x) - 0.9
    span = max(1.0 - stagger * (n - 1), 0.2)

    def f(m, a):
        for i, ch in enumerate(m):
            p = min(max((a - stagger * i) / span, 0.0), 1.0)
            ch.move_to(starts[i] + np.array([direction * (dist - gap * i) * p, 0, 0]))
            ch.set_opacity(0.0 if p <= 0 else 1.0)
    return UpdateFromAlphaFunc(group, f, rate_func=linear, run_time=run_time)

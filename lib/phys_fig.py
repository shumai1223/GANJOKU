"""物理の図の部品: 力の矢印（長さは値に比例＋縮尺表示）、グラフ軸、エネルギーの棒グラフ、斜面、箱。

どの部品も色は docs/CONVENTIONS.md の色表（力＝黄、重力＝赤、垂直抗力＝水色）に従う。
単位と軸ラベルは省略しない。
"""
import numpy as np
from manim import (VGroup, Line, Arrow, Polygon, Rectangle, Circle, Dot, RoundedRectangle, Arc, DashedLine,
                   VMobject, ValueTracker, always_redraw, UP, DOWN, LEFT, RIGHT, ORIGIN, PI, DEGREES)
from . import theme as th
from .text import T, M, Tex

# ---------------------------------------------------------------- 力の矢印
UNITS_PER_N = 0.06          # 既定の縮尺: 1 N = 0.06 単位（10 N の矢印 = 0.6 単位）


def force_arrow(start, direction, value_N, scale=UNITS_PER_N, color=th.FORCE, width=7):
    """start から direction（単位ベクトルにして使う）へ、長さ = value_N × scale の矢印。長さは値に比例"""
    d = np.array(direction, dtype=float)
    d = d / np.linalg.norm(d)
    s = np.array(start, dtype=float)
    a = Arrow(s, s + d * float(value_N) * scale, buff=0, stroke_width=width, color=color,
              max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=14)
    a.value_N = float(value_N)
    return a


def scale_key(scale=UNITS_PER_N, ref_N=10, color=th.MUTED, px=38):
    """縮尺の凡例: ref_N [N] の長さの矢印 ＋「＝ 10 N」"""
    a = force_arrow(ORIGIN, RIGHT, ref_N, scale, color, width=6)
    lab = T(f"＝ {ref_N} N（矢印の縮尺）", px, color)
    lab.next_to(a, RIGHT, buff=0.2)
    g = VGroup(a, lab)
    g.key_len = float(ref_N) * scale
    return g


# ---------------------------------------------------------------- グラフ（軸・目盛・ラベルを省略しない）
class Graph(VGroup):
    """xr=(x0,x1), yr=(y0,y1)。xticks/yticks は目盛りの位置のリスト。軸ラベルは「量 [単位]」の形で渡す。"""

    def __init__(self, xr, yr, xticks, yticks, xlabel, ylabel, w=5.6, h=3.6, grid=True,
                 tick_px=th.SIZE_NOTE, label_px=th.SIZE_NOTE, xfmt=None, yfmt=None, hide_ytick_labels=False):
        super().__init__()
        self.xr, self.yr, self.w, self.h = xr, yr, w, h
        self.origin = np.array([0.0, 0.0, 0.0])
        xfmt = xfmt or (lambda v: f"{v:g}")
        yfmt = yfmt or (lambda v: f"{v:g}")
        frame = VGroup()
        self.grid_ = VGroup()
        for x in xticks:
            p = self.p(x, yr[0])
            if grid and xr[0] < x < xr[1]:
                g = Line(p, self.p(x, yr[1]), stroke_width=1.5, color=th.LINE, stroke_opacity=0.35)
                g.qa_allow = True
                self.grid_.add(g)
            tk = Line(p, p + DOWN * 0.08, stroke_width=3, color=th.TEXT)
            lab = T(xfmt(x), tick_px, th.MUTED).next_to(p, DOWN, buff=0.1)
            frame.add(tk, lab)
        for y in yticks:
            p = self.p(xr[0], y)
            if grid and yr[0] < y < yr[1]:
                g = Line(p, self.p(xr[1], y), stroke_width=1.5, color=th.LINE, stroke_opacity=0.35)
                g.qa_allow = True
                self.grid_.add(g)
            tk = Line(p, p + LEFT * 0.08, stroke_width=3, color=th.TEXT)
            frame.add(tk)
            if not hide_ytick_labels:
                frame.add(T(yfmt(y), tick_px, th.MUTED).next_to(p, LEFT, buff=0.12))
        ax = Line(self.p(xr[0], yr[0]), self.p(xr[1], yr[0]), stroke_width=4, color=th.TEXT)
        ay = Line(self.p(xr[0], yr[0]), self.p(xr[0], yr[1]), stroke_width=4, color=th.TEXT)
        xl = T(xlabel, label_px, th.TEXT)
        xl.next_to(self.p((xr[0] + xr[1]) / 2, yr[0]), DOWN, buff=0.62)
        yl = T(ylabel, label_px, th.TEXT)
        yl.next_to(self.p(xr[0], yr[1]), UP, buff=0.14).align_to(self.p(xr[0], 0), LEFT).shift(LEFT * 0.0)
        self.add(self.grid_, frame, ax, ay, xl, yl)
        self.axes_lines = VGroup(ax, ay)
        self.xlabel, self.ylabel = xl, yl

    def p(self, x, y):
        fx = (x - self.xr[0]) / (self.xr[1] - self.xr[0])
        fy = (y - self.yr[0]) / (self.yr[1] - self.yr[0])
        return self.origin + np.array([fx * self.w, fy * self.h, 0.0])

    def polyline(self, pts, color=th.FORCE, width=6):
        """データ点 [(x,y)...] を結ぶ折れ線（点が密なら曲線に見える）"""
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        m.set_points_as_corners([self.p(x, y) for x, y in pts])
        return m

    def curve(self, fn, x0, x1, n=80, color=th.FORCE, width=6):
        xs = np.linspace(x0, x1, n)
        return self.polyline([(x, fn(x)) for x in xs], color, width)

    def dot(self, x, y, color=th.HINT, r=0.09):
        return Dot(self.p(x, y), radius=r, color=color)

    def move_to_(self, pt):
        """図全体の中心を pt へ（p() は move 後も正しく動く: origin を更新する）"""
        c = self.get_center()
        self.shift(np.array(pt) - c)
        self.origin = self.origin + (np.array(pt) - c)
        return self

    def shift_(self, v):
        self.shift(v)
        self.origin = self.origin + np.array(v)
        return self

    def scale_(self, k):
        c = self.get_center()
        self.scale(k)
        self.origin = c + (self.origin - c) * k
        self.w *= k
        self.h *= k
        return self


# ---------------------------------------------------------------- エネルギーの棒グラフ（値は関数から）
class EnergyBars(VGroup):
    """3本の棒: 位置エネルギー・運動エネルギー・力学的エネルギー（合計）。
    values_fn() → (U, K) を毎フレーム読み、棒の高さ = 値 × (h / vmax)。ValueTracker を動かすと棒が動く。"""

    def __init__(self, values_fn, vmax, h=3.0, bw=0.95, gap=1.7, labels=("位置", "運動", "合計"), unit_px=th.SIZE_NOTE,
                 colors=(th.NORMAL_F, th.WARN, th.OK), show_scale=True, names=None, center=(0.0, 0.0)):
        super().__init__()
        self.values_fn, self.vmax, self.h = values_fn, vmax, h
        k = h / vmax
        n = len(labels)
        xs = [center[0] + (i - (n - 1) / 2) * gap for i in range(n)]
        self.xs = xs
        base_y = float(center[1])
        base = Line([xs[0] - 0.85, base_y, 0], [xs[-1] + 0.85, base_y, 0], stroke_width=4, color=th.TEXT)
        self.add(base)
        self.bars = VGroup()

        def mk(i):
            def f():
                U, K = values_fn()
                v = (U, K, U + K)[i]
                hh = max(float(v) * k, 0.012)
                r = Rectangle(width=bw, height=hh, stroke_width=0, fill_color=colors[i], fill_opacity=0.95)
                r.move_to([xs[i], base_y + hh / 2, 0])
                return r
            return always_redraw(f)
        for i in range(n):
            b = mk(i)
            b.qa_skip = True
            self.bars.add(b)
        self.add(self.bars)
        names = names or labels
        for i in range(n):
            nm = names[i]
            t = T(nm, unit_px, colors[i]).next_to([xs[i], base_y, 0], DOWN, buff=0.12)
            self.add(t)
        # 目盛り（全体を 4 等分）
        self.top_line = DashedLine([xs[0] - 0.85, base_y + h, 0], [xs[-1] + 0.85, base_y + h, 0], stroke_width=3,
                                   color=th.OK, dash_length=0.12)
        self.top_line.qa_allow = True
        self.add(self.top_line)

    def top_y(self):
        return self.top_line.get_center()[1]

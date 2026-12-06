"""機械の図: 斜面・てこ・輪軸・ばねばかりと木片・階段。長さは model の値から決めた比に比例させる。"""
import numpy as np
from manim import (VGroup, Line, Polygon, Rectangle, Circle, Dot, Arc, ValueTracker, always_redraw, RoundedRectangle,
                   PI, UP, DOWN, LEFT, RIGHT, ORIGIN, DEGREES, VMobject)
from . import theme as th
from .text import T
from .phys_fig import force_arrow, UNITS_PER_N


# ------------------------------------------------------------------ 斜面
class Incline(VGroup):
    """底辺 base、高さ height の直角三角形の斜面（左下が角、右が垂直の壁）。blocks は面の上に置く箱。"""

    def __init__(self, base, height, origin=(0.0, 0.0), color=th.LINE):
        super().__init__()
        self.base, self.height = base, height
        self.o = np.array([origin[0], origin[1], 0.0])
        self.A = self.o
        self.B = self.o + np.array([base, 0, 0])
        self.C = self.o + np.array([base, height, 0])
        tri = Polygon(self.A, self.B, self.C, stroke_color=color, stroke_width=5, fill_color=th.PANEL, fill_opacity=1)
        self.length = float(np.linalg.norm(self.C - self.A))
        self.u = (self.C - self.A) / self.length                    # 斜面に沿って上向き
        self.n = np.array([-self.u[1], self.u[0], 0.0])             # 面に垂直（外向き）
        self.ang = float(np.arctan2(height, base))
        sq = 0.22
        rt = VMobject(stroke_color=color, stroke_width=3)
        rt.set_points_as_corners([self.B + [-sq, 0, 0], self.B + [-sq, sq, 0], self.B + [0, sq, 0]])
        self.tri = tri
        self.add(tri, rt)

    def pt(self, f):
        return self.A + f * (self.C - self.A)

    def block(self, f, w=0.7, h=0.45, color="#2A3552", label=None):
        r = Rectangle(width=w, height=h, stroke_color=th.TEXT, stroke_width=4, fill_color=color, fill_opacity=1)
        r.rotate(self.ang)
        r.move_to(self.pt(f) + self.n * (h / 2))
        return r

    def block_pos(self, f, h=0.45):
        return self.pt(f) + self.n * (h / 2)


# ------------------------------------------------------------------ てこ
class Lever:
    """支点 O、作用点 B（左）と力点 A（右）。OA : OB は model の値（m）で、描画では u 単位/m。
    tilt（ValueTracker, ラジアン）> 0 で A が下がり B が上がる。B の上昇 = OB sinθ、A の下降 = OA sinθ（比は OA:OB）"""

    def __init__(self, OA_m, OB_m, u=1.6, origin=(0.0, -0.5), load_label="12 kg"):
        self.OA, self.OB, self.u = float(OA_m), float(OB_m), u
        self.o = np.array([origin[0], origin[1], 0.0])
        self.tilt = ValueTracker(0.0)
        self.A = lambda: self.o + self.OA * u * np.array([np.cos(self.tilt.get_value()), -np.sin(self.tilt.get_value()), 0])
        self.B = lambda: self.o + self.OB * u * np.array([-np.cos(self.tilt.get_value()), np.sin(self.tilt.get_value()), 0])
        self.bar = always_redraw(lambda: Line(self.B() + (self.B() - self.o) * 0.0, self.A(), stroke_width=12, color="#C9B58A"))
        self.bar.qa_skip = True
        fp = [self.o + [-0.3, -0.45, 0], self.o + [0.3, -0.45, 0], self.o + [0, -0.02, 0]]
        self.fulcrum = Polygon(*fp, stroke_color=th.LINE, stroke_width=4, fill_color=th.PANEL, fill_opacity=1)
        bw = 0.8
        self.load = Rectangle(width=bw, height=0.55, stroke_color=th.TEXT, stroke_width=4, fill_color="#2A3552", fill_opacity=1)
        self.load_lab = T(load_label, th.SIZE_NOTE, th.TEXT)
        self.load_lab.qa_allow = True
        self.load_grp = VGroup(self.load, self.load_lab)

        def upd(m):
            b = self.B()
            m.move_to(b + np.array([0.0, 0.3 + 0.03, 0]))
            self.load_lab.move_to(self.load)
        self.load_grp.add_updater(upd)
        upd(self.load_grp)
        self.ground = Line(self.o + [-4.0, -0.45, 0], self.o + [4.0, -0.45, 0], stroke_width=4, color=th.LINE)

    def group(self):
        return VGroup(self.ground, self.fulcrum, self.bar, self.load_grp)

    def theta_for_lift(self, lift_m):
        """B を lift_m [m] 持ち上げるのに必要な傾き（sinθ = lift/OB）"""
        return float(np.arcsin(lift_m / self.OB))


# ------------------------------------------------------------------ 輪軸
class WheelAxle:
    """中心 C、小さい円盤の半径 a、大きい円盤の半径 b（描画は u 単位/cm）。φ（ValueTracker, ラジアン, 時計回りが正）
    で回すと、小さい円盤のひもの物体は a·φ 上がり、大きい円盤のひもの端は b·φ 下がる。"""

    def __init__(self, a_cm, b_cm, u=0.045, center=(0.0, 1.2), drop=2.4):
        self.a, self.b, self.u = a_cm * u, b_cm * u, u
        self.c = np.array([center[0], center[1], 0.0])
        self.phi = ValueTracker(0.0)
        self.drop = drop
        big = Circle(radius=self.b, stroke_color=th.LINE, stroke_width=5, fill_color=th.PANEL, fill_opacity=1).move_to(self.c)
        small = Circle(radius=self.a, stroke_color=th.TEXT, stroke_width=5, fill_color="#26324D", fill_opacity=1).move_to(self.c)
        self.disks = VGroup(big, small)
        self.axis = Dot(self.c, radius=0.07, color=th.TEXT)
        L0 = 2.0
        self.L0 = L0

        def rope():
            ph = self.phi.get_value()
            g = VGroup()
            yl = self.c[1] - L0 + self.a * ph      # 物体（小さい円盤側＝左）の上端
            yr = self.c[1] - L0 - self.b * ph      # 手（大きい円盤側＝右）
            g.add(Line([self.c[0] - self.a, self.c[1], 0], [self.c[0] - self.a, yl, 0], stroke_width=5, color="#D8C7A0"))
            g.add(Line([self.c[0] + self.b, self.c[1], 0], [self.c[0] + self.b, yr, 0], stroke_width=5, color="#D8C7A0"))
            g.add(Dot([self.c[0] + self.b, yr, 0], radius=0.13, color=th.FORCE))
            return g
        self.ropes = always_redraw(rope)
        self.ropes.qa_skip = True

        def mark():
            ph = self.phi.get_value()
            ang = PI / 2 - ph
            return Line(self.c, self.c + self.b * np.array([np.cos(ang), np.sin(ang), 0]), stroke_width=4, color=th.HINT)
        self.marker = always_redraw(mark)
        self.marker.qa_skip = True
        self.load = Rectangle(width=0.9, height=0.55, stroke_color=th.TEXT, stroke_width=4, fill_color="#2A3552", fill_opacity=1)
        self.load.add_updater(lambda m: m.move_to([self.c[0] - self.a, self.c[1] - L0 + self.a * self.phi.get_value() - 0.275, 0]))
        self.load.move_to([self.c[0] - self.a, self.c[1] - L0 - 0.275, 0])
        self.support = Line(self.c + [0, 0.0, 0], self.c + [0, self.b + 0.6, 0], stroke_width=6, color=th.LINE)

    def group(self):
        return VGroup(self.support, self.disks, self.ropes, self.marker, self.axis, self.load)


# ------------------------------------------------------------------ 木片とばねばかり（摩擦）
def block_with_scale(w=1.5, h=1.2, label="木片 500 g"):
    """床の上の箱。左端が x=0、底が y=0"""
    box = Rectangle(width=w, height=h, stroke_color=th.TEXT, stroke_width=4, fill_color="#3A4560", fill_opacity=1)
    box.move_to([w / 2, h / 2, 0])
    lab = T(label, th.SIZE_NOTE, th.TEXT)
    lab.qa_allow = True
    lab.move_to(box)
    return VGroup(box, lab)


def floor(x0, x1, y=0.0, color=th.LINE):
    f = Line([x0, y, 0], [x1, y, 0], stroke_width=6, color=color)
    hatches = VGroup(*[Line([x, y, 0], [x - 0.22, y - 0.22, 0], stroke_width=2.5, color=color) for x in np.arange(x0 + 0.25, x1 + 0.01, 0.25)])
    hatches.qa_allow = True
    g = VGroup(f, hatches)
    return g


def stairs(n_steps=6, step_w=0.55, step_h=0.45, origin=(0.0, 0.0), color=th.LINE):
    pts = [np.array([origin[0], origin[1], 0.0])]
    for i in range(n_steps):
        pts.append(pts[-1] + [0, step_h, 0])
        pts.append(pts[-1] + [step_w, 0, 0])
    m = VMobject(stroke_color=color, stroke_width=5, fill_opacity=0)
    m.set_points_as_corners(pts)
    return m


# ------------------------------------------------------------------ 仕事の図（押す・持ち上げる）
def push_fig(F_N, scale, dist_m=None, m_per=1.0, box_w=1.2, box_h=1.0, labelF="力", moved=True, F_unit_label=True):
    """床の上の箱を右へ押す図。箱の左端が x=0、床は y=0。力の矢印は箱の左側（長さ = F×scale）。
    dist_m があれば、箱が動いた距離を寸法線で示す（ゴーストの箱）。"""
    from .phys_fig import force_arrow
    g = VGroup()
    L = F_N * scale
    xmax = box_w + (dist_m * m_per if dist_m else 0) + 0.6
    g.add(floor(-L - 0.5, xmax, y=0.0))
    box = Rectangle(width=box_w, height=box_h, stroke_color=th.TEXT, stroke_width=4, fill_color="#3A4560", fill_opacity=1)
    box.move_to([box_w / 2, box_h / 2, 0])
    g.add(box)
    a = force_arrow([-L, box_h / 2, 0], RIGHT, F_N, scale, th.FORCE)
    g.add(a)
    lab = T(f"{labelF} {F_N:g} N" if F_unit_label else labelF, th.SIZE_NOTE, th.FORCE)
    lab.next_to(a, UP, buff=0.15).align_to(a, LEFT)
    g.add(lab)
    if dist_m:
        dx = dist_m * m_per
        ghost = Rectangle(width=box_w, height=box_h, stroke_color=th.MUTED, stroke_width=3, fill_opacity=0)
        ghost.move_to([box_w / 2 + dx, box_h / 2, 0])
        from manim import DashedVMobject
        g.add(DashedVMobject(ghost, num_dashes=24))
        dim = Line([box_w, box_h + 0.35, 0], [box_w + dx, box_h + 0.35, 0], stroke_width=4, color=th.HINT)
        t1 = Line([box_w, box_h + 0.25, 0], [box_w, box_h + 0.45, 0], stroke_width=4, color=th.HINT)
        t2 = Line([box_w + dx, box_h + 0.25, 0], [box_w + dx, box_h + 0.45, 0], stroke_width=4, color=th.HINT)
        dl = T(f"動いた距離 {dist_m:g} m", th.SIZE_NOTE, th.HINT).next_to(dim, UP, buff=0.12)
        g.add(dim, t1, t2, dl)
    g.box, g.arrow = box, a
    return g


def lift_fig(Wt_N, h_m, scale, m_per=0.9, box_w=1.0, box_h=0.8):
    """床の箱（実線）と、h_m 持ち上げた位置の箱（点線）。持ち上げた位置で 上向きの力 F と 重力 W を同じ長さで描く。"""
    from .phys_fig import force_arrow
    from manim import DashedVMobject
    g = VGroup()
    H = h_m * m_per
    g.add(floor(-1.4, 3.6, y=0.0))
    box = Rectangle(width=box_w, height=box_h, stroke_color=th.TEXT, stroke_width=4, fill_color="#3A4560", fill_opacity=1)
    box.move_to([0, box_h / 2, 0])
    g.add(box)
    ghost = Rectangle(width=box_w, height=box_h, stroke_color=th.MUTED, stroke_width=3, fill_opacity=0).move_to([0, H + box_h / 2, 0])
    g.add(DashedVMobject(ghost, num_dashes=20))
    L = Wt_N * scale
    up = force_arrow([-0.2, H + box_h, 0], UP, Wt_N, scale, th.FORCE)
    dn = force_arrow([0.2, H, 0], DOWN, Wt_N, scale, th.WEIGHT)
    g.add(up, dn)
    g.add(T(f"手の力 {Wt_N:g} N", th.SIZE_NOTE, th.FORCE).next_to(up, LEFT, buff=0.15))
    g.add(T(f"重力 {Wt_N:g} N", th.SIZE_NOTE, th.WEIGHT).next_to(dn, RIGHT, buff=0.15))
    dim = Line([3.0, 0, 0], [3.0, H, 0], stroke_width=4, color=th.HINT)
    for y in (0, H):
        g.add(Line([2.9, y, 0], [3.1, y, 0], stroke_width=4, color=th.HINT))
    g.add(dim, T(f"{h_m:g} m", th.SIZE_NOTE, th.HINT).next_to(dim, RIGHT, buff=0.12))
    g.box = box
    return g


def spring_zigzag(x0, x1, y, n=6, amp=0.16, color=th.MUTED):
    pts = [np.array([x0, y, 0.0])]
    seg = (x1 - x0) / (2 * n + 2)
    x = x0 + seg
    pts.append(np.array([x, y, 0.0]))
    for i in range(2 * n):
        x += seg
        pts.append(np.array([x, y + (amp if i % 2 == 0 else -amp), 0.0]))
    pts.append(np.array([x1, y, 0.0]))
    m = VMobject(stroke_color=color, stroke_width=4, fill_opacity=0)
    m.set_points_as_corners(pts)
    return m


def friction_fig(F_pull, F_fric, scale, label_box="木片 500 g", moved_m=None, m_per=1.0, spring_label=True,
                 fric_label="摩擦力", pull_label="引く力", fric_color=th.WARN):
    """木片をばねばかりで引く図。引く力は右向き（黄）、摩擦力は左向き（橙黄）。矢印の長さは値に比例（scale 単位/N）"""
    from .phys_fig import force_arrow
    g = VGroup()
    bw, bh = 1.3, 1.0
    sp_len = 0.9
    g.add(floor(-F_fric * scale - 0.5, bw + sp_len + F_pull * scale + 0.4, y=0.0))
    box = Rectangle(width=bw, height=bh, stroke_color=th.TEXT, stroke_width=4, fill_color="#3A4560", fill_opacity=1).move_to([bw / 2, bh / 2, 0])
    g.add(box)
    bl = T(label_box, th.SIZE_NOTE, th.TEXT)
    bl.qa_allow = True
    bl.move_to(box)
    if bl.width > bw - 0.1:
        bl.scale((bw - 0.1) / bl.width)
        bl.qa_px = None
    g.add(bl)
    g.add(spring_zigzag(bw, bw + sp_len, bh / 2))
    ap = force_arrow([bw + sp_len, bh / 2, 0], RIGHT, F_pull, scale, th.FORCE)
    g.add(ap)
    pl = T(f"{pull_label} {F_pull:g} N", th.SIZE_NOTE, th.FORCE).next_to(ap, UP, buff=0.4).align_to(ap, LEFT)
    g.add(pl)
    af = force_arrow([0, bh / 2, 0], LEFT, F_fric, scale, fric_color)
    g.add(af)
    fl = T(f"{fric_label} {F_fric:g} N", th.SIZE_NOTE, fric_color).next_to(af, UP, buff=0.4).align_to(af, RIGHT)
    fl.shift(RIGHT * 0.0)
    g.add(fl)
    if spring_label and not moved_m:
        g.add(T("ばねばかり", th.SIZE_NOTE, th.MUTED).next_to(box, DOWN, buff=0.45).shift(RIGHT * (bw / 2 + sp_len / 2)))
    if moved_m:
        dx = moved_m * m_per
        from manim import DashedVMobject
        ghost = Rectangle(width=bw, height=bh, stroke_color=th.MUTED, stroke_width=3, fill_opacity=0).move_to([bw / 2 + dx, bh / 2, 0])
        # 動かした距離は図の下に寸法線で示す（箱の位置はそのまま）
        dim = Line([0, -0.35, 0], [dx, -0.35, 0], stroke_width=4, color=th.HINT)
        g.add(dim, Line([0, -0.25, 0], [0, -0.45, 0], stroke_width=4, color=th.HINT),
              Line([dx, -0.25, 0], [dx, -0.45, 0], stroke_width=4, color=th.HINT))
        g.add(T(f"動いた距離 {moved_m * 100:g} cm ＝ {moved_m:g} m", th.SIZE_NOTE, th.HINT).next_to(dim, DOWN, buff=0.1))
    g.box = box
    return g

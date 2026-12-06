"""化学の図の部品：イオンの粒子モデル・ビーカー・こまごめピペット・結晶・表・グラフ軸。

色（CONVENTIONS）: H⁺赤・OH⁻青・Na⁺橙・Cl⁻緑。H₂O は水色の角丸。
文字は T()/M() のみ。イオンの個数は model/chem.py の計算から渡す。
"""
from manim import (VGroup, Circle, RoundedRectangle, Rectangle, Line, Polygon, VMobject, Dot, Ellipse,
                   UP, DOWN, LEFT, RIGHT, PI, np, AnimationGroup, FadeIn, FadeOut,
                   UpdateFromAlphaFunc, smooth, ManimColor, interpolate_color, DashedVMobject)
from . import theme as th
from .text import T, M

INK = th.BG                     # 丸の中の文字色（濃紺）
WALL = "#C9D3E6"                # ガラス・ビーカーの線
WATER = "#7FB8FF"

# kind: (マークアップ, 色, 半径)
ION = {
    "H+": ("H<sup>+</sup>", "#FF6B6B", 0.38),
    "OH-": ("OH<sup>−</sup>", "#5B9BFF", 0.40),
    "Na+": ("Na<sup>+</sup>", "#FFA64D", 0.40),
    "Cl-": ("Cl<sup>−</sup>", "#4FD18B", 0.40),
    "K+": ("K<sup>+</sup>", "#C08CFF", 0.38),
    "NO3-": ("NO<sub>3</sub><sup>−</sup>", "#35D0C0", 0.52),
    "SO4 2-": ("SO<sub>4</sub><sup>2−</sup>", "#D0A8FF", 0.56),
    "Ba2+": ("Ba<sup>2+</sup>", "#F0DC5A", 0.48),
    "Mg2+": ("Mg<sup>2+</sup>", "#A5E36E", 0.50),
}
ION_ORDER = ["H+", "K+", "Na+", "Ba2+", "Mg2+", "Cl-", "NO3-", "SO4 2-", "OH-", "H2O", "BaSO4"]


def ion(kind: str, scale: float = 1.0, dot: bool = False):
    """イオン1個の粒子モデル。kind は ION のキー、'H2O'、'BaSO4'。dot=True なら文字なしの小さな丸。"""
    if kind == "H2O":
        box = RoundedRectangle(corner_radius=0.14, width=0.95 * scale if not dot else 0.5,
                               height=0.52 if not dot else 0.34, stroke_color="#EAF4FF", stroke_width=3,
                               fill_color="#9CCBFF", fill_opacity=0.95)
        g = VGroup(box)
        if not dot:
            g.add(M("H<sub>2</sub>O", th.SIZE_NOTE, INK).move_to(box))
    elif kind == "BaSO4":
        box = RoundedRectangle(corner_radius=0.1, width=1.25 * scale, height=0.52, stroke_color="#FFFFFF",
                               stroke_width=3, fill_color="#F2F4F8", fill_opacity=1)
        g = VGroup(box, M("BaSO<sub>4</sub>", th.SIZE_NOTE, INK).move_to(box))
    else:
        mk, col, r = ION[kind]
        if dot:
            g = VGroup(Circle(radius=0.2, stroke_color="#FFFFFF", stroke_width=2, fill_color=col, fill_opacity=0.95))
        else:
            c = Circle(radius=r * scale, stroke_color="#FFFFFF", stroke_width=3, fill_color=col, fill_opacity=0.95)
            g = VGroup(c, M(mk, th.SIZE_NOTE, INK).move_to(c))
    g.kind = kind
    return g


class Beaker(VGroup):
    """上が開いたビーカー。液面の高さは level（0〜1）。"""

    def __init__(self, w=3.2, h=3.0, level=0.55, color=WATER, opacity=0.28, **kw):
        super().__init__(**kw)
        self.w, self.h, self.level = w, h, level
        out = VMobject(stroke_color=WALL, stroke_width=5, fill_opacity=0)
        out.set_points_as_corners([[-w / 2, h / 2, 0], [-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2, 0]])
        self.outline = out
        self.liquid = Rectangle(width=w - 0.1, height=max(level * (h - 0.1), 0.02), stroke_width=0,
                                fill_color=color, fill_opacity=opacity)
        self.liquid.move_to([0, -h / 2 + 0.05 + self.liquid.height / 2, 0])
        self.add(self.liquid, self.outline)

    def interior(self, pad=0.12):
        """(x0, x1, y0, y1) ビーカー内側の領域（現在位置）。"""
        c = self.outline.get_center()
        return (c[0] - self.w / 2 + pad, c[0] + self.w / 2 - pad, c[1] - self.h / 2 + 0.1, c[1] + self.h / 2)

    def set_liquid(self, level=None, color=None, opacity=None):
        """液面と色を（アニメーションなしで）変える。"""
        if level is not None:
            self.level = level
            hh = max(level * (self.h - 0.1), 0.02)
            bottom = self.liquid.get_bottom()[1]
            self.liquid.stretch_to_fit_height(hh)
            self.liquid.move_to([self.liquid.get_center()[0], bottom + hh / 2, 0])
        if color is not None:
            self.liquid.set_fill(color, opacity=opacity if opacity is not None else self.liquid.get_fill_opacity())
        return self

    def liquid_anim(self, level=None, color=None, opacity=None):
        """液面・色のアニメーション（UpdateFromAlphaFunc）。"""
        old_level, old_col, old_op = self.level, ManimColor(self.liquid.get_fill_color()), self.liquid.get_fill_opacity()
        new_level = old_level if level is None else level
        new_col = old_col if color is None else ManimColor(color)
        new_op = old_op if opacity is None else opacity
        bottom_y, cx, bh = self.liquid.get_bottom()[1], self.liquid.get_center()[0], self.h - 0.1

        def f(m, a):
            hh = max((old_level + (new_level - old_level) * a) * bh, 0.02)
            m.stretch_to_fit_height(hh)
            m.move_to([cx, bottom_y + hh / 2, 0])
            m.set_fill(interpolate_color(old_col, new_col, a), opacity=old_op + (new_op - old_op) * a)

        self.level = new_level
        return UpdateFromAlphaFunc(self.liquid, f, rate_func=smooth)


def slot_positions(box, n, cell=0.86):
    """ビーカー内側 box=(x0,x1,y0,y1) の下から詰めた n 個ぶんの座標。1行の個数は幅から決める。"""
    x0, x1, y0, y1 = box
    cols = max(1, int((x1 - x0) / cell + 1e-6))
    cell_w = (x1 - x0) / cols
    out = []
    for i in range(n):
        r, c = divmod(i, cols)
        out.append(np.array([x0 + cell_w * (c + 0.5), y0 + cell * (r + 0.5), 0.0]))
    return out


class IonBeaker:
    """ビーカーとその中のイオン。反応（H⁺＋OH⁻→H₂O）を model の個数どおりに動かす。"""

    def __init__(self, beaker: Beaker, cell=0.86, scale=1.0, dot=False):
        self.beaker, self.cell, self.scale, self.dot = beaker, cell, scale, dot
        self.items: list = []

    def counts(self):
        d = {}
        for m in self.items:
            d[m.kind] = d.get(m.kind, 0) + 1
        return d

    def targets(self):
        its = sorted(self.items, key=lambda m: ION_ORDER.index(m.kind) if m.kind in ION_ORDER else 99)
        return list(zip(its, slot_positions(self.beaker.interior(), len(its), self.cell)))

    def fill(self, counts: dict):
        """個数どおりに（アニメーションなしで）置く。VGroup を返す。"""
        for k, n in counts.items():
            for _ in range(int(n)):
                self.items.append(ion(k, self.scale, self.dot))
        for m, p in self.targets():
            m.move_to(p)
        return VGroup(*self.items)

    def relayout_anim(self, run_time=0.7):
        return AnimationGroup(*[m.animate.move_to(p) for m, p in self.targets()], run_time=run_time)

    def add_from(self, kinds, from_pt):
        """kinds（例 ["Na+","OH-"]）を上 from_pt に作り、(新しいイオンのリスト, 登場アニメ) を返す。落とす動きは relayout_anim。"""
        new = []
        for k in kinds:
            m = ion(k, self.scale, self.dot).move_to(from_pt)
            new.append(m)
        for i, m in enumerate(new):
            m.shift(RIGHT * (i - (len(new) - 1) / 2) * 0.9)
        self.items += new
        return new, AnimationGroup(*[FadeIn(m, shift=DOWN * 0.2) for m in new], run_time=0.5)

    def react(self, kind_a="H+", kind_b="OH-", product="H2O"):
        """kind_a と kind_b を1個ずつ近づけて product に変える。(近づくアニメ, 結合アニメ) を返す。"""
        a = next(m for m in reversed(self.items) if m.kind == kind_a)
        b = next(m for m in reversed(self.items) if m.kind == kind_b)
        mid = (a.get_center() + b.get_center()) / 2
        w = ion(product, self.scale, self.dot).move_to(mid)
        self.items.remove(a)
        self.items.remove(b)
        self.items.append(w)
        approach = AnimationGroup(a.animate.move_to(mid + LEFT * 0.4), b.animate.move_to(mid + RIGHT * 0.4), run_time=0.8)
        merge = AnimationGroup(FadeOut(a), FadeOut(b), FadeIn(w, scale=1.3), run_time=0.6)
        return approach, merge


# ----------------------------------------------------------------- 実験器具
def pipette(length=2.4, bulb_color="#3B4256"):
    """こまごめピペット（先が下）。原点＝全体の中心。"""
    bulb = Ellipse(width=0.55, height=0.8, stroke_width=3, stroke_color="#8A94AB", fill_color=bulb_color,
                   fill_opacity=1).move_to([0, length / 2 - 0.4, 0])
    collar = Rectangle(width=0.5, height=0.14, stroke_width=0, fill_color="#8A94AB", fill_opacity=1)
    collar.move_to([0, length / 2 - 0.85, 0])
    tube = Polygon([-0.14, length / 2 - 0.92, 0], [0.14, length / 2 - 0.92, 0], [0.04, -length / 2, 0],
                   [-0.04, -length / 2, 0], stroke_color=WALL, stroke_width=3, fill_color="#DCE6F5", fill_opacity=0.35)
    return VGroup(tube, collar, bulb)


def hand_grip(center, size=1.0):
    """ゴム球をにぎる手（指4本を重ね、親指を上に）。ゴム球の上に重ねる（図式化）。"""
    skin, edge = "#E9B98C", "#B98A5E"
    cx, cy = center[0], center[1]

    def rr(w, h, x, y):
        return RoundedRectangle(corner_radius=0.09 * size, width=w * size, height=h * size, stroke_color=edge,
                                stroke_width=2, fill_color=skin, fill_opacity=1).move_to([cx + x * size, cy + y * size, 0])
    g = VGroup(rr(0.5, 1.0, 0.32, -0.1), *[rr(0.62, 0.2, -0.08, -0.18 - 0.2 * i) for i in range(4)], rr(0.5, 0.22, 0.1, 0.45))
    return g


def droplet(color, r=0.09):
    from manim import Circle as C
    return C(radius=r, stroke_width=0, fill_color=color, fill_opacity=1)


def cube_crystal(s=1.0, color="#EDEFF5"):
    """立方体（塩化ナトリウム）。"""
    a, d = 0.8 * s, 0.35 * s
    g = VGroup(Polygon([0, 0, 0], [a, 0, 0], [a, a, 0], [0, a, 0]),
               Polygon([0, a, 0], [a, a, 0], [a + d, a + d, 0], [d, a + d, 0]),
               Polygon([a, 0, 0], [a + d, d, 0], [a + d, a + d, 0], [a, a, 0]))
    for p, f in zip(g, [1.0, 0.8, 0.6]):
        p.set_stroke("#9AA6BF", 3).set_fill(color, f)
    return g.center()


def octa_crystal(s=1.0, color="#EDEFF5"):
    """正八面体。"""
    h, w, c = 0.8 * s, 0.6 * s, [0.18 * s, -0.12 * s, 0]
    body = Polygon([0, h, 0], [w, 0, 0], [0, -h, 0], [-w, 0, 0]).set_stroke("#9AA6BF", 3).set_fill(color, 0.85)
    ls = [Line([-w, 0, 0], c), Line(c, [w, 0, 0]), Line([0, h, 0], c), Line(c, [0, -h, 0])]
    for l in ls:
        l.set_stroke("#9AA6BF", 2)
    return VGroup(body, *ls).center()


def needle_crystal(s=1.0, color="#EDEFF5"):
    """針状・柱状の結晶。"""
    bars = VGroup()
    for dx, ang in [(-0.2, 0.5), (0.1, 0.35), (0.35, 0.6)]:
        b = Polygon([-0.07, -0.55, 0], [0.07, -0.55, 0], [0.07, 0.55, 0], [-0.07, 0.55, 0])
        b.scale(s).set_stroke("#9AA6BF", 2).set_fill(color, 0.9).rotate(ang).shift([dx * s, 0, 0])
        bars.add(b)
    return bars.center()


def plate_crystal(s=1.0, color="#EDEFF5"):
    """六角板状の結晶。"""
    return Polygon(*[[0.7 * s * np.cos(a), 0.55 * s * np.sin(a), 0] for a in np.linspace(0, 2 * PI, 7)[:-1]]
                   ).set_stroke("#9AA6BF", 3).set_fill(color, 0.85)


# ----------------------------------------------------------------- 表・グラフ
def cell(text, px=th.SIZE_NOTE, color=th.TEXT):
    """'<' を含めば M()、なければ T()。"""
    return M(text, px, color) if "<" in text else T(text, px, color)


def grid_table(data, col_w, row_h, px=th.SIZE_NOTE, header_color=th.HINT, color=th.TEXT, line_color=th.LINE,
               first_col_color=None):
    """data: 行のリスト（先頭行は見出し）。原点中心。g.cells[i][j] で各セル。"""
    nr, nc = len(data), len(data[0])
    wcols = list(col_w) if isinstance(col_w, (list, tuple)) else [col_w] * nc
    W, H = sum(wcols), row_h * nr
    g = VGroup()
    cells = [[None] * nc for _ in range(nr)]
    xs, acc = [], -W / 2
    for w in wcols:
        xs.append(acc + w / 2)
        acc += w
    for i in range(nr):
        for j in range(nc):
            col = header_color if i == 0 else ((first_col_color or color) if j == 0 else color)
            t = cell(str(data[i][j]), px, col).move_to([xs[j], H / 2 - row_h * (i + 0.5), 0])
            cells[i][j] = t
            g.add(t)
    lines = VGroup()
    for i in range(nr + 1):
        lines.add(Line([-W / 2, H / 2 - row_h * i, 0], [W / 2, H / 2 - row_h * i, 0], stroke_color=line_color, stroke_width=2))
    acc = -W / 2
    for k in range(nc + 1):
        lines.add(Line([acc, H / 2, 0], [acc, -H / 2, 0], stroke_color=line_color, stroke_width=2))
        if k < nc:
            acc += wcols[k]
    g.add(lines)
    g.cells, g.lines = cells, lines
    return g


class Plot(VGroup):
    """手作りのグラフ軸。x_range=(0,xmax,step), y_range=(0,ymax,step)。pt(x,y) で画面座標。文字は34px。"""

    def __init__(self, origin, w, h, x_range, y_range, xlabel="", ylabel="", xticks=None, yticks=None,
                 grid=False, ytick_fmt=lambda v: f"{v:g}", xtick_fmt=lambda v: f"{v:g}", label_px=th.SIZE_NOTE, **kw):
        super().__init__(**kw)
        self.o = np.array([origin[0], origin[1], 0.0])
        self.w, self.h = w, h
        self.xmax, self.ymax = x_range[1], y_range[1]
        self.add(Line(self.o, self.o + RIGHT * w, stroke_color=th.TEXT, stroke_width=3),
                 Line(self.o, self.o + UP * h, stroke_color=th.TEXT, stroke_width=3))
        xt = xticks if xticks is not None else list(np.arange(x_range[0], x_range[1] + 1e-9, x_range[2]))
        yt = yticks if yticks is not None else list(np.arange(y_range[0], y_range[1] + 1e-9, y_range[2]))
        for v in xt:
            p = self.pt(v, 0)
            if grid:
                self.add(Line(p, self.pt(v, self.ymax), stroke_color=th.LINE, stroke_width=1, stroke_opacity=0.45))
            self.add(Line(p, p + DOWN * 0.08, stroke_color=th.TEXT, stroke_width=2))
            self.add(T(xtick_fmt(v), label_px, th.MUTED).next_to(p, DOWN, buff=0.1))
        for v in yt:
            p = self.pt(0, v)
            if grid:
                self.add(Line(p, self.pt(self.xmax, v), stroke_color=th.LINE, stroke_width=1, stroke_opacity=0.45))
            self.add(Line(p, p + LEFT * 0.08, stroke_color=th.TEXT, stroke_width=2))
            self.add(T(ytick_fmt(v), label_px, th.MUTED).next_to(p, LEFT, buff=0.1))
        if xlabel:
            self.add(cell(xlabel, label_px, th.TEXT).next_to(self.o + RIGHT * w / 2, DOWN, buff=0.55))
        if ylabel:
            yl = cell(ylabel, label_px, th.TEXT)
            yl.move_to(self.o + UP * (h + 0.3)).align_to(self.o + LEFT * 0.0, LEFT)
            self.add(yl)

    def pt(self, x, y):
        return self.o + np.array([self.w * float(x) / self.xmax, self.h * float(y) / self.ymax, 0.0])

    def polyline(self, pts, color=th.HINT, width=5, dashed=False):
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        m.set_points_as_corners([self.pt(x, y) for x, y in pts])
        return DashedVMobject(m, num_dashes=24) if dashed else m

    def dot(self, x, y, color=th.WARN, r=0.09):
        return Dot(self.pt(x, y), radius=r, color=color)


# ----------------------------------------------------------------- 小さな図（色の変化・泡・マグネシウム）
def color_change(col_a, col_b, label_a="", label_b="", w=1.7, h=0.8, color_a_text=th.TEXT, color_b_text=th.TEXT):
    """［色A］→［色B］。下にラベル。原点中心。"""
    from manim import Arrow
    a = RoundedRectangle(corner_radius=0.1, width=w, height=h, stroke_color="#DDE3F0", stroke_width=2, fill_color=col_a, fill_opacity=0.95)
    b = RoundedRectangle(corner_radius=0.1, width=w, height=h, stroke_color="#DDE3F0", stroke_width=2, fill_color=col_b, fill_opacity=0.95)
    a.shift(LEFT * (w / 2 + 0.55))
    b.shift(RIGHT * (w / 2 + 0.55))
    ar = Arrow(a.get_right() + RIGHT * 0.08, b.get_left() + LEFT * 0.08, buff=0, stroke_width=6, color=th.TEXT,
               max_tip_length_to_length_ratio=0.5)
    g = VGroup(a, b, ar)
    if label_a:
        g.add(T(label_a, th.SIZE_NOTE, color_a_text).next_to(a, DOWN, buff=0.2))
    if label_b:
        g.add(T(label_b, th.SIZE_NOTE, color_b_text).next_to(b, DOWN, buff=0.2))
    return g


def mg_beaker(center, color="#F2D64B", opacity=0.4, w=2.9, h=2.6):
    """マグネシウムリボンを入れたビーカー（ビーカー, リボン）。"""
    b = Beaker(w, h, 0.62, color=color, opacity=opacity).move_to([center[0], center[1], 0])
    mg = Rectangle(width=0.22, height=1.4, stroke_color="#C9D3E6", stroke_width=2, fill_color="#B9C0CC",
                   fill_opacity=1).move_to([center[0], center[1] - 0.4, 0]).rotate(0.12)
    return VGroup(b, mg), b, mg


def bubbles_at(x, y, n=5):
    """水素の泡（輪）。bubble_anim で上へ昇る。"""
    pts = [(-0.2, 0), (0.15, 0.2), (0.0, 0.5), (0.25, 0.7), (-0.15, 0.9), (0.1, 1.1)][:n]
    return VGroup(*[Circle(radius=0.09, stroke_color="#EAF4FF", stroke_width=3, fill_opacity=0).move_to([x + dx, y + dy, 0]) for dx, dy in pts])


def bubble_anim(bubbles, rise=1.5, run_time=3.0):
    return AnimationGroup(*[bb.animate.shift(UP * rise).set_opacity(0.0) for bb in bubbles], lag_ratio=0.2, run_time=run_time)


def atom(label, color, r=0.34):
    """電離する前の原子（丸＋元素記号）。"""
    c = Circle(radius=r, stroke_color="#FFFFFF", stroke_width=3, fill_color=color, fill_opacity=0.95)
    return VGroup(c, M(label, th.SIZE_NOTE, INK).move_to(c))


def eq_row(lhs, products, scale=0.85, buff=0.22):
    """電離式の1行：lhs（マークアップ）→ 係数 ＋ イオンの丸 ＋ …。products=[(係数, kind), ...]。中心は原点。"""
    parts = [M(lhs, th.SIZE_BODY, th.TEXT), T("→", th.SIZE_BODY, th.TEXT)]
    ions = []
    for i, (n, k) in enumerate(products):
        if i > 0:
            parts.append(T("＋", th.SIZE_BODY, th.TEXT))
        if n > 1:
            parts.append(T(str(n), th.SIZE_BODY, th.WARN, weight="BOLD"))
        m = ion(k, scale)
        parts.append(m)
        ions.append(m)
    g = VGroup(*parts).arrange(RIGHT, buff=buff)
    g.ions = ions
    return g

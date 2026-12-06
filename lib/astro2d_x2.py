"""天体・問題解説（2D）用の図の部品。数値は必ず model/astro.py・model/astro_prob_x2.py から引く。

- phase_disc      … 月・金星の「地球から見た形」。輝く割合 frac と輝く側(R/L) から作る（欠け際は楕円弧）。
- MoonOrbitView   … 北極側から見た 太陽・地球・月の位置関係（8か所の月と記号、月の公転の向き）。
- VenusOrbitView  … 北極側から見た 太陽・金星・地球の公転軌道。
- eclipse_*       … 日食・月食の模式図（本影・半影。縮尺は実際と違う）。
- sun_disc        … 太陽の像と黒点（球面上の点を正射影。周辺ではつぶれる）。
- solar_row       … 太陽系の惑星を横一列に（距離は平方根で縮めて表示）。
- QuizMixin       … 問題提示 → 考える間 → 解説 の流れ（左カラム）。
座標は Manim 単位。向きは docs/CONVENTIONS.md（北極側から見て反時計回り＝西→東）。
"""
from __future__ import annotations
import math
import numpy as np
from manim import (Indicate, DoubleArrow, ParametricFunction, Annulus, VMobject, VGroup, Circle, Polygon, Line, Arrow, Arc, Rectangle, RoundedRectangle, Dot, Ellipse, FadeIn,
                   FadeOut, ORIGIN, UP, DOWN, LEFT, RIGHT, PI, always_redraw, DashedVMobject, ArcBetweenPoints)
from . import theme as th
from .text import T, M, Tex
from .problem import Column
from model import astro as A
from model import astro_prob_x2 as P

NIGHT = "#2B3550"          # 月・金星・地球の影の側
OUTLINE = "#8FA0BF"
EARTH_NIGHT = "#1B3A66"
ORBIT = "#6B7A99"
d2r = math.radians


def v3(x, y):
    return np.array([x, y, 0.0])


def polar(c, r, deg):
    return v3(c[0] + r * math.cos(d2r(deg)), c[1] + r * math.sin(d2r(deg)))


# ---------------------------------------------------------------- 日本語の折り返し
def wrap_ja(text: str, n: int = 19) -> list[str]:
    """1行 n 字以内で折る（句読点・助詞のあとを優先）。"""
    out, s = [], text
    while len(s) > n:
        cut = None
        for i in range(n, max(n // 2, 1), -1):
            if s[i - 1] in "、。，）)」":
                cut = i
                break
        if cut is None:
            for i in range(n, max(n // 2, 1), -1):
                if s[i] not in "、。，）)」ぁぃぅぇぉっゃゅょー" and s[i - 1] in "をがはにでとのもへ、":
                    cut = i
                    break
        cut = cut or n
        out.append(s[:cut])
        s = s[cut:]
    if s:
        out.append(s)
    return out


# ---------------------------------------------------------------- 月・金星の形
def phase_disc(frac: float, side: str | None, r: float = 0.5, center=ORIGIN, lit: str = th.MOON,
               dark: str = NIGHT, outline: bool = True, rot: float = 0.0, n: int = 72) -> VGroup:
    """輝く割合 frac・輝く側 side('R'/'L') の円盤。frac=(1−cosE)/2 → 欠け際は 横半径 |1−2frac|·r の楕円弧。
    side='R' は +x 側が光る。rot[°] で全体を回す（太陽の方向に光る側を向ける）。"""
    g = VGroup()
    disc = Circle(radius=r, stroke_width=3 if outline else 0, stroke_color=OUTLINE, fill_color=dark, fill_opacity=1)
    g.add(disc)
    if frac >= 0.9995:
        g.add(Circle(radius=r, stroke_width=0, fill_color=lit, fill_opacity=1))
    elif frac > 0.003 and side:
        k = 1.0 - 2.0 * frac
        t = np.linspace(0, np.pi, n)
        limb = [(r * math.sin(a), r * math.cos(a)) for a in t]
        term = [(k * r * math.sin(a), r * math.cos(a)) for a in t[::-1]]
        pts = limb + term
        if side == "L":
            pts = [(-x, y) for x, y in pts]
        g.add(Polygon(*[v3(x, y) for x, y in pts], stroke_width=0, fill_color=lit, fill_opacity=1))
    if rot:
        g.rotate(d2r(rot), about_point=ORIGIN)
    g.move_to(np.array(center, float))
    return g


def moon_disc(E: float, r: float = 0.5, center=ORIGIN, **kw) -> VGroup:
    """地球（北半球）から見た月。E は月の離角。"""
    g = P.moon_glyph(E)
    return phase_disc(g["frac"], g["side"], r, center, **kw)


def venus_disc(info: dict, r: float = 0.5, center=ORIGIN, rot: float = 0.0, **kw) -> VGroup:
    return phase_disc(info["frac"], info["side"], r, center, lit=th.VENUS, rot=rot, **kw)


def glyph_disc(kind: str, side: str | None, r=0.5, center=ORIGIN, lit=th.MOON, **kw) -> VGroup:
    """選択肢の記号の形（kind: new/crescent/half/gibbous/full）。代表の輝く割合で描く。"""
    frac = {"new": 0.0, "crescent": 0.17, "half": 0.5, "gibbous": 0.83, "full": 1.0}[kind]
    return phase_disc(frac, side, r, center, lit=lit, **kw)


def choice_row(items: list, y: float, x_center: float, r: float = 0.42, gap: float = 1.25, label_px: int = 34,
               lit: str = th.MOON) -> VGroup:
    """選択肢（記号＋形）を横に並べる。items=[(記号, kind, side)] または [(記号, kind, side, rot)]"""
    g = VGroup()
    n = len(items)
    for i, it in enumerate(items):
        sym, kind, side = it[0], it[1], it[2]
        rot = it[3] if len(it) > 3 else 0.0
        x = x_center + (i - (n - 1) / 2) * gap
        d = glyph_disc(kind, side, r, v3(x, y), lit=lit, rot=rot)
        d.qa_allow = False
        lab = T(sym, label_px, th.WARN, weight="BOLD").move_to(v3(x, y - r - 0.28))
        g.add(VGroup(d, lab))
    return g


# ---------------------------------------------------------------- 太陽の記号・矢印
def sun_symbol(center, r=0.34) -> VGroup:
    g = VGroup(Circle(radius=r, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to(center))
    for k in range(8):
        a = k * 45
        g.add(Line(polar(center, r + 0.1, a), polar(center, r + 0.24, a), stroke_color=th.SUN, stroke_width=4))
    return g


def sunlight_arrows(frm, to_dir_deg, n=3, spacing=0.34, length=0.7) -> VGroup:
    """太陽の光の矢印（to_dir_deg の向き）。frm は矢印群の中心（矢印の根元側）。"""
    g = VGroup()
    d = np.array([math.cos(d2r(to_dir_deg)), math.sin(d2r(to_dir_deg)), 0])
    p = np.array([-d[1], d[0], 0])
    for i in range(n):
        s = (i - (n - 1) / 2) * spacing
        a = np.array(frm, float) + p * s
        g.add(Arrow(a, a + d * length, buff=0, color=th.SUN, stroke_width=5, max_tip_length_to_length_ratio=0.35))
    return g


def earth_top(center, sun_angle: float, r=0.38, north_dot=True) -> VGroup:
    """北極側から見た地球。太陽側の半分が昼（青）、反対が夜（濃い青）。中心の点が北極。"""
    g = phase_disc(0.5, "R", r, center, lit=th.EARTH, dark=EARTH_NIGHT, rot=sun_angle)
    if north_dot:
        g.add(Dot(center, radius=0.05, color=th.TEXT))
    return g


class MoonOrbitView:
    """北極側から見た 太陽・地球・月。太陽方向 sun_angle[°]（右=0, 左=180）。月は反時計回りに公転（離角 E が増える向き）。"""

    def __init__(self, center=(2.9, 0.35), R=1.5, sun_angle=0.0, letters: dict | None = None, moon_r=0.19,
                 sun=True, label_letters=True, earth_label=True, label_off=0.46):
        self.c = np.array([center[0], center[1], 0.0])
        self.R, self.sun_angle, self.moon_r = R, sun_angle, moon_r
        self.letters = letters or {}
        self.orbit = Circle(radius=R, stroke_color=ORBIT, stroke_width=3).move_to(self.c)
        self.earth = earth_top(self.c, sun_angle)
        self.group = VGroup(self.orbit, self.earth)
        if earth_label:
            self.earth_lab = T("地球", th.SIZE_NOTE, th.EARTH).move_to(self.c + v3(0, -0.78))
            self.group.add(self.earth_lab)
        self.sun = None
        if sun:
            sp = polar(self.c, R + 1.6, sun_angle)
            self.sun = VGroup(sun_symbol(sp), sunlight_arrows(polar(self.c, R + 1.2, sun_angle), sun_angle + 180, n=3, spacing=0.3, length=0.5))
            self.sun_lab = T("太陽", th.SIZE_NOTE, th.SUN).move_to(sp + v3(0, -0.7))
            self.group.add(self.sun, self.sun_lab)
        self.moons, self.labels = {}, {}
        for L, E in self.letters.items():
            m = self.moon_marker(E)
            self.moons[L] = m
            self.group.add(m)
            if label_letters:
                lab = T(L, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(self.pos(E, R + label_off))
                self.labels[L] = lab
                self.group.add(lab)

    def pos(self, E: float, r: float | None = None):
        return polar(self.c, self.R if r is None else r, P.moon_screen_angle(E, self.sun_angle))

    def moon_marker(self, E: float, r: float | None = None) -> VGroup:
        """月（太陽側の半分が光る）。"""
        return phase_disc(0.5, "R", r or self.moon_r, self.pos(E), rot=self.sun_angle)

    def direction_arrow(self, E0=60, E1=100, color=th.HINT):
        a = ArcBetweenPoints(self.pos(E0, self.R - 0.38), self.pos(E1, self.R - 0.38), angle=-0.45 * (E1 - E0) / 45,
                             color=color, stroke_width=5).add_tip(tip_length=0.2)
        return a


class VenusOrbitView:
    """北極側から見た 太陽・金星・地球の公転軌道（反時計回り）。scale = 地球軌道の半径（Manim単位）。"""

    def __init__(self, center=(3.2, 0.3), scale=1.85, a=A.VENUS_A, letters_venus: dict | None = None, planet_r=0.12,
                 inner_label=True, sun_r=0.22):
        self.c = np.array([center[0], center[1], 0.0])
        self.scale, self.a = scale, a
        self.eorb = Circle(radius=scale, stroke_color=th.EARTH, stroke_width=3, stroke_opacity=0.8).move_to(self.c)
        self.vorb = Circle(radius=scale * a, stroke_color=th.VENUS, stroke_width=3, stroke_opacity=0.9).move_to(self.c)
        self.sun = VGroup(Circle(radius=sun_r, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to(self.c))
        for k in range(8):
            self.sun.add(Line(polar(self.c, sun_r + 0.05, k * 45), polar(self.c, sun_r + 0.14, k * 45), stroke_color=th.SUN, stroke_width=3))
        self.group = VGroup(self.eorb, self.vorb, self.sun)
        self.pr = planet_r
        self.letters = letters_venus or {}
        self.vmarks, self.vlabels = {}, {}
        for L, phi in self.letters.items():
            m = Circle(radius=planet_r, stroke_color=th.VENUS, stroke_width=3, fill_color=th.BG, fill_opacity=1).move_to(self.vpos(phi))
            lab = T(L, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(polar(self.c, scale * a + 0.3, phi))
            self.vmarks[L], self.vlabels[L] = m, lab
            self.group.add(m, lab)

    def epos(self, phi):
        return polar(self.c, self.scale, phi)

    def vpos(self, phi):
        return polar(self.c, self.scale * self.a, phi)

    def earth_mark(self, phi):
        return Circle(radius=self.pr * 1.15, stroke_width=0, fill_color=th.EARTH, fill_opacity=1).move_to(self.epos(phi))

    def venus_mark(self, phi):
        return Circle(radius=self.pr, stroke_width=0, fill_color=th.VENUS, fill_opacity=1).move_to(self.vpos(phi))


# ---------------------------------------------------------------- 日食・月食の模式図（縮尺は実際と違う）
def umbra_penumbra(geom: A.EclipseGeom, origin_x: float, y: float, scale: float, extend: float = 1.25):
    """geom は x 軸上に 太陽(x=0)・遮る天体(x=D)。影を x=D から D·extend ぶん先まで描く。
    本影＝濃い灰、半影＝薄い灰（ポリゴン）。戻り値 (penumbra, umbra, x_end)。"""
    D = geom.D
    L = geom.d * extend
    xs = [0.0, L]
    def X(x): return origin_x + (D + x) * scale
    pen = Polygon(v3(X(0), y + geom.Rm * scale), v3(X(L), y + geom.penumbra_radius_at(L) * scale),
                  v3(X(L), y - geom.penumbra_radius_at(L) * scale), v3(X(0), y - geom.Rm * scale),
                  stroke_width=0, fill_color="#5B6785", fill_opacity=0.45)
    tip = min(L, geom.umbra_len)
    um = Polygon(v3(X(0), y + geom.Rm * scale), v3(X(tip), y + geom.umbra_radius_at(tip) * scale),
                 v3(X(tip), y - geom.umbra_radius_at(tip) * scale), v3(X(0), y - geom.Rm * scale),
                 stroke_width=0, fill_color="#20283A", fill_opacity=0.95)
    return pen, um, X(L)


SOLAR_TOTAL = A.EclipseGeom(Rs=1.0, Rm=0.25, Re=0.6, D=7.0, d=2.0)      # 皆既日食の模式図（太陽–月–地球）
LUNAR_GEOM = A.EclipseGeom(Rs=1.0, Rm=0.5, Re=0.15, D=7.0, d=2.0)        # 月食の模式図（太陽–地球(遮る)–月。Re は月の半径）


def solar_geom_check():
    """皆既日食の模式図: 本影の先端が地球表面より地球半径の10%以上奥に届く／見かけの大きさは 月＞太陽。"""
    g = SOLAR_TOTAL
    assert g.umbra_tip_margin >= 0.1 * g.Re and g.apparent_moon > g.apparent_sun and g.kind() == "皆既"
    assert g.Rs > g.Re > g.Rm and g.D > g.d
    return g


def lunar_geom_check():
    """月食の模式図: 月は地球の本影の中に完全に入る（皆既）。 本影の半径(月の位置) ≥ 月の半径。"""
    g = LUNAR_GEOM
    assert g.umbra_radius_at(g.d) >= g.Re and g.umbra_len > g.d
    assert g.Rs > g.Rm > g.Re and g.D > g.d
    return g


def eclipse_fig(kind: str, x_sun: float = -5.8, y: float = 0.1, scale: float = 0.85, names: bool = True, extend: float = 2.2):
    """日食('solar')・月食('lunar')の模式図（横一列）。戻り値 dict(group, sun, mid, far, shadow)。
    mid=真ん中の天体（日食=月、月食=地球）、far=いちばん右（日食=地球、月食=月）。縮尺は実際と違う。"""
    g = solar_geom_check() if kind == "solar" else lunar_geom_check()
    pen, um, x_end = umbra_penumbra(g, x_sun, y, scale, extend)
    X = lambda x: x_sun + x * scale
    sun = Circle(radius=g.Rs * scale, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to(v3(X(0), y))
    mid_col, far_col = (th.MOON, th.EARTH) if kind == "solar" else (th.EARTH, th.MOON)
    mid = Circle(radius=g.Rm * scale, stroke_width=0, fill_color=mid_col, fill_opacity=1).move_to(v3(X(g.D), y))
    far = Circle(radius=g.Re * scale, stroke_width=0, fill_color=far_col, fill_opacity=1).move_to(v3(X(g.D + g.d), y))
    shadow = VGroup(pen, um)
    shadow.set_z_index(0)
    for m in (sun, mid, far):
        m.set_z_index(1)
    grp = VGroup(shadow, sun, mid, far)
    if names:
        nm = ("太陽", "月", "地球") if kind == "solar" else ("太陽", "地球", "月")
        grp.add(T(nm[0], th.SIZE_NOTE, th.SUN).move_to(v3(X(0), y - g.Rs * scale - 0.35)),
                T(nm[1], th.SIZE_NOTE, th.TEXT).move_to(v3(X(g.D), y + 0.62)),
                T(nm[2], th.SIZE_NOTE, th.TEXT).move_to(v3(X(g.D + g.d), y - 0.7)))
        for m in grp[-3:]:
            m.set_z_index(2)
    return dict(group=grp, sun=sun, mid=mid, far=far, shadow=shadow, geom=g, X=X, y=y, scale=scale)


# ---------------------------------------------------------------- 太陽の像
def sun_disc(center, R=1.35, spots: list | None = None, lon_shift: float = 0.0, fill=th.SUN, board: bool = False,
             spot_size: float = 0.13, west_left: bool = True):
    """太陽の像。spots=[(緯度, 経度)] を lon_shift だけ西へ回した位置に描く（正射影。周辺ほど横につぶれる）。
    経度が ±90° を越えた点は裏側で描かない。west_left=True は 資料の図4（北が上・西が左・東が右）と同じ向き。"""
    g = VGroup()
    sgn = -1.0 if west_left else 1.0
    if board:
        g.add(Rectangle(width=2 * R + 0.5, height=2 * R + 0.5, stroke_color=th.LINE, stroke_width=3,
                        fill_color="#2C3550", fill_opacity=1).move_to(v3(center[0], center[1])))
    g.add(Circle(radius=R, stroke_color=th.TEXT, stroke_width=3, fill_color=fill, fill_opacity=1).move_to(v3(center[0], center[1])))
    for lat, lon in (spots or []):
        L = lon + lon_shift
        if abs(L) >= 88:
            continue
        x, y, z = P.sunspot_xy(lat, L)
        p = v3(center[0] + sgn * R * x, center[1] + R * y)
        e = Ellipse(width=spot_size * max(z, 0.15), height=spot_size, stroke_width=0, fill_color="#2A1A10", fill_opacity=1)
        e.rotate(math.atan2(y, sgn * x))
        e.move_to(p)
        g.add(e)
    return g


def prominence_arc(center, R, ang_deg: float, w: float = 0.55, h: float = 0.7, color="#FF6B4A") -> VMobject:
    """縁（角度 ang_deg）から噴き出す炎のような形（プロミネンス）。太い弧で描く。"""
    c = v3(center[0], center[1])
    base = polar(c, R, ang_deg)
    out = np.array([math.cos(d2r(ang_deg)), math.sin(d2r(ang_deg)), 0.0])
    tan = np.array([-out[1], out[0], 0.0])
    f = lambda t: base + tan * (w * math.cos(t)) + out * (h * math.sin(t) - 0.04)
    return ParametricFunction(f, t_range=[0, math.pi], stroke_color=color, stroke_width=14, fill_opacity=0).set_z_index(1)


def corona_ring(center, R, width: float = 0.45, color="#FFE9B0", opacity: float = 0.22) -> Annulus:
    """コロナ（太陽をとりまく淡い層）。べた塗りの輪。"""
    return Annulus(inner_radius=R, outer_radius=R + width, stroke_width=0, fill_color=color, fill_opacity=opacity).move_to(v3(center[0], center[1])).set_z_index(-1)


# ---------------------------------------------------------------- 太陽系
def solar_row(x0: float, x1: float, y: float, names=None, label_px=34, planet_scale=0.07,
              levels=(0.62, -0.62, 1.2, -1.2), sun_r=0.3, pmax=0.3) -> VGroup:
    """惑星を横一列に（太陽からの距離は √(軌道半径[AU]) で縮める。『距離は縮めて表示』と画面に書くこと）。"""
    sel = [p for p in P.PLANETS if names is None or p[0] in names]
    smax = math.sqrt(max(p[1] for p in sel))
    sc = (x1 - x0 - 0.9) / smax
    g = VGroup()
    sun = Circle(radius=sun_r, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to(v3(x0, y))
    g.add(sun)
    for i, (nm, a, per, rad, kind) in enumerate(sel):
        x = x0 + 0.9 + math.sqrt(a) * sc
        r = max(0.07, min(pmax, planet_scale * math.sqrt(rad) * 1.6))
        col = th.EARTH if nm == "地球" else (th.VENUS if nm == "金星" else ("#C9A27A" if kind == "地球型" else "#8FB3D9"))
        d = Circle(radius=r, stroke_width=0, fill_color=col, fill_opacity=1).move_to(v3(x, y))
        lv = levels[i % len(levels)]
        txt = T(nm, label_px, th.TEXT).move_to(v3(x, y + lv))
        if abs(lv) > 0.7:
            ld = Line(v3(x, y + math.copysign(r + 0.03, lv)), v3(x, y + lv - math.copysign(0.22, lv)), stroke_color=th.LINE, stroke_width=1.5)
            lab = VGroup(ld, txt)
        else:
            lab = VGroup(txt)
        g.add(d, lab)
    g.add(Line(v3(x0, y), v3(x1, y), stroke_color=th.LINE, stroke_width=1.5, stroke_opacity=0.6).set_z_index(-1))
    return g


# ---------------------------------------------------------------- 問題の流れ
class QuizMixin:
    """SciScene と一緒に使う。左カラム＋右の図。 class X(SciScene, QuizMixin)"""
    _chip = None

    def set_chip(self, label: str):
        lab = T(label, th.SIZE_NOTE, th.BG, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.12, width=lab.width + 0.5, height=lab.height + 0.3, stroke_width=0,
                               fill_color=th.HINT, fill_opacity=1)
        lab.move_to(box)
        grp = VGroup(box, lab).to_corner(UP + LEFT, buff=0.35)
        anims = [FadeIn(grp, shift=DOWN * 0.15)]
        if self._chip is not None:
            anims.append(FadeOut(self._chip))
        self.play(*anims, run_time=0.4)
        self._chip = grp

    def new_col(self, **kw) -> Column:
        return Column(self, **kw)

    def ask_lines(self, col: Column, text: str, n: int = 19, px: int = th.SIZE_BODY, color=th.TEXT):
        """問題文を折って左カラムに積む（アニメーションのリストを返す）。"""
        anims = []
        for ln in wrap_ja(text, n):
            anims.append(col.push(T(ln, px, color)))
        return anims

    def push_lines(self, col, text, n=19, px=th.SIZE_BODY, color=th.TEXT):
        self.play(*self.ask_lines(col, text, n, px, color), run_time=0.6)

    def ans_box(self, col: Column, text: str, px=th.SIZE_BODY, color=th.OK, markup=False):
        t = M(text, px, color) if markup else T(text, px, color, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.15, width=t.width + 0.55, height=t.height + 0.32, stroke_color=color,
                               stroke_width=4, fill_color=th.BG, fill_opacity=0.95)
        t.move_to(box)
        g = VGroup(box, t)
        self.play(col.push(g, anim=FadeIn(g, scale=0.92)), run_time=0.5)
        return g

    def q_think(self, sec=5.0, prompt="さあ、考えてみましょう。", pos=(-3.6, -1.45)):
        self.think(sec, prompt=prompt, pos=pos)

    def fade_all(self, *mobs, run_time=0.4):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)


    def qa_round(self, col: Column, say_q: str, qtext: str, think: float, say_a: str, ans: str, hi=None, extra=None,
                 pos=(-3.6, -1.5), q_read: str | None = None, a_read: str | None = None, ans_px: int = 56, hi_color=th.WARN):
        """一問一答の型: 問題を読む→考える間→解説(ハイライト)→途中式 extra（Mobjectの列）→答え枠。左カラム col を使い、最後に空にする。"""
        self.say(say_q, q_read)
        self.play(*self.ask_lines(col, qtext, 18), run_time=0.7)
        self.sync(0.1)
        self.q_think(think, pos=pos)
        self.play(col.clear(), run_time=0.3)
        self.say(say_a, a_read)
        anims = [Indicate(h, color=hi_color, scale_factor=1.12) for h in ([] if hi is None else (hi if isinstance(hi, (list, tuple)) else [hi]))]
        self.play(*anims, run_time=0.9)
        if extra:
            self.play(*[col.push(e) for e in extra], run_time=0.6)
        self.ans_box(col, ans, px=ans_px, markup=("\n" in ans))
        self.sync(0.6)
        self.play(col.clear(), run_time=0.3)


# ---------------------------------------------------------------- 空の帯（南向き）
class SkyStrip:
    """南を向いて見た空の帯。東=左・南=中央・西=右（docs/CONVENTIONS.md）。方位角 az[°]（北0→東90→南180→西270）と高度 alt[°]から位置を出す。"""

    def __init__(self, cx: float, y0: float, w: float = 6.0, h: float = 1.5, alt_max: float = 60.0, az_half: float = 100.0,
                 title: str | None = None):
        self.cx, self.y0, self.w, self.h, self.alt_max, self.az_half = cx, y0, w, h, alt_max, az_half
        sky = Rectangle(width=w, height=h, stroke_width=0, fill_color="#16213B", fill_opacity=1).move_to(v3(cx, y0 + h / 2))
        ground = Rectangle(width=w, height=0.1, stroke_width=0, fill_color="#3A4A33", fill_opacity=1).move_to(v3(cx, y0 - 0.05))
        hor = Line(v3(cx - w / 2, y0), v3(cx + w / 2, y0), stroke_color=th.LINE, stroke_width=3)
        self.group = VGroup(sky, ground, hor)
        for nm, az in (("東", 90), ("南", 180), ("西", 270)):
            lab = T(nm, th.SIZE_NOTE, th.MUTED).move_to(v3(self.x(az), y0 - 0.34))
            self.group.add(lab)
        if title:
            t = T(title, th.SIZE_NOTE, th.MUTED)
            t.move_to(v3(cx - w / 2 + 0.15 + t.width / 2, y0 + h - 0.22))
            self.group.add(t)

    def sun_mark(self, az: float, alt: float, r: float = 0.11):
        """地平線近くの太陽（光線なし）。"""
        return Circle(radius=r, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to(self.at(az, alt))

    def x(self, az: float) -> float:
        return self.cx + (az - 180.0) / self.az_half * (self.w / 2)

    def at(self, az: float, alt: float):
        return v3(self.x(az), self.y0 + max(alt, 0.0) / self.alt_max * (self.h - 0.15))


def moon_row(E_list: list, symbols: list, y: float, x0: float, x1: float, r: float = 0.3) -> tuple[VGroup, dict]:
    """月の形の選択肢（図2）を横一列に。戻り値 (グループ, {記号: 円盤VGroup})。"""
    g, d = VGroup(), {}
    n = len(symbols)
    for i, (E, s) in enumerate(zip(E_list, symbols)):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        disc = moon_disc(E, r, v3(x, y)) if E is not None else None
        lab = T(s, th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(v3(x, y - r - 0.27))
        g.add(VGroup(disc, lab))
        d[s] = disc
    return g, d


def _vocab(self, label: str, q: str, ans: str, why: str, say_q: str | None = None, read_q: str | None = None,
           say_a: str | None = None, read_a: str | None = None, think: float = 5.0, n: int = 18, fig=None,
           ans_px: int | None = None, why_n: int = 13, fig_pos=None, keep_fig: bool = False,
           why_say: str | None = None, why_read: str | None = None):
    """用語・短い答えの問題を1問: 問題文(左) → 考える間 → 答えカード(右)＋ひとこと解説。fig は右側に先に出す図（任意）。"""
    self.set_chip(label)
    col = self.new_col()
    if fig is not None:
        self.play(FadeIn(fig), run_time=0.5)
    self.say(say_q or q, read_q)
    self.play(*self.ask_lines(col, q, n), run_time=0.7)
    self.sync()
    self.q_think(think)
    px = ans_px or (64 if len(ans) <= 8 else 44)
    at = T(ans, px, th.OK, weight="BOLD")
    box = RoundedRectangle(corner_radius=0.2, width=max(at.width + 0.8, 2.4), height=at.height + 0.5, stroke_color=th.OK,
                           stroke_width=4, fill_color=th.BG, fill_opacity=0.95)
    cx = 3.6
    cy = 1.9 if fig is None else (fig_pos or 2.4)
    box.move_to([cx, cy, 0])
    at.move_to(box)
    card = VGroup(box, at)
    why_lines = VGroup(*[T(s, th.SIZE_BODY, th.TEXT) for s in wrap_ja(why, why_n)]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    why_lines.next_to(card, DOWN, buff=0.45)
    why_lines.set_x(cx)
    self.say(say_a or ("答えは、" + ans + "です。"), read_a)
    self.play(FadeIn(card, scale=0.92), run_time=0.5)
    self.sync(0.2)
    ws = why_say or why
    if len(ws) > 46:
        raise ValueError("why が長い。why_say を渡すこと: " + ws)
    self.say(ws, why_read)
    self.play(FadeIn(why_lines, shift=UP * 0.15), run_time=0.5)
    self.sync(0.4)
    out = [col.items, card, why_lines] + ([] if (fig is None or keep_fig) else [fig])
    self.play(*[FadeOut(m) for m in out], run_time=0.4)


QuizMixin.vocab = _vocab


# ---------------------------------------------------------------- 2つの円の共通部分（月食・日食の欠け際）
def disc_intersection(c1, r1, c2, r2, n: int = 160):
    """円1と円2の共通部分の多角形の頂点列（凸）。交わらなければ None。片方がもう片方に入るなら小さい円。"""
    c1, c2 = np.array(c1[:2], float), np.array(c2[:2], float)
    d = float(np.linalg.norm(c1 - c2))
    if d >= r1 + r2:
        return None
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    p1 = np.stack([c1[0] + r1 * np.cos(t), c1[1] + r1 * np.sin(t)], 1)
    p2 = np.stack([c2[0] + r2 * np.cos(t), c2[1] + r2 * np.sin(t)], 1)
    a = p1[np.linalg.norm(p1 - c2, axis=1) <= r2 + 1e-9]
    b = p2[np.linalg.norm(p2 - c1, axis=1) <= r1 + 1e-9]
    pts = np.vstack([a, b]) if len(a) + len(b) else None
    if pts is None or len(pts) < 3:
        return None
    ctr = pts.mean(0)
    ang = np.arctan2(pts[:, 1] - ctr[1], pts[:, 0] - ctr[0])
    return pts[np.argsort(ang)]


def shaded_disc(center, r, dark_poly, base=th.MOON, shade="#3B1F1F", outline=True):
    """月（明るい円）に 影の多角形 dark_poly をかぶせた図。"""
    g = VGroup(Circle(radius=r, stroke_width=3 if outline else 0, stroke_color=OUTLINE, fill_color=base, fill_opacity=1).move_to(v3(*center[:2])))
    if dark_poly is not None:
        g.add(Polygon(*[v3(x, y) for x, y in dark_poly], stroke_width=0, fill_color=shade, fill_opacity=1))
    return g


def _step(self, col, text, say=None, read=None, color=th.TEXT, wait=0.3, px=th.SIZE_BODY, markup=True, run=0.5):
    """途中式を1行出す。say があれば同時に読み上げて終わりまで待つ。"""
    if say:
        self.say(say, read)
    t = M(text, px, color) if markup else T(text, px, color)
    self.play(col.push(t), run_time=run)
    if say:
        self.sync(wait)
    return t


def _ask(self, label, text, choices=None, say=None, read=None, n=18, think=6.0, prompt="さあ、考えてみましょう。", col=None):
    """問題提示 → 考える間。左カラムに問題文と選択肢（各行）を積み、Column を返す。"""
    self.set_chip(label)
    col = col or self.new_col()
    self.say(say or text, read)
    self.play(*self.ask_lines(col, text, n), *[col.push(T(s, th.SIZE_BODY)) for s in (choices or [])], run_time=0.8)
    self.sync()
    self.q_think(think, prompt)
    return col


QuizMixin.step = _step
QuizMixin.ask = _ask


# ---------------------------------------------------------------- 月食の見え方の選択肢（p.202 練習3(4)）
LUNAR_SHADOW_DIR = 50.0       # 地球の本影の中心の向き（月の中心から見て、右上）
LUNAR_OVERLAP = 0.8           # 影の円と月の円が重なる幅（月の半径=1 として）


def lunar_shadow_circle(center, r: float):
    """月（中心 center, 半径 r）にかかる地球の本影の円（中心, 半径）。半径は 月の半径×約2.65（model）。"""
    Rr = P.lunar_umbra_radius_over_moon_radius() * r
    d = Rr + r - LUNAR_OVERLAP * r
    c = (center[0] + d * math.cos(d2r(LUNAR_SHADOW_DIR)), center[1] + d * math.sin(d2r(LUNAR_SHADOW_DIR)))
    return c, Rr


def lunar_option(kind: str, r: float = 0.6, center=ORIGIN) -> VGroup:
    """月食の欠け方の4つの図。kind は P.LUNAR_OPTIONS の値: inner_disc / straight / curve_toward_dark / curve_toward_lit。"""
    cx, cy = float(center[0]), float(center[1])
    base = Circle(radius=r, stroke_width=3, stroke_color=OUTLINE, fill_color=th.MOON, fill_opacity=1).move_to(v3(cx, cy))
    g = VGroup(base)
    dark = None
    if kind == "inner_disc":
        g.add(Circle(radius=0.62 * r, stroke_width=0, fill_color=NIGHT, fill_opacity=1).move_to(v3(cx, cy)))
        return g
    if kind == "straight":
        t = np.linspace(-np.pi / 2, np.pi / 2, 48)
        pts = [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in t]
        dark = pts
    elif kind == "curve_toward_dark":
        return VGroup(phase_disc(0.78, "R", r, v3(cx, cy), rot=12.0))
    elif kind == "curve_toward_lit":
        (sx, sy), Rr = lunar_shadow_circle((cx, cy), r)
        dark = disc_intersection((cx, cy), r, (sx, sy), Rr)
    g.add(Polygon(*[v3(x, y) for x, y in dark], stroke_width=0, fill_color=NIGHT, fill_opacity=1))
    return g


# ---------------------------------------------------------------- 同じ大きさに見える天体の図（課題32）
def cone_fig(xe: float, xs: float, y: float, rs: float, b_over_a: float, body_col=th.MOON, body="金星",
             la: str = "距離 a", lb: str = "距離 b", lc: str = "直径 c", ld: str = "直径 d") -> dict:
    """地球(xe)から、遠い天体（太陽, 半径 rs, 位置 xs）を見る視線の円すい。途中（距離の比 b/a）に置いた天体が
    『太陽と同じ大きさに見えると仮定した直径 d』= c × b/a を線分で示す。縮尺は実際と違う（天体の大きさだけ誇張）。
    戻り値 dict(group, earth, sun, cone, seg_d, dot, br_a, br_b, xv)。"""
    xv = xe + b_over_a * (xs - xe)
    earth = Circle(radius=0.17, stroke_width=0, fill_color=th.EARTH, fill_opacity=1).move_to(v3(xe, y))
    sun = Circle(radius=rs, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to(v3(xs, y))
    top = Line(v3(xe, y), v3(xs, y + rs), color=th.LINE, stroke_width=3)
    bot = Line(v3(xe, y), v3(xs, y - rs), color=th.LINE, stroke_width=3)
    dh = rs * b_over_a
    seg = Line(v3(xv, y - dh), v3(xv, y + dh), color=th.HINT, stroke_width=6)
    dot = Circle(radius=max(dh / 33.0, 0.05), stroke_width=0, fill_color=body_col, fill_opacity=1).move_to(v3(xv, y))
    ya, yb = y + rs + 0.45, y - rs - 0.55
    br_a = VGroup(DoubleArrow(v3(xe, ya), v3(xs, ya), buff=0, color=th.TEXT, stroke_width=3, tip_length=0.15),
                  T(la, th.SIZE_NOTE, th.TEXT).move_to(v3((xe + xs) / 2, ya + 0.3)))
    br_b = VGroup(DoubleArrow(v3(xe, yb), v3(xv, yb), buff=0, color=th.TEXT, stroke_width=3, tip_length=0.15),
                  T(lb, th.SIZE_NOTE, th.TEXT).move_to(v3((xe + xv) / 2, yb - 0.3)))
    tc = T(lc, th.SIZE_NOTE, th.BG, weight="BOLD").move_to(v3(xs, y))
    td = T(ld, th.SIZE_NOTE, th.HINT).move_to(v3(xv + 0.55, y + dh + 0.35))
    g = VGroup(top, bot, earth, sun, tc)
    return dict(group=g, earth=earth, sun=sun, cone=VGroup(top, bot), seg_d=seg, dot=dot, br_a=br_a, br_b=br_b, xv=xv, tc=tc, td=td)

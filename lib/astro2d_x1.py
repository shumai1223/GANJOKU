"""天体・問題解説(2D)の図の部品。数値は model/astro_prob_x1.py と model/astro.py から取る。

部品一覧
  zodiac_ring      … 地球の公転軌道と黄道12星座のリング図（星座の並びを arrangement で指定。楕円にもできる）
  SkyPanel         … 地球から見た南の空/西の空のパネル（東西の向き・地平線つき。実在の星座線を高度・方位で描く）
  polar_chart      … 北の空（北極星を中心に反時計回り）
  HemiView         … 透明半球（太陽の通り道・南中高度・日の出入りの位置）
  EarthSection     … 地球の断面図（公転面・地軸・赤道・観測点・太陽光・南中高度の角）
  rise_set_chart   … 日の出・日の入りの時刻のグラフ（p,q,r,s の期間つき）
  shadow_view      … 棒のかげの先の軌跡の俯瞰図
座標は Manim 単位。色は theme.py（CONVENTIONS の色の意味）。
"""
from __future__ import annotations
import math
import numpy as np
from manim import (VGroup, Circle, Ellipse, Line, DashedLine, Dot, Arc, Polygon, Rectangle, VMobject, Arrow,
                   RoundedRectangle, FadeIn, FadeOut, ORIGIN, UP, DOWN, LEFT, RIGHT, PI, TAU, Triangle)
from . import theme as th
from .text import T, M, Tex
from model import astro as A
from model import astro_prob_x1 as P


def pt(x, y):
    return np.array([float(x), float(y), 0.0])


def rd(text: str) -> str:
    """字幕の文を読み上げ用に直す（記号・単位を読み仮名に）"""
    for a, b in (("°C", "度"), ("°", "度"), ("×", "かける"), ("÷", "わる"), ("＋", "たす"), ("+", "たす"),
                 ("−", "ひく"), ("～", "から"), ("→", "から"), ("＝", "は"), ("=", "は"), ("cm", "センチ")):
        text = text.replace(a, b)
    return text


def poly(points, color=th.LINE, width=3.0, dashed=False, opacity=1.0):
    pts = [pt(*p) if len(p) == 2 else np.array(p, float) for p in points]
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    m.set_points_as_corners(pts)
    if dashed:
        from manim import DashedVMobject
        return DashedVMobject(m, num_dashes=max(8, int(len(pts) * 0.8)), dashed_ratio=0.55)
    return m


def label(text, x, y, px=th.SIZE_NOTE, color=th.TEXT, bold=False):
    t = T(text, px, color, weight="BOLD" if bold else "NORMAL")
    t.move_to(pt(x, y))
    return t


# ======================================================================================================== リング図
class Ring:
    """zodiac_ring の戻り値。parts: dict(name→Mobject)"""

    def __init__(self, group, labels, dots, earth, center, geom, arr, earth_theta):
        self.group, self.labels, self.dots, self.earth = group, labels, dots, earth
        self.center, self.geom, self.arr, self.earth_theta = center, geom, arr, earth_theta

    def at(self, theta, which="orbit"):
        cx, cy = self.center
        rx, ry = self.geom[which]
        a = math.radians(theta)
        return pt(cx + rx * math.cos(a), cy + ry * math.sin(a))

    def ray(self, theta_deg, frm=None, color=th.HINT, width=4, to="star"):
        """太陽（または地球）から星座の向きへ引く線"""
        cx, cy = self.center
        p0 = frm if frm is not None else pt(cx, cy)
        p1 = self.at(theta_deg, to)
        return Line(p0, p1, color=color, stroke_width=width)

    def hl(self, name, color=th.OK):
        """星座ラベルの強調（色を変える）"""
        return self.labels[name].animate.set_color(color)


def zodiac_ring(arr: dict, earth: dict | None = None, center=(3.55, 0.3), orbit=(1.15, 1.15), star=(2.15, 2.15),
                lab=(2.75, 2.32), show_sun=True, orbit_arrow=True, sun_label=True, earth_color=th.EARTH,
                ring_style=True, season: dict | None = None, label_px=th.SIZE_NOTE, earth_label_px=th.SIZE_NOTE,
                arrow_theta=None, arrow_bold=True, sun_label_at=(0.0, -0.5), outer: dict | None = None, tag_off: float = 0.3):
    """黄道12星座のリング図。arr: 星座名→角度(°, 右から反時計回り)。earth: 記号→角度。
    center: 太陽の位置。orbit: 公転軌道の半径(x,y)。star: 星座の点を並べる円の半径。lab: ラベル中心の半径。
    楕円(遠近を表す図)にするときは y を小さくする。"""
    cx, cy = center
    parts = []
    # 星座の円
    ring_circle = Ellipse(width=2 * star[0], height=2 * star[1], stroke_color=th.LINE, stroke_width=2.5, stroke_opacity=0.7)
    ring_circle.move_to(pt(cx, cy))
    orb = Ellipse(width=2 * orbit[0], height=2 * orbit[1], stroke_color=th.EARTH, stroke_width=3.5)
    orb.move_to(pt(cx, cy))
    parts += [ring_circle, orb]
    labels, dots = {}, {}
    for name, th_deg in arr.items():
        a = math.radians(th_deg)
        d = Dot(pt(cx + star[0] * math.cos(a), cy + star[1] * math.sin(a)), radius=0.06, color=th.MUTED)
        t = T(name, label_px, th.MUTED)
        t.move_to(pt(cx + lab[0] * math.cos(a), cy + lab[1] * math.sin(a)))
        labels[name], dots[name] = t, d
        parts += [d, t]
    sun = None
    if show_sun:
        sun = Circle(radius=0.22, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to(pt(cx, cy))
        parts.append(sun)
        if sun_label and orbit[1] >= 0.95:
            sl = T("太陽", label_px, th.SUN).move_to(pt(cx + sun_label_at[0], cy + sun_label_at[1]))
            parts.append(sl)
    # 公転の向き（反時計回りの矢印）
    if orbit_arrow:
        th0 = 200.0 if arrow_theta is None else arrow_theta
        a0, a1 = math.radians(th0), math.radians(th0 + 22)
        p0 = pt(cx + orbit[0] * math.cos(a0), cy + orbit[1] * math.sin(a0))
        p1 = pt(cx + orbit[0] * math.cos(a1), cy + orbit[1] * math.sin(a1))
        ar = Arrow(p0, p1, buff=0, color=th.EARTH, stroke_width=5, max_tip_length_to_length_ratio=0.9,
                   max_stroke_width_to_length_ratio=20)
        ar.set_stroke(width=5)
        parts.append(ar)
    earth_m = {}
    if earth:
        for k, th_deg in earth.items():
            a = math.radians(th_deg)
            p = pt(cx + orbit[0] * math.cos(a), cy + orbit[1] * math.sin(a))
            d = Circle(radius=0.14, stroke_color=th.BG, stroke_width=2, fill_color=earth_color, fill_opacity=1).move_to(p)
            txt = k if not season else f"{k}"
            # 記号は軌道の内側(太陽側)に置く（外側は星座ラベルと重なるため）
            inner = pt(cx + (orbit[0] - 0.36) * math.cos(a), cy + (orbit[1] - 0.36 * orbit[1] / orbit[0]) * math.sin(a))
            tl = T(txt, label_px, th.TEXT, weight="BOLD").move_to(inner + pt(-math.sin(a), math.cos(a)) * tag_off)
            earth_m[k] = VGroup(d, tl)
            if outer and k in outer:
                ol = T(outer[k], label_px, th.MUTED).move_to(pt(cx + orbit[0] * 1.5 * math.cos(a) - 0.42 * math.sin(a), cy + orbit[1] * 1.5 * math.sin(a) + 0.42 * math.cos(a)))
                earth_m[k].add(ol)
            earth_m[k].dot, earth_m[k].tag = d, tl
            parts.append(earth_m[k])
    g = VGroup(*parts)
    return Ring(g, labels, dots, earth_m, center, {"orbit": orbit, "star": star, "lab": lab}, arr, earth or {})


def move_earth_dot(ring: Ring, key: str, theta_deg: float):
    """地球の点を軌道上の θ に動かす（dot のみ）"""
    ring.earth[key].dot.move_to(ring.at(theta_deg))


# ======================================================================================================== 実在の星座
def _lines(abbr):
    from lib.gl3d import load_sky
    return load_sky()["lines"][abbr]


def altaz(ra, dec, lat, lst):
    """赤経・赤緯[°] → (方位角[°] 北0東90南180西270, 高度[°])"""
    e, n, u = A.enu(lat, dec, lst - ra)
    return math.degrees(math.atan2(e, n)) % 360.0, math.degrees(math.asin(max(-1, min(1, u))))


def const_center(abbr):
    pts = np.array([p for seg in _lines(abbr) for p in seg])
    # 赤経は0°をまたぐ星座(カシオペヤ)があるので円周平均
    ra = math.degrees(math.atan2(np.sin(np.radians(pts[:, 0])).mean(), np.cos(np.radians(pts[:, 0])).mean())) % 360
    return ra, float(pts[:, 1].mean())


def big_dipper_lines():
    """北斗七星（柄の先から）：実在の星の位置。折れ線と、ひしゃくの口の閉じ線"""
    from model import skydata as S
    order = ["alkaid", "mizar", "alioth", "megrez", "phecda", "merak", "dubhe", "megrez"]
    hip = S.asterism_big_dipper()
    from lib.gl3d import load_sky
    sky = load_sky()
    out = []
    for k in order:
        i = int(np.where(sky["hip"] == hip[k])[0][0])
        out.append((float(sky["ra"][i]), float(sky["dec"][i])))
    return [out]


def draw_lines(segs, proj, color=th.TEXT, width=2.5, dot_r=0.04, region=None):
    """segs: [[(ra,dec),...]]。proj(ra,dec) → (x,y) または None。region=(x0,y0,x1,y1) の外に出る線分は描かない。"""
    g = VGroup()
    for seg in segs:
        pts = [proj(*p) for p in seg]
        for a, b in zip(pts, pts[1:]):
            if a is None or b is None:
                continue
            if region and not (_in(a, region) and _in(b, region)):
                continue
            g.add(Line(pt(*a), pt(*b), color=color, stroke_width=width))
        for p in pts:
            if p is not None and (not region or _in(p, region)):
                g.add(Dot(pt(*p), radius=dot_r, color=color))
    return g


def _in(p, r):
    return r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3]


class SkyPanel:
    """地球から見た空のパネル（南向き・西向き）。facing='S'：東が左・南が中央・西が右。facing='W'：南が左・西が中央・北が右。
    az_span: 中央から左右に何°まで。 alt_max: 上端の高度。"""

    def __init__(self, center=(3.6, 0.45), size=(6.6, 4.5), facing="S", az_span=100.0, alt_max=75.0, lat=A.LAT_JAPAN,
                 ground=0.28, ticks=True, north_arrow=False, side_labels=True, az_center=None):
        self.cx, self.cy = center
        self.w, self.h = size
        self.facing, self.lat = facing, lat
        self.az0 = (180.0 if facing == "S" else 270.0) if az_center is None else az_center
        self.az_span, self.alt_max = az_span, alt_max
        self.gh = ground
        self.sx = (self.w / 2) / az_span
        self.y0 = self.cy - self.h / 2 + ground          # 地平線のy
        self.sy = (self.h - ground) / alt_max
        frame = Rectangle(width=self.w, height=self.h, stroke_color=th.LINE, stroke_width=3,
                          fill_color="#101A33", fill_opacity=1).move_to(pt(self.cx, self.cy))
        gr = Rectangle(width=self.w, height=ground, stroke_width=0, fill_color="#3A4258", fill_opacity=1)
        gr.move_to(pt(self.cx, self.cy - self.h / 2 + ground / 2))
        hor = Line(pt(self.cx - self.w / 2, self.y0), pt(self.cx + self.w / 2, self.y0), color=th.LINE, stroke_width=3)
        names = {"S": [("東", 90), ("南", 180), ("西", 270)], "W": [("南", 180), ("西", 270), ("北", 360)]}[facing]
        labs = VGroup()
        for n, az in names:
            if abs(az - self.az0) <= az_span:
                t = T(n, th.SIZE_NOTE, th.WARN, weight="BOLD")
                t.move_to(pt(self.x_of(az), self.cy - self.h / 2 - 0.3))
                labs.add(t)
            elif side_labels:
                # 狭い視野のとき：左端・右端に方角名（左＝その方角の側）
                sgn = -1 if ((az - self.az0 + 180) % 360 - 180) < 0 else 1
                t = T(n, th.SIZE_NOTE, th.WARN, weight="BOLD")
                t.move_to(pt(self.cx + sgn * (self.w / 2 - 0.3), self.cy - self.h / 2 - 0.3))
                labs.add(t)
        self.frame = VGroup(frame, gr, hor, labs)
        self.region = (self.cx - self.w / 2 + 0.05, self.y0 + 0.02, self.cx + self.w / 2 - 0.05, self.cy + self.h / 2 - 0.05)

    def x_of(self, az):
        return self.cx + ((az - self.az0 + 180) % 360 - 180) * self.sx

    def xy(self, az, alt):
        return self.x_of(az), self.y0 + alt * self.sy

    def proj(self, lst):
        def f(ra, dec):
            az, alt = altaz(ra, dec, self.lat, lst)
            if alt < 0:
                return None
            return self.xy(az, alt)
        return f

    def const(self, abbr, lst, color=th.TEXT, width=2.5):
        return draw_lines(_lines(abbr), self.proj(lst), color, width, region=self.region)

    def const_at_hour_angle(self, abbr, H, color=th.TEXT, width=2.5):
        """星座が子午線から時角 H[°]（西が正）にあるときの姿"""
        ra, _ = const_center(abbr)
        return self.const(abbr, ra + H, color, width)

    def center_of(self, abbr, H):
        ra, dec = const_center(abbr)
        az, alt = altaz(ra, dec, self.lat, ra + H)
        return self.xy(az, alt)


def polar_chart(center=(3.6, 0.2), scale=0.052, half_h=2.1, half_w=3.1, lat=A.LAT_JAPAN, below=2.2):
    """北の空。北極星が中心。星の位置 = 中心 + r(−sinH, cosH)、r=(90°−赤緯)×scale、H=時角（西が正。反時計回りに増える）。
    地平線は北極星の高度＝緯度 だけ下（北極星から lat×scale 下）。"""
    cx, cy = center
    ground_y = cy - lat * scale
    bottom = ground_y - 0.35
    frame = Rectangle(width=2 * half_w, height=cy + half_h - bottom, stroke_color=th.LINE, stroke_width=3,
                      fill_color="#101A33", fill_opacity=1)
    frame.move_to(pt(cx, (cy + half_h + bottom) / 2))
    gr = Rectangle(width=2 * half_w, height=0.35, stroke_width=0, fill_color="#3A4258", fill_opacity=1)
    gr.move_to(pt(cx, bottom + 0.175))
    hor = Line(pt(cx - half_w, ground_y), pt(cx + half_w, ground_y), color=th.LINE, stroke_width=3)
    pol = Dot(pt(cx, cy), radius=0.07, color=th.SUN)
    labs = VGroup(T("北西", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(cx - 2.1, bottom - 0.3)),
                  T("北", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(cx, bottom - 0.3)),
                  T("北東", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(cx + 2.1, bottom - 0.3)))
    region = (cx - half_w + 0.05, ground_y + 0.02, cx + half_w - 0.05, cy + half_h - 0.05)

    def proj_for(H0):
        def f(ra, dec):
            H = H0 - ra
            r = (90.0 - dec) * scale
            return cx - r * math.sin(math.radians(H)), cy + r * math.cos(math.radians(H))
        return f

    class Chart:
        pass
    c = Chart()
    c.frame = VGroup(frame, gr, hor, labs)
    c.polaris, c.region, c.center, c.scale, c.ground_y = pol, region, center, scale, ground_y
    c.proj_for = proj_for
    c.at_angle = lambda psi_ccw, dec_deg: pt(cx - (90 - dec_deg) * scale * math.sin(math.radians(psi_ccw)),
                                             cy + (90 - dec_deg) * scale * math.cos(math.radians(psi_ccw)))

    def cas(psi_ccw, color=th.TEXT, width=2.5):
        ra, _ = const_center("Cas")
        return draw_lines(_lines("Cas"), proj_for(ra + psi_ccw), color, width, region=region)

    def dipper(psi_ccw, color=th.TEXT, width=2.5):
        ra, _ = _dipper_center()
        return draw_lines(big_dipper_lines(), proj_for(ra + psi_ccw), color, width, region=region)
    c.cas, c.dipper = cas, dipper
    return c


def _dipper_center():
    segs = big_dipper_lines()
    pts = np.array(segs[0])
    ra = math.degrees(math.atan2(np.sin(np.radians(pts[:, 0])).mean(), np.cos(np.radians(pts[:, 0])).mean())) % 360
    return ra, float(pts[:, 1].mean())


# ======================================================================================================== 透明半球
class HemiView:
    """透明半球を斜めから(el>0)、または真横から(el=0)見た図。
    世界座標 (E, N, U)。視点は東側から西を見る：画面の右=北、左=南、手前=東。
        x = N·R,  y = (U·cos el − E·sin el)·R   導出: 東が手前なので E が大きいほど画面の下へ。"""

    def __init__(self, center=(3.6, -0.3), R=2.6, el=22.0, lat=A.LAT_JAPAN):
        self.cx, self.cy, self.R, self.el, self.lat = center[0], center[1], R, el, lat
        self.c, self.s = math.cos(math.radians(el)), math.sin(math.radians(el))

    def p(self, E, N, U):
        return pt(self.cx + N * self.R, self.cy + (U * self.c - E * self.s) * self.R)

    def base(self, labels=True, ew=True):
        g = VGroup()
        # 地平の円（東西南北の円）。E=cos t', N=sin t'
        t = np.linspace(0, TAU, 120)
        pts = [self.p(math.cos(a), math.sin(a), 0) for a in t]
        base = VMobject(stroke_color=th.LINE, stroke_width=3)
        base.set_points_as_corners(pts)
        g.add(base)
        if self.el > 1:
            # ドームの輪郭（半径Rの円の上半分）
            arc = Arc(radius=self.R, start_angle=0, angle=PI, stroke_color=th.LINE, stroke_width=3)
            arc.move_to(pt(self.cx, self.cy), aligned_edge=ORIGIN)
            arc.shift(pt(self.cx, self.cy) - arc.get_arc_center())
            g.add(arc)
        else:
            arc = Arc(radius=self.R, start_angle=0, angle=PI, stroke_color=th.LINE, stroke_width=3)
            arc.shift(pt(self.cx, self.cy) - arc.get_arc_center())
            g.add(arc)
        g.add(Line(self.p(0, -1, 0), self.p(0, 1, 0), color=th.MUTED, stroke_width=2))   # 南北線
        if self.el > 1:
            g.add(Line(self.p(1, 0, 0), self.p(-1, 0, 0), color=th.MUTED, stroke_width=2))  # 東西線
        g.add(Dot(self.p(0, 0, 0), radius=0.05, color=th.TEXT))
        return g

    def dir_labels(self, px=th.SIZE_NOTE, which="SNEW"):
        g = VGroup()
        pos = {"S": (0, -1, 0, -0.45, 0), "N": (0, 1, 0, 0.45, 0), "E": (1, 0, 0, 0, -0.32), "W": (-1, 0, 0, 0, 0.32)}
        txt = {"S": "南", "N": "北", "E": "東", "W": "西"}
        for k in which:
            e, n, u, dx, dy = pos[k]
            t = T(txt[k], px, th.WARN, weight="BOLD")
            t.move_to(self.p(e, n, u) + pt(dx, dy))
            g.add(t)
        return g

    def path(self, dec, color=th.SUN, width=4, lat=None, min_alt=0.0, step_min=4.0, ratio=1.0):
        """日周運動の道すじ（昼の部分）。日の出から日の入りまで。"""
        lat = self.lat if lat is None else lat
        H0 = A.hour_angle_rise(lat, dec)
        if H0 is None:
            H0 = 180.0
        Hs = np.linspace(-H0, H0, 160)
        pts = []
        for H in Hs:
            e, n, u = A.enu(lat, dec, H)
            if u >= -1e-9:
                pts.append(self.p(e, n, max(u, 0)))
        m = VMobject(stroke_color=color, stroke_width=width)
        m.set_points_smoothly(pts)
        return m

    def hour_dots(self, dec, hours, color=th.SUN, r=0.07, lat=None, offset=0.0):
        """時刻の印（真太陽時 hours のリスト。offset は時計の南中時刻−12 の補正[時]）"""
        lat = self.lat if lat is None else lat
        g = VGroup()
        for t in hours:
            H = (t - 12.0 - offset) * 15.0
            e, n, u = A.enu(lat, dec, H)
            if u >= 0:
                g.add(Dot(self.p(e, n, u), radius=r, color=color))
        return g

    def point(self, dec, H, lat=None):
        lat = self.lat if lat is None else lat
        e, n, u = A.enu(lat, dec, H)
        return self.p(e, n, u)

    def meridian(self, color=th.HINT, width=2.5):
        """南北の真上を通る大円（子午線）"""
        pts = [self.p(0, math.cos(math.radians(a)), math.sin(math.radians(a))) for a in np.linspace(0, 180, 90)]
        m = VMobject(stroke_color=color, stroke_width=width)
        m.set_points_as_corners(pts)
        return m


# ======================================================================================================== 地球の断面図
class EarthSection:
    """地球の断面。公転面は水平。太陽光は水平（公転面と平行）。tilt_dir=+1：地軸の北が右に傾く。sun_side=+1：太陽が右。
    すべての向きは P.earth_section_geometry の n, e, X から。"""

    def __init__(self, center=(3.6, 0.0), R=1.9, lat=A.LAT_JAPAN, tilt_dir=+1, sun_side=-1, eps=A.EPS):
        self.cx, self.cy, self.R, self.lat, self.eps = center[0], center[1], R, lat, eps
        self.td, self.ss = tilt_dir, sun_side
        self.g = P.earth_section_geometry(lat, tilt_dir, sun_side, eps)

    def c(self):
        return pt(self.cx, self.cy)

    def v(self, vec, k=1.0):
        return pt(self.cx + vec[0] * self.R * k, self.cy + vec[1] * self.R * k)

    def circle(self, color=th.EARTH):
        return Circle(radius=self.R, stroke_color=color, stroke_width=4, fill_color="#14325A", fill_opacity=0.55).move_to(self.c())

    def orbit_plane(self, k=1.25, color=th.MUTED):
        return DashedLine(self.v((-1, 0), k), self.v((1, 0), k), color=color, stroke_width=2.5)

    def vertical(self, k=1.2, color=th.MUTED):
        return DashedLine(self.v((0, -1), k), self.v((0, 1), k), color=color, stroke_width=2.5)

    def axis(self, k=1.32, color=th.AXIS):
        n = self.g["n"]
        return Line(self.v((-n[0], -n[1]), k), self.v(n, k), color=color, stroke_width=4)

    def equator(self, k=1.0, color=th.WARN):
        e = self.g["e"]
        return Line(self.v((-e[0], -e[1]), k), self.v(e, k), color=color, stroke_width=3.5)

    def observer(self, color=th.SUN):
        return Dot(self.v(self.g["X"]), radius=0.1, color=color)

    def horizon(self, half=0.9, color=th.HINT, width=3.5):
        X = self.g["X"]
        t = (-X[1], X[0])
        p = self.v(X)
        return Line(p - pt(t[0], t[1]) * half, p + pt(t[0], t[1]) * half, color=color, stroke_width=width)

    def zenith_line(self, k=1.35, color=th.MUTED):
        X = self.g["X"]
        return DashedLine(self.c(), self.v(X, k), color=color, stroke_width=2.5)

    def sun_rays(self, n=3, color=th.SUN, span=0.9, length=1.2):
        g = VGroup()
        s = self.ss
        x_start = self.cx + s * (self.R + length + 0.5)
        x_end = self.cx + s * (self.R + 0.5)
        for i in range(n):
            y = self.cy + (i - (n - 1) / 2) * span
            g.add(Arrow(pt(x_start, y), pt(x_end, y), buff=0, color=color, stroke_width=5, max_tip_length_to_length_ratio=0.3))
        return g

    def ray_to_observer(self, color=th.SUN, length=2.0):
        """観測点に当たる太陽光1本（水平）"""
        X = self.v(self.g["X"])
        s = self.ss
        return Arrow(pt(X[0] + s * length, X[1]), X, buff=0.02, color=color, stroke_width=6, max_tip_length_to_length_ratio=0.18)

    def angle_arc(self, a_deg0, a_deg1, radius, color=th.HINT, at=None, width=4):
        """at を中心に a_deg0 から a_deg1（数学の角度）まで"""
        c = self.c() if at is None else at
        arc = Arc(radius=radius, start_angle=math.radians(a_deg0), angle=math.radians(a_deg1 - a_deg0),
                  stroke_color=color, stroke_width=width)
        arc.shift(c - arc.get_arc_center())
        return arc

    def dir_deg(self, vec):
        return math.degrees(math.atan2(vec[1], vec[0]))


def night_half(es: EarthSection, color="#05080F", opacity=0.55):
    """太陽と反対側の半円（夜）。太陽が右(+1)なら左半分。"""
    R = es.R
    start = 90 if es.ss > 0 else -90
    sec = Arc(radius=R, start_angle=math.radians(start), angle=PI, stroke_width=0)
    pts = [es.c()] + [es.c() + pt(R * math.cos(a), R * math.sin(a)) for a in np.linspace(math.radians(start), math.radians(start) + PI, 40)]
    g = Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)
    return g


def sector(es: EarthSection, a0_deg: float, a1_deg: float, color=th.WARN, opacity=0.6):
    pts = [es.c()] + [es.c() + pt(es.R * math.cos(math.radians(a)), es.R * math.sin(math.radians(a))) for a in np.linspace(a0_deg, a1_deg, 30)]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)


# ======================================================================================================== グラフ
class Chart:
    def __init__(self, x0, y0, w, h, xr, yr):
        self.x0, self.y0, self.w, self.h, self.xr, self.yr = x0, y0, w, h, xr, yr

    def p(self, x, y):
        return pt(self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w,
                  self.y0 + (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h)


def rise_set_chart(x0=0.6, y0=-1.8, w=6.0, h=3.9, lat=A.LAT_JAPAN, start_doy=32, show_period=True, noon_clock=12.0):
    """日の出・日の入りの時刻のグラフ。横軸＝2月1日から1年。縦軸＝時刻(0〜24時)。曲線は model.astro から（簡易赤緯モデル）。
    戻り値 (group, chart, rise_curve, set_curve)。"""
    ch = Chart(x0, y0, w, h, (0, 365), (0, 24))
    frame = Rectangle(width=w, height=h, stroke_color=th.LINE, stroke_width=3, fill_color="#101A33", fill_opacity=1)
    frame.move_to(pt(x0 + w / 2, y0 + h / 2))
    g = VGroup(frame)
    for hh in (6, 12, 18):
        g.add(Line(ch.p(0, hh), ch.p(365, hh), color=th.LINE, stroke_width=1.5, stroke_opacity=0.5))
        g.add(label(f"{hh}", x0 - 0.28, y0 + hh / 24 * h, 34, th.MUTED))
    rise, sett = [], []
    for d in range(0, 366, 3):
        doy = (start_doy + d - 1) % 365 + 1
        dec = P.sun_dec_doy(doy)
        rise.append(ch.p(d, A.sunrise_time(lat, dec)))
        sett.append(ch.p(d, A.sunset_time(lat, dec)))
    rc = VMobject(stroke_color=th.WARN, stroke_width=4)
    rc.set_points_smoothly(rise)
    sc = VMobject(stroke_color=th.VENUS, stroke_width=4)
    sc.set_points_smoothly(sett)
    g.add(rc, sc)
    # 期間 p,q,r,s
    marks = {}
    if show_period:
        for k, ms in P.PERIOD_MONTHS.items():
            m0 = ms[0]
            d0 = P.month_to_doy(m0) - start_doy + (365 if m0 < 2 else 0)
            d1 = d0 + sum(P.MONTH_DAYS[m - 1] for m in ms)
            ya = y0 + h + 0.28
            ln = Line(ch.p(d0, 24) + pt(0.02, 0.28), ch.p(d1, 24) + pt(-0.02, 0.28), color=th.HINT, stroke_width=3)
            t = label(k, (ch.p(d0, 0)[0] + ch.p(d1, 0)[0]) / 2, y0 + h + 0.58, 34, th.HINT, True)
            g.add(ln, t)
            marks[k] = (d0, d1)
    for m in range(2, 14):
        mm = (m - 1) % 12 + 1
        d = P.month_to_doy(mm) - start_doy + (365 if mm < 2 else 0)
    # 月の目盛り（偶数月だけ）
    for mm in (2, 4, 6, 8, 10, 12):
        d = P.month_to_doy(mm, 15) - start_doy
        g.add(label(f"{mm}", ch.p(d, 0)[0], y0 - 0.3, 34, th.MUTED))
    g.add(label("月", x0 + w + 0.3, y0 - 0.3, 34, th.MUTED), label("時", x0 - 0.1, y0 + h + 0.28, 34, th.MUTED))
    return g, ch, rc, sc, marks


def doy_x(ch: Chart, doy: int, start_doy=32):
    return ch.p((doy - start_doy) % 365, 0)[0]


# ======================================================================================================== 棒のかげ
def shadow_view(center=(3.6, 0.2), scale=1.1, half=(2.9, 2.2), pole_dx=0.0):
    """棒のかげの先の軌跡の俯瞰図（資料p195図2と同じ向き：西が上・東が下・南が左・北が右）。
    画面座標 = (北, 西)×scale。かげの長さは棒の高さ=1 の倍数。"""
    fx, cy = center                      # 枠の中心
    cx = fx + pole_dx                    # 棒の位置（pole_dx<0 で左へ寄せ、北側を広くとる）
    g = VGroup()
    frame = Rectangle(width=2 * half[0], height=2 * half[1], stroke_color=th.LINE, stroke_width=3,
                      fill_color="#101A33", fill_opacity=1).move_to(pt(fx, cy))
    g.add(frame)
    g.add(Line(pt(fx - half[0] + 0.1, cy), pt(fx + half[0] - 0.1, cy), color=th.MUTED, stroke_width=2))
    g.add(Line(pt(cx, cy - half[1] + 0.1), pt(cx, cy + half[1] - 0.1), color=th.MUTED, stroke_width=2))
    for n, x, y in (("南", fx - half[0] + 0.3, cy), ("北", fx + half[0] - 0.3, cy),
                    ("西", cx, cy + half[1] - 0.25), ("東", cx, cy - half[1] + 0.25)):
        g.add(label(n, x, y, 34, th.WARN, True).set_z_index(3))
    g.add(Dot(pt(cx, cy), radius=0.07, color=th.TEXT))

    def to_screen(north, west):
        return pt(cx + north * scale, cy + west * scale)
    return g, to_screen


# ======================================================================================================== 小さな図
def right_angle(p, d1, d2, size=0.2, color=th.MUTED):
    d1 = np.array(d1, float); d2 = np.array(d2, float)
    d1 /= np.linalg.norm(d1); d2 /= np.linalg.norm(d2)
    a, b, c = p + d1 * size, p + (d1 + d2) * size, p + d2 * size
    return VMobject(stroke_color=color, stroke_width=2.5).set_points_as_corners([a, b, c])


def tick_box(w=1.0, h=0.5):
    return Rectangle(width=w, height=h)


# ======================================================================================================== リング図の上の向きの矢印
def dir_arrow(ring: Ring, theta_e: float, dir_deg: float, color=th.OK, name: str | None = None, r_end: float | None = None,
              start=None, side: float = 1.0, at: float = 0.55):
    """地球(θe)から、星座の円の方向 dir_deg（ページの角度）へ向かう矢印と、方角名ラベル。戻り値 VGroup(矢印, ラベル)。
    start を渡すと、そこから描く。矢印の先は半径 r_end の円（リング図の中心から測る）に届くようにする。"""
    cx, cy = ring.center
    ox, oy = ring.geom["orbit"]
    sx, sy = ring.geom["star"]
    r_end = 0.89 * ring.geom["star"][0] if r_end is None else r_end
    p0 = ring.at(theta_e) if start is None else start
    d = np.array([math.cos(math.radians(dir_deg)), math.sin(math.radians(dir_deg)), 0.0])
    rel = p0 - pt(cx, cy)
    # 中心から測って半径 r_end の円との交点まで（円リング前提）
    b = float(rel[0] * d[0] + rel[1] * d[1])
    c = float(rel[0] ** 2 + rel[1] ** 2) - r_end ** 2
    t = -b + math.sqrt(max(b * b - c, 0.01))
    tip = p0 + t * d
    ar = Arrow(p0, tip, buff=0.12, color=color, stroke_width=5, max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=20)
    g = VGroup(ar)
    if name:
        perp = np.array([-d[1], d[0], 0.0])
        lab = T(name, th.SIZE_NOTE, color, weight="BOLD")
        off = 0.5 * (abs(perp[0]) * lab.width + abs(perp[1]) * lab.height) + 0.14
        lab.move_to(p0 + at * t * d + off * side * perp)
        g.add(lab)
    return g


# ======================================================================================================== 太陽の赤経・星座の群れ
def sun_ra_doy(doy: float) -> float:
    """通日 doy の太陽の赤経[°]（春分=80日で黄経0°の簡易モデル。P.sun_dec_doy と同じ前提）"""
    lam = math.radians((doy - P.EQ_DAY["春分"]) * 360.0 / 365.0)
    return math.degrees(math.atan2(math.cos(math.radians(A.EPS)) * math.sin(lam), math.cos(lam))) % 360.0


def hour_angle_at(abbr: str, doy: float, clock_hour: float) -> float:
    """その日・その時刻（真太陽時）に、星座 abbr が子午線から西へ何°にあるか。LST = 太陽の赤経 + 15°(t−12)"""
    ra_c, _ = const_center(abbr)
    lst = sun_ra_doy(doy) + 15.0 * (clock_hour - 12.0)
    return (lst - ra_c + 180.0) % 360.0 - 180.0


def polar_cas(center, scale, psi_cw, color=th.TEXT, width=3.0):
    """北極星のまわりに、位置角 psi_cw（真上から時計回り[°]）でカシオペヤ座を描く（北極星が center）"""
    ra_c, _ = const_center("Cas")

    def proj(ra, dec):
        ang = math.radians(-psi_cw + (ra_c - ra))
        r = (90.0 - dec) * scale
        return center[0] - r * math.sin(ang), center[1] + r * math.cos(ang)
    return draw_lines(_lines("Cas"), proj, color, width)


# ======================================================================================================== 地球を中心にした星座の輪
class Wheel:
    def __init__(self, group, labels, center, R):
        self.group, self.labels, self.center, self.R = group, labels, center, R

    def at(self, theta, k=1.0):
        return pt(self.center[0] + self.R * k * math.cos(math.radians(theta)), self.center[1] + self.R * k * math.sin(math.radians(theta)))


def earth_wheel(arr: dict, center=(3.55, 0.3), R=1.75, lab_k=1.42, px=th.SIZE_NOTE, earth_text="地球"):
    """地球を中心にして、黄道12星座を等間隔に並べた輪（課題28の図）。arr: 星座名→角度。"""
    cx, cy = center
    g = VGroup(Circle(radius=R, stroke_color=th.LINE, stroke_width=2.5, stroke_opacity=0.7).move_to(pt(cx, cy)))
    labels = {}
    for name, a in arr.items():
        r = math.radians(a)
        g.add(Line(pt(cx, cy), pt(cx + R * math.cos(r), cy + R * math.sin(r)), color=th.MUTED, stroke_width=1.8, stroke_opacity=0.5))
        g.add(Dot(pt(cx + R * math.cos(r), cy + R * math.sin(r)), radius=0.06, color=th.MUTED))
        t = T(name, px, th.MUTED).move_to(pt(cx + R * lab_k * 1.0 * math.cos(r) * (1.0 if abs(math.cos(r)) < 0.2 else 1.0), cy + R * lab_k * 0.9 * math.sin(r)))
        g.add(t)
        labels[name] = t
    g.add(Circle(radius=0.28, stroke_color=th.BG, stroke_width=2, fill_color=th.EARTH, fill_opacity=1).move_to(pt(cx, cy)),
          T(earth_text, px, th.TEXT).move_to(pt(cx, cy - 0.58)))
    return Wheel(g, labels, center, R)


def cas_wheel(center=(3.6, 0.4), R=2.2, scale=0.052, marks: dict | None = None, spokes_every=45, lab_k=1.17, label_px=th.SIZE_NOTE):
    """北の空：北極星を中心の円盤に、カシオペヤ座を位置角 psi_cw（真上から時計回り[°]）に並べる。
    marks: 名前→psi_cw。名前は円の外側（半径 R·lab_k）に出す。戻り値 (group, {名前: カシオペヤのVGroup}, label辞書)"""
    cx, cy = center
    g = VGroup(Circle(radius=R, stroke_color=th.LINE, stroke_width=3, fill_color="#101A33", fill_opacity=1).move_to(pt(cx, cy)))
    for k in range(0, 360, spokes_every):
        a = math.radians(90 - k)
        g.add(DashedLine(pt(cx, cy), pt(cx + R * math.cos(a), cy + R * math.sin(a)), color=th.MUTED, stroke_width=1.6, stroke_opacity=0.7))
    g.add(Dot(pt(cx, cy), radius=0.07, color=th.SUN))
    cas, labs = {}, {}
    for name, psi in (marks or {}).items():
        c = polar_cas(center, scale, psi, th.TEXT)
        cas[name] = c
        g.add(c)
        a = math.radians(90 - psi)
        t = T(name, label_px, th.WARN, weight="BOLD").move_to(pt(cx + R * lab_k * math.cos(a), cy + R * lab_k * math.sin(a)))
        g.add(t)
        labs[name] = t
    return g, cas, labs


# ======================================================================================================== 季節の地球（公転図）
class SeasonOrbit:
    """太陽を中心に、地軸を同じ向きに傾けた地球を A(左)・B(上)・C(右)・D(下) に置いた公転図（資料の図の配置）。
    地軸の北は右上に傾く。したがって 左＝北半球が太陽側に傾く(夏至)、右＝冬至、上＝春分、下＝秋分（反時計回り＝A→D→C→B）。"""
    POS = {"A": 180.0, "B": 90.0, "C": 0.0, "D": 270.0}

    def __init__(self, center=(3.55, 0.25), rx=2.55, ry=1.45, r_earth=0.42, tags=None, tilt=A.EPS, arrow=True, labels=True,
                 night=True, axis_len=0.78):
        self.cx, self.cy, self.rx, self.ry, self.r = center[0], center[1], rx, ry, r_earth
        self.tilt = tilt
        g = VGroup()
        orb = Ellipse(width=2 * rx, height=2 * ry, stroke_color=th.EARTH, stroke_width=3.5).move_to(pt(*center))
        g.add(orb)
        sun = Circle(radius=0.3, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to(pt(*center))
        g.add(sun)
        self.earth, self.tag = {}, {}
        for k, a in self.POS.items():
            p = self.pos(k)
            eg = VGroup()
            disc = Circle(radius=r_earth, stroke_color=th.EARTH, stroke_width=3.5, fill_color="#14325A", fill_opacity=1).move_to(p)
            eg.add(disc)
            if night:
                # 太陽と反対側の半円を暗く
                to_sun = (pt(*center) - p)
                to_sun = to_sun / np.linalg.norm(to_sun)
                ang0 = math.degrees(math.atan2(to_sun[1], to_sun[0])) + 90.0   # 太陽側の反対の半円の始点
                pts = [p] + [p + r_earth * np.array([math.cos(math.radians(ang0 + s_)), math.sin(math.radians(ang0 + s_)), 0.0]) for s_ in np.linspace(0, 180, 30)]
                eg.add(Polygon(*pts, stroke_width=0, fill_color="#05080F", fill_opacity=0.65))
            n = np.array([math.sin(math.radians(tilt)), math.cos(math.radians(tilt)), 0.0])
            eg.add(Line(p - n * axis_len, p + n * axis_len, color=th.AXIS, stroke_width=4))
            g.add(eg)
            self.earth[k] = eg
            if labels:
                out = (p - pt(*center))
                out = out / np.linalg.norm(out)
                t = T((tags or {}).get(k, k), th.SIZE_NOTE, th.TEXT, weight="BOLD")
                t.move_to(p + out * 0.78 + (pt(0, 0.0) if abs(out[0]) < 0.5 else pt(0, 0)))
                g.add(t)
                self.tag[k] = t
        if arrow:
            a0, a1 = math.radians(215), math.radians(240)
            pa = pt(center[0] + (rx + 0.22) * math.cos(a0), center[1] + (ry + 0.22) * math.sin(a0))
            pb = pt(center[0] + (rx + 0.22) * math.cos(a1), center[1] + (ry + 0.22) * math.sin(a1))
            g.add(Arrow(pa, pb, buff=0, color=th.EARTH, stroke_width=5, max_tip_length_to_length_ratio=0.5))
        self.group = g

    def pos(self, k):
        a = math.radians(self.POS[k])
        return pt(self.cx + self.rx * math.cos(a), self.cy + self.ry * math.sin(a))


# ======================================================================================================== 透明半球の道すじ＋ラベル（左に縦に並べて、引き出し線でつなぐ）
def hemi_paths(hv: "HemiView", items, x: float = 1.55, y0: float = 2.55, dy: float = 0.6, width: float = 5.0, show_dots: bool = True):
    """items: [(ラベル文字, 赤緯[°], 色)] を上から順に。各道すじ(南中点に点)と、左に並べたラベル＋引き出し線を作る。
    戻り値: (VGroup 全体, {ラベル文字: dict(path, dot, label, lead)})"""
    g = VGroup()
    parts = {}
    for i, (txt, dec, col) in enumerate(items):
        ln = hv.path(dec, col, width)
        mp = hv.point(dec, 0.0)
        dot = Dot(mp, radius=0.09, color=col)
        lab = T(txt, th.SIZE_NOTE, col, weight="BOLD").move_to(pt(x, y0 - i * dy))
        st = lab.get_right() + pt(0.12, 0)
        v = st - mp
        lead = Line(st, mp + v / np.linalg.norm(v) * 0.12, color=col, stroke_width=2.5)
        parts[txt] = dict(path=ln, dot=dot, label=lab, lead=lead)
        g.add(ln, lab, lead)
        if show_dots:
            g.add(dot)
    return g, parts

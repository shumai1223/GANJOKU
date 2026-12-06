"""A3 太陽の通り道・南中高度・昼の長さ（3D 透明半球）。
カメラ: 北側の上空から南を向いて半球を見る（東が左・西が右 = 南を向いた観測者と同じ並び）。南中高度を読むときだけ、真東の横から子午線面を正面に見る（角度を読むため）。
数値はすべて model/astro.py から（南中高度=90−緯度+赤緯）。
"""
import math
from manim import *
import numpy as np
from lib.base import SciScene
from lib import theme as th
from lib.text import T, Title
from lib.space import SpaceStage
from lib.skyview import az_dir
from model import astro as A

LAT = A.LAT_JAPAN
DAYS = [  # (名前, 赤緯, RGB 0-1, 表示色)
    ("春分・秋分", 0.0, (1.0, 0.85, 0.30), th.SUN),
    ("夏至", A.declination(90.0), (1.0, 0.50, 0.20), "#FF8A3D"),
    ("冬至", A.declination(270.0), (0.45, 0.85, 1.0), th.HINT),
]
RD = 1.0


def path_pts(dec, frac=1.0, n=120):
    """日の出から日の入りまでの道（半球上の点）。frac=0..1 は日の出からの進み具合。"""
    H0 = A.hour_angle_rise(LAT, dec)
    Hs = np.linspace(-H0, -H0 + 2 * H0 * frac, max(2, int(n * frac) + 2))
    return np.array([A.enu(LAT, dec, h) for h in Hs]) * RD


def sun_pos(dec, frac):
    H0 = A.hour_angle_rise(LAT, dec)
    return A.enu(LAT, dec, -H0 + 2 * H0 * frac) * RD


def culm_dir(dec):
    return A.enu(LAT, dec, 0.0)


class A3Path(SciScene):
    def construct(self):
        prog = [ValueTracker(0.0) for _ in DAYS]
        for i, p in enumerate(prog):
            self.track(f"道{i}", p, "inc")
        dome_a = ValueTracker(0.0)
        meas_a = [ValueTracker(0.0) for _ in DAYS]       # 南中高度の線と弧

        def draw(gl, cam, st):
            da = dome_a.get_value()
            if da > 0.01:
                disc = []
                for i in range(72):
                    t0, t1 = 2 * math.pi * i / 72, 2 * math.pi * (i + 1) / 72
                    disc.append([[0, 0, 0], [RD * math.cos(t0), RD * math.sin(t0), 0], [RD * math.cos(t1), RD * math.sin(t1), 0]])
                gl.mesh(np.array(disc), color=(0.20, 0.45, 0.30), alpha=0.50 * da)
                t = np.radians(np.linspace(0, 360, 181))
                gl.polyline(np.c_[RD * np.cos(t), RD * np.sin(t), 0 * t], color=(0.9, 0.95, 1.0), width=4, alpha=da)
                # 子午線（北−天頂−南）と東西線
                u = np.radians(np.linspace(0, 180, 91))
                gl.polyline(np.c_[0 * u, -RD * np.cos(u), RD * np.sin(u)] , color=(0.55, 0.85, 1.0), width=3, alpha=0.8 * da)
                gl.polyline(np.c_[RD * np.cos(u), 0 * u, RD * np.sin(u)], color=(0.75, 0.80, 0.95), width=2, alpha=0.4 * da)
                gl.sphere((0, 0, 0.0), 0.035, "planet", color=(1.0, 0.35, 0.35))
            for (name, dec, rgb, col), pr, ma in zip(DAYS, prog, meas_a):
                f = pr.get_value()
                if f > 1e-3:
                    gl.polyline(path_pts(dec, f), color=rgb, width=6, alpha=1.0)
                    gl.sphere(sun_pos(dec, f), 0.055, "sun", color=(1.0, 0.80, 0.28))
                m = ma.get_value()
                if m > 0.01:
                    cd = culm_dir(dec)
                    alt = A.culmination_altitude(LAT, dec)
                    gl.polyline(np.array([[0, 0, 0], cd * (RD + 0.12)]), color=rgb, width=4, alpha=m)
                    south = np.array([0, -1.0, 0]); up = np.array([0, 0, 1.0])
                    r = {0: 0.40, 1: 0.55, 2: 0.25}[DAYS.index((name, dec, rgb, col))]
                    t = np.radians(np.linspace(0, alt, 40))
                    gl.polyline(np.array([r * (math.cos(a) * south + math.sin(a) * up) for a in t]), color=rgb, width=5, alpha=m, depth=False)

        sx = ValueTracker(0.0)          # 画面の横ずらし（レンズシフト）。南中高度の板書の場所を空けるため
        st = SpaceStage(self, draw, az=90, el=24, dist=4.6, fov=36, target=(0, 0, 0.30), shift=(0.0, -0.02))
        st.view.add_updater(lambda m: setattr(st, "shift", (sx.get_value(), -0.02)))
        st.state_key = lambda: (tuple(round(p.get_value(), 3) for p in prog) + (round(dome_a.get_value(), 3), round(sx.get_value(), 4))
                                + tuple(round(m.get_value(), 3) for m in meas_a))

        title = Title("太陽の通り道")
        self.say("地面を、水平な円に。空を、半球に見立てて、太陽の通り道を描きます。")
        self.play(FadeIn(title), dome_a.animate.set_value(1.0), run_time=1.4)
        comp = [st.label(n, az_dir(a, 0.0) * 1.18, px=th.SIZE_BODY, color=th.WARN, hide_when_occluded=False)
                for n, a in (("北", 0.0), ("東", 90.0), ("南", 180.0), ("西", 270.0))]
        self.play(*[FadeIn(c) for c in comp], run_time=0.6)
        self.sync(freeze=True)

        calls = [
            ("春分・秋分の日、太陽は、真東から昇って、真西に沈みます。", "春分・秋分"),
            ("夏至の日は、真東より北寄りから昇り、高く、長い道を通って、北寄りに沈みます。", "夏至"),
            ("冬至の日は、真東より南寄りから昇り、低く、短い道を通って、南寄りに沈みます。", "冬至"),
        ]
        labs = []
        for i, (txt, nm) in enumerate(calls):
            self.say(txt)
            self.play(prog[i].animate.set_value(1.0), run_time=4.2, rate_func=linear)
            dec_i = DAYS[i][1]
            lab = st.label(nm, A.enu(LAT, dec_i, -62.0) * RD, offset=[(-1.15, -0.32), (-0.35, 0.55), (-1.0, -0.62)][i], px=th.SIZE_NOTE, color=DAYS[i][3], hide_when_occluded=False)
            labs.append(lab)
            self.play(FadeIn(lab), run_time=0.4)
            self.sync(freeze=True)

        # 日の出・日の入りの方位
        self.say("日の出の方位は、夏至は東より北寄り、冬至は南寄りです。春秋分は真東です。")
        rows = VGroup(*[T(f"{nm}　日の出 方位{A.sunrise_azimuth(LAT, dec):.1f}°", th.SIZE_NOTE, col)
                        for (nm, dec, rgb, col) in DAYS]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        rows.to_corner(UL, buff=0.35).shift(DOWN * 0.8)
        pan = RoundedRectangle(corner_radius=0.12, width=rows.width + 0.4, height=rows.height + 0.3, stroke_width=0,
                               fill_color="#000000", fill_opacity=0.55).move_to(rows)
        pan.qa_skip = True
        note_az = T("方位は北を0°として東回り", th.SIZE_NOTE, th.MUTED)
        note_az.next_to(pan, DOWN, buff=0.12, aligned_edge=LEFT)
        self.play(FadeIn(pan), FadeIn(rows), FadeIn(note_az), run_time=0.8)
        self.sync(freeze=True)
        self.play(FadeOut(pan), FadeOut(rows), FadeOut(note_az), *[FadeOut(l) for l in labs], *[FadeOut(c) for c in comp], run_time=0.6)

        # ---- 南中高度：真東の横から子午線面を見る ----
        self.say("次に、南中高度を調べます。真東の横から、南北の断面を見ましょう。")
        self.play(st.az.animate.set_value(0), st.el.animate.set_value(0.3), st.dist.animate.set_value(6.8), sx.animate.set_value(0.60), run_time=2.8, rate_func=smooth)
        sc = [st.label("南", az_dir(180, 0.0) * 1.22, px=th.SIZE_BODY, color=th.WARN, hide_when_occluded=False),
              st.label("北", az_dir(0, 0.0) * 1.22, px=th.SIZE_BODY, color=th.WARN, hide_when_occluded=False)]
        self.play(*[FadeIn(c) for c in sc], run_time=0.5)
        self.sync(freeze=True)
        # 計算の板書
        title2 = Title("南中高度")
        self.play(ReplacementTransform(title, title2), run_time=0.5)
        base = T("南中高度 ＝ 90° − 緯度 ＋ 赤緯", th.SIZE_BODY, th.TEXT)
        base.align_to([-6.8, 0, 0], LEFT).set_y(2.35)
        self.say("南中高度は、九十度ひく緯度、たす赤緯、で求めます。", "南中高度は、90度ひく緯度、たす赤緯、で求めます。")
        self.play(FadeIn(base), run_time=0.6)
        self.sync(freeze=True)
        eqs = []
        pos_end = []
        for i, (nm, dec, rgb, col) in enumerate(DAYS):
            alt = A.culmination_altitude(LAT, dec)
            sign = "＋" if dec >= 0 else "−"
            if i == 0:
                s = f"春秋分　90−{LAT:g}＋0 ＝ {alt:g}°"
            else:
                s = f"{nm}　90−{LAT:g}{sign}{abs(dec):g} ＝ {alt:.1f}°"
            eq = T(s, th.SIZE_BODY, col)
            eq.align_to([-6.8, 0, 0], LEFT).set_y(1.55 - 0.8 * i)
            eqs.append(eq)
        for i, (nm, dec, rgb, col) in enumerate(DAYS):
            alt = A.culmination_altitude(LAT, dec)
            self.say(f"{nm}の南中高度は、{alt:.1f}度です。" if i else f"春分・秋分の南中高度は、{alt:g}度です。")
            cd = culm_dir(dec)
            lab = st.label(f"{alt:g}°" if i == 0 else f"{alt:.1f}°", cd * (RD + 0.3), offset=(0.0, 0.0), px=th.SIZE_NOTE, color=col, hide_when_occluded=False)
            self.play(meas_a[i].animate.set_value(1.0), FadeIn(eqs[i]), FadeIn(lab), run_time=1.0)
            labs.append(lab)
            self.sync(freeze=True)
        self.say("夏は高く、冬は低い。春分と秋分は、その間です。")
        self.sync(freeze=True)
        self.play(*[FadeOut(m) for m in eqs + [base] + labs + sc], FadeOut(title2), *[m.animate.set_value(0.0) for m in meas_a], run_time=0.7)

        # ---- 昼の長さ・方位の表（計算から）----
        self.play(FadeOut(st.view), run_time=0.4)
        self.remove(st.view)
        head = Title("昼の長さと日の出の方位（北緯36°）")
        hdr = ["", "昼の長さ", "日の出", "日の入り"]
        xs = [-4.9, -1.5, 1.7, 5.0]
        grid = VGroup()
        for x, h in zip(xs, hdr):
            grid.add(T(h, th.SIZE_BODY, th.MUTED).move_to([x, 2.15, 0]))
        for r, (nm, dec, rgb, col) in enumerate(DAYS):
            y = 1.15 - 0.95 * r
            dl = A.day_length(LAT, dec)
            cells = [nm, f"{dl:.1f}時間", f"{A.sunrise_time(LAT, dec):.1f}時ごろ" if False else f"方位{A.sunrise_azimuth(LAT, dec):.1f}°",
                     f"方位{A.sunset_azimuth(LAT, dec):.1f}°"]
            for x, c in zip(xs, cells):
                grid.add(T(c, th.SIZE_BODY, col if x == xs[0] else th.TEXT, weight="BOLD" if x == xs[0] else "NORMAL").move_to([x, y, 0]))
        self.say("昼の長さは、春秋分で十二時間、夏至は約十四・四時間、冬至は約九・六時間です。", "昼の長さは、春秋分で12時間、夏至は約14.4時間、冬至は約9.6時間です。")
        self.play(FadeIn(head), LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in grid], lag_ratio=0.05), run_time=2.0)
        foot = T("大気による光の曲がりは、無視しています", th.SIZE_NOTE, th.MUTED).move_to([0, -2.0, 0])
        self.play(FadeIn(foot), run_time=0.4)
        self.sync(freeze=True)
        self.play(FadeOut(grid), FadeOut(head), FadeOut(foot), run_time=0.5)

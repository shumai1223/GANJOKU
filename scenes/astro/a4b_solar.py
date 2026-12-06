"""A4b-1 日食のしくみ（3D）。皆既日食と金環日食。
カメラ: 太陽・月・地球をつなぐ線を、少し上の横から（az=-90, el=14）。本影・半影の円錐の形を読むため。
太陽は左の遠く（図の外）。大きさ・距離の比は model.astro.EclipseGeom（教科書の模式図）。
"""
import math
from manim import *
import numpy as np
from lib.base import SciScene
from lib import theme as th
from lib.text import T, Title
from lib.space import SpaceStage
from lib.gl3d import rot_z
from lib import astro3d as G
from lib.ecl3d import cone_mesh, circle_pts
from model import astro as A

EG_T, EG_A = A.ECLIPSE_TOTAL, A.ECLIPSE_ANNULAR
K = 1.15 / EG_T.Re                  # 地球の半径を 1.15 に
RE, RM = EG_T.Re * K, EG_T.Rm * K
XE = 4.0                            # 地球の中心 x
SUN_DIR = np.array([-1.0, 0.0, 0.0])
UMB_C, PEN_C, ANT_C = (0.62, 0.38, 1.0), (0.62, 0.78, 1.0), (1.0, 0.62, 0.25)


def geom_for(d_model):
    return A.EclipseGeom(Rs=EG_T.Rs, Rm=EG_T.Rm, Re=EG_T.Re, D=EG_T.D, d=d_model)


class A4bSolar(SciScene):
    def construct(self):
        dm = ValueTracker(EG_T.d)          # 月–地球の距離（模式図の単位）
        a_pen = ValueTracker(0.0)
        a_umb = ValueTracker(0.0)
        a_ant = ValueTracker(0.0)
        a_ring = ValueTracker(0.0)
        self.track("月-地球の距離d", dm, "inc") if False else None

        def xm():
            return XE - dm.get_value() * K

        def draw(gl, cam, st):
            G.draw_bg_stars(gl)
            g = geom_for(dm.get_value())
            x_m = xm()
            gl.sphere((XE, 0, 0), RE, "earth", model_rot=rot_z(40.0), sun_dir=SUN_DIR, texture=G.EARTH_TEX, ambient=0.12)
            gl.sphere((x_m, 0, 0), RM, "moon", sun_dir=SUN_DIR, ambient=0.05)
            u = np.array([1.0, 0, 0])
            c_m = np.array([x_m, 0, 0])
            lu = g.umbra_len * K
            ratio_u = (g.Rs - g.Rm) / g.D
            ratio_p = (g.Rs + g.Rm) / g.D
            reach = (XE - x_m) + 0.9
            # 注意: 半透明メッシュは、内側（本影）→外側（半影）の順に描く（逆だと半影に隠れて本影が消える）
            if a_umb.get_value() > 0.01:
                gl.mesh(cone_mesh(c_m, u, RM, 0.0, lu), color=UMB_C, alpha=0.8 * a_umb.get_value())
                for sz in (1, -1):
                    gl.polyline(np.array([c_m + np.array([0, 0, sz * RM]), c_m + u * lu]), color=UMB_C, width=4, alpha=a_umb.get_value())
            if a_ant.get_value() > 0.01:        # 本影の先端より先：反本影（金環が見える範囲）
                la = reach - lu
                if la > 0:
                    gl.mesh(cone_mesh(c_m + u * lu, u, 0.0, la * ratio_u, la), color=ANT_C, alpha=0.4 * a_ant.get_value())
                    for sz in (1, -1):
                        gl.polyline(np.array([c_m + u * lu, c_m + u * reach + np.array([0, 0, sz * la * ratio_u])]), color=ANT_C, width=3, alpha=0.9 * a_ant.get_value())
            if a_pen.get_value() > 0.01:
                gl.mesh(cone_mesh(c_m, u, RM, RM + reach * ratio_p, reach), color=PEN_C, alpha=0.17 * a_pen.get_value())
                for sz in (1, -1):
                    gl.polyline(np.array([c_m + np.array([0, 0, sz * RM]), c_m + u * reach + np.array([0, 0, sz * (RM + reach * ratio_p)])]),
                                color=PEN_C, width=3, alpha=0.85 * a_pen.get_value())
            if a_ring.get_value() > 0.01:       # 地球表面に当たる本影・半影の断面
                xs = XE - RE * 0.97
                t_u = xs - x_m
                r_pen = RM + t_u * ratio_p
                gl.polyline(circle_pts((xs, 0, 0), u, r_pen), color=PEN_C, width=5, alpha=0.9 * a_ring.get_value(), closed=True)
                r_u = RM - t_u * ratio_u
                if r_u > 0:
                    gl.polyline(circle_pts((xs, 0, 0), u, max(r_u, 0.03)), color=UMB_C, width=7, alpha=a_ring.get_value(), closed=True)
                else:
                    gl.polyline(circle_pts((xs, 0, 0), u, min(-r_u, 0.6) + 0.03), color=ANT_C, width=7, alpha=a_ring.get_value(), closed=True)

        st = SpaceStage(self, draw, az=-90, el=12, dist=11.0, fov=36, target=(-0.2, 0, 0), shift=(0.0, 0.04))
        st.state_key = lambda: (round(dm.get_value(), 4), round(a_pen.get_value(), 3), round(a_umb.get_value(), 3),
                                round(a_ant.get_value(), 3), round(a_ring.get_value(), 3))
        st.occluders = [(lambda: (XE, 0, 0), RE), (lambda: (xm(), 0, 0), RM)]

        # ========== 1. 日食とは ==========
        title = Title("日食のしくみ")
        self.say("太陽、月、地球が、この順に、一直線に並ぶことがあります。")
        sun_hint = T("◀ 太陽（遠くにあります）", th.SIZE_NOTE, th.SUN).move_to([-4.9, 2.55, 0])
        moon_lab = st.label("月", lambda: np.array([xm(), 0, 0]), offset=(0.0, 0.9), color=th.MOON, hide_when_occluded=False)
        earth_lab = st.label("地球", np.array([XE, 0, 0]), offset=(0.0, 1.85), color=th.EARTH, hide_when_occluded=False)
        self.play(FadeIn(title), FadeIn(sun_hint), FadeIn(moon_lab), FadeIn(earth_lab), run_time=1.0)
        self.sync(freeze=True)
        self.say("このときの月は、太陽と同じ向きにある、新月です。")
        nm = T("新月のとき", th.SIZE_BODY, th.MOON).move_to([-4.0, -1.55, 0])
        self.play(FadeIn(nm), run_time=0.5)
        self.sync(freeze=True)
        self.say("月が、太陽の光をさえぎって、地球に影ができます。")
        self.play(a_pen.animate.set_value(1.0), a_umb.animate.set_value(1.0), run_time=1.6)
        pen_lab = st.label("半影", lambda: np.array([xm() + 2.4, 0, 0.7]), offset=(0.0, 0.5), color="#C4CEE6", hide_when_occluded=False)
        umb_lab = st.label("本影", lambda: np.array([xm() + 2.2, 0, -0.3]), offset=(0.0, -0.55), color="#B58CFF", hide_when_occluded=False)
        self.play(FadeIn(pen_lab), FadeIn(umb_lab), run_time=0.6)
        self.sync(freeze=True)

        self.say("本影の中では、太陽が完全にかくれます。皆既日食です。")
        self.play(a_ring.animate.set_value(1.0), run_time=0.8)
        spot = st.label("皆既日食", np.array([XE - RE, 0, 0]), offset=(-1.6, -1.2), color="#B58CFF", hide_when_occluded=False)
        self.play(FadeIn(spot), run_time=0.5)
        self.sync(freeze=True)
        self.say("半影の中では、太陽の一部だけがかくれます。部分日食です。")
        spot2 = st.label("部分日食", np.array([XE - RE, 0.0, 0.95]), offset=(-1.6, 0.55), color="#C4CEE6", hide_when_occluded=False)
        self.play(FadeIn(spot2), run_time=0.5)
        self.sync(freeze=True)
        self.say("本影の先端は、地球の表面で、ほんの小さな点です。皆既日食が見える場所は、せまいのです。")
        self.sync(freeze=True)
        self.play(FadeOut(nm), FadeOut(spot), FadeOut(spot2), run_time=0.4)

        # ========== 2. 金環日食 ==========
        self.play(FadeOut(title), run_time=0.3)
        title2 = Title("金環日食")
        self.say("月と地球の距離は、いつも同じではありません。月が遠いときは、どうなるでしょう。")
        self.play(FadeIn(title2), run_time=0.5)
        self.sync(freeze=True)
        self.say("月が遠いと、本影の先端が、地球に届きません。")
        self.play(dm.animate.set_value(EG_A.d), a_ant.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        ant = st.label("反本影", lambda: np.array([XE - 2.4, 0, 0.0]), offset=(0.0, 0.85), color="#FFB04D", hide_when_occluded=False)
        self.play(FadeIn(ant), run_time=0.5)
        self.sync(freeze=True)
        self.say("本影の先の、広がった部分に入ると、月が太陽より小さく見えます。")
        spot3 = st.label("金環日食", np.array([XE - RE, 0, 0]), offset=(-1.6, -1.2), color="#FFB04D", hide_when_occluded=False)
        self.play(FadeIn(spot3), run_time=0.5)
        self.sync(freeze=True)
        self.say("月のまわりに、太陽が、細い輪のように残ります。金環日食です。")
        self.sync(freeze=True)
        kind = A.ECLIPSE_ANNULAR.kind()
        self.say("月が近いと皆既日食、遠いと金環日食になります。")
        rule = T("月が近い → 皆既日食　　月が遠い → 金環日食", th.SIZE_BODY, th.OK).move_to([0, -2.05, 0])
        self.play(FadeIn(rule), run_time=0.6)
        self.sync(freeze=True)
        self.play(FadeOut(rule), FadeOut(spot3), FadeOut(ant), FadeOut(pen_lab), FadeOut(umb_lab), FadeOut(title2), run_time=0.5)

        # ========== 3. まとめ ==========
        self.play(FadeOut(st.view), FadeOut(sun_hint), FadeOut(moon_lab), FadeOut(earth_lab), run_time=0.5)
        self.remove(st.view)
        head = Title("日食のまとめ")
        self.play(FadeIn(head), run_time=0.4)
        rows = [("起こる月", "新月（太陽・月・地球の順）"),
                ("日食の種類", "皆既・金環・部分"),
                ("見える場所", "地球上のせまい範囲だけ"),
                ("太陽の欠け方", "西側（右）から欠け始める")]
        grid = VGroup()
        for r, (a, b) in enumerate(rows):
            y = 1.7 - r * 1.0
            grid.add(T(a, th.SIZE_BODY, th.MUTED).move_to([-4.6, y, 0]))
            grid.add(T(b, th.SIZE_BODY, th.TEXT, weight="BOLD").move_to([1.9, y, 0]))
        self.say("日食は、新月のときに起こります。見える場所は、せまい範囲です。")
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.12) for m in grid], lag_ratio=0.12), run_time=2.0)
        self.sync(freeze=True)
        self.say("月は西から東へ動くので、太陽は、西側、右側から欠け始めます。")
        self.sync(freeze=True)
        self.play(FadeOut(grid), FadeOut(head), run_time=0.5)

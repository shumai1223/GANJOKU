"""A6 太陽のつくりと黒点（3D）。
カメラ: 地球から太陽を見る向き（北が上・東が左・西が右の「空の向き」）。az=-90, el=0。黒点が周辺で細くなる→球体、黒点が動く→自転、を読むため。
太陽の自転は、見かけ上、黒点が東（左）から西（右）へ動く。
"""
import math
from manim import *
import numpy as np
from lib.base import SciScene
from lib import theme as th
from lib.text import T, Title
from lib.space import SpaceStage
from lib import astro3d as G
from model import astro as A
from model import astro_prob_x2 as P

R_S = 1.7
SPOTS = [(14.0, -52.0, 0.17), (11.0, -30.0, 0.12), (-12.0, -8.0, 0.15), (18.0, 20.0, 0.10), (-8.0, 40.0, 0.13)]
RATE = 12.0        # 見た目の自転 [deg/s]（実際の速さではない。fps に依存しない）


def sph(lat, lon, R=R_S):
    la, lo = math.radians(lat), math.radians(lon)
    return R * np.array([math.cos(la) * math.sin(lo), -math.cos(la) * math.cos(lo), math.sin(la)])


def disc_on_sphere(c, r, R=R_S, n=24):
    """球面の点 c に接する、半径 r の円盤（三角形の扇）。"""
    nrm = c / np.linalg.norm(c)
    a = np.cross(nrm, [0, 0, 1.0]); a /= np.linalg.norm(a)
    b = np.cross(nrm, a)
    ctr = nrm * R * 1.004
    t = np.linspace(0, 2 * math.pi, n + 1)
    ring = ctr[None, :] + r * (np.cos(t)[:, None] * a[None, :] + np.sin(t)[:, None] * b[None, :])
    ring = ring / np.linalg.norm(ring, axis=1)[:, None] * R * 1.004
    return np.array([[ctr, ring[i], ring[i + 1]] for i in range(n)])


class A6Sun(SciScene):
    def construct(self):
        rot = ValueTracker(0.0)
        rate = {"v": 0.0}
        self.track("太陽の自転角", rot, "inc")
        a_prom = ValueTracker(0.0)
        a_cor = ValueTracker(0.0)
        a_spot = ValueTracker(0.0)
        a_mark = ValueTracker(0.0)
        rng = np.random.default_rng(7)
        cor_lines = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.18, 0.5)) for _ in range(54)]
        proms = [(200.0, 0.55, 0.30), (320.0, 0.40, 0.22)]       # (角度[°], 高さ, 幅)

        def draw(gl, cam, st):
            G.draw_bg_stars(gl)
            if a_cor.get_value() > 0.01:
                for ang, ln in cor_lines:
                    d = np.array([math.cos(ang), 0.0, math.sin(ang)])
                    gl.polyline(np.array([d * R_S * 1.02, d * R_S * (1.02 + ln)]), color=(0.92, 0.94, 1.0), width=3, alpha=0.5 * a_cor.get_value() * (1.0 - 0.4 * ln))
            gl.sphere((0, 0, 0), R_S, "sun", color=(1.0, 0.78, 0.26))
            if a_prom.get_value() > 0.01:
                for ang, h, w in proms:
                    t0 = math.radians(ang)
                    base = np.array([math.cos(t0), 0.0, math.sin(t0)])
                    tan = np.array([-math.sin(t0), 0.0, math.cos(t0)])
                    ts = np.linspace(0, math.pi, 28)
                    pts = [(base * (R_S * 0.99 + h * R_S * math.sin(t)) + tan * (w * R_S * (math.cos(t) * 1.0))) for t in ts]
                    gl.polyline(np.array(pts), color=(1.0, 0.35, 0.20), width=9, alpha=0.95 * a_prom.get_value())
            if a_spot.get_value() > 0.01:
                al = a_spot.get_value()
                for lat, lon0, r in SPOTS:
                    lon = lon0 + rot.get_value()
                    lon = (lon + 180.0) % 360.0 - 180.0
                    if abs(lon) < 88.0:
                        c = sph(lat, lon)
                        gl.mesh(disc_on_sphere(c, r * 1.9), color=(0.55, 0.25, 0.08), alpha=0.9 * al)
                        gl.mesh(disc_on_sphere(c, r), color=(0.06, 0.03, 0.02), alpha=0.98 * al)

        st = SpaceStage(self, draw, az=-90, el=0, dist=10.5, fov=36, shift=(-0.25, 0.03))
        st.state_key = lambda: (round(rot.get_value(), 3), round(a_prom.get_value(), 3), round(a_cor.get_value(), 3), round(a_spot.get_value(), 3))
        st.occluders = [(lambda: (0, 0, 0), R_S)]
        rot.add_updater(lambda m, dt: m.increment_value(rate["v"] * dt))
        self.add(rot)

        title = Title("太陽のつくり")
        self.say("太陽は、自分で光を出している天体です。恒星といいます。")
        self.play(FadeIn(title), run_time=0.8)
        sun_lab = st.label("太陽", np.array([0, 0, 0]), offset=(0, 0), px=th.SIZE_BODY, color="#3A2A00", backing=False, hide_when_occluded=False)
        self.play(FadeIn(sun_lab), run_time=0.4)
        self.sync(freeze=True)
        self.say("おもに、水素などの気体でできています。表面の温度は、約6000℃です。")
        t1 = T("表面の温度：約6000℃", th.SIZE_BODY, th.SUN).move_to([4.5, 1.6, 0])
        t2 = T("内部のほうが、温度が高い", th.SIZE_BODY, th.TEXT).move_to([4.5, 0.7, 0])
        self.play(FadeIn(t1), run_time=0.5)
        self.sync(freeze=True)
        self.say("内部の温度は、表面よりも、ずっと高くなっています。")
        self.play(FadeIn(t2), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(sun_lab), FadeOut(t1), FadeOut(t2), run_time=0.4)

        # ---- 表面のようす ----
        self.say("太陽の表面には、黒い点が見えます。黒点です。")
        self.play(a_spot.animate.set_value(1.0), run_time=1.0)
        l_spot = st.label("黒点", lambda: sph(-12.0, -8.0 + rot.get_value()), offset=(0.0, -0.5), color=th.TEXT, hide_when_occluded=False)
        self.play(FadeIn(l_spot), run_time=0.4)
        self.sync(freeze=True)
        self.say("黒点は、まわりより温度が低い、約4000℃の部分です。だから、黒く見えます。")
        s1 = T("黒点：約4000℃（まわりより低温）", th.SIZE_BODY, th.WARN).move_to([4.0, 1.4, 0])
        self.play(FadeIn(s1), run_time=0.5)
        self.sync(freeze=True)
        self.say("縁には、炎のような形の、濃いガスが見られます。プロミネンス、紅炎です。")
        self.play(a_prom.animate.set_value(1.0), run_time=1.0)
        l_prom = st.label("プロミネンス（紅炎）", lambda: np.array([math.cos(math.radians(200)) * R_S * 1.55, 0, math.sin(math.radians(200)) * R_S * 1.55]),
                          offset=(-0.2, -0.45), color="#FF7A5C", hide_when_occluded=False)
        self.play(FadeIn(l_prom), run_time=0.4)
        self.sync(freeze=True)
        self.say("さらに外側に、うすいガスの層が広がっています。コロナです。")
        self.play(a_cor.animate.set_value(1.0), run_time=1.2)
        l_cor = st.label("コロナ", np.array([R_S * 1.6 * math.cos(math.radians(15)), 0, R_S * 1.6 * math.sin(math.radians(15))]), offset=(0.75, 0.0), color="#DCE4FF", hide_when_occluded=False)
        self.play(FadeIn(l_cor), run_time=0.4)
        self.sync(freeze=True)
        self.say("コロナは、ふだんは明るくて見えません。皆既日食のときに、観察できます。")
        self.sync(freeze=True)
        self.play(FadeOut(l_prom), FadeOut(l_cor), FadeOut(s1), a_prom.animate.set_value(0.0), a_cor.animate.set_value(0.0), run_time=0.8)

        # ---- 自転 ----
        self.play(FadeOut(title), run_time=0.3)
        title2 = Title("黒点の動きと太陽の自転")
        self.say("黒点を、毎日観察すると、少しずつ動いていきます。")
        self.play(FadeIn(title2), run_time=0.5)
        nm = T("北が上（空の向き）", th.SIZE_NOTE, th.MUTED).move_to([4.3, 2.5, 0])
        lw = st.label("東", np.array([-R_S * 1.3, 0, 0]), offset=(0.0, 0.0), px=th.SIZE_BODY, color=th.WARN, hide_when_occluded=False)
        le = st.label("西", np.array([R_S * 1.3, 0, 0]), offset=(0.0, 0.0), px=th.SIZE_BODY, color=th.WARN, hide_when_occluded=False)
        self.play(FadeIn(nm), FadeIn(lw), FadeIn(le), run_time=0.5)
        self.sync(freeze=True)
        rate["v"] = RATE
        self.say("黒点は、東から西へ、動いています。これは、太陽が自転しているからです。")
        self.play(Wait(4.2))
        self.sync(freeze=True)
        rate["v"] = 0.0
        self.say("自転の周期は、約25日から30日です。ゆっくり、回っています。")
        p = T("自転の周期：約25〜30日", th.SIZE_BODY, th.TEXT).move_to([4.2, 1.2, 0])
        self.play(FadeIn(p), run_time=0.5)
        self.sync(freeze=True)
        rate["v"] = RATE
        self.say("黒点が、中央から縁に近づくと、横に細くなって見えます。")
        self.play(Wait(5.0))
        self.sync(freeze=True)
        rate["v"] = 0.0
        self.say("これは、太陽が丸い、球形だからです。円盤なら、形は変わりません。")
        q = T("縁で細くなる ＝ 太陽は球形", th.SIZE_BODY, th.OK).move_to([4.0, 0.1, 0])
        self.play(FadeIn(q), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(p), FadeOut(q), FadeOut(nm), FadeOut(lw), FadeOut(le), FadeOut(l_spot), FadeOut(title2), run_time=0.5)

        # ---- 太陽の像が動くわけ（地球の自転） ----
        title3 = Title("太陽の像が動くわけ")
        self.say("天体望遠鏡で、太陽の像を、記録用紙に映します。しばらくすると、像は、円からずれていきます。")
        self.play(FadeOut(st.view), run_time=0.4)
        self.remove(st.view)
        self.play(FadeIn(title3), run_time=0.4)
        paper = Circle(radius=1.5, stroke_width=4, stroke_color="#B4BED2").move_to([-2.4, 0.2, 0])
        img = Circle(radius=1.5, stroke_width=0, fill_color=th.SUN, fill_opacity=0.9).move_to([-2.4, 0.2, 0])
        self.play(FadeIn(paper), FadeIn(img), run_time=0.6)
        self.play(img.animate.shift(LEFT * 2.6), run_time=3.0, rate_func=linear)
        arrow = Arrow([-1.4, -1.55, 0], [-3.2, -1.55, 0], color="#FFA25A", buff=0, stroke_width=8)
        al = T("西へ動く（図で左向き）", th.SIZE_NOTE, "#FFA25A").move_to([-2.4, -2.05, 0])
        self.play(FadeIn(arrow), FadeIn(al), run_time=0.5)
        self.sync(freeze=True)
        self.say("これは、地球が、西から東へ自転しているからです。太陽の像は、東から西へ動きます。")
        r1 = T("地球が自転：西 → 東", th.SIZE_BODY, th.EARTH).move_to([3.3, 1.5, 0])
        r2 = T("太陽の像：東 → 西", th.SIZE_BODY, th.SUN).move_to([3.3, 0.6, 0])
        self.play(FadeIn(r1), FadeIn(r2), run_time=0.6)
        self.sync(freeze=True)
        self.say("地球は、24時間で360度回ります。1分では0.25度、2分では0.5度です。")
        deg2 = P.earth_rotation_deg(2.0)
        r3 = T(f"360° ÷ 24時間 ＝ 15°/時 → 2分で {deg2:g}°", th.SIZE_BODY, th.WARN).move_to([3.3, -0.6, 0])
        self.play(FadeIn(r3), run_time=0.6)
        self.sync(freeze=True)
        self.play(FadeOut(r1), FadeOut(r2), FadeOut(r3), FadeOut(paper), FadeOut(img), FadeOut(arrow), FadeOut(al), run_time=0.5)
        self.say("安全のために、望遠鏡で太陽を直接見ては、いけません。目をいためます。")
        wn = T("太陽は、直接見ない（投影板に映して観察する）", th.SIZE_BODY, th.NG).move_to([0, 0.4, 0])
        self.play(FadeIn(wn), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(wn), FadeOut(title3), run_time=0.5)

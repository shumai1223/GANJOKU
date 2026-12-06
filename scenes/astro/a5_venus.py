"""A5 金星の公転と見え方（3D）。
カメラ: 北極の真上（el=89°）。金星が地球より内側を反時計回りに回り、地球から見る向き（太陽の東か西か）と満ち欠けが決まる様子を読むため。
右に「地球から見た金星」（形と大きさ）。数値は model.astro.venus_state / model.astro_prob_x2.venus_info。
"""
import math
from manim import *
import numpy as np
from lib.base import SciScene
from lib import theme as th
from lib.text import T, Title
from lib.space import SpaceStage
from lib import astro3d as G
from lib.astro2d_x2 import venus_disc
from model import astro as A
from model import astro_prob_x2 as P

R_E, R_V = 2.3, 2.3 * A.VENUS_A
PHI_E = 270.0                       # 地球は図の下（問題集の図と同じ向き）
SUN_R, E_R, V_R = 0.42, 0.26, 0.20
VENUS_RGB = (1.0, 0.62, 0.26)


def pos(R, phi):
    t = math.radians(phi)
    return R * np.array([math.cos(t), math.sin(t), 0.0])


def size_r(info, k=0.26):
    return min(k * info["size"], 1.0)


class A5Venus(SciScene):
    def construct(self):
        phiV = ValueTracker(90.0)        # 外合の位置から。反時計回りに増える
        self.track("金星の公転角", phiV, "inc")
        a_line = ValueTracker(0.0)       # 地球→金星 / 地球→太陽 の線
        a_tan = ValueTracker(0.0)        # 最大離角の接線と直角

        def draw(gl, cam, st):
            G.draw_bg_stars(gl)
            t = np.radians(np.linspace(0, 360, 360, endpoint=False))
            for R, col in ((R_E, (0.45, 0.62, 1.0)), (R_V, (1.0, 0.72, 0.4))):
                gl.polyline(np.c_[R * np.cos(t), R * np.sin(t), 0 * t], color=col, width=3, alpha=0.8, closed=True)
            G.draw_sun(gl, SUN_R)
            ep = pos(R_E, PHI_E)
            vp = pos(R_V, phiV.get_value())
            gl.sphere(ep, E_R, "earth", model_rot=np.eye(4), sun_dir=-ep, texture=G.EARTH_TEX, ambient=0.12)
            gl.sphere(vp, V_R, "planet", color=VENUS_RGB, sun_dir=-vp, ambient=0.06)
            if a_line.get_value() > 0.01:
                al = a_line.get_value()
                gl.polyline(np.array([ep, vp]), color=(1, 1, 1), width=4, alpha=0.9 * al)
                gl.polyline(np.array([ep, (0, 0, 0)]), color=(1.0, 0.85, 0.3), width=3, alpha=0.7 * al)
            if a_tan.get_value() > 0.01:       # 金星→太陽 の線（最大離角では 地球–金星 と 直角）
                gl.polyline(np.array([vp, (0, 0, 0)]), color=(1.0, 0.6, 0.3), width=3, alpha=0.8 * a_tan.get_value())
                u1 = (ep - vp); u1 /= np.linalg.norm(u1)
                u2 = -vp; u2 /= np.linalg.norm(u2)
                k = 0.2
                gl.polyline(np.array([vp + u1 * k, vp + (u1 + u2) * k, vp + u2 * k]), color=(1, 1, 1), width=3, alpha=a_tan.get_value())

        st = SpaceStage(self, draw, az=-90, el=89, dist=12.0, fov=36, shift=(-0.2, 0.09))
        st.state_key = lambda: (round(phiV.get_value(), 3), round(a_line.get_value(), 3), round(a_tan.get_value(), 3))
        st.occluders = []

        def info():
            return P.venus_info(PHI_E, phiV.get_value() % 360)

        PC = [5.3, 1.8, 0]
        disc = always_redraw(lambda: venus_disc(info(), size_r(info()), PC))
        def star_text():
            i = info()
            if not i["visible"]:
                return "見えない（太陽の近すぎ）"
            return {"よいの明星": "よいの明星（夕方・西）", "明けの明星": "明けの明星（明け方・東）"}[i["star"]]
        lab = always_redraw(lambda: T(star_text(), th.SIZE_NOTE, th.WARN if info()["visible"] else th.MUTED).move_to([4.9, 0.55, 0]))
        cap = T("地球から見た金星", th.SIZE_NOTE, th.MUTED).move_to([5.0, 3.0, 0])

        title = Title("金星の公転と見え方")
        self.say("金星は、地球より内側の軌道を、回っています。")
        sun_lab = st.label("太陽", np.array([0, 0, 0]), offset=(0.0, 0.6), color=th.SUN, hide_when_occluded=False)
        earth_lab = st.label("地球", lambda: pos(R_E, PHI_E), offset=(-0.75, 0.05), color=th.EARTH, hide_when_occluded=False)
        ven_lab = st.label("金星", lambda: pos(R_V, phiV.get_value()), offset=(0.0, 0.5), color=th.VENUS, hide_when_occluded=False)
        self.play(FadeIn(title), FadeIn(sun_lab), FadeIn(earth_lab), FadeIn(ven_lab), run_time=0.9)
        self.sync(freeze=True)
        self.say("公転周期は、約0.62年。地球より速く回っています。向きは、反時計回りです。")
        self.play(phiV.animate.set_value(90.0 + 150.0), run_time=3.6, rate_func=smooth)
        self.sync(freeze=True)
        self.say("そのため、地球から見ると、金星は、いつも太陽の近くにしか見えません。")
        self.play(phiV.animate.set_value(90.0 + 360.0), run_time=4.0, rate_func=smooth)     # 一周して外合へ
        self.sync(freeze=True)

        self.say("金星の位置で、地球から見た形と大きさが変わります。右の図を見ましょう。")
        self.play(FadeIn(cap), FadeIn(disc), FadeIn(lab), a_line.animate.set_value(1.0), run_time=0.9)
        self.sync(freeze=True)

        def go(target_phi, text_say, secs=2.6):
            cur = phiV.get_value()
            tgt = math.ceil((cur - target_phi) / 360.0 - 1e-9) * 360.0 + target_phi
            if tgt - cur > 1e-6:
                self.play(phiV.animate.set_value(tgt), run_time=secs, rate_func=smooth)
            if text_say:
                self.say(text_say)

        # 外合 → よいの明星(東最大離角) → 内合 → 明けの明星(西最大離角)
        e_phi = P.venus_tangent_phi(PHI_E, east=True)
        w_phi = P.venus_tangent_phi(PHI_E, east=False)
        self.say("外合です。太陽の向こう側にあるので、丸く見えますが、遠いので小さいです。")
        i0 = info()
        n0 = T(f"丸い・小さい（地球まで約{i0['dist']:.2f}）", th.SIZE_NOTE, th.TEXT).move_to([4.9, -0.2, 0])
        self.play(FadeIn(n0), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(n0), run_time=0.3)

        go(e_phi, "")
        self.play(a_tan.animate.set_value(1.0), run_time=0.6)
        ie = info()
        self.say("地球から引いた線が軌道に接するとき、離角が最大です。太陽の東側で、よいの明星です。")
        ne = T(f"半月・夕方の西の空　離角約{ie['elong']:.0f}°", th.SIZE_NOTE, th.TEXT).move_to([4.5, -0.2, 0])
        self.play(FadeIn(ne), run_time=0.5)
        self.sync(freeze=True)
        self.say("このとき、地球・金星・太陽の角は直角です。最大離角は、約46度になります。")
        self.sync(freeze=True)
        self.play(FadeOut(ne), a_tan.animate.set_value(0.0), run_time=0.4)

        go(PHI_E, "")
        ii = info()
        self.say("内合です。一番大きく見えますが、光る面が反対側なので、ほとんど見えません。")
        ni = T(f"大きい・ほぼ見えない（地球まで約{ii['dist']:.2f}）", th.SIZE_NOTE, th.TEXT).move_to([4.2, -0.2, 0])
        self.play(FadeIn(ni), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(ni), run_time=0.3)

        go(w_phi, "")
        self.play(a_tan.animate.set_value(1.0), run_time=0.6)
        iw = info()
        self.say("太陽の西側の最大離角は、明けの明星です。明け方の東の空に、半月の形で見えます。")
        nw = T(f"半月・明け方の東の空　離角約{abs(iw['elong']):.0f}°", th.SIZE_NOTE, th.TEXT).move_to([4.2, -0.2, 0])
        self.play(FadeIn(nw), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(nw), a_tan.animate.set_value(0.0), run_time=0.4)

        self.say("金星が内合に近づくほど、大きく見えて、細い三日月の形になります。")
        self.sync(freeze=True)
        for m in (disc, lab):
            m.clear_updaters()
        # ---- まとめ ----
        self.play(FadeOut(disc), FadeOut(lab), FadeOut(cap), FadeOut(title), FadeOut(sun_lab), FadeOut(earth_lab), FadeOut(ven_lab),
                  FadeOut(st.view), run_time=0.6)
        self.remove(st.view)
        head = Title("金星の見え方のまとめ")
        self.play(FadeIn(head), run_time=0.4)
        rows = [("", "位置", "形", "大きさ"),
                ("よいの明星", "太陽の東側", "右側が光る", "夕方・西の空"),
                ("明けの明星", "太陽の西側", "左側が光る", "明け方・東の空"),
                ("内合に近い", "地球に近い", "三日月（細い）", "大きい"),
                ("外合に近い", "地球から遠い", "丸い", "小さい")]
        grid = VGroup()
        xs = [-5.0, -1.7, 1.5, 4.9]
        for r, row in enumerate(rows):
            y = 2.25 - r * 0.85
            for c, (x, v) in enumerate(zip(xs, row)):
                col = th.MUTED if (r == 0 or c == 0) else th.TEXT
                grid.add(T(v, th.SIZE_BODY if True else 34, col, weight="BOLD" if c == 0 and r else "NORMAL").move_to([x, y, 0]))
        self.say("まとめです。東側はよいの明星、西側は明けの明星。近いほど大きく、細くなります。")
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in grid], lag_ratio=0.04), run_time=2.4)
        self.sync(freeze=True)
        self.play(FadeOut(grid), FadeOut(head), run_time=0.5)

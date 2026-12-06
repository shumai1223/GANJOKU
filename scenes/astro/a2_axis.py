"""A2b 北極星の高度＝緯度 / 星が東から西へ動いて見える理由＝地球の自転（3D）。
カメラ: 前半は子午線面を真横（el=12°）から。角度を読むため。後半は北極側の真上から。自転の向き（反時計回り）を読むため。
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
from model import astro as A

LAT = A.LAT_JAPAN
R_E = 1.0
LON_JP = 140.0


def basis(lat=LAT):
    p = np.array([math.cos(math.radians(lat)), 0.0, math.sin(math.radians(lat))])          # 観測者（天頂方向）
    n = np.array([-math.sin(math.radians(lat)), 0.0, math.cos(math.radians(lat))])         # 地平線の北向き
    return p, n


def arc_pts(c, u, v, r, a0, a1, k=40):
    """c を中心に、単位ベクトル u→v の面で角 a0..a1[°] の円弧（u を 0°、v を 90° とする）。"""
    t = np.radians(np.linspace(a0, a1, k))
    return np.asarray(c)[None, :] + r * (np.cos(t)[:, None] * u[None, :] + np.sin(t)[:, None] * v[None, :])


class A2Axis(SciScene):
    def construct(self):
        a_axis = ValueTracker(0.0)    # 地軸・北極星の線
        a_zen = ValueTracker(0.0)     # 天頂・地平線・角度の弧
        a_eq = ValueTracker(0.0)      # 赤道面と緯度の弧
        theta = ValueTracker(-LON_JP)       # 地球の自転角（反時計回り・単調増加）
        self.track("自転角theta", theta, "inc")
        mode = {"top": False}
        a_top = ValueTracker(0.0)

        p, n = basis()
        obs = p * R_E
        sun_dir = np.array([0.5, -0.8, 0.45])

        def draw(gl, cam, st):
            gl.sphere((0, 0, 0), R_E, "earth", model_rot=rot_z(theta.get_value()), sun_dir=sun_dir, texture=G.EARTH_TEX, ambient=0.18)
            if not mode["top"]:
                if a_axis.get_value() > 0.01:
                    al = a_axis.get_value()
                    gl.polyline(np.array([[0, 0, -1.15], [0, 0, 2.0]]), color=(1.0, 0.30, 0.30), width=5, alpha=al)
                    gl.polyline(np.array([obs, obs + np.array([0, 0, 1.3])]), color=(1.0, 0.82, 0.25), width=5, alpha=al)
                if a_zen.get_value() > 0.01:
                    al = a_zen.get_value()
                    e = np.array([0, 1.0, 0])
                    disc = []
                    for i in range(48):
                        t0, t1 = 2 * math.pi * i / 48, 2 * math.pi * (i + 1) / 48
                        a = obs + 0.95 * (math.cos(t0) * n + math.sin(t0) * e)
                        b = obs + 0.95 * (math.cos(t1) * n + math.sin(t1) * e)
                        disc.append([obs, a, b])
                    gl.mesh(np.array(disc), color=(0.35, 0.80, 0.55), alpha=0.35 * al)
                    gl.polyline(np.array([obs, obs + n * 1.5]), color=(1, 1, 1), width=4, alpha=al)
                    gl.polyline(np.array([obs, obs + p * 1.3]), color=(0.55, 0.85, 1.0), width=4, alpha=al)
                    gl.polyline(arc_pts(obs, p, np.array([0, 0, 1.0]), 0.62, 0, A.r2d(math.acos(float(p @ np.array([0, 0, 1.0]))))),
                                color=(0.55, 0.85, 1.0), width=5, alpha=al, depth=False)
                    gl.polyline(arc_pts(obs, n, np.array([0, 0, 1.0]), 0.95, 0, LAT), color=(1.0, 0.82, 0.25), width=6, alpha=al, depth=False)
                if a_eq.get_value() > 0.01:
                    al = a_eq.get_value()
                    gl.polyline(np.array([[0, 0, 0], [1.9, 0, 0]]), color=(0.8, 0.85, 1.0), width=4, alpha=al)
                    gl.polyline(np.array([[0, 0, 0], obs]), color=(0.55, 0.85, 1.0), width=4, alpha=al)
                    gl.polyline(arc_pts((0, 0, 0), np.array([1.0, 0, 0]), np.array([0, 0, 1.0]), 0.62, 0, LAT), color=(1.0, 0.82, 0.25), width=6, alpha=al, depth=False)
            else:
                al = a_top.get_value()
                th_now = math.radians(theta.get_value())
                o = np.array([math.cos(th_now), math.sin(th_now), 0.0])
                e_t = np.array([-math.sin(th_now), math.cos(th_now), 0.0])
                star = np.array([1.0, 0.0, 0.0]) * 4.6
                gl.stars(np.array([[1.0, 0, 0]]), np.array([[1.0, 0.95, 0.7]]), np.array([26.0]), radius=4.6)
                gl.polyline(np.array([o, o + np.array([1.0, 0, 0]) * 4.3]), color=(1.0, 0.82, 0.25), width=3, alpha=0.8 * al)   # 星はとても遠い → どこから見ても同じ向き
                gl.polyline(np.array([o - e_t * 1.3, o + e_t * 1.3]), color=(1, 1, 1), width=4, alpha=al)         # 地平線（接線）
                gl.polyline(np.array([o, o + o * 1.1]), color=(0.55, 0.85, 1.0), width=4, alpha=al)               # 天頂
                gl.sphere(o * 1.02, 0.08, "planet", color=(1.0, 0.35, 0.35))
                # 自転の向き（北極側から見て反時計回り）の矢印
                tt = np.radians(np.linspace(20, 130, 40))
                gl.polyline(np.c_[1.45 * np.cos(tt), 1.45 * np.sin(tt), 0 * tt], color=(1.0, 0.55, 0.2), width=7, alpha=al, depth=False)
                e = math.radians(133)
                tip = np.array([1.45 * math.cos(e), 1.45 * math.sin(e), 0])
                tan_ = np.array([-math.sin(e), math.cos(e), 0]); nor = np.array([math.cos(e), math.sin(e), 0])
                gl.mesh(np.array([[tip + tan_ * 0.3, tip - tan_ * 0.05 + nor * 0.17, tip - tan_ * 0.05 - nor * 0.17]]),
                        color=(1.0, 0.55, 0.2), alpha=al, depth_test=False)

        st = SpaceStage(self, draw, az=-90, el=10, dist=6.1, fov=36, target=(0.55, 0, 0.42), shift=(-0.12, -0.02))
        st.state_key = lambda: (round(theta.get_value(), 3), round(a_axis.get_value(), 3), round(a_zen.get_value(), 3),
                                round(a_eq.get_value(), 3), round(a_top.get_value(), 3), mode["top"])
        st.occluders = [(lambda: (0, 0, 0), R_E)]

        # ---------- 1. 北極星の高度 = 緯度 ----------
        title = Title("北極星の高度＝緯度")
        self.say("北極星は、地軸の延長線上にあります。だから、一年中ほとんど動きません。")
        self.play(FadeIn(title), a_axis.animate.set_value(1.0), run_time=1.2)
        lab_axis = st.label("地軸", [0, 0, 2.0], offset=(-0.55, 0.0), color=th.AXIS)
        lab_pol = st.label("北極星の方向", lambda: obs + np.array([0, 0, 1.3]), offset=(1.45, 0.0), color=th.SUN)
        lab_obs = st.label("日本（北緯36°）", lambda: obs, offset=(1.7, -0.75), color=th.EARTH, hide_when_occluded=False)
        self.play(FadeIn(lab_axis), FadeIn(lab_pol), FadeIn(lab_obs), run_time=0.8)
        self.sync(freeze=True)

        self.say("まず、赤道と、日本を結ぶ線のなす角が、緯度です。ここでは三十六度です。", "まず、赤道と、日本を結ぶ線のなす角が、緯度です。ここでは36度です。")
        self.play(a_eq.animate.set_value(1.0), run_time=0.9)
        lab_lat = st.label("緯度36°", lambda: np.array([0.45, 0, 0.12]), offset=(0.0, -0.45), color=th.WARN, hide_when_occluded=False)
        self.play(FadeIn(lab_lat), run_time=0.5)
        self.sync(freeze=True)

        self.say("日本で見ると、地平線は、天頂と直角です。")
        self.play(a_zen.animate.set_value(1.0), run_time=1.0)
        lab_zen = st.label("天頂", lambda: obs + p * 1.35, offset=(-0.45, 0.2), color=th.HINT)
        lab_hor = st.label("地平線", lambda: obs + n * 1.35, offset=(-0.75, 0.15), color=th.TEXT)
        self.play(FadeIn(lab_zen), FadeIn(lab_hor), run_time=0.5)
        self.sync(freeze=True)

        self.say("天頂と北極星の間は、九十度ひく三十六度で、五十四度です。", "天頂と北極星の間は、90度ひく36度で、54度です。")
        lab54 = st.label("54°", lambda: obs + 0.95 * (0.5 * p + 0.5 * np.array([0, 0, 1.0])) / np.linalg.norm(0.5 * p + 0.5 * np.array([0, 0, 1.0])),
                         offset=(0.05, 0.1), color=th.HINT, hide_when_occluded=False)
        self.play(FadeIn(lab54), run_time=0.5)
        self.sync(freeze=True)

        self.say("地平線と天頂は直角ですから、北極星の高度は、九十度ひく五十四度で、三十六度です。", "地平線と天頂は直角ですから、北極星の高度は、90度ひく54度で、36度です。")
        lab36 = st.label("高度36°", lambda: obs + 0.95 * (0.5 * n + 0.5 * np.array([0, 0, 1.0])) / np.linalg.norm(0.5 * n + 0.5 * np.array([0, 0, 1.0])),
                         offset=(-0.6, -0.15), color=th.WARN, hide_when_occluded=False)
        self.play(FadeIn(lab36), run_time=0.5)
        self.sync(freeze=True)

        rule = T("北極星の高度 ＝ その場所の緯度", th.SIZE_BODY, th.OK)
        rule.move_to([0, -2.0, 0])
        self.say("つまり、北極星の高度は、その場所の緯度に等しくなります。")
        self.play(FadeIn(rule), run_time=0.6)
        self.sync(freeze=True)
        self.play(FadeOut(rule), FadeOut(title), *[FadeOut(m) for m in (lab_axis, lab_pol, lab_obs, lab_lat, lab_zen, lab_hor, lab54, lab36)],
                  a_axis.animate.set_value(0.0), a_zen.animate.set_value(0.0), a_eq.animate.set_value(0.0), run_time=0.8)

        # ---------- 2. 星が動いて見える理由：地球の自転 ----------
        mode["top"] = True
        title2 = Title("星が動いて見える理由")
        self.say("星が動いて見えるのは、地球が、西から東へ、自転しているからです。")
        st.tx.set_value(1.2); st.tz.set_value(0.0); st.dist.set_value(7.2)
        self.play(FadeIn(title2), st.el.animate.set_value(86), run_time=1.6, rate_func=smooth)
        self.play(a_top.animate.set_value(1.0), theta.animate.set_value(-90.0), run_time=2.0, rate_func=linear)
        note = T("北極側から見て反時計回り（西→東）", th.SIZE_NOTE, "#FFA25A")
        note.move_to([-4.3, 2.2, 0])
        self.play(FadeIn(note), run_time=0.5)
        self.sync(freeze=True)

        self.say("赤道の観測者から見ると、動かない星は、東の地平線から昇ります。")
        lab_star = st.label("遠くの星（向きは一定）", np.array([4.6, 0, 0]), offset=(-1.25, 0.55), color=th.SUN, hide_when_occluded=False)
        lab_o = st.label("観測者", lambda: np.array([math.cos(math.radians(theta.get_value())), math.sin(math.radians(theta.get_value())), 0]) * 1.02,
                         offset=(0.0, -0.55), color=th.EARTH, hide_when_occluded=False)
        self.play(FadeIn(lab_star), FadeIn(lab_o), run_time=0.5)
        self.sync(freeze=True)

        self.say("地球が回ると、星は、頭の真上を通り、西の地平線へ沈みます。")
        self.play(theta.animate.set_value(0.0), run_time=3.2, rate_func=linear)
        self.wait(0.6, frozen_frame=True)
        self.play(theta.animate.set_value(90.0), run_time=3.2, rate_func=linear)
        self.sync(freeze=True)
        self.say("地球が西から東へ回るので、星は、東から西へ動いて見えるのです。")
        self.sync(freeze=True)
        self.say("電車に乗ると、景色が後ろへ流れるのと、同じ考え方です。")
        self.sync(freeze=True)
        self.play(FadeOut(title2), FadeOut(note), FadeOut(lab_star), FadeOut(lab_o), run_time=0.6)

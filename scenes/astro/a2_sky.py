"""A2 星の日周運動（観測者の目線）。東・南・西・北の空で、星が実際にどう動くかを実在の星で見せる。
カメラ: 観測者の位置から各方位へ向きを変える（理由：その方位の星の動きを正面から読むため）。向きは 東→南→西→北 と一方向。"""
import math
from manim import *
import numpy as np
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Title
from lib.skystage import SkyStage
from lib import skyview as K
from lib.gl3d import load_sky
from model import astro as A, skydata as S

LST0 = 10.0 * 15.0          # 観測開始の恒星時[°]（北の空に北斗七星とカシオペヤが見える時刻）
EXPOSE_H = 2.0              # 1方位あたりの露出時間[時]
HIP = dict(polaris=11767, dubhe=54061, merak=53910, phecda=58001, megrez=59774, alioth=62956, mizar=65378, alkaid=67301,
           caph=746, schedar=3179, navi=4427, ruchbah=6686, segin=8886)
DIPPER = ["alkaid", "mizar", "alioth", "megrez", "dubhe", "merak", "phecda", "megrez"]
CAS = ["caph", "schedar", "navi", "ruchbah", "segin"]
PITCH, FOV = 21.0, 66.0


def hip_radec(name):
    sky = load_sky()
    i = int(np.where(sky["hip"] == HIP[name])[0][0])
    return float(sky["ra"][i]), float(sky["dec"][i])


def enu_of(name, lst):
    ra, dec = hip_radec(name)
    return A.stars_enu(K.LAT, [ra], [dec], lst)[0]


def make_arrow(name, st):
    """動く向きを示す矢印（画面に重ねる）。向きは 東=右上がり・南=左→右の弧・西=右下がり・北=北極星まわりの反時計回り。"""
    col = "#FF8A3D"
    if name == "東":
        a = Arrow([-2.6, -0.9, 0], [2.6, 1.3, 0], buff=0, stroke_width=10, color=col, max_tip_length_to_length_ratio=0.18)
    elif name == "西":
        a = Arrow([-2.6, 1.3, 0], [2.6, -0.9, 0], buff=0, stroke_width=10, color=col, max_tip_length_to_length_ratio=0.18)
    elif name == "南":
        a = ArcBetweenPoints([-3.6, -0.6, 0], [3.6, -0.6, 0], angle=-1.1, stroke_width=10, color=col)
        a.add_tip(tip_length=0.4)
    else:
        pol = st.to_screen(K.az_dir(0, 90.0 - 0.0) * 0 + enu_of("polaris", LST0 + 15.0 * st.scene._hr_now()))[0]
        a = Arc(radius=1.5, start_angle=0.5 * PI + 0.3, angle=1.35 * PI * 0.5, arc_center=pol, stroke_width=10, color=col)
        a.add_tip(tip_length=0.4)
    a.qa_allow = True
    for m in a.family_members_with_points():
        m.qa_allow = True
    return a


class A2Sky(SciScene):
    def _hr_now(self):
        return self._hr.get_value()

    def construct(self):
        hr = ValueTracker(0.0)                # 観測開始からの経過時間[時]。単調増加のみ
        self._hr = hr
        self.track("経過時間hr", hr, "inc")
        trail_on = ValueTracker(0.0)
        helper_on = ValueTracker(0.0)         # 北斗七星・カシオペヤ・見つけ方の線
        arc_on = ValueTracker(0.0)            # 北極星のまわりの15°の扇
        ex = {"lst0": LST0, "stars": []}      # 今の露出の開始恒星時と対象の星

        def lst():
            return LST0 + 15.0 * hr.get_value()

        def draw(gl, cam, st):
            K.draw_sky(gl, lst(), max_mag=5.4)
            if trail_on.get_value() > 0.01 and ex["stars"]:
                K.draw_trails(gl, ex["lst0"], lst(), ex["stars"], width=2.6, alpha=0.9 * trail_on.get_value(), step_deg=1.0)
            if helper_on.get_value() > 0.01:
                al = helper_on.get_value()
                L = lst()
                gl.polyline(np.array([enu_of(n, L) for n in DIPPER]) * 99, color=(1.0, 0.82, 0.25), width=4, alpha=al, depth=False)
                gl.polyline(np.array([enu_of(n, L) for n in CAS]) * 99, color=(0.55, 0.85, 1.0), width=4, alpha=al, depth=False)
                pol = enu_of("polaris", L)
                dub, mer = enu_of("dubhe", L), enu_of("merak", L)
                gl.polyline(np.array([mer, dub, pol]) * 99, color=(1.0, 0.82, 0.25), width=2.5, alpha=0.8 * al, depth=False)
                gl.polyline(np.array([enu_of("navi", L), pol]) * 99, color=(0.55, 0.85, 1.0), width=2.5, alpha=0.8 * al, depth=False)
            if arc_on.get_value() > 0.01:
                al = arc_on.get_value()
                ra, dec = hip_radec("dubhe")
                a0 = ex["lst0"]
                pol = enu_of("polaris", a0)
                # 北斗七星の星（ドゥーベ）が1時間（=15°）に動く道すじと、北極星からの2本の線
                pts = K.trail(K.LAT, ra, dec, a0, a0 + 15.0, step_deg=0.5)
                gl.polyline(pts * 99, color=(1.0, 0.55, 0.2), width=7, alpha=al, depth=False)
                for p in (pts[0], pts[-1]):
                    gl.polyline(np.array([pol, p]) * 99, color=(1.0, 0.55, 0.2), width=3.5, alpha=al, depth=False)
            K.draw_ground(gl)

        st = SkyStage(self, draw, az=90.0, el=PITCH, fov=FOV)
        st.state_key = lambda: (round(hr.get_value(), 4), round(trail_on.get_value(), 3), round(helper_on.get_value(), 3),
                                round(arc_on.get_value(), 3), tuple(round(s[0], 2) for s in ex["stars"][:3]), ex["lst0"])

        def compass_labels():
            labs = []
            for name, az in K.COMPASS.items():
                labs.append(st.label(name, K.az_dir(az, 5.0) * 30.0, px=th.SIZE_BODY, color=th.WARN, hide_when_occluded=False))
            return labs
        comp = compass_labels()

        def pick_stars(az, lst0, hours=EXPOSE_H, max_mag=3.7):
            """露出中のどこかで視野に入る明るい星。"""
            cam = K.view_camera(az, PITCH, fov=FOV)
            ra, dec, mag, col = K.sky_stars(max_mag)
            sel = set()
            for h in np.linspace(0, hours, 9):
                d = A.stars_enu(K.LAT, ra, dec, lst0 + 15.0 * h)
                for i, p in enumerate(d):
                    if p[2] <= 0.02:
                        continue
                    x, y, ok, w = cam.project1(p * 99.0)
                    if ok and abs(x) < 7.0 and abs(y) < 3.9:
                        sel.add(i)
            return [(ra[i], dec[i], mag[i], col[i]) for i in sorted(sel)]

        title = Title("星の日周運動")
        self.say("夜空の星は、一晩のうちに、少しずつ動いていきます。")
        self.play(FadeIn(title), FadeIn(VGroup(*comp)), run_time=1.0)
        self.play(hr.animate.set_value(1.0), run_time=3.0, rate_func=linear)
        self.sync(freeze=False)

        self.say("方位ごとに、動き方が決まっています。まず、東の空から見ましょう。")
        self.play(FadeOut(title), run_time=0.4)
        order = [("東", 90.0, "東の空：右上がりに昇る"),
                 ("南", 180.0, "南の空：東から西へ、弧を描く"),
                 ("西", 270.0, "西の空：右下がりに沈む"),
                 ("北", 360.0, "北の空：北極星を中心に反時計回り")]
        say_pan = {"東": None,
                   "南": "次は、南の空です。体を南に向けると、東が左、西が右です。",
                   "西": "西の空を見ます。",
                   "北": "最後に、北の空です。"}
        say_move = {"東": "東の空では、星は、右上がりに昇っていきます。",
                    "南": "南の空では、星は、左の東から右の西へ、弧を描いて動きます。",
                    "西": "西の空では、星は、右下がりに沈んでいきます。",
                    "北": "北の空では、星は、北極星を中心に、反時計回りに回ります。"}
        for k, (name, az, rule) in enumerate(order):
            if say_pan[name]:
                self.say(say_pan[name])
            if abs(st.az.get_value() - az) > 1e-6:
                self.play(trail_on.animate.set_value(0.0), run_time=0.4)
                self.play(st.az.animate.set_value(az), run_time=2.2, rate_func=smooth)
            self.sync(0.0)
            head = Title(f"{name}の空")
            rule_t = T(rule, th.SIZE_BODY, th.HINT).next_to(head, DOWN, buff=0.12)
            ex["lst0"] = lst()
            ex["stars"] = pick_stars(az % 360.0, ex["lst0"])
            if name == "北":
                self.play(FadeIn(head), run_time=0.4)
            else:
                self.play(FadeIn(head), run_time=0.4)
            self.say(say_move[name])
            arrow = make_arrow(name, st)
            self.play(FadeIn(rule_t), trail_on.animate.set_value(1.0), run_time=0.5)
            self.play(hr.animate.set_value(hr.get_value() + EXPOSE_H), run_time=5.5, rate_func=linear)
            self.sync(freeze=True)
            self.play(FadeIn(arrow), run_time=0.5)
            self.wait(0.8, frozen_frame=True)
            self.play(FadeOut(arrow), run_time=0.3)
            if name == "北":
                # 北斗七星・カシオペヤと見つけ方、1時間で15°
                self.say("北斗七星とカシオペヤ座は、北極星のまわりを回ります。")
                self.play(helper_on.animate.set_value(1.0), run_time=1.0)
                self.sync(freeze=True)
                self.say("北斗七星の先の二つ星を五倍のばすと、北極星です。")
                self.sync(freeze=True)
                self.say("カシオペヤ座の真ん中の星から、五倍のばしても、北極星です。")
                self.sync(freeze=True)
                self.play(trail_on.animate.set_value(0.0), run_time=0.4)
                ex["lst0"] = lst()
                self.say("星は、一時間に十五度ずつ動きます。一日で、三百六十度です。", "星は、一時間に15度ずつ動きます。一日で、360度です。")
                self.play(arc_on.animate.set_value(1.0), run_time=0.8)
                lab15 = T("1時間で15°", th.SIZE_BODY, "#FFA25A")
                lab15.move_to([3.6, 2.1, 0])
                self.play(FadeIn(lab15), run_time=0.5)
                self.sync(freeze=True)
                self.play(FadeOut(lab15), arc_on.animate.set_value(0.0), helper_on.animate.set_value(0.0), run_time=0.5)
            self.play(FadeOut(head), FadeOut(rule_t), run_time=0.4)
        self.play(trail_on.animate.set_value(0.0), run_time=0.3)
        self.say("東は右上がり、南は東から西へ、西は右下がり、北は反時計回りです。")
        end = Title("星の動きのまとめ")
        self.play(FadeIn(end), run_time=0.4)
        self.sync(freeze=True)
        self.play(FadeOut(end), run_time=0.4)

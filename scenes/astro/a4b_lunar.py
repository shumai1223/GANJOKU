"""A4b-2 月食のしくみと、毎月は起きない理由（3D）。
カメラ: ①北極の真上（el=89°）。月が地球の本影を東へ通る様子を読むため。②黄道面を真横（el=5°）から。月の公転面の傾き5°を読むため。
縮尺は実際と違う（地球・月を大きく、距離を近く描く）。本影の太さ（月の距離で月の約2.65倍）は model の値に合わせる。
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
from lib.astro2d_x2 import phase_disc
from model import astro as A
from model import astro_prob_x2 as P

# ---- ① 月食（北から見た図）----
R_E, R_M, A_M = 1.25, 0.34, 3.7
UMB_RATIO = P.lunar_umbra_radius_over_moon_radius()          # 月の距離での本影の半径 ÷ 月の半径
R_UMB_MOON = UMB_RATIO * R_M
TAPER = (R_E - R_UMB_MOON) / A_M                              # 本影が細くなる割合
L_UMB = R_E / TAPER
r_ = A.REAL
R_PEN_MOON = R_E * (r_["Re"] + r_["d_mean"] * (r_["Rs"] + r_["Re"]) / r_["D"]) / r_["Re"]      # 月の距離での半影の半径
SPREAD = (R_PEN_MOON - R_E) / A_M
SUN_DIR = np.array([1.0, 0.0, 0.0])
UMB_C, PEN_C = (0.62, 0.38, 1.0), (0.62, 0.78, 1.0)
# ---- ② 傾き ----
INC = A.MOON_ORBIT_INCLINATION
A2, RE2, RM2 = 3.8, 0.2, 0.13


def moon_pos(e):
    t = math.radians(e)
    return A_M * np.array([math.cos(t), math.sin(t), 0.0])


def tilted(theta_deg, node_deg):
    """月の公転面は、昇交点方向（node_deg）を軸に INC だけ傾く。theta は軌道上の角（+x から）。"""
    th_ = math.radians(theta_deg - node_deg)
    i = math.radians(INC)
    local = np.array([math.cos(th_), math.sin(th_) * math.cos(i), math.sin(th_) * math.sin(i)])
    c, s_ = math.cos(math.radians(node_deg)), math.sin(math.radians(node_deg))
    return A2 * np.array([c * local[0] - s_ * local[1], s_ * local[0] + c * local[1], local[2]])


class A4bLunar(SciScene):
    def construct(self):
        E = ValueTracker(150.0)       # 月の位置角（北から見て反時計回り・単調増加）
        node = ValueTracker(90.0)     # 昇交点の向き（②で使う）。90°のとき真横から見ると、傾きが一番はっきり見える
        self.track("月の位置角E", E, "inc")
        a1 = ValueTracker(1.0)        # ①の表示
        a_umb = ValueTracker(0.0)
        a_pen = ValueTracker(0.0)
        a2 = ValueTracker(0.0)        # ②の表示
        a2_sh = ValueTracker(0.0)
        mode = {"v": 1}

        def draw(gl, cam, st):
            G.draw_bg_stars(gl)
            if mode["v"] == 1:
                gl.sphere((0, 0, 0), R_E, "earth", model_rot=rot_z(30.0), sun_dir=SUN_DIR, texture=G.EARTH_TEX, ambient=0.10)
                t = np.radians(np.linspace(0, 360, 360, endpoint=False))
                gl.polyline(np.c_[A_M * np.cos(t), A_M * np.sin(t), 0 * t], color=(0.62, 0.66, 0.78), width=3, alpha=0.7, closed=True)
                mp = moon_pos(E.get_value())
                # 月は地球の本影に入ると暗くなる（影の中心線からの距離で判定）
                f = float(np.clip((R_UMB_MOON + R_M - abs(mp[1])) / (2 * R_M), 0.0, 1.0)) if mp[0] < 0 else 0.0
                sdir = (1 - f) * SUN_DIR + f * np.array([0.0, 0.0, -1.0])        # 影の中の月は、太陽の光がとどかず暗くなる
                gl.sphere(mp, R_M, "moon", sun_dir=sdir, ambient=0.03 + 0.10 * f)
                u = np.array([-1.0, 0, 0])
                for y in (-1.0, -0.5, 0.0, 0.5, 1.0):
                    a, b = np.array([8.0, y * 0.9, 0.0]), np.array([5.2, y * 0.9, 0.0])
                    gl.polyline(np.array([a, b]), color=(1.0, 0.85, 0.3), width=5, alpha=0.95)
                    gl.mesh(np.array([[b, b + np.array([0.34, 0.14, 0]), b + np.array([0.34, -0.14, 0])]]), color=(1.0, 0.85, 0.3), alpha=0.95)
                if a_umb.get_value() > 0.01:
                    gl.mesh(cone_mesh((0, 0, 0), u, R_E, 0.0, min(L_UMB, 16.0)), color=UMB_C, alpha=0.55 * a_umb.get_value())
                if a_pen.get_value() > 0.01:
                    gl.mesh(cone_mesh((0, 0, 0), u, R_E, R_E + SPREAD * 9.0, 9.0), color=PEN_C, alpha=0.15 * a_pen.get_value())
                return
            # ---- ② 黄道面を真横から ----
            n_deg = node.get_value()
            gl.sphere((0, 0, 0), RE2, "earth", model_rot=rot_z(30.0), sun_dir=SUN_DIR, texture=G.EARTH_TEX, ambient=0.14)
            t = np.radians(np.linspace(0, 360, 240, endpoint=False))
            gl.polyline(np.c_[A2 * np.cos(t), A2 * np.sin(t), 0 * t], color=(0.45, 0.62, 1.0), width=3, alpha=0.9 * a2.get_value(), closed=True)   # 地球の公転面（黄道面）
            pts = np.array([tilted(x, n_deg) for x in np.linspace(0, 360, 241)[:-1]])
            gl.polyline(pts, color=(1.0, 1.0, 1.0), width=3, alpha=0.95 * a2.get_value(), closed=True)                                       # 月の公転面
            for tt, col in ((0.0, (1.0, 0.82, 0.25)), (180.0, (0.55, 0.85, 1.0))):
                q = tilted(tt, n_deg)
                gl.sphere(q, RM2, "moon", sun_dir=SUN_DIR, ambient=0.2)
                if a2_sh.get_value() > 0.01:
                    # 影の向き: 新月(θ=0)は −x（太陽と反対）へ。満月(θ=180)の側は、地球の影が −x へ伸びるので月は影のほうへ
                    d = np.array([-1.0, 0, 0])
                    start = q if tt == 0.0 else np.zeros(3)                         # 新月側: 月から地球の向きへ / 満月側: 地球の影が月へ向かう
                    gl.polyline(np.array([start, start + d * (A2 + 0.9)]), color=(0.62, 0.38, 1.0), width=5, alpha=0.9 * a2_sh.get_value())
            for y in (-0.3, 0.0, 0.3):                                           # 太陽の光（右から）
                a_, b_ = np.array([6.2, 0.0, y]), np.array([4.9, 0.0, y])
                gl.polyline(np.array([a_, b_]), color=(1.0, 0.85, 0.3), width=5, alpha=0.95)
                gl.mesh(np.array([[b_, b_ + np.array([0.3, 0, 0.12]), b_ + np.array([0.3, 0, -0.12])]]), color=(1.0, 0.85, 0.3), alpha=0.95)

        st = SpaceStage(self, draw, az=-90, el=89, dist=12.5, fov=36, shift=(-0.18, 0.07))
        st.state_key = lambda: (round(E.get_value(), 3), round(node.get_value(), 3), round(a_umb.get_value(), 3),
                                round(a_pen.get_value(), 3), round(a2.get_value(), 3), round(a2_sh.get_value(), 3), mode["v"])
        st.occluders = [(lambda: (0, 0, 0), R_E)]

        # ---- 右上の「地球から見た月」2D ----
        PC = np.array([5.3, 1.9, 0.0]); RM_PANEL = 0.62
        moon_face = Circle(radius=RM_PANEL, stroke_width=3, stroke_color="#B4BED2", fill_color=th.MOON, fill_opacity=1)
        moon_face.move_to(PC)
        from lib.astro2d_x2 import disc_intersection

        def shadow_center_x():
            delta = (E.get_value() % 360.0) - 180.0                                  # 満月の位置(E=180)からのずれ[°]（何周目でも同じ）
            x_rel = (-delta * math.pi / 180.0 * A_M) / R_M      # 月の中心の影の中心に対する x（月の半径単位）。月は 右 → 左
            return PC[0] - x_rel * RM_PANEL                                          # 影の中心は月の中心から −x_rel だけ離れる

        def inter_upd(m):
            poly = disc_intersection((PC[0], PC[1]), RM_PANEL, (shadow_center_x(), PC[1]), UMB_RATIO * RM_PANEL)
            if poly is not None and len(poly) > 2:
                m.become(Polygon(*[np.array([x, y, 0]) for x, y in poly], stroke_width=0, fill_color="#3A1D3A", fill_opacity=0.95))
            else:
                m.become(VMobject())
        inter = VMobject(); inter.add_updater(inter_upd)
        panel_head = T("地球から見た月", th.SIZE_NOTE, th.MUTED).move_to([5.2, 3.0, 0])

        # ================= ① 月食 =================
        title = Title("月食のしくみ")
        self.say("次は、月食です。太陽、地球、月が、この順に、一直線に並びます。")
        sun_hint = T("太陽の光 ▶", th.SIZE_NOTE, th.SUN).move_to([3.7, -2.0, 0])
        earth_lab = st.label("地球", np.array([0, 0, 0]), offset=(0.0, -1.0), color=th.EARTH, hide_when_occluded=False)
        moon_lab = st.label("月", lambda: moon_pos(E.get_value()), offset=(0.0, 0.6), color=th.MOON, hide_when_occluded=False)
        self.play(FadeIn(title), FadeIn(earth_lab), FadeIn(moon_lab), run_time=0.8)
        self.sync(freeze=True)
        self.say("このとき月は、太陽の反対側にある、満月です。")
        self.play(E.animate.set_value(180.0 - 0.0), run_time=1.5, rate_func=smooth)
        full = T("満月のとき", th.SIZE_BODY, th.MOON).move_to([-4.6, -2.0, 0])
        self.play(FadeIn(full), run_time=0.4)
        self.sync(freeze=True)
        self.say("地球の後ろには、太陽の光がとどかない、影ができます。")
        self.play(a_umb.animate.set_value(1.0), a_pen.animate.set_value(1.0), run_time=1.6)
        ul = st.label("本影", np.array([-5.4, -0.9, 0.0]), offset=(0.0, 0.0), color="#B58CFF", hide_when_occluded=False)
        pl = st.label("半影", np.array([-5.4, 2.0, 0.0]), offset=(0.0, 0.0), color="#C4CEE6", hide_when_occluded=False)
        self.play(FadeIn(ul), FadeIn(pl), run_time=0.5)
        self.sync(freeze=True)
        self.say("月がこの影に入ると、月が欠けて見えます。これが月食です。")
        self.sync(freeze=True)
        # 月が影の手前まで戻って(=開始位置)から通過……逆戻り禁止なので、位置角はすでに180。次の周回で通す
        self.play(FadeOut(full), run_time=0.3)
        self.say("月は、東へ動いて、影の中を通ります。月のどちら側から欠けるでしょう。")
        self.play(FadeIn(panel_head), FadeIn(moon_face), run_time=0.5)
        BASE = 540.0                                           # 次の満月の位置（180° + 360°）
        sd = P.lunar_eclipse_stage_offsets()
        d1 = math.degrees((sd["R"] + 1.0) * R_M / A_M)          # 影に触れ始める位置角のずれ[°]（図の縮尺での値）
        self.play(E.animate.set_value(BASE - d1 - 6.0), run_time=3.0, rate_func=smooth)     # 1か月後の満月の少し前まで
        inter.set_z_index(6)
        self.add(inter)
        self.sync(freeze=True)
        self.say("月は、図で下向きに、つまり東へ進みます。先に影に入るのは、月の東側、左側です。")
        self.play(E.animate.set_value(BASE - d1 + 2.5), run_time=2.6, rate_func=linear)
        left_note = T("左側から欠け始める", th.SIZE_BODY, th.WARN).move_to([4.5, -1.75, 0])
        self.play(FadeIn(left_note), run_time=0.4)
        self.sync(freeze=True)
        base = BASE
        self.say("影の中心を通ると、月は、ほとんど光らなくなります。皆既月食です。")
        self.play(FadeOut(left_note), E.animate.set_value(base), run_time=2.4, rate_func=linear)
        tot = T("皆既月食", th.SIZE_BODY, "#B58CFF").move_to([4.5, -1.75, 0])
        self.play(FadeIn(tot), run_time=0.4)
        self.sync(freeze=True)
        self.say("そのあと、月は、右側から光を取りもどして、満月にもどります。")
        self.play(FadeOut(tot), E.animate.set_value(base + d1 + 4.0), run_time=3.6, rate_func=linear)
        self.sync(freeze=True)
        self.say("月食は、月が見える場所なら、どこからでも見えます。")
        self.sync(freeze=True)
        self.play(FadeOut(inter), FadeOut(moon_face), FadeOut(panel_head), FadeOut(ul), FadeOut(pl),
                  FadeOut(earth_lab), FadeOut(moon_lab), FadeOut(title), run_time=0.6)

        # ================= ② 毎月は起きない理由 =================
        mode["v"] = 2
        title2 = Title("毎月は起きない理由")
        st.az.set_value(-90.0); st.el.set_value(1.0); st.dist.set_value(7.8); st.shift = (0.0, 0.0)
        self.say("新月や満月は、毎月あります。それなのに、日食や月食は、毎月は起きません。")
        self.play(FadeIn(title2), a2.animate.set_value(1.0), run_time=1.2)
        self.sync(freeze=True)
        self.say("それは、月の公転面が、地球の公転面に対して、約5度傾いているからです。", "それは、月の公転面が、地球の公転面に対して、約5度傾いているからです。")
        lg = VGroup(T("青い線：地球の公転面", th.SIZE_NOTE, "#7BA3FF"), T("白い線：月の公転面", th.SIZE_NOTE, th.TEXT),
                    T("2つの面のなす角：約5°", th.SIZE_NOTE, th.WARN)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        lg.to_corner(UL, buff=0.35).shift(DOWN * 0.8)
        l_ear = st.label("地球", np.array([0, 0, 0]), offset=(0.0, -0.55), color=th.EARTH, hide_when_occluded=False)
        l_new = st.label("新月の位置", lambda: tilted(0.0, node.get_value()), offset=(0.0, -0.62), color=th.SUN, hide_when_occluded=False)
        l_ful = st.label("満月の位置", lambda: tilted(180.0, node.get_value()), offset=(0.0, 0.62), color=th.HINT, hide_when_occluded=False)
        self.play(FadeIn(lg), FadeIn(l_ear), FadeIn(l_new), FadeIn(l_ful), run_time=0.7)
        self.sync(freeze=True)
        self.say("新月の位置にある月は、公転面が傾いているため、地球の影の位置から、上や下にずれます。")
        self.play(a2_sh.animate.set_value(1.0), run_time=1.6)
        sh_l = T("影が地球に当たらない", th.SIZE_BODY, th.NG).move_to([0, -1.9, 0])
        self.play(FadeIn(sh_l), run_time=0.5)
        self.sync(freeze=True)
        self.say("影が地球に当たらなければ、日食は起きません。満月のときも同じで、月は地球の影から外れます。")
        self.sync(freeze=True)
        self.play(FadeOut(sh_l), node.animate.set_value(360.0), run_time=3.6, rate_func=smooth)
        sh_o = T("2つの公転面が交わる所に月があると、起きる", th.SIZE_BODY, th.OK).move_to([0, -1.9, 0])
        self.say("月が、2つの公転面が交わる所にあるとき、新月なら日食、満月なら月食が起こります。")
        self.play(FadeIn(sh_o), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(sh_o), FadeOut(lg), FadeOut(l_ear), FadeOut(l_new), FadeOut(l_ful), FadeOut(title2), run_time=0.5)

        # ================= ③ 日食と月食の比較 =================
        self.play(FadeOut(st.view), run_time=0.4)
        self.remove(st.view)
        head = Title("日食と月食の比較")
        self.play(FadeIn(head), run_time=0.4)
        rows = [("", "日食", "月食"),
                ("起こる月", "新月", "満月"),
                ("並び方", "太陽・月・地球", "太陽・地球・月"),
                ("欠け始め", "西（右）側から", "東（左）側から"),
                ("見える場所", "せまい範囲", "月が見える所すべて"),
                ("種類", "皆既・金環・部分", "皆既・部分")]
        grid = VGroup()
        xs = [-4.9, -0.7, 3.9]
        for r, row in enumerate(rows):
            y = 2.2 - r * 0.78
            for c, (x, v) in enumerate(zip(xs, row)):
                col = th.MUTED if (r == 0 or c == 0) else th.TEXT
                if r == 0 and c > 0:
                    col = th.SUN if c == 1 else th.MOON
                grid.add(T(v, th.SIZE_BODY if r else th.SIZE_BODY, col, weight="BOLD" if r == 0 else "NORMAL").move_to([x, y, 0]))
        self.say("日食と月食を、くらべてみましょう。")
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in grid], lag_ratio=0.04), run_time=2.4)
        self.sync(freeze=True)
        self.say("月の動きは、西から東です。だから、日食は西から、月食は東から欠け始めます。")
        self.sync(freeze=True)
        self.play(FadeOut(grid), FadeOut(head), run_time=0.5)

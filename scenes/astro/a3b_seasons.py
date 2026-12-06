"""A3b 季節の変化と地軸の傾き（3D）。
カメラ: ①公転面を斜め上から（地軸が4つの位置で平行なことを見る） ②地軸と太陽光を含む面を真横から（az=0, el=4）。
②では、夏至は太陽が左、冬至は太陽が右に見える。傾き・南中高度・昼夜の境目を「断面」で読むため。
③は地軸の真上から（昼の長さ＝緯線の明るい部分）。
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

LAT = A.LAT_JAPAN
R_ORBIT, R_EARTH_O, R_SUN_O = 3.4, 0.62, 1.0
R_E = 1.45


def ring(c, axis, r, n=120):
    """axis に垂直な円（中心 c、半径 r）"""
    axis = np.asarray(axis, float) / np.linalg.norm(axis)
    u = np.cross(axis, [1, 0, 0]);
    if np.linalg.norm(u) < 1e-6: u = np.cross(axis, [0, 1, 0])
    u /= np.linalg.norm(u); v = np.cross(axis, u)
    t = np.radians(np.linspace(0, 360, n, endpoint=False))
    return np.asarray(c)[None, :] + r * (np.cos(t)[:, None] * u[None, :] + np.sin(t)[:, None] * v[None, :]), u, v


def lat_circle(lat, r, ax, noon_dir):
    """緯度 lat の緯線上の点列（地球中心原点）。noon_dir=経線0の方向。"""
    pts, u, v = ring(ax * r * math.sin(math.radians(lat)), ax, r * math.cos(math.radians(lat)))
    return pts


def meridian_basis(phi):
    """正午の観測者（太陽に向く経線）での基底。p=天頂、s=南（地平線上で太陽側）、軸=地軸。"""
    ax = A.axis_vector()
    sd = A.sun_dir_from_earth(phi)
    h = sd - ax * np.dot(sd, ax)            # 軸に垂直な成分（正午の経線の水平方向）
    h = h / np.linalg.norm(h)
    la = math.radians(LAT)
    p = math.cos(la) * h + math.sin(la) * ax
    s = -math.sin(la) * h + math.cos(la) * ax   # 北向き（地平線上）。南は -s
    return ax, sd, h, p, -s


class A3bSeasons(SciScene):
    def construct(self):
        phi = ValueTracker(90.0)
        spin = ValueTracker(0.0)
        # phi は「どの季節の断面を見せるか」を選ぶ状態（アニメする時間量ではない）ので track しない
        # --- 表示切替用 ---
        a_ghost = ValueTracker(0.0)   # 4つの地球と地軸（概観）
        a_sect = ValueTracker(0.0)    # 断面（軸・赤道・緯線・観測者・太陽光）
        a_alt = ValueTracker(0.0)     # 地平面と南中高度の弧
        a_pole = ValueTracker(0.0)    # 極の昼・夜の帯
        a_top = ValueTracker(0.0)     # 真上から: 緯線の明暗
        mode = {"view": "orbit", "show_obs": False}

        def noon_spin(ph):
            return G.lon_facing_sun(ph)    # 経度0の観測者が正午になる自転角

        def draw(gl, cam, st):
            ph = phi.get_value()
            if mode["view"] == "orbit":
                G.draw_bg_stars(gl)
                G.draw_sun(gl, R_SUN_O)
                G.draw_orbit(gl, R_ORBIT)
                ax = A.axis_vector()
                if a_ghost.get_value() > 0.01:
                    for name, pp in A.SEASON_PHI.items():
                        ep = A.earth_position(pp, R_ORBIT)
                        G.draw_earth(gl, ep, R_EARTH_O, pp, 0.0)
                        col = (1.0, 0.30, 0.30)
                        gl.polyline(np.array([ep - ax * 1.1, ep + ax * 1.1]), color=col, width=5, alpha=a_ghost.get_value())
                        gl.polyline(ring(ep, ax, R_EARTH_O * 1.0)[0], color=(0.8, 0.85, 1.0), width=2.5, alpha=0.7 * a_ghost.get_value(), closed=True)
                        # 太陽→地球の向き（細い線）
                        gl.polyline(np.array([(0, 0, 0), ep * 0.82]), color=(1.0, 0.82, 0.25), width=2, alpha=0.35 * a_ghost.get_value())
                # 公転の矢印は A1 で扱った。ここでは出さない
                return
            if mode["view"] == "top":
                th_ = noon_spin(ph)
                ax = A.axis_vector(); sd = A.sun_dir_from_earth(ph)
                gl.sphere((0, 0, 0), R_E, "earth", model_rot=G.earth_model(spin.get_value()), sun_dir=sd, texture=G.EARTH_TEX, ambient=0.14)
                al = a_top.get_value()
                for lat, col in ((LAT, None),):
                    pts = lat_circle(lat, R_E * 1.01, ax, None)
                    lit = (pts @ sd) > 0
                    n = len(pts)
                    seg_l, seg_d = [], []
                    for i in range(n):
                        j = (i + 1) % n
                        (seg_l if (lit[i] and lit[j]) else seg_d).append((pts[i], pts[j]))
                    for a, b in seg_l:
                        gl.polyline(np.array([a, b]), color=(1.0, 0.82, 0.25), width=8, alpha=al)
                    for a, b in seg_d:
                        gl.polyline(np.array([a, b]), color=(0.45, 0.55, 0.85), width=8, alpha=al)
                gl.polyline(np.array([ax * -0.2, ax * 2.2]), color=(1.0, 0.30, 0.30), width=4, alpha=al)
                return
            # ---- 断面（太陽・地軸を含む面を真横から）----
            ax, sd, h, p, south = meridian_basis(ph)
            gl.sphere((0, 0, 0), R_E, "earth", model_rot=G.earth_model(spin.get_value()), sun_dir=sd, texture=G.EARTH_TEX, ambient=0.16)
            # 太陽（縮尺は実際と違う）と平行光線
            sun_c = sd * 5.9
            gl.sphere(sun_c, 0.75, "sun", color=(1.0, 0.80, 0.28))
            perp = ax - sd * float(np.dot(ax, sd)); perp /= np.linalg.norm(perp)     # sd に垂直で、地軸と太陽を含む面の中
            for k in (-1.7, -1.1, -0.55, 0.0, 0.55, 1.1, 1.7):
                off = perp * k
                if abs(k) < R_E * 0.999:
                    end = off + sd * math.sqrt(R_E ** 2 - k * k) * 1.02       # 地球の表面に当たる
                else:
                    end = off - sd * 1.8                                       # 地球をかすめて通る
                q0 = off + sd * 5.0
                gl.polyline(np.array([q0, end]), color=(1.0, 0.85, 0.3), width=4, alpha=0.9)
                if abs(k) < R_E * 0.999:
                    gl.mesh(np.array([[end + sd * 0.34 + perp * 0.11, end + sd * 0.34 - perp * 0.11, end]]), color=(1.0, 0.85, 0.3), alpha=0.95)
            if a_sect.get_value() > 0.01:
                al = a_sect.get_value()
                gl.polyline(np.array([ax * -2.15, ax * 2.35]), color=(1.0, 0.30, 0.30), width=6, alpha=al)           # 地軸
                gl.polyline(ring((0, 0, 0), ax, R_E * 1.01)[0], color=(0.8, 0.9, 1.0), width=4, alpha=0.9 * al, closed=True)   # 赤道
                gl.polyline(lat_circle(LAT, R_E * 1.01, ax, h), color=(0.55, 0.85, 1.0), width=4, alpha=0.8 * al, closed=True)  # 北緯36°
                # 昼夜の境目（大円 sd に垂直）
                tm = ring((0, 0, 0), sd, R_E * 1.01)[0]
                gl.polyline(tm, color=(1.0, 1.0, 1.0), width=3, alpha=0.8 * al, closed=True)
            if a_pole.get_value() > 0.01:
                al = a_pole.get_value()
                la_p = 90.0 - A.EPS
                for sgn, col in ((1, (0.55, 0.95, 1.0)), (-1, (1.0, 0.7, 0.4))):
                    pts = lat_circle(sgn * la_p, R_E * 1.012, ax, h)
                    gl.polyline(pts, color=col, width=6, alpha=al, closed=True)
            if mode["show_obs"]:
                o = p * R_E * 1.0
                gl.sphere(o * 1.015, 0.085, "planet", color=(1.0, 0.35, 0.35))
                if a_alt.get_value() > 0.01:
                    al = a_alt.get_value()
                    disc = []
                    e = np.cross(p, south); e /= np.linalg.norm(e)
                    for i in range(48):
                        t0, t1 = 2 * math.pi * i / 48, 2 * math.pi * (i + 1) / 48
                        a = o + 1.15 * (math.cos(t0) * south + math.sin(t0) * e)
                        b = o + 1.15 * (math.cos(t1) * south + math.sin(t1) * e)
                        disc.append([o, a, b])
                    gl.mesh(np.array(disc), color=(0.35, 0.80, 0.55), alpha=0.35 * al)
                    gl.polyline(np.array([o, o + south * 1.9]), color=(1, 1, 1), width=4, alpha=al, depth=False)           # 南の地平線
                    gl.polyline(np.array([o, o - south * 1.3]), color=(0.8, 0.8, 0.8), width=3, alpha=al, depth=False)     # 北の地平線
                    gl.polyline(np.array([o, o + p * 1.1]), color=(0.55, 0.85, 1.0), width=3, alpha=0.9 * al, depth=False)
                    gl.polyline(np.array([o, o + sd * 2.6]), color=(1.0, 0.85, 0.3), width=5, alpha=al, depth=False)       # 太陽の方向
                    ang = math.degrees(math.acos(float(np.clip(np.dot(south, sd), -1, 1))))
                    t = np.radians(np.linspace(0, ang, 40))
                    q = np.cross(south, sd); q = np.cross(q, south); q /= np.linalg.norm(q)
                    arc = o[None, :] + 1.0 * (np.cos(t)[:, None] * south[None, :] + np.sin(t)[:, None] * q[None, :])
                    gl.polyline(arc, color=(1.0, 0.72, 0.30), width=7, alpha=al, depth=False)

        st = SpaceStage(self, draw, az=-90, el=24, dist=12.5, fov=36, shift=(0.0, 0.10))
        st.state_key = lambda: (round(phi.get_value(), 3), round(spin.get_value(), 2), mode["view"], mode["show_obs"],
                                round(a_ghost.get_value(), 3), round(a_sect.get_value(), 3), round(a_alt.get_value(), 3),
                                round(a_pole.get_value(), 3), round(a_top.get_value(), 3))
        st.occluders = [(lambda: (0, 0, 0), R_E)]

        def go_section(ph, sun_side):
            """断面ビューに切り替える。カメラは「地軸と太陽の向きを含む面」を真横から見る向き。
            sun_side=-1: 太陽が画面左、+1: 画面右に見えるように向きの符号を選ぶ。"""
            phi.set_value(ph)
            spin.set_value(noon_spin(ph))
            mode["view"] = "sect"
            ax_, sd_ = A.axis_vector(), A.sun_dir_from_earth(ph)
            n = np.cross(ax_, sd_); n /= np.linalg.norm(n)
            for sgn in (1, -1):
                c = sgn * n
                right = np.cross(-c, [0, 0, 1.0])
                if np.sign(np.dot(right, sd_)) == sun_side or abs(np.dot(right, sd_)) < 1e-9:
                    break
            if c[2] < -1e-9:
                c = -c if abs(np.dot(np.cross(-(-c), [0, 0, 1.0]), sd_)) < 1e-9 else c
            st.az.set_value(math.degrees(math.atan2(c[1], c[0])))
            st.el.set_value(math.degrees(math.asin(float(np.clip(c[2], -1, 1)))))
            st.dist.set_value(10.5); st.tx.set_value(0.0); st.ty.set_value(0.0); st.tz.set_value(0.0)
            st.shift = (-0.12 * sun_side, 0.0)

        # ================= ① 4つの季節の地軸 =================
        title = Title("季節の変化と地軸の傾き")
        self.say("地球は、地軸を傾けたまま、太陽のまわりを回っています。")
        self.play(FadeIn(title), a_ghost.animate.set_value(1.0), run_time=1.6)
        labs = []
        for name, pp in A.SEASON_PHI.items():
            ep = A.earth_position(pp, R_ORBIT)
            off = {"春分": (0.0, -0.95), "夏至": (0.0, 0.95), "秋分": (0.0, 0.95), "冬至": (0.0, -0.95)}[name]
            lab = st.label(name, ep, offset=off, color=th.WARN, hide_when_occluded=False)
            labs.append(lab)
        self.play(*[FadeIn(l) for l in labs], run_time=0.8)
        self.sync(freeze=True)
        self.say("地軸は、公転面に垂直な向きから、二十三・四度傾いています。", "地軸は、公転面に垂直な向きから、23.4度傾いています。")
        self.sync(freeze=True)
        self.say("そして、どの位置でも、地軸は同じ向きのまま、平行です。")
        par = T("地軸の向きは、公転しても変わらない", th.SIZE_BODY, th.OK)
        par.move_to([0, -2.0, 0])
        self.play(FadeIn(par), run_time=0.6)
        self.sync(freeze=True)
        self.play(FadeOut(par), run_time=0.4)

        # ================= ② 夏至の断面 =================
        self.play(FadeOut(title), *[FadeOut(l) for l in labs], a_ghost.animate.set_value(0.0), run_time=0.6)
        go_section(90.0, -1)
        mode["show_obs"] = True
        title2 = Title("夏至（6月ごろ）")
        self.say("夏至のころです。北半球が、太陽のほうへ傾いています。")
        self.play(FadeIn(title2), a_sect.animate.set_value(1.0), run_time=1.4)
        lab_sun = st.label("太陽", lambda: A.sun_dir_from_earth(phi.get_value()) * 5.9, offset=(0, 1.05), color=th.SUN, hide_when_occluded=False)
        lab_ax = st.label("地軸", lambda: A.axis_vector() * 2.35, offset=(0.0, 0.5), color=th.AXIS, hide_when_occluded=False)
        self.play(FadeIn(lab_sun), FadeIn(lab_ax), run_time=0.6)
        self.sync(freeze=True)

        self.say("太陽が真上に来る緯度は、北緯二十三・四度です。北半球は、日光がたくさん当たります。", "太陽が真上に来る緯度は、北緯23.4度です。北半球は、日光がたくさん当たります。")
        sub = T("太陽が真上に来る緯度：北緯23.4°", th.SIZE_NOTE, th.SUN)
        sub.to_corner(UL, buff=0.35).shift(DOWN * 0.8)
        self.play(FadeIn(sub), run_time=0.5)
        self.sync(freeze=True)

        self.say("日本では、太陽の高さが、一年で一番高くなります。")
        self.play(a_alt.animate.set_value(1.0), run_time=1.0)
        lab_obs = st.label("日本（北緯36°）", lambda: meridian_basis(phi.get_value())[3] * R_E, offset=(-1.2, 0.85), color=th.EARTH, hide_when_occluded=False)
        self.play(FadeIn(lab_obs), run_time=0.5)
        self.sync(freeze=True)
        dec = A.declination(90.0)
        alt = A.culmination_altitude(LAT, dec)
        self.say(f"南中高度は、九十度ひく三十六度たす二十三・四度で、{alt:.1f}度です。", f"南中高度は、90度ひく36度たす23.4度で、{alt:.1f}度です。")
        eq = T(f"90° − 36° + 23.4° ＝ {alt:.1f}°", th.SIZE_BODY, th.WARN)
        eq.move_to([-3.6, -1.75, 0])
        eq.qa_allow = False
        self.play(FadeIn(eq), run_time=0.7)
        def alt_pos():
            _, sd_, _, p_, s_ = meridian_basis(phi.get_value())
            m = s_ + sd_
            return p_ * R_E + 1.25 * m / np.linalg.norm(m)
        lab_alt = st.label(f"南中高度 {alt:.1f}°", alt_pos, offset=(-0.15, 0.4), color=th.WARN, hide_when_occluded=False)
        self.play(FadeIn(lab_alt), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(eq), FadeOut(lab_alt), run_time=0.4)

        self.say("北緯六十六・六度より北では、一日中、太陽がしずみません。これが白夜、極昼です。", "北緯66.6度より北では、一日中、太陽がしずみません。これが極昼です。")
        self.play(a_pole.animate.set_value(1.0), run_time=1.0)
        lab_p = st.label("北緯66.6°", lambda: ring((0, 0, 0), A.axis_vector(), 1)[0][0] * 0 + A.axis_vector() * R_E * math.sin(math.radians(90 - A.EPS)) + meridian_basis(phi.get_value())[2] * R_E * math.cos(math.radians(90 - A.EPS)),
                         offset=(-0.9, 0.55), color=th.HINT, hide_when_occluded=False)
        self.play(FadeIn(lab_p), run_time=0.5)
        self.sync(freeze=True)
        self.say("南極側は、一日中、太陽が出ない、極夜になります。")
        self.sync(freeze=True)
        self.play(FadeOut(lab_p), FadeOut(sub), run_time=0.4)

        # ================= 昼の長さ（真上から）=================
        title2b = Title("夏至の昼の長さ")
        self.play(FadeOut(title2), FadeIn(title2b), run_time=0.4)
        mode["view"] = "top"; mode["show_obs"] = False
        self.say("地軸の真上から見ましょう。北緯三十六度の緯線のうち、明るい部分が昼です。", "地軸の真上から見ましょう。北緯36度の緯線のうち、明るい部分が昼です。")
        self.play(st.az.animate.set_value(-90.0), st.el.animate.set_value(90.0 - A.EPS), st.dist.animate.set_value(6.6), st.tx.animate.set_value(0.0),
                  a_top.animate.set_value(1.0), a_sect.animate.set_value(0.0), a_pole.animate.set_value(0.0),
                  a_alt.animate.set_value(0.0), run_time=2.4, rate_func=smooth)
        self.play(FadeOut(lab_sun), FadeOut(lab_ax), FadeOut(lab_obs), run_time=0.3)
        dl = A.day_length(LAT, dec)
        self.say(f"夏至は、昼の長さが、約{dl:.1f}時間です。夜より長くなります。", f"夏至は、昼の長さが、約{dl:.1f}時間です。夜より長くなります。")
        info = T(f"昼 {dl:.1f}時間　夜 {24 - dl:.1f}時間", th.SIZE_BODY, th.WARN)
        info.move_to([-3.6, 2.35, 0])
        legend = VGroup(T("黄：昼（明るい側）", th.SIZE_NOTE, "#FFD23F"), T("青：夜（暗い側）", th.SIZE_NOTE, "#8FA9FF")).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        legend.move_to([-4.8, 1.2, 0])
        legend.align_to(info, LEFT)
        self.play(FadeIn(info), FadeIn(legend), run_time=0.6)
        self.sync(freeze=True)
        self.play(FadeOut(info), FadeOut(legend), FadeOut(title2b), a_top.animate.set_value(0.0), run_time=0.5)

        # ================= ③ 冬至 =================
        mode["show_obs"] = True
        go_section(270.0, +1)
        title3 = Title("冬至（12月ごろ）")
        self.say("冬至のころです。北半球は、太陽と反対側へ傾いています。")
        self.play(FadeIn(title3), a_sect.animate.set_value(1.0), a_alt.animate.set_value(1.0), run_time=1.2)
        lab_sun2 = st.label("太陽", lambda: A.sun_dir_from_earth(phi.get_value()) * 5.9, offset=(0, 1.05), color=th.SUN, hide_when_occluded=False)
        self.play(FadeIn(lab_sun2), run_time=0.4)
        self.sync(freeze=True)
        dec_w = A.declination(270.0)
        alt_w = A.culmination_altitude(LAT, dec_w)
        dl_w = A.day_length(LAT, dec_w)
        self.say("太陽が真上に来るのは、南緯二十三・四度です。日本では、日光が斜めに当たります。", "太陽が真上に来るのは、南緯23.4度です。日本では、日光が斜めに当たります。")
        self.sync(freeze=True)
        self.say(f"南中高度は、九十度ひく三十六度ひく二十三・四度で、{alt_w:.1f}度です。", f"南中高度は、90度ひく36度ひく23.4度で、{alt_w:.1f}度です。")
        eqw = T(f"90° − 36° − 23.4° ＝ {alt_w:.1f}°", th.SIZE_BODY, th.WARN)
        eqw.move_to([-3.6, -1.75, 0])
        self.play(FadeIn(eqw), run_time=0.6)
        self.sync(freeze=True)
        self.say(f"昼の長さも短くなって、約{dl_w:.1f}時間です。")
        self.sync(freeze=True)
        self.play(FadeOut(eqw), FadeOut(lab_sun2), FadeOut(title3), run_time=0.5)

        # ================= ④ 春分・秋分 =================
        go_section(180.0, +1)
        title4 = Title("春分・秋分")
        self.say("春分と秋分は、地軸が、太陽の向きに対して横向きです。")
        self.play(FadeIn(title4), run_time=0.6)
        self.sync(freeze=True)
        alt_e = A.culmination_altitude(LAT, 0.0)
        self.say(f"太陽は赤道の真上に来ます。南中高度は、九十度ひく三十六度で、{alt_e:.0f}度です。", f"太陽は赤道の真上に来ます。南中高度は、90度ひく36度で、{alt_e:.0f}度です。")
        eqe = T(f"90° − 36° ＝ {alt_e:.0f}°", th.SIZE_BODY, th.WARN)
        eqe.move_to([-3.6, -1.75, 0])
        self.play(FadeIn(eqe), run_time=0.6)
        self.sync(freeze=True)
        self.say("昼と夜の長さは、ほぼ同じ、十二時間ずつになります。", "昼と夜の長さは、ほぼ同じ、12時間ずつになります。")
        self.sync(freeze=True)
        self.play(FadeOut(eqe), FadeOut(title4), run_time=0.4)

        # ================= まとめ =================
        self.say("春分・秋分を基準に、夏至は23.4度高く、冬至は23.4度低くなります。", "春分・秋分を基準に、夏至は23.4度高く、冬至は23.4度低くなります。")
        self.play(FadeOut(st.view), run_time=0.5)
        self.remove(st.view)
        head = Title("まとめ：北緯36°の南中高度")
        self.play(FadeIn(head), run_time=0.4)
        rows = [("夏至", A.culmination_altitude(LAT, A.declination(90.0)), "90 − 36 + 23.4"),
                ("春分・秋分", A.culmination_altitude(LAT, 0.0), "90 − 36"),
                ("冬至", A.culmination_altitude(LAT, A.declination(270.0)), "90 − 36 − 23.4")]
        grid = VGroup()
        for r, (n, v, f) in enumerate(rows):
            y = 1.5 - r * 1.15
            a = T(n, th.SIZE_BODY + 4, th.TEXT, weight="BOLD").move_to([-4.6, y, 0])
            b = T(f"{f}  ＝  {v:.1f}°".replace(".0°", "°"), th.SIZE_BODY + 4, th.WARN).move_to([1.4, y, 0])
            grid.add(a, b)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in grid], lag_ratio=0.2), run_time=2.0)
        rule = T("南中高度 ＝ 90° − 緯度 ＋ 太陽の赤緯", th.SIZE_BODY, th.OK).move_to([0, -1.9, 0])
        self.play(FadeIn(rule), run_time=0.6)
        self.sync(freeze=True)
        self.play(FadeOut(grid), FadeOut(rule), FadeOut(head), run_time=0.5)

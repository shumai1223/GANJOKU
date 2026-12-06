"""A1 地球の公転と黄道12星座（3D）。
カメラ: 黄道面を斜め上から見る(el=38°)。途中で北極側(el=80°)へ上がるのは「反時計回り」を読むため（理由つき）。
"""
import math
from manim import *
import numpy as np
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Title
from lib.space import SpaceStage
from lib.gl3d import ROOT
from lib import astro3d as G
from model import astro as A, skydata as S

R_ORBIT, R_STAR, R_EARTH, R_SUN = 3.4, 6.9, 0.95, 1.05
SPIN_RATE = 60.0          # 見た目の自転 [deg/s]（実際の速さではない。fps に依存しない）
YEAR_RATE = 30.0          # 公転 [deg/s]（1か月=1秒の「早送り」）


def ja(abbr):
    return S.JA[abbr]


class A1Orbit(SciScene):
    def construct(self):
        phi = ValueTracker(0.0)
        spin = ValueTracker(0.0)
        self.track("公転角phi", phi, "inc")
        self.track("自転角spin", spin, "inc")
        ring_a = ValueTracker(0.0)      # 星座の濃さ
        beam_a = ValueTracker(0.0)
        hl = {"sun": None, "mid": None}
        arrow_a = ValueTracker(0.0)

        def draw(gl, cam, st):
            G.draw_bg_stars(gl)
            if ring_a.get_value() > 0.01:
                hmap = {}
                if hl["sun"]: hmap[hl["sun"]] = ((1.0, 0.82, 0.25), 4.5)
                if hl["mid"]: hmap[hl["mid"]] = ((0.45, 0.85, 1.0), 4.5)
                G.draw_zodiac(gl, R_STAR, hmap, base_alpha=0.6 * ring_a.get_value())
            G.draw_sun(gl, R_SUN)
            G.draw_orbit(gl, R_ORBIT)
            ep = A.earth_position(phi.get_value(), R_ORBIT)
            if beam_a.get_value() > 0.01:
                e_hat = ep / np.linalg.norm(ep)
                al = beam_a.get_value()
                if hl["sun"]:
                    gl.polyline(np.array([ep, e_hat * -R_STAR]), color=(1.0, 0.82, 0.25), width=4, alpha=0.9 * al)
                if hl["mid"]:
                    gl.polyline(np.array([ep, e_hat * R_STAR]), color=(0.45, 0.85, 1.0), width=4, alpha=0.9 * al)
            G.draw_earth(gl, ep, R_EARTH, phi.get_value(), spin.get_value())
            if arrow_a.get_value() > 0.01:       # 公転の向き（進行方向の矢印: 接線方向）
                p = phi.get_value()
                t = np.radians(np.linspace(p + 18, p + 52, 20))
                gl.polyline(np.c_[R_ORBIT * np.cos(t), R_ORBIT * np.sin(t), 0 * t], color=(1, 0.55, 0.2), width=7, alpha=arrow_a.get_value())
                e = np.radians(p + 55)
                tip = np.array([R_ORBIT * math.cos(e), R_ORBIT * math.sin(e), 0])
                tan = np.array([-math.sin(e), math.cos(e), 0])
                nor = np.array([math.cos(e), math.sin(e), 0])
                tri = np.array([tip + tan * 0.35, tip - tan * 0.05 + nor * 0.22, tip - tan * 0.05 - nor * 0.22])
                gl.mesh(tri[None], color=(1, 0.55, 0.2), alpha=arrow_a.get_value(), depth_test=False)

        st = SpaceStage(self, draw, az=-90, el=36, dist=21.0, fov=36, shift=(0.0, 0.16))
        st.state_key = lambda: (round(phi.get_value(), 4), round(spin.get_value(), 3), round(ring_a.get_value(), 3),
                                round(beam_a.get_value(), 3), round(arrow_a.get_value(), 3), hl["sun"], hl["mid"])
        st.occluders = [(lambda: (0, 0, 0), R_SUN), (lambda: A.earth_position(phi.get_value(), R_ORBIT), R_EARTH)]
        spin.add_updater(lambda m, dt: m.increment_value(SPIN_RATE * dt))
        self.add(spin)

        note = T("大きさ・距離は実際とちがいます", th.SIZE_NOTE, th.MUTED)
        note.to_corner(UL, buff=0.3)
        note.qa_skip = False

        # ---------------- 1. 公転 ----------------
        title = Title("地球の公転")
        self.say("地球は、太陽のまわりを、一年かけて一周しています。")
        self.play(FadeIn(title), run_time=0.8)
        earth_lab = st.label("地球", lambda: A.earth_position(phi.get_value(), R_ORBIT), offset=(0, 0.75))
        sun_lab = st.label("太陽", lambda: (0, 0, 0), offset=(0, -0.95), color=th.SUN)
        self.play(FadeIn(earth_lab), FadeIn(sun_lab), FadeIn(note), run_time=0.6)
        self.sync(freeze=True)

        self.say("これを、地球の公転といいます。")
        self.play(phi.animate.set_value(phi.get_value() + 120), run_time=3.2, rate_func=smooth)
        self.sync(freeze=True)

        self.say("向きは、北極側から見て、反時計回りです。")
        dirlab = T("公転の向き：反時計回り（北極側から見て）", th.SIZE_NOTE, "#FFA25A")
        dirlab.to_edge(DOWN, buff=1.75)
        self.play(arrow_a.animate.set_value(1.0), FadeIn(dirlab), run_time=0.8)
        self.play(st.el.animate.set_value(80), run_time=2.0, rate_func=smooth)     # 北極側から読む
        self.play(phi.animate.set_value(phi.get_value() + 90), run_time=2.4, rate_func=smooth)
        self.sync(freeze=True)
        self.play(st.el.animate.set_value(38), FadeOut(dirlab), arrow_a.animate.set_value(0.0), run_time=1.6, rate_func=smooth)

        self.say("自転も同じ向き、反時計回りです。")
        spin_lab = T("自転：北極側から見て反時計回り", th.SIZE_NOTE, th.EARTH)
        spin_lab.to_edge(DOWN, buff=1.75)
        self.play(FadeIn(spin_lab), run_time=0.6)
        self.sync(freeze=True)
        self.play(FadeOut(spin_lab), run_time=0.4)

        # 1年360° = 1日約1° = 1か月約30°
        self.say("一年で三百六十度ですから、一日に約一度、一か月に約三十度です。", "一年で360度ですから、一日に約1度、一か月に約30度です。")
        rule = VGroup(T("1年  → 360°", th.SIZE_BODY), T("1か月 → 約30°", th.SIZE_BODY), T("1日   → 約1°", th.SIZE_BODY))
        rule.arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_corner(UL, buff=0.35).shift(DOWN * 0.7)
        panel = RoundedRectangle(corner_radius=0.15, width=rule.width + 0.5, height=rule.height + 0.4, stroke_width=0,
                                 fill_color="#000000", fill_opacity=0.55).move_to(rule)
        panel.qa_skip = True
        rg = VGroup(panel, rule)
        self.play(FadeIn(rg), run_time=0.7)
        self.play(phi.animate.set_value(phi.get_value() + 150), run_time=4.0, rate_func=smooth)   # 5か月ぶん
        self.sync(freeze=True)
        p_now = phi.get_value()
        nxt = (math.floor(p_now / 360.0) + 1) * 360.0
        self.play(phi.animate.set_value(nxt), FadeOut(rg), run_time=2.0, rate_func=smooth)       # 春分の位置まで進める（逆戻りしない）
        self.play(FadeOut(title), run_time=0.4)

        # ---------------- 2. 黄道12星座 ----------------
        title2 = Title("黄道12星座")
        self.say("地球から見て、太陽の向こう側にも、星座が並んでいます。")
        self.play(FadeIn(title2), ring_a.animate.set_value(1.0), run_time=2.0)
        zd = G.zodiac_data()
        labs = {}
        for a in S.ZODIAC:
            c = zd[a]["center"] * (R_STAR + 0.15)
            labs[a] = st.label(ja(a), c, offset=(0, 0.38), hide_when_occluded=False)
        self.play(*[FadeIn(l) for l in labs.values()], run_time=1.2)
        self.sync(freeze=True)
        self.say("太陽の通り道にある十二の星座を、黄道十二星座といいます。")
        self.sync(freeze=True)
        self.say("三百六十度を十二で割って、一つの星座は三十度ずつです。", "360度を12で割って、一つの星座は30度ずつです。")
        self.sync(freeze=True)
        self.say("これは教科書のモデルです。実際の星座の大きさは、ばらばらです。")
        note2 = T("教科書のモデル：12星座を30°ずつ等間隔に並べる", th.SIZE_NOTE, th.MUTED)
        note2.next_to(title2, DOWN, buff=0.12)
        self.play(FadeIn(note2), run_time=0.6)
        self.sync(freeze=True)
        self.play(FadeOut(note2), run_time=0.4)

        # ---------------- 3. 4つの季節の位置で止まる ----------------
        self.play(FadeOut(title2), FadeOut(note), run_time=0.3)
        title3 = Title("季節と見える星座")
        self.play(FadeIn(title3), run_time=0.4)
        results = []
        for k, (name, ph) in enumerate(A.SEASON_PHI.items()):
            cur = phi.get_value()
            target = math.ceil((cur - ph) / 360.0 - 1e-9) * 360.0 + ph      # 現在値から見て次に来る（逆戻りしない）
            hl["sun"], hl["mid"] = None, None
            self.play(beam_a.animate.set_value(0.0), run_time=0.3)
            if target - cur > 1e-6:
                self.play(phi.animate.set_value(target), run_time=2.6, rate_func=smooth)
            lam_sun = A.sun_ecliptic_longitude(ph)
            sun_abbr = [a for a, l in S.MODEL_CENTER_LON.items() if abs(l - lam_sun) < 1e-6][0]
            mid_abbr = [a for a, l in S.MODEL_CENTER_LON.items() if abs(l - (lam_sun + 180) % 360) < 1e-6][0]
            chip = T(f"{name}　　太陽の向き：{ja(sun_abbr)}　　真夜中に南中：{ja(mid_abbr)}", th.SIZE_NOTE + 4, th.TEXT)
            season_tag = T(name, th.SIZE_TITLE, th.WARN, weight="BOLD").move_to([5.6, th.TITLE_Y, 0])
            self.play(FadeIn(season_tag), run_time=0.3)
            hl["sun"] = sun_abbr
            self.say(f"地球が{name}の位置にあるとき、太陽は、{ja(sun_abbr)}の方向にあります。")
            self.play(beam_a.animate.set_value(1.0), labs[sun_abbr][-1].animate.set_color(th.SUN), run_time=1.0)
            self.sync(freeze=True)
            hl["mid"] = mid_abbr
            self.say(f"そのとき、真夜中に南中するのは、反対側の、{ja(mid_abbr)}です。")
            self.play(beam_a.animate.set_value(1.0), labs[mid_abbr][-1].animate.set_color(th.HINT), run_time=0.8)
            self.sync(freeze=True)
            results.append((name, ja(sun_abbr), ja(mid_abbr)))
            self.play(FadeOut(season_tag), labs[sun_abbr][-1].animate.set_color(th.TEXT),
                      labs[mid_abbr][-1].animate.set_color(th.TEXT), run_time=0.4)
        hl["sun"], hl["mid"] = None, None
        self.play(beam_a.animate.set_value(0.0), run_time=0.3)

        # ---------------- 4. まとめカード ----------------
        self.say("太陽の反対側にある星座が、真夜中に南中します。これが基本のルールです。")
        self.play(FadeOut(title3), FadeOut(st.view), *[FadeOut(l) for l in labs.values()], FadeOut(earth_lab), FadeOut(sun_lab), run_time=0.8)
        self.remove(st.view)
        head_t = Title("まとめ：季節と星座")
        self.play(FadeIn(head_t), run_time=0.4)
        cols = [-4.6, -0.4, 4.2]
        hdr = [T("季節", th.SIZE_BODY, th.MUTED), T("太陽の向き", th.SIZE_BODY, th.SUN), T("真夜中に南中", th.SIZE_BODY, th.HINT)]
        grid = VGroup()
        for c, h in zip(cols, hdr):
            h.move_to([c, 2.2, 0]); grid.add(h)
        for r, (n, a, b) in enumerate(results):
            y = 1.3 - r * 0.8
            for c, txt, colr in zip(cols, (n, a, b), (th.TEXT, th.TEXT, th.TEXT)):
                t = T(txt, th.SIZE_BODY + 4, colr, weight="BOLD" if c == cols[0] else "NORMAL")
                t.move_to([c, y, 0]); grid.add(t)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in grid], lag_ratio=0.06), run_time=2.2)
        rule = T("ルール：太陽と反対側の星座が、真夜中に南中する", th.SIZE_BODY, th.OK)
        rule.move_to([0, -2.1, 0])
        self.play(FadeIn(rule), run_time=0.6)
        self.sync(freeze=True)
        self.play(FadeOut(grid), FadeOut(rule), FadeOut(head_t), run_time=0.6)

"""A4 月の公転と満ち欠け（3D）。
カメラ: 北極の真上（el=89°）から。月の公転が「反時計回り」で、光る側がいつも太陽側になることを読むため。
右上に「地球から見た月」を2Dで並べる（形は model.astro_prob_x2.moon_glyph から）。
地球には観測者を立て、自転で観測者が月の真下に来る時刻＝月の南中時刻を示す。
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
from lib.astro2d_x2 import moon_disc
from model import astro as A
from model import astro_prob_x2 as P

R_M_ORBIT, R_EARTH, R_MOON = 2.0, 0.95, 0.40
SUN_DIR = np.array([1.0, 0.0, 0.0])
LON_OBS = 140.0
PHASES = [(0, "新月"), (45, "三日月"), (90, "上弦の月"), (135, "十日夜ごろの月"), (180, "満月"),
          (225, "十八夜ごろの月"), (270, "下弦の月"), (315, "二十六夜ごろの月")]
CLOCK = [(0.0, "12時"), (90.0, "18時"), (180.0, "0時"), (270.0, "6時")]


def hour_text(h):
    h = h % 24
    return {0: "0時"}.get(int(round(h)) % 24, f"{int(round(h)) % 24}時")


class A4Moon(SciScene):
    def construct(self):
        E = ValueTracker(0.0)       # 月の離角（反時計回り・単調増加）
        psi = ValueTracker(0.0)     # 観測者の位置角（太陽方向から反時計回り）
        self.track("月の離角E", E, "inc")
        self.track("観測者角psi", psi, "inc")
        a_arrow = ValueTracker(0.0)
        a_obs = ValueTracker(0.0)
        a_dir = ValueTracker(0.0)
        a_line = ValueTracker(0.0)

        def moon_pos(e):
            t = math.radians(e)
            return R_M_ORBIT * np.array([math.cos(t), math.sin(t), 0.0])

        def draw(gl, cam, st):
            G.draw_bg_stars(gl)
            ps = psi.get_value()
            gl.sphere((0, 0, 0), R_EARTH, "earth", model_rot=rot_z(ps - LON_OBS), sun_dir=SUN_DIR, texture=G.EARTH_TEX, ambient=0.10)
            t = np.radians(np.linspace(0, 360, 360, endpoint=False))
            gl.polyline(np.c_[R_M_ORBIT * np.cos(t), R_M_ORBIT * np.sin(t), 0 * t], color=(0.62, 0.66, 0.78), width=3, alpha=0.8, closed=True)
            mp = moon_pos(E.get_value())
            gl.sphere(mp, R_MOON, "moon", sun_dir=SUN_DIR, ambient=0.03)
            # 太陽の光（右から）
            for y in (-0.8, -0.4, 0.0, 0.4, 0.8):
                a, b = np.array([6.6, y, 0.0]), np.array([4.3, y, 0.0])
                gl.polyline(np.array([a, b]), color=(1.0, 0.85, 0.3), width=5, alpha=0.95)
                gl.mesh(np.array([[b + np.array([0.0, 0.0, 0]), b + np.array([0.34, 0.14, 0]), b + np.array([0.34, -0.14, 0])]]), color=(1.0, 0.85, 0.3), alpha=0.95)
            if a_arrow.get_value() > 0.01:       # 公転の向き
                e0 = E.get_value()
                tt = np.radians(np.linspace(e0 + 14, e0 + 46, 20))
                gl.polyline(np.c_[R_M_ORBIT * np.cos(tt), R_M_ORBIT * np.sin(tt), 0 * tt], color=(1, 0.55, 0.2), width=7, alpha=a_arrow.get_value())
                e = np.radians(e0 + 49)
                tip = np.array([R_M_ORBIT * math.cos(e), R_M_ORBIT * math.sin(e), 0])
                tan = np.array([-math.sin(e), math.cos(e), 0]); nor = np.array([math.cos(e), math.sin(e), 0])
                gl.mesh(np.array([[tip + tan * 0.33, tip - tan * 0.04 + nor * 0.2, tip - tan * 0.04 - nor * 0.2]]), color=(1, 0.55, 0.2), alpha=a_arrow.get_value(), depth_test=False)
            if a_line.get_value() > 0.01:        # 地球→月
                gl.polyline(np.array([[0, 0, 0.01], mp]), color=(0.8, 0.85, 1.0), width=3, alpha=0.55 * a_line.get_value())
            if a_obs.get_value() > 0.01:
                al = a_obs.get_value()
                o = np.array([math.cos(math.radians(ps)), math.sin(math.radians(ps)), 0.0])
                tn = np.array([-o[1], o[0], 0.0])
                gl.sphere(o * R_EARTH * 1.03, 0.08, "planet", color=(1.0, 0.35, 0.35))
                gl.polyline(np.array([o * R_EARTH, o * (R_EARTH + 0.45)]), color=(0.55, 0.85, 1.0), width=4, alpha=al, depth=False)     # 天頂
                gl.polyline(np.array([o * R_EARTH - tn * 0.6, o * R_EARTH + tn * 0.6]), color=(1, 1, 1), width=4, alpha=al, depth=False)   # 地平線
            if a_dir.get_value() > 0.01:        # 時刻の目盛り（空間に固定）
                for ang, _ in CLOCK:
                    q = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0.0])
                    gl.polyline(np.array([q * (R_EARTH + 0.05), q * (R_EARTH + 0.3)]), color=(1.0, 0.82, 0.25), width=3, alpha=a_dir.get_value())

        st = SpaceStage(self, draw, az=-90, el=89, dist=13.5, fov=36, shift=(-0.22, 0.075))
        st.state_key = lambda: (round(E.get_value(), 3), round(psi.get_value(), 3), round(a_arrow.get_value(), 3),
                                round(a_obs.get_value(), 3), round(a_dir.get_value(), 3), round(a_line.get_value(), 3))
        st.occluders = [(lambda: (0, 0, 0), R_EARTH), (lambda: moon_pos(E.get_value()), R_MOON)]

        # ---------- 右側のパネル（地球から見た月）----------
        panel_c = np.array([5.2, 2.05, 0.0])
        head_g = T("地球から見た月", th.SIZE_NOTE, th.MUTED).move_to([5.0, 3.0, 0])
        glyph = {"g": None}
        name_t = {"t": None}

        def set_glyph(e, label, extra=None, run=0.5):
            g = moon_disc(e, r=0.55, center=panel_c)
            nt = T(label, th.SIZE_BODY, th.TEXT).move_to([5.0, 1.3, 0])
            anims = [FadeIn(g), FadeIn(nt)]
            if glyph["g"] is not None:
                anims += [FadeOut(glyph["g"]), FadeOut(name_t["t"])]
            glyph["g"], name_t["t"] = g, nt
            return anims

        # ================= 1. 公転 =================
        title = Title("月の公転と満ち欠け")
        self.say("月は、地球のまわりを、公転しています。")
        sun_lab = st.label("太陽の光", np.array([5.5, -1.25, 0.0]), offset=(0.0, 0.0), color=th.SUN, hide_when_occluded=False)
        earth_lab = st.label("地球", np.array([0, 0, 0]), offset=(0.0, -0.8), color=th.EARTH, hide_when_occluded=False)
        self.play(FadeIn(title), FadeIn(sun_lab), FadeIn(earth_lab), run_time=1.0)
        self.play(E.animate.set_value(70), run_time=2.6, rate_func=smooth)
        self.sync(freeze=True)
        self.say("向きは、北極側から見て、反時計回りです。地球の自転と、同じ向きです。")
        self.play(a_arrow.animate.set_value(1.0), run_time=0.8)
        self.play(E.animate.set_value(140), run_time=2.4, rate_func=smooth)
        self.sync(freeze=True)
        self.play(a_arrow.animate.set_value(0.0), run_time=0.4)
        self.say("月は自分では光りません。太陽の光を反射して、光って見えます。")
        self.sync(freeze=True)
        self.say("だから、太陽のほうを向いた半分が、いつも明るくなっています。")
        self.sync(freeze=True)

        # ================= 2. 8つの位置と形 =================
        self.say("では、位置ごとに、地球から見た形を確かめましょう。")
        self.play(FadeIn(head_g), run_time=0.4)
        self.sync(freeze=True)
        next_E = math.ceil(E.get_value() / 360.0 - 1e-9) * 360.0        # 次の新月の位置まで進める（逆戻りしない）
        self.play(E.animate.set_value(next_E), a_line.animate.set_value(1.0), run_time=2.4, rate_func=smooth)
        base = next_E
        notes = {
            0: "月は太陽と同じ向きにあります。光る面は、地球と反対側です。",
            45: "光る面の、ほんの一部が見えます。細い、右側の月です。",
            90: "ちょうど半分が見えます。右半分が光る上弦の月です。",
            135: "半分より多く光っています。右側がふくらんだ月です。",
            180: "光る面が、まるごと見えます。満月です。",
            225: "光る部分は、左側に移ります。欠けていきます。",
            270: "左半分が光る、下弦の月です。",
            315: "左側の細い月です。新月のすぐ前です。",
        }
        for i, (e, name) in enumerate(PHASES):
            tgt = base + e
            if abs(E.get_value() - tgt) > 1e-6:
                self.play(E.animate.set_value(tgt), run_time=1.6, rate_func=smooth)
            age = A.moon_age(e)
            lab = f"{name}"
            anims = set_glyph(e, lab)
            sub_age = T(f"月齢 約{age:.1f}日", th.SIZE_NOTE, th.MUTED).move_to([5.0, -1.9, 0])
            old_age = getattr(self, "_age", None)
            self.say(notes[e])
            self.play(*anims, FadeIn(sub_age), *([FadeOut(old_age)] if old_age else []), run_time=0.6)
            self._age = sub_age
            self.sync(freeze=True)
        self.play(FadeOut(glyph["g"]), FadeOut(name_t["t"]), FadeOut(self._age), FadeOut(head_g), run_time=0.5)
        next_E = base + 360.0
        self.play(E.animate.set_value(next_E), run_time=1.2, rate_func=smooth)   # 新月の位置へ（一周）
        self.say("新月から次の新月まで、約二十九・五日。満ち欠けの周期です。", "新月から次の新月まで、約29.5日。満ち欠けの周期です。")
        per = T("満ち欠けの周期：約29.5日", th.SIZE_NOTE + 4, th.OK).move_to([4.7, -1.9, 0])
        self.play(FadeIn(per), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(per), FadeOut(sun_lab), run_time=0.4)

        # ================= 3. 地球の自転と月の南中 =================
        self.play(FadeOut(title), run_time=0.3)
        title2 = Title("月はいつ見える？")
        self.say("次は、観測者の目で見ましょう。地球に、観測者を立てます。")
        base2 = E.get_value()
        self.play(FadeIn(title2), a_obs.animate.set_value(1.0), a_dir.animate.set_value(1.0), a_line.animate.set_value(0.0), st.dist.animate.set_value(10.8), run_time=1.2)
        clock_labs = []
        for ang, tx in CLOCK:
            q = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0.0]) * (R_EARTH + 0.55)
            lab = st.label(tx, q, offset=(0.0, 0.0), color=th.WARN, hide_when_occluded=False)
            clock_labs.append(lab)
        obs_lab = st.label("観測者", lambda: np.array([math.cos(math.radians(psi.get_value())), math.sin(math.radians(psi.get_value())), 0.0]) * (R_EARTH * 1.03),
                           offset=(0.0, -0.55), color="#FF6B6B", hide_when_occluded=False)
        self.play(*[FadeIn(l) for l in clock_labs], FadeIn(obs_lab), run_time=0.6)
        self.sync(freeze=True)
        self.say("観測者が太陽のほうを向いているとき、正午、十二時です。", "観測者が太陽のほうを向いているとき、正午、12時です。")
        self.sync(freeze=True)
        self.say("地球は1日に1回転。1時間で15度、6時間で90度回ります。")
        self.play(psi.animate.set_value(psi.get_value() + 90.0), run_time=2.4, rate_func=linear)
        self.sync(freeze=True)
        self.say("六時間後の十八時、観測者は、夕方の位置に来ます。", "6時間後の18時、観測者は、夕方の位置に来ます。")
        self.sync(freeze=True)
        # 上弦(E=90): 月が真上に来る
        self.say("月が、上弦の位置にあるとします。観測者の頭の真上に月が来るのは、いつでしょう。")
        # 月を上弦(E=90)の位置へ（次の一周分の90°）
        tgt90 = math.ceil((E.get_value() - 90.0) / 360.0 - 1e-9) * 360.0 + 90.0
        self.play(E.animate.set_value(tgt90), a_line.animate.set_value(1.0), run_time=1.6, rate_func=smooth)
        # 観測者を12時の位置(360の倍数)まで進めてから、月の真下(=18時=ψ=90)までもう一度回す
        nxt = math.ceil(psi.get_value() / 360.0 - 1e-9) * 360.0
        self.sync(freeze=True)
        self.play(psi.animate.set_value(nxt), run_time=2.4, rate_func=linear)
        self.think(4.0, prompt="観測者を回しながら、考えてみましょう。")
        self.say("観測者を、正午の位置から回していきます。")
        self.play(psi.animate.set_value(nxt + 90.0), run_time=3.0, rate_func=linear)
        self.sync(freeze=True)
        tr = A.moon_transit_time(90.0)
        self.say("十八時に、月が真上、つまり南中します。上弦の月は、夕方に南中するのです。", "18時に、月が真上、つまり南中します。上弦の月は、夕方に南中するのです。")
        res = T(f"上弦の月の南中：{hour_text(tr)}（夕方）", th.SIZE_NOTE + 4, th.OK).move_to([4.7, -1.9, 0])
        self.play(FadeIn(res), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(res), run_time=0.3)
        # 満月
        tgt180 = math.ceil((E.get_value() - 180.0) / 360.0 - 1e-9) * 360.0 + 180.0
        self.say("満月はどうでしょう。月は、太陽の反対側にあります。")
        self.play(E.animate.set_value(tgt180), run_time=1.8, rate_func=smooth)
        nxt2 = math.ceil((psi.get_value() - 0.0) / 360.0 - 1e-9) * 360.0
        self.play(psi.animate.set_value(nxt2), run_time=2.0, rate_func=linear)
        self.play(psi.animate.set_value(nxt2 + 180.0), run_time=3.2, rate_func=linear)
        tr2 = A.moon_transit_time(180.0)
        self.say("観測者が半周する、零時に南中します。満月は、真夜中に南中します。", "観測者が半周する、0時に南中します。満月は、真夜中に南中します。")
        res2 = T(f"満月の南中：{hour_text(tr2)}（真夜中）", th.SIZE_NOTE + 4, th.OK).move_to([4.7, -1.9, 0])
        self.play(FadeIn(res2), run_time=0.5)
        self.sync(freeze=True)
        self.play(FadeOut(res2), *[FadeOut(l) for l in clock_labs], FadeOut(obs_lab), FadeOut(title2), FadeOut(earth_lab),
                  a_obs.animate.set_value(0.0), a_dir.animate.set_value(0.0), a_line.animate.set_value(0.0), run_time=0.6)

        # ================= 4. まとめの表 =================
        self.say("月の出、南中、月の入りの時刻を、まとめましょう。")
        self.play(FadeOut(st.view), run_time=0.5)
        self.remove(st.view)
        head = Title("月の位置と時刻")
        self.play(FadeIn(head), run_time=0.4)
        cols = [-5.3, -2.2, 0.6, 3.4, 6.0]
        hdr = ["月", "月の出", "南中", "月の入り"]
        hx = [-4.8, -1.4, 1.5, 4.5]
        grid = VGroup()
        for x, h in zip(hx, hdr):
            grid.add(T(h, th.SIZE_BODY, th.MUTED).move_to([x, 2.35, 0]))
        rows = [(0, "新月"), (90, "上弦の月"), (180, "満月"), (270, "下弦の月")]
        for r, (e, nm) in enumerate(rows):
            y = 1.4 - r * 0.85
            rise, tran, sett = A.moon_rise_time(e), A.moon_transit_time(e), A.moon_set_time(e)
            vals = [nm, hour_text(rise), hour_text(tran), hour_text(sett)]
            for x, v, c in zip(hx, vals, (th.TEXT, th.WARN, th.OK, th.WARN)):
                grid.add(T(v, th.SIZE_BODY + 2, c, weight="BOLD" if x == hx[0] else "NORMAL").move_to([x, y, 0]))
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.12) for m in grid], lag_ratio=0.05), run_time=2.4)
        rule = T("南中の時刻 ＝ 12時 ＋ E ÷ 15°　（E：月が太陽の東にある角）", th.SIZE_NOTE + 2, th.OK).move_to([0, -2.0, 0])
        self.play(FadeIn(rule), run_time=0.6)
        self.sync(freeze=True)
        self.say(f"同じ時刻に見える月は、一日に約12度、東へ動き、月の出は、毎日約{A.MOON_DELAY_MIN_PER_DAY:.0f}分ずつ遅れます。",
                 f"同じ時刻に見える月は、1日に約12度、東へ動き、月の出は、毎日約{A.MOON_DELAY_MIN_PER_DAY:.0f}分ずつ遅れます。")
        self.sync(freeze=True)
        self.play(FadeOut(grid), FadeOut(rule), FadeOut(head), run_time=0.5)

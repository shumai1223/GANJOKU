"""章4(7/7)：課題33 解説 公転周期から、一定時間後の金星と地球の位置・角度（p.205）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

PHI0 = 270.0                      # ある日：地球も金星も 図の真下
VC, VS = (3.8, 0.4), 2.4
PER = float(P.VENUS_PERIOD)


class ProbsX2K33Method(SciScene, QuizMixin):
    def construct(self):
        s = P.k33_steps()
        v = VenusOrbitView(center=VC, scale=VS, planet_r=0.12, sun_r=0.2)
        ghost_e = v.earth_mark(PHI0).set_opacity(0.35)
        ghost_v = v.venus_mark(PHI0).set_opacity(0.35)
        sl = T("太陽", th.SIZE_NOTE, th.SUN).move_to(v.c + v3(0.0, 0.58))
        names = VGroup(T("地球", th.SIZE_NOTE, th.EARTH).move_to(v.epos(PHI0) + v3(-0.8, -0.1)),
                       T("金星", th.SIZE_NOTE, th.VENUS).move_to(v.vpos(PHI0) + v3(0.6, -0.33)))

        def live(tr, name):
            self.track(name, tr, "inc")
            em = always_redraw(lambda: v.earth_mark(PHI0 + 360.0 * tr.get_value()))
            vm = always_redraw(lambda: v.venus_mark((PHI0 + 360.0 * tr.get_value() / PER) % 360))
            return em, vm

        def tag(txt, phi, r, color):
            return T(txt, th.SIZE_BODY, color, weight="BOLD").move_to(polar(v.c, r, phi))

        self.set_chip("課題33　p.205")
        col = self.new_col()
        self.say("課題33です。金星の公転周期から、一定時間後の、位置や角度を求めます。")
        self.play(FadeIn(v.group), FadeIn(ghost_e), FadeIn(ghost_v), FadeIn(sl), FadeIn(names), run_time=0.9)
        self.play(*self.ask_lines(col, f"金星の公転周期は {float(P.VENUS_PERIOD)}年", 18), run_time=0.6)
        self.sync(0.2)
        self.say("ある日、地球と金星は、太陽から見て、同じ向きにありました。")
        self.sync(0.3)
        # ---------- ① 1年後の金星
        t1 = ValueTracker(0.0)
        em, vm = live(t1, "t1_years")
        self.play(col.clear(), FadeIn(em), FadeIn(vm), run_time=0.4)
        self.say("まず、1年後の金星の位置です。回転数で、考えましょう。")
        self.play(col.push(T("① 1年後の金星の位置", th.SIZE_BODY, th.WARN, weight="BOLD")), run_time=0.5)
        self.sync(0.2)
        self.say(f"1年に、x周するとすると、0.62たい1が、1たいxです。xは、約{s['x_round']}周です。", f"1ねんに、エックスしゅう するとすると、れいてんろくに たい いちが、いち たい エックスです。エックスは、やく いってんろく しゅうです。")
        self.play(col.push(M(f"0.62 : 1 ＝ 1 : x　→　x ＝ {float(s['x']):.2f}…", th.SIZE_NOTE)),
                  col.push(M(f"　　約 <b>{s['x_round']}周</b>", th.SIZE_NOTE, th.HINT)), run_time=0.7)
        self.sync(0.2)
        self.say("角度でも、考えられます。360度かける、0.62分の1で、約581度です。")
        self.play(col.push(M(f"360° × 1/0.62 ＝ {s['ang1_float']:.1f}° ≒ <b>{s['ang1_int']}°</b>", th.SIZE_NOTE)), run_time=0.7)
        self.sync(0.2)
        self.say("1年間、地球は1周、金星は、1.6周します。見てみましょう。")
        self.play(t1.animate.set_value(1.0), run_time=8.0, rate_func=linear)
        self.sync(0.1)
        ca = tag("A", PHI0 + s["rest"], VS * A.VENUS_A + 0.4, th.WARN)
        self.say(f"581度は、1周と、221度です。金星は、図のAの位置にあります。", f"ごひゃく はちじゅういち どは、いっしゅうと、にひゃく にじゅういち どです。きんせいは、ずの エーの いちに あります。")
        self.play(col.push(M(f"{s['ang1_int']}° ＝ 1周 ＋ <b>{s['rest']}°</b>　⇒ 図のA", th.SIZE_NOTE, th.OK)), FadeIn(ca), Indicate(vm, color=th.WARN, scale_factor=2.0), run_time=0.9)
        self.sync(0.5)
        for m_ in (em, vm):
            m_.clear_updaters()
        self.play(*[FadeOut(x) for x in (col.items, em, vm, ca)], run_time=0.5)
        # ---------- ② 1か月後の角度の差
        t2 = ValueTracker(0.0)
        em, vm = live(t2, "t2_years")
        col = self.new_col()
        self.play(FadeIn(em), FadeIn(vm), run_time=0.3)
        self.say("次に、1か月後の、金星と地球の、角度の差です。")
        self.play(col.push(T("② 1か月後の角度の差", th.SIZE_BODY, th.WARN, weight="BOLD")), run_time=0.5)
        self.sync(0.2)
        self.play(t2.animate.set_value(1.0 / 12.0), run_time=3.5, rate_func=linear)
        self.say(f"金星は、581度を12で割って、約{s['venus_m_int']}度。地球は、360度を12で割って、{s['earth_m']}度です。")
        arcv = Arc(radius=0.9, start_angle=math.radians(PHI0), angle=math.radians(s["venus_m_int"]), arc_center=v.c, color=th.VENUS, stroke_width=6)
        arce = Arc(radius=1.3, start_angle=math.radians(PHI0), angle=math.radians(s["earth_m"]), arc_center=v.c, color=th.EARTH, stroke_width=6)
        lv = T(f"{s['venus_m_int']}°", th.SIZE_NOTE, th.VENUS, weight="BOLD").move_to(polar(v.c, 0.7, PHI0 + s["venus_m_int"] * 0.62))
        le = T(f"{s['earth_m']}°", th.SIZE_NOTE, th.EARTH, weight="BOLD").move_to(polar(v.c, 1.6, PHI0 + s["earth_m"] * 0.5))
        rays = VGroup(Line(v.c, v.vpos(PHI0 + s["venus_m_int"]), color=th.VENUS, stroke_width=3), Line(v.c, v.epos(PHI0 + s["earth_m"]), color=th.EARTH, stroke_width=3))
        self.play(Create(arcv), Create(arce), FadeIn(rays), FadeIn(lv), FadeIn(le), run_time=0.9)
        self.play(col.push(M(f"金星 {s['ang1_int']}° ÷ 12 ＝ 48.4… ≒ <b>{s['venus_m_int']}°</b>", th.SIZE_NOTE, th.VENUS)),
                  col.push(M(f"地球 360° ÷ 12 ＝ <b>{s['earth_m']}°</b>", th.SIZE_NOTE, th.EARTH)), run_time=0.8)
        self.sync(0.2)
        self.say(f"角度の差は、{s['venus_m_int']}引く{s['earth_m']}で、{s['diff']}度です。金星のほうが、{s['diff']}度、先に進みます。")
        self.play(col.push(M(f"差 ＝ {s['venus_m_int']}° − {s['earth_m']}° ＝ <b>{s['diff']}°</b>", th.SIZE_BODY, th.OK)), run_time=0.7)
        self.sync(0.5)
        for m_ in (em, vm):
            m_.clear_updaters()
        self.play(*[FadeOut(x) for x in (col.items, em, vm, arcv, arce, lv, le, rays)], run_time=0.5)
        # ---------- ③ 金星が1回公転したときの地球
        t3 = ValueTracker(0.0)
        em, vm = live(t3, "t3_years")
        col = self.new_col()
        self.play(FadeIn(em), FadeIn(vm), run_time=0.3)
        self.say("最後に、金星が、1回公転したときの、地球の位置です。")
        self.play(col.push(T("③ 金星が1回公転したとき", th.SIZE_BODY, th.WARN, weight="BOLD")), run_time=0.5)
        self.sync(0.2)
        self.say("金星が1回公転するのは、0.62年後です。地球は、1年で1周するので、0.62周します。")
        self.play(col.push(M("回転数　地球は1年で1周", th.SIZE_NOTE)), col.push(M("　→ 0.62年では <b>0.62周</b>", th.SIZE_NOTE, th.HINT)), run_time=0.7)
        self.sync(0.1)
        self.play(t3.animate.set_value(PER), run_time=6.0, rate_func=linear)
        cb = tag("B", PHI0 + s["earth_ang_int"], VS + 0.4, th.WARN)
        self.say(f"角度なら、360度かける0.62で、約{s['earth_ang_int']}度です。図のBの位置になります。", f"かくどなら、さんびゃく ろくじゅうど かける れいてんろくに で、やく にひゃく にじゅうさん どです。ずの ビーの いちに なります。")
        self.play(col.push(M(f"360° × 0.62 ＝ {float(s['earth_ang']):.1f}° ≒ <b>{s['earth_ang_int']}°</b>", th.SIZE_NOTE)),
                  col.push(M("　⇒ 図のB", th.SIZE_NOTE, th.OK)), FadeIn(cb), Indicate(em, color=th.WARN, scale_factor=2.0), run_time=0.9)
        self.sync(0.2)
        self.say("この考え方は、火星など、ほかの惑星にも使えます。")
        self.sync(0.5)
        for m_ in (em, vm):
            m_.clear_updaters()
        self.play(*[FadeOut(x) for x in (col.items, em, vm, cb, v.group, ghost_e, ghost_v, sl, names)], run_time=0.5)

"""章4(8/7→最終)：課題33 問5 1か月後の日没直後に見える金星の形（p.205）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

VC, VS = (3.9, 0.45), 2.4
PHI_E0 = 0.0
ROT = -20.0


class ProbsX2K33Q5(SciScene, QuizMixin):
    def construct(self):
        q = P.k33_q5()
        i0, i1 = q["i0"], q["i1"]
        phiV0 = P.venus_tangent_phi(PHI_E0, east=True)
        v = VenusOrbitView(center=VC, scale=VS, planet_r=0.12, sun_r=0.2)
        t = ValueTracker(0.0)
        self.track("t_month", t, "inc")
        em = always_redraw(lambda: v.earth_mark(PHI_E0 + q["dE"] * t.get_value()))
        vm = always_redraw(lambda: v.venus_mark(phiV0 + q["dV"] * t.get_value()))
        sight = always_redraw(lambda: DashedLine(v.epos(PHI_E0 + q["dE"] * t.get_value()), v.vpos(phiV0 + q["dV"] * t.get_value()), color=th.HINT, stroke_width=3))
        ghost_e = v.earth_mark(PHI_E0).set_opacity(0.35)
        ghost_v = v.venus_mark(phiV0).set_opacity(0.35)
        sl = T("太陽", th.SIZE_NOTE, th.SUN).move_to(v.c + v3(0.0, 0.58))
        el = T("地球", th.SIZE_NOTE, th.EARTH).move_to(v.epos(PHI_E0) + v3(0.0, -0.5))
        # 図1・選択肢（資料の形：図1＝半月、ア＝小さい丸み、イ＝図1と同じ半月、ウ＝大きい三日月）
        d1 = venus_disc(i0, 0.45, v3(-5.9, -1.35), rot=ROT)
        t1 = T("図1", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(v3(-5.9, -2.1))
        ch = {"ア": (0.85, 0.3, -4.5), "イ": (0.5, 0.45, -3.3), "ウ": (0.30, 0.66, -1.7)}
        opts = VGroup()
        for k, (fr, r, x) in ch.items():
            d = phase_disc(fr, "R", r, v3(x, -1.35), lit=th.VENUS, rot=ROT)
            d.qa_allow = False
            opts.add(VGroup(d, T(k, th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(v3(x, -2.1))))
        d1.qa_allow = False
        self.set_chip("課題33 問5　p.205")
        col = self.new_col()
        self.say("問5です。図1のような金星が見えた日から、1か月後の、日没直後の金星を答えます。")
        self.play(FadeIn(v.group), FadeIn(ghost_e), FadeIn(ghost_v), FadeIn(em), FadeIn(vm), FadeIn(sl), FadeIn(el), run_time=0.9)
        self.sync(0.1)
        self.say("図1は半月です。図2のア、イ、ウから、選びましょう。公転周期は、0.62年です。")
        self.play(*self.ask_lines(col, "(問5) 図1の金星が見えた日の1か月後、日没直後に見える金星は図2のア〜ウのどれか。公転周期は0.62年。", 18), FadeIn(d1), FadeIn(t1), FadeIn(opts), run_time=0.9)
        self.sync()
        self.q_think(9, pos=(-0.9, 0.0))
        self.play(col.clear(), run_time=0.4)
        tang = Line(v.epos(PHI_E0), v.epos(PHI_E0) + (v.vpos(phiV0) - v.epos(PHI_E0)) * 1.6, color=th.WARN, stroke_width=4)
        self.say("図1は、半月です。金星が、地球から引いた接線の位置、最大離角にあります。")
        self.play(Create(tang), FadeIn(sight), run_time=0.9)
        self.play(col.push(T("図1：半月 → 最大離角の位置", th.SIZE_BODY)), run_time=0.6)
        self.sync(0.2)
        self.say("1か月で、地球は30度、金星は48度、進みます。金星のほうが、18度、先に進みます。")
        self.play(col.push(M(f"1か月：地球 <b>{P.k33_steps()['earth_m']}°</b>、金星 <b>{P.k33_steps()['venus_m_int']}°</b>", th.SIZE_BODY)), run_time=0.5)
        self.play(t.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.sync(0.1)
        self.say("金星は、地球に近づきました。近いと、大きく見えて、欠け方も、大きくなります。")
        self.play(col.push(T("地球に近づく → 大きく・細くなる", th.SIZE_BODY, th.HINT)), run_time=0.6)
        self.sync(0.2)
        self.say("まだ、太陽の東側で、日没直後に見えます。光る側は、右のままです。")
        self.play(col.push(T("光る側は右のまま", th.SIZE_BODY, th.HINT)), run_time=0.5)
        self.sync(0.2)
        bx = SurroundingRectangle(opts[["ア", "イ", "ウ"].index(q["choice"])], color=th.OK, buff=0.12, stroke_width=4)
        self.play(Create(bx), run_time=0.5)
        self.ans_box(col, f"答え  {q['choice']}", px=64)
        self.say("図1より、大きくて、欠けた形。答えは、ウです。")
        self.sync(0.6)
        for m_ in (em, vm, sight):
            m_.clear_updaters()
        self.play(*[FadeOut(x) for x in (col.items, v.group, em, vm, sight, ghost_e, ghost_v, sl, el, tang, d1, t1, opts, bx)], run_time=0.5)

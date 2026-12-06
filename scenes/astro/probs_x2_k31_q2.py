"""章4(3/7)：課題31 問2 水星と木星の見え方（p.204）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

CH = [("ア", "crescent", "L"), ("イ", "crescent", "R"), ("ウ", "half", "L", 45.0), ("エ", "half", "R", -45.0), ("オ", "full", None)]
VC, VS = (3.3, 0.45), 2.0


class ProbsX2K31Q2(SciScene, QuizMixin):
    def construct(self):
        q = P.k31_q2()
        v = VenusOrbitView(center=VC, scale=VS, a=P.MERCURY_A_FIG, planet_r=0.1, sun_r=0.17)
        v.vorb.set_stroke(color=th.MUTED)
        e = v.epos(P.PHI_EARTH_BOTTOM)
        m_pos = v.vpos(P.PHI_MERCURY_FIG)
        merc = Circle(radius=0.1, stroke_width=0, fill_color=th.MOON, fill_opacity=1).move_to(m_pos)
        earth = v.earth_mark(P.PHI_EARTH_BOTTOM)
        labs = VGroup(T("水星", th.SIZE_NOTE, th.MOON).move_to(m_pos + v3(0.5, -0.25)), T("地球", th.SIZE_NOTE, th.EARTH).move_to(e + v3(-0.8, -0.05)),
                      T("太陽", th.SIZE_NOTE, th.SUN).move_to(v.c + v3(0.0, -0.5)))
        u = (m_pos - e) / np.linalg.norm(m_pos - e)
        lj = Arrow(e, e + u * 4.2, color=th.HINT, stroke_width=4, buff=0)
        lj_lab = T("木星の方向", th.SIZE_NOTE, th.HINT).move_to(e + u * 4.2 + v3(-0.2, 0.35))
        row = choice_row(CH, 0.0, -3.6, r=0.42, gap=1.28, label_px=34, lit=th.MOON)
        # ---------- 水星
        self.set_chip("課題31 問2　p.204")
        col = self.new_col()
        self.play(FadeIn(v.group), FadeIn(merc), FadeIn(earth), FadeIn(labs), FadeIn(lj), FadeIn(lj_lab), run_time=0.8)
        self.say("問2です。図は、ある日の、太陽、水星、地球の位置です。木星は、水星とほぼ同じ向きにありました。")
        self.sync(0.1)
        self.say("水星と木星は、望遠鏡で見ると、どんな形に見えるでしょうか。")
        self.play(*self.ask_lines(col, "問2 水星と木星を望遠鏡で観察すると、どのような形に見えるか。ア〜オから選べ。", 18), FadeIn(row), run_time=0.9)
        self.sync()
        self.q_think(8, pos=(-3.6, -1.7))
        self.play(row.animate.shift(DOWN * 1.5), col.clear(), run_time=0.5)
        self.say("水星は、地球から引いた接線の位置にあります。最大離角で、半月に見えます。")
        self.play(col.push(T("水星：接線の位置（最大離角）", th.SIZE_BODY)), Indicate(merc, color=th.WARN, scale_factor=2.0), run_time=0.9)
        self.sync(0.2)
        self.say("地球から見て、太陽の右、つまり西側です。光る側は、太陽がある、左側です。")
        self.play(col.push(T("　→ 半月・太陽側（左）が光る", th.SIZE_BODY, th.HINT)), run_time=0.5)
        self.sync(0.2)
        bx = SurroundingRectangle(row[[c[0] for c in CH].index(q["choice_mercury"])], color=th.OK, buff=0.1, stroke_width=4)
        self.play(Create(bx), run_time=0.5)
        self.ans_box(col, f"水星の答え  {q['choice_mercury']}", px=64)
        self.sync(0.6)
        self.play(*[FadeOut(x) for x in (col.items, v.group, merc, earth, labs, lj, lj_lab)], run_time=0.4)
        # ---------- 木星
        col = self.new_col()
        dist = [p for p in P.PLANETS if p[0] == "木星"][0][1]
        SY, X0 = 1.35, 0.9
        sun = sun_symbol(v3(X0, SY), 0.2)
        er = Circle(radius=1.0, stroke_color=th.EARTH, stroke_width=3).move_to(v3(X0, SY))
        earth2 = Circle(radius=0.1, stroke_width=0, fill_color=th.EARTH, fill_opacity=1).move_to(v3(X0, SY - 1.0))
        jx = X0 + dist * 1.0
        jup = Circle(radius=0.3, stroke_width=0, fill_color="#D9A066", fill_opacity=1).move_to(v3(jx, SY))
        l1 = Line(v3(X0, SY), v3(jx - 0.3, SY), color=th.SUN, stroke_width=3)
        l2 = Line(v3(X0, SY - 1.0), v3(jx - 0.29, SY - 0.07), color=th.EARTH, stroke_width=3)
        jl = VGroup(T("太陽", th.SIZE_NOTE, th.SUN).move_to(v3(X0, SY + 0.6)), T("地球", th.SIZE_NOTE, th.EARTH).move_to(v3(X0 + 0.6, SY - 1.2)),
                    T("木星", th.SIZE_NOTE, th.VENUS).move_to(v3(jx, SY + 0.6)))
        note = VGroup(T(f"太陽から木星まで ＝ 地球の約{dist}倍", th.SIZE_NOTE, th.MUTED).move_to([3.6, -0.55, 0]),
                      T(f"太陽・木星・地球の角は 最大でも約{q['jup_max_phase_angle']:.0f}°", th.SIZE_NOTE, th.MUTED).move_to([3.6, -1.1, 0]))
        self.say("次に、木星です。木星は、地球の外側を回る、外惑星です。")
        self.play(FadeIn(VGroup(sun, er, earth2, jup, l1, l2, jl, note)), run_time=0.9)
        self.play(col.push(T("木星：外惑星（遠い）", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("太陽から地球までは、木星までの距離に比べて、とても小さいのです。")
        self.sync(0.2)
        self.say("そのため、地球から見ると、太陽の光が当たる面を、ほぼ正面から見ます。")
        self.play(col.push(T("　→ ほぼ全体が光る＝丸", th.SIZE_BODY, th.HINT)), run_time=0.6)
        self.play(col.push(M(f"光る割合は最小でも 約<b>{q['jup_min_frac'] * 100:.0f}％</b>", th.SIZE_NOTE, th.MUTED)), run_time=0.5)
        self.sync(0.2)
        self.ans_box(col, f"木星の答え  {q['choice_jupiter']}", px=64)
        bx2 = SurroundingRectangle(row[[c[0] for c in CH].index(q["choice_jupiter"])], color=th.OK, buff=0.1, stroke_width=4)
        self.play(Create(bx2), run_time=0.5)
        self.sync(0.6)
        self.play(*[FadeOut(x) for x in (col.items, sun, er, earth2, jup, l1, l2, jl, note, row, bx, bx2)], run_time=0.5)

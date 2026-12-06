"""章4(2/7)：課題31 問1 (1)a・b の金星の形 (2)大きく見えた方（p.204）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

K = P.K31_Q1
VC, VS = (3.9, 0.45), 2.0
CH = [("ア", "crescent", "R"), ("イ", "half", "R"), ("ウ", "gibbous", "R"), ("エ", "gibbous", "L"), ("オ", "half", "L"), ("カ", "crescent", "L")]


class ProbsX2K31Q1(SciScene, QuizMixin):
    def construct(self):
        q = P.k31_q1()
        v = VenusOrbitView(center=VC, scale=VS, planet_r=0.1, sun_r=0.17)
        t = ValueTracker(0.0)
        self.track("t_days", t, "inc")
        phiE = lambda: K["phiA"] + t.get_value() * (K["phiB"] - K["phiA"])
        phiV = lambda: K["phi_a"] + t.get_value() * (q["phi_b"] - K["phi_a"])
        em = always_redraw(lambda: v.earth_mark(phiE()))
        vm = always_redraw(lambda: v.venus_mark(phiV() % 360))
        sight = always_redraw(lambda: DashedLine(v.epos(phiE()), v.vpos(phiV() % 360), color=th.HINT, stroke_width=3))
        lab = lambda s, phi, r, col=th.TEXT: T(s, th.SIZE_NOTE, col, weight="BOLD").move_to(polar(v.c, r, phi))
        labels = VGroup(lab("A", K["phiA"], VS + 0.32), lab("B", K["phiB"], VS + 0.32),
                        lab("a", K["phi_a"], VS * A.VENUS_A - 0.3, th.VENUS), lab("b", q["phi_b"], VS * A.VENUS_A - 0.3, th.VENUS))
        sl = T("太陽", th.SIZE_NOTE, th.SUN).move_to(v.c + v3(0.0, -0.5))
        ghostB = v.earth_mark(K["phiB"]).set_opacity(0.35)
        ghostb = v.venus_mark(q["phi_b"]).set_opacity(0.35)
        row = choice_row(CH, 0.0, -3.6, r=0.4, gap=1.1, label_px=34)
        # ---------- (1)
        self.set_chip("課題31 問1 (1)　p.204")
        col = self.new_col()
        self.play(FadeIn(v.group), FadeIn(em), FadeIn(vm), FadeIn(sight), FadeIn(labels), FadeIn(sl), FadeIn(ghostB), FadeIn(ghostb), run_time=0.8)
        self.say("課題31の問1です。Aにあった地球と、aにあった金星が、数十日後に、Bとbに動きました。")
        self.sync(0.1)
        self.say("地球がAとBにあるとき、aとbの金星は、どんな形に見えるでしょうか。")
        self.play(*self.ask_lines(col, "(1) 地球がA、Bにあるとき、a、bの金星はどのような形に見えるか。ア〜カから選べ。", 18), FadeIn(row), run_time=0.9)
        self.sync()
        self.q_think(8, pos=(-3.6, -1.7))
        self.play(row.animate.shift(DOWN * 1.55), run_time=0.4)
        self.say("まず、Aの地球から見た、aの金星です。太陽の東側で、接点より、遠くにあります。")
        self.play(col.clear(), col.push(T("a：太陽の東側（左）", th.SIZE_BODY)), col.push(T("　接点Aより遠い", th.SIZE_BODY)), run_time=0.6)
        self.sync(0.2)
        self.say("遠いので、欠け方が小さく、ほぼ丸く、光る側は右です。")
        self.play(col.push(T("　→ 欠けが小さい・右が光る", th.SIZE_BODY, th.HINT)), run_time=0.5)
        box_a = SurroundingRectangle(row[[c[0] for c in CH].index(q["choice_a"])], color=th.OK, buff=0.1, stroke_width=4)
        self.play(Create(box_a), run_time=0.5)
        self.ans_box(col, f"a の答え  {q['choice_a']}", px=64)
        self.sync(0.5)
        # b
        self.play(col.clear(), run_time=0.3)
        self.say("数十日後、地球はBへ、金星はbへ動きました。")
        self.play(t.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.sync(0.1)
        tang = Line(v.epos(K["phiB"]), v.epos(K["phiB"]) + (v.vpos(q["phi_b"]) - v.epos(K["phiB"])) * 1.5, color=th.WARN, stroke_width=4)
        self.say("bは、Bの地球から引いた、接線の接点です。最大離角の位置なので、半月に見えます。")
        self.play(Create(tang), run_time=0.8)
        self.play(col.push(T("b：接線の接点（最大離角）", th.SIZE_BODY)), col.push(T("　→ 半月・右が光る", th.SIZE_BODY, th.HINT)), run_time=0.6)
        box_b = SurroundingRectangle(row[[c[0] for c in CH].index(q["choice_b"])], color=th.OK, buff=0.1, stroke_width=4)
        self.play(Create(box_b), run_time=0.5)
        self.ans_box(col, f"b の答え  {q['choice_b']}", px=64)
        self.sync(0.6)
        self.play(*[FadeOut(x) for x in (col.items, box_a, box_b, row, tang)], run_time=0.4)
        # ---------- (2)
        self.set_chip("課題31 問1 (2)　p.204")
        col = self.new_col()
        self.say("二問目。aとbの金星は、どちらのほうが、大きく見えたでしょうか。")
        self.play(*self.ask_lines(col, "(2) aとbの金星はどちらのほうが大きく見えたか。", 18), run_time=0.7)
        self.sync()
        self.q_think(5, pos=(-3.6, -0.6))
        self.say("大きさは、地球からの距離で決まります。近いほど、大きく見えます。")
        self.play(col.clear(), col.push(T("近いほど大きく見える", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        t.set_value(1.0)
        la = DashedLine(v.epos(K["phiA"]), v.vpos(K["phi_a"]), color=th.HINT, stroke_width=4)
        self.say(f"距離を比べます。aまでは約{q['a']['dist']:.2f}、bまでは約{q['b']['dist']:.2f}です。")
        self.play(Create(la), run_time=0.7)
        self.play(col.push(M(f"a：<b>{q['a']['dist']:.2f}</b>　b：<b>{q['b']['dist']:.2f}</b>", th.SIZE_BODY)),
                  col.push(T("（地球と太陽の距離を1とする）", th.SIZE_NOTE, th.MUTED)), run_time=0.6)
        self.sync(0.2)
        self.ans_box(col, f"答え  {q['bigger']}（地球に近い）", px=64)
        self.sync(0.6)
        for m_ in (em, vm, sight):
            m_.clear_updaters()
        self.play(*[FadeOut(x) for x in (col.items, la, v.group, em, vm, sight, labels, sl, ghostB, ghostb)], run_time=0.5)

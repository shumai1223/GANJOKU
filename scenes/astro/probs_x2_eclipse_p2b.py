"""章2「日食・月食の問題」(3/4)：練習問題2 (4) 日食で太陽が欠けていく向き（p.202）＋よくある間違い。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


def sun_and_moon(c, rs, rm, x, k=1.0, dashed=True):
    """太陽（中心 c）と、そこに重なる月（中心は x だけ西(右)にずれ、少し上）。月は太陽にかさなる部分だけ暗く見える。"""
    mc = (c[0] + x * k, c[1] + (0.10 + 0.08 * x) * k)
    g = VGroup(Circle(radius=rs * k, stroke_width=3, stroke_color=OUTLINE, fill_color=th.SUN, fill_opacity=1).move_to(v3(c[0], c[1])))
    poly = disc_intersection((c[0], c[1]), rs * k, mc, rm * k)
    if poly is not None:
        g.add(Polygon(*[v3(px, py) for px, py in poly], stroke_width=0, fill_color="#2A2230", fill_opacity=1))
    if dashed:
        g.add(DashedVMobject(Circle(radius=rm * k, stroke_color=th.MUTED, stroke_width=2).move_to(v3(*mc)), num_dashes=36))
    return g


class ProbsX2EclipseP2b(SciScene, QuizMixin):
    def construct(self):
        a4 = P.p2_answers()["4"]
        rs, rm = 0.85, 0.9
        k3 = 0.8
        fig3 = VGroup()
        for i, x in enumerate((1.9, 0.9, -0.3)):
            fig3.add(sun_and_moon([1.6 + 2.25 * i, 0.9], rs, rm, x, k3, dashed=False))
            if i < 2:
                fig3.add(Arrow([1.6 + 2.25 * i + 0.9, 0.9, 0], [1.6 + 2.25 * i + 1.45, 0.9, 0], color=th.MUTED, stroke_width=4, buff=0, tip_length=0.18))
        # ---------- (4)
        self.set_chip("練習問題2 (4)　p.202")
        col = self.new_col()
        self.play(FadeIn(fig3), run_time=0.6)
        self.say("四問目。日食のとき、太陽は右の図のように、少しずつ欠けていきます。")
        self.sync(0.1)
        self.say("その理由を、北極側から見た、月の公転で答えましょう。")
        self.play(*self.ask_lines(col, "(4) 日食で太陽が図のように欠けて見える理由。北極側から見て、", 18), run_time=0.7)
        self.play(col.push(T("① ア 地球　イ 月 が", th.SIZE_BODY)), col.push(T("② ア 時計回り　イ 反時計回り", th.SIZE_BODY)),
                  col.push(T("に公転しているから。", th.SIZE_BODY)), run_time=0.6)
        self.sync()
        self.q_think(7)
        c0 = np.array([3.4, 0.7, 0.0])
        KB = 1.2
        X = ValueTracker(1.9)
        self.track("moon_x", X, "dec")

        def eclipse_now():
            return sun_and_moon(c0, rs, rm, X.get_value(), KB)
        sun_view = always_redraw(eclipse_now)
        w_lab = T("西", th.SIZE_NOTE, th.MUTED).move_to([c0[0] + 3.0, c0[1] - 1.95, 0])
        e_lab = T("東", th.SIZE_NOTE, th.MUTED).move_to([c0[0] - 3.0, c0[1] - 1.95, 0])
        cap = T("南の空の太陽（南向き）", th.SIZE_NOTE, th.MUTED).move_to([c0[0], c0[1] + 1.75, 0])
        self.say("月が、太陽の前を通っていきます。欠けはじめるのは、太陽の右側、つまり西側です。")
        self.play(col.clear(), FadeOut(fig3), FadeIn(sun_view), FadeIn(w_lab), FadeIn(e_lab), FadeIn(cap), run_time=0.6)
        self.play(X.animate.set_value(-0.35), run_time=7.0, rate_func=linear)
        self.sync(0.1)
        arrow = Arrow([c0[0] + 2.8, c0[1] - 1.5, 0], [c0[0] - 2.8, c0[1] - 1.5, 0], color=th.HINT, stroke_width=6, buff=0)
        at = T("月の動く向き", th.SIZE_NOTE, th.HINT).move_to([c0[0], c0[1] - 1.5 - 0.4, 0])
        col2 = self.new_col()
        self.say("月は、西から東へ動くので、太陽の西側から欠けます。")
        self.play(GrowArrow(arrow), FadeIn(at), run_time=0.8)
        self.play(col2.push(T("月は 西 → 東 へ動く", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("西から東は、北極側から見て、反時計回りです。公転しているのは、月です。")
        self.play(col2.push(T("西 → 東 ＝ 反時計回り", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("答えは、①がイ、②もイです。")
        self.ans_box(col2, f"答え  ①{a4['c1']}（月）  ②{a4['c2']}（反時計回り）", px=44)
        self.sync(0.8)
        self.play(*[FadeOut(m) for m in (col2.items, sun_view, w_lab, e_lab, cap, arrow, at)], run_time=0.4)
        sun_view.clear_updaters()
        # ---------- よくある間違い
        self.set_chip("よくある間違い")
        col = self.new_col()
        fs, fl = eclipse_fig("solar", x_sun=0.6, y=1.2, scale=0.62, extend=0.9), eclipse_fig("lunar", x_sun=0.6, y=-0.95, scale=0.62, extend=0.9)
        cs = T("日食：新月のとき", th.SIZE_NOTE, th.SUN).move_to([3.6, 2.3, 0])
        cl = T("月食：満月のとき", th.SIZE_NOTE, th.MOON).move_to([3.6, 0.15, 0])
        self.play(FadeIn(fs["group"]), FadeIn(fl["group"]), FadeIn(cs), FadeIn(cl), run_time=0.6)
        rows = [("日食は満月、月食は新月", "日食は新月、月食は満月"),
                ("新月のたびに日食が起こる", "新月でも起こらないことが多い")]
        say_wrong = ["まず、日食と月食を、逆にしてしまう間違いです。日食は新月、月食は満月です。",
                     "もう一つ。新月のたびに日食が起こる、と思ってしまう間違いです。"]
        say_fix = [None, "月の通り道が少しかたむいているので、一直線に並ばないことが多いのです。"]
        for (w, r), sw, sf in zip(rows, say_wrong, say_fix):
            self.say(sw)
            self.play(col.push(M(f"<span color='{th.NG}'>×</span>  {w}", th.SIZE_BODY, th.TEXT)), run_time=0.6)
            self.sync(0.3)
            self.play(col.push(M(f"<span color='{th.OK}'>○</span>  {r}", th.SIZE_BODY, th.TEXT)), run_time=0.6)
            if sf:
                self.say(sf)
                self.play(col.push(T("（月の通り道が少しかたむいている）", th.SIZE_NOTE, th.MUTED)), run_time=0.5)
                self.sync(0.3)
            else:
                self.sync(0.4)
        self.sync(0.3)
        self.play(FadeOut(col.items), FadeOut(fs["group"]), FadeOut(fl["group"]), FadeOut(cs), FadeOut(cl), run_time=0.4)

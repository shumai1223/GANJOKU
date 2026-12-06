"""章2「日食・月食の問題」(4/5)：練習問題3 (1)月食のときの月の位置 (2)満月 (3)月食とは（p.202）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


def orbit_fig3(cx=3.2, cy=1.35):
    """p.202 練習3の図：太陽・地球の公転軌道（細長い楕円）と、地球のまわりの月の公転軌道（小さい楕円）。"""
    big = Ellipse(width=5.4, height=2.3, stroke_color=th.LINE, stroke_width=3).move_to([cx, cy, 0])
    sun = Circle(radius=0.4, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to([cx - 0.5, cy, 0])
    ex = cx + 2.7
    earth = Circle(radius=0.17, stroke_width=0, fill_color=th.EARTH, fill_opacity=1).move_to([ex, cy, 0])
    mo = Ellipse(width=1.6, height=0.8, stroke_color=th.MOON, stroke_width=3).move_to([ex, cy, 0])
    labs = VGroup(T("太陽", th.SIZE_NOTE, th.SUN).move_to([cx - 0.5, cy - 0.72, 0]),
                  T("地球", th.SIZE_NOTE, th.EARTH).move_to([ex + 0.2, cy + 0.72, 0]),
                  T("月の公転軌道", th.SIZE_NOTE, th.MOON).move_to([ex, cy - 0.95, 0]))
    g = VGroup(big, sun, earth, mo, labs)
    return g, dict(earth=np.array([ex, cy, 0.0]), rx=0.8, ry=0.4, sun=np.array([cx - 0.5, cy, 0.0]))


class ProbsX2EclipseP3a(SciScene, QuizMixin):
    def construct(self):
        a = P.p3_answers()
        # ---------- (1)
        self.set_chip("練習問題3 (1)　p.202")
        col = self.new_col()
        fig, geo = orbit_fig3()
        self.play(FadeIn(fig), run_time=0.7)
        self.say("練習問題3。図は、太陽、地球、月の公転軌道を、模式的に表したものです。")
        self.sync(0.2)
        self.say("一問目。月食が起こっているとき、月は図のどの位置にありますか。")
        self.play(*self.ask_lines(col, "(1) 月食が起こっているとき、月は図のどの位置にあるか。図に月の位置を●でかき加えよ。", 18), run_time=0.8)
        self.sync()
        self.q_think(6)
        lun = eclipse_fig("lunar", x_sun=0.55, y=-1.25, scale=0.55, names=True, extend=0.9)
        self.say("月食は、月が、地球のかげに入るときです。かげは、太陽と反対側にできます。")
        self.play(FadeIn(lun["group"]), run_time=0.8)
        self.play(col.push(T("かげは太陽の反対側", th.SIZE_BODY, th.HINT)), run_time=0.5)
        self.sync(0.2)
        self.say("だから月は、地球をはさんで、太陽の反対側。月の軌道の、右はしです。")
        dot = Dot(geo["earth"] + RIGHT * geo["rx"], radius=0.13, color=th.OK)
        self.play(FadeIn(dot, scale=2.5), Flash(dot, color=th.OK, flash_radius=0.4), run_time=0.8)
        self.ans_box(col, "答え  月の軌道の右はし（太陽の反対側）", px=44)
        self.sync(0.5)
        self.play(FadeOut(lun["group"]), FadeOut(col.items), run_time=0.4)
        # ---------- (2)
        self.set_chip("練習問題3 (2)　p.202")
        col = self.new_col()
        self.say("二問目。月食が起こるときの月は、一般に何とよばれるでしょうか。")
        self.play(*self.ask_lines(col, "(2) 月食が起こるときの月は、一般に何とよばれるか。", 18), run_time=0.7)
        self.sync()
        self.q_think(4)
        g = moon_disc(180.0, 0.9, [3.6, -1.1, 0])
        self.say("太陽と反対側にある月は、地球から見て、全体が光っています。満月です。")
        self.play(FadeIn(g, scale=0.6), run_time=0.8)
        self.ans_box(col, "答え  " + a["name"], px=64)
        self.sync(0.5)
        self.play(FadeOut(col.items), FadeOut(g), FadeOut(fig), FadeOut(dot), run_time=0.4)
        # ---------- (3)
        self.set_chip("練習問題3 (3)　p.202")
        col = self.new_col()
        self.say("三問目。月食とは、どのような現象でしょうか。位置関係と、かげという言葉を使って答えます。")
        self.play(*self.ask_lines(col, "(3) 月食とはどのような現象か。太陽・月・地球の位置関係を説明し、「かげ」という言葉を用いて答えよ。", 18), run_time=0.8)
        self.sync()
        self.q_think(8)
        f = eclipse_fig("lunar", x_sun=0.6, y=0.7, scale=0.68, names=True, extend=1.0)
        far0 = f["far"].get_center().copy()
        f["far"].shift(UP * 1.0)
        self.say("まず、太陽、地球、月の順に、一直線に並びます。")
        self.play(FadeIn(f["group"]), run_time=0.8)
        self.play(f["far"].animate.move_to(far0), run_time=1.6)
        self.play(col.clear(), col.push(T("① 太陽・地球・月が一直線", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("そして、月が、地球のかげに入って、欠けて見える現象です。")
        self.play(col.push(T("② 月が地球のかげに入る", th.SIZE_BODY)), Indicate(f["shadow"], color=th.HINT, scale_factor=1.0), run_time=0.8)
        self.sync(0.2)
        self.ans_box(col, "答え\n太陽・地球・月の順に一直線に並び、\n月が地球のかげに入る現象", px=44, markup=True)
        self.sync(0.5)
        self.play(FadeOut(col.items), FadeOut(f["group"]), run_time=0.4)

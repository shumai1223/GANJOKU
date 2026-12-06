"""章2「日食・月食の問題」(1/4)：章カード・ルール（日食と月食の並び）・基本演習 2 日食と月食 (1)〜(5)・文章記述(1)（p.200）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


class ProbsX2EclipseBasic(SciScene, QuizMixin):
    def construct(self):
        B = P.ECLIPSE_BASIC
        self.chapter_card("天体　問題解説 2", "日食・月食の問題", "ゴール：太陽・月・地球の並び方で説明する",
                          narration="次は、日食と月食の問題です。太陽、月、地球の並び方がポイントです。")
        # ---- ルール：日食（太陽・月・地球）
        self.set_chip("ルール")
        f = eclipse_fig("solar", x_sun=-5.9, y=1.0, scale=0.95, names=False)
        mid0 = f["mid"].get_center().copy()
        f["mid"].shift(UP * 0.9)
        cap = T("日食", th.SIZE_TITLE, th.SUN, weight="BOLD").move_to([0, -0.85, 0])
        self.say("まず日食です。月が、太陽と地球の間に入って、太陽をかくすと、日食になります。")
        self.play(FadeIn(f["sun"]), FadeIn(f["far"]), FadeIn(f["mid"]), run_time=0.8)
        nm = [T("太陽", th.SIZE_NOTE, th.SUN).next_to(f["sun"], DOWN, buff=0.15),
              T("月", th.SIZE_NOTE, th.TEXT).next_to(f["mid"], UP, buff=0.12),
              T("地球", th.SIZE_NOTE, th.EARTH).next_to(f["far"], DOWN, buff=0.15)]
        self.play(*[FadeIn(n) for n in nm], run_time=0.5)
        self.play(f["mid"].animate.move_to(mid0), nm[1].animate.move_to(mid0 + UP * 0.45), run_time=1.5)
        self.play(FadeIn(f["shadow"]), FadeIn(cap), run_time=0.8)
        self.sync(0.4)
        ln = T("太陽 ― 月 ― 地球 の順に一直線", th.SIZE_BODY, th.TEXT).move_to([0, -1.6, 0])
        self.say("太陽、月、地球の順に、一直線に並んだときです。このときの月は、新月です。")
        self.play(FadeIn(ln), run_time=0.6)
        self.sync(0.5)
        self.play(FadeOut(VGroup(f["group"], *nm, cap, ln)), run_time=0.4)
        # ---- ルール：月食（太陽・地球・月）
        g = eclipse_fig("lunar", x_sun=-5.9, y=1.0, scale=0.95, names=False)
        far0 = g["far"].get_center().copy()
        g["far"].shift(UP * 0.8)
        cap = T("月食", th.SIZE_TITLE, th.MOON, weight="BOLD").move_to([0, -0.85, 0])
        self.say("次に月食です。月が、地球のかげに入ると、月食になります。")
        self.play(FadeIn(g["sun"]), FadeIn(g["mid"]), FadeIn(g["far"]), FadeIn(g["shadow"]), run_time=0.8)
        nm = [T("太陽", th.SIZE_NOTE, th.SUN).next_to(g["sun"], DOWN, buff=0.15),
              T("地球", th.SIZE_NOTE, th.EARTH).next_to(g["mid"], UP, buff=0.35),
              T("月", th.SIZE_NOTE, th.TEXT).next_to(g["far"], DOWN, buff=0.4)]
        self.play(*[FadeIn(n) for n in nm], run_time=0.5)
        self.play(g["far"].animate.move_to(far0), nm[2].animate.move_to(far0 + DOWN * 0.8), run_time=1.5)
        self.play(FadeIn(cap), run_time=0.5)
        ln = T("太陽 ― 地球 ― 月 の順に一直線", th.SIZE_BODY, th.TEXT).move_to([0, -1.6, 0])
        self.say("太陽、地球、月の順に、一直線に並んだときです。このときの月は、満月です。")
        self.play(FadeIn(ln), run_time=0.6)
        self.sync(0.5)
        self.play(FadeOut(VGroup(g["group"], *nm, cap, ln)), run_time=0.4)
        # ---- 基本演習 2
        L = "基本演習 2"
        self.vocab(f"{L}(1)　p.200", "(1) 太陽の全体または一部が月にかくれて見えなくなる現象を何というか。", B["2-1"],
                   "月が太陽をかくす → 日食。", say_q="一問目。太陽が月にかくれて見えなくなる現象を、何というでしょうか。",
                   why_say="月が太陽をかくすので、日食です。")
        self.vocab(f"{L}(2)　p.200", "(2) 月の全体または一部が地球のかげに入って見えなくなる現象を何というか。", B["2-2"],
                   "月が地球のかげに入る → 月食。", say_q="二問目。月の全体または一部が、地球のかげに入って見えなくなる現象を、何というでしょうか。",
                   why_say="月が地球のかげに入るので、月食です。")
        # (3)(4) 図：A=左(E=180) B=右(E=0)
        view = MoonOrbitView(center=(3.6, 0.4), R=1.2, sun_angle=0.0, letters={"A": 180.0, "B": 0.0}, moon_r=0.2, label_off=0.62)
        self.set_chip(f"{L}(3)　p.200")
        col = self.new_col()
        self.play(FadeIn(view.group), run_time=0.6)
        self.say("三問目。日食が起こることがあるのは、月が図の、AとBのどちらにあるときでしょうか。")
        self.play(*self.ask_lines(col, "(3) 日食が起こることがあるのは、図のA、Bのどちらに月があるときか。", 18), run_time=0.7)
        self.sync()
        self.q_think(5)
        ring = Circle(radius=0.3, stroke_color=th.OK, stroke_width=5).move_to(view.pos(B["2-3-E"]))
        self.say("日食は、月が太陽と地球の間に入るときです。太陽側にある、Bが答えです。")
        self.play(Create(ring), run_time=0.8)
        self.ans_box(col, "答え  " + B["2-3"], px=64)
        self.sync(0.4)
        self.play(FadeOut(col.items), FadeOut(ring), run_time=0.4)
        self.set_chip(f"{L}(4)　p.200")
        col = self.new_col()
        self.say("四問目。月食が起こることがあるのは、新月、満月のどちらのときでしょうか。")
        self.play(*self.ask_lines(col, "(4) 月食が起こることがあるのは、新月、満月のどちらのときか。", 18), run_time=0.7)
        self.sync()
        self.q_think(5)
        ring = Circle(radius=0.3, stroke_color=th.OK, stroke_width=5).move_to(view.pos(B["2-4-E"]))
        self.say("月食は、地球をはさんで太陽の反対側に月があるときです。それは、満月です。")
        self.play(Create(ring), run_time=0.8)
        self.ans_box(col, "答え  " + B["2-4"], px=64)
        self.sync(0.4)
        self.play(FadeOut(col.items), FadeOut(ring), FadeOut(view.group), run_time=0.4)
        # (5) 皆既と金環
        self.set_chip(f"{L}(5)　p.200")
        col = self.new_col()
        sun = Circle(radius=0.8, stroke_width=0, fill_color=th.SUN, fill_opacity=1)
        a = Circle(radius=0.84, stroke_width=3, stroke_color=th.SUN, fill_color=th.BG, fill_opacity=1).move_to([1.4, 0.7, 0])
        b = VGroup(sun.copy(), Circle(radius=0.55, stroke_width=0, fill_color=th.BG, fill_opacity=1)).move_to([5.0, 0.7, 0])
        ta = T("月が大きい", th.SIZE_NOTE, th.MUTED).move_to([1.4, -0.55, 0])
        tb = T("月が小さい", th.SIZE_NOTE, th.MUTED).move_to([5.0, -0.55, 0])
        self.say("五問目。太陽がリング状に見えるのは、皆既日食と金環日食の、どちらでしょうか。")
        self.play(*self.ask_lines(col, "(5) 見かけの大きさが月より太陽のほうが大きく、太陽がリング状に見えるのは、皆既日食、金環日食のどちらか。", 18), run_time=0.8)
        self.sync()
        self.q_think(5)
        self.say("月が小さいと、太陽のふちが残って、リング状に見えます。これは、金環日食です。")
        self.play(FadeIn(a), FadeIn(ta), run_time=0.5)
        self.play(FadeIn(b), FadeIn(tb), run_time=0.5)
        self.play(Indicate(b, color=th.OK, scale_factor=1.08))
        t1 = T("皆既日食", th.SIZE_NOTE, th.TEXT).move_to([1.4, 1.95, 0])
        t2 = T(B["2-5"], th.SIZE_NOTE, th.OK).move_to([5.0, 1.95, 0])
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.4)
        self.ans_box(col, "答え  " + B["2-5"])
        self.sync(0.4)
        self.play(*[FadeOut(m) for m in (col.items, a, b, ta, tb, t1, t2)], run_time=0.4)
        # 文章記述(1)
        self.set_chip("文章記述(1)　p.200")
        col = self.new_col()
        self.say("文章で答える問題です。日食は、太陽、月、地球が、どのように並んだときに起こるでしょうか。")
        self.play(*self.ask_lines(col, "(1) 日食は、太陽、月、地球がどのように並んだときに起こるか。", 18), run_time=0.7)
        self.sync()
        self.q_think(6)
        f = eclipse_fig("solar", x_sun=-0.3, y=0.7, scale=0.5, names=True)
        self.say("太陽、月、地球の順に、一直線に並んだときです。月が太陽をかくします。")
        self.play(FadeIn(f["group"]), run_time=0.8)
        for s in ["太陽・月・地球の順に", "一直線に並んだとき"]:
            self.play(col.push(T(s, th.SIZE_BODY, th.OK)), run_time=0.5)
        self.sync(0.5)
        self.play(FadeOut(col.items), FadeOut(f["group"]), run_time=0.4)

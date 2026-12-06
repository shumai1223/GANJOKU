"""章1「月の満ち欠けの問題」(1/3)：今日のゴール・ルール・基本演習 1 月の動きと見え方 (1)〜(7)（p.200）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


class ProbsX2MoonBasic(SciScene, QuizMixin):
    def construct(self):
        self.chapter_card("天体　問題解説 1", "月の満ち欠けの問題", "ゴール：月の形・位置・時刻を図から読む",
                          narration="ここからは問題集の問題を、一問ずつ解いていきます。まず、月の満ち欠けです。")
        # ---- ルール（図で確認）
        self.set_chip("ルール")
        col = self.new_col()
        view = MoonOrbitView(center=(3.4, 1.15), R=1.2, sun_angle=0.0, letters={}, moon_r=0.2)
        E = ValueTracker(0.0)
        self.track("moon_E", E, "inc")
        mk = always_redraw(lambda: view.moon_marker(E.get_value(), 0.22))
        disc = always_redraw(lambda: moon_disc(E.get_value() % 360.0, 0.5, [3.4, -1.55, 0]))
        cap = T("地球から見た形", th.SIZE_NOTE, th.MUTED).move_to([5.6, -1.55, 0])
        self.say("まず、ルールを確認しましょう。月は、太陽の光を反射して光っています。")
        self.play(FadeIn(view.group), FadeIn(mk), FadeIn(disc), FadeIn(cap), run_time=0.8)
        self.play(*self.ask_lines(col, "① 月は太陽の光を反射して光る。太陽側が光って見える。", 18), run_time=0.6)
        self.sync()
        self.say("月は、地球のまわりを、反時計回りに、西から東へ公転しています。")
        self.play(*self.ask_lines(col, "② 月は反時計回り（西から東）に公転する。", 18), run_time=0.6)
        self.play(E.animate.set_value(360.0), run_time=9.0, rate_func=linear)
        self.sync(0.1)
        self.say("月の位置が変わるので、地球から見た形が変わります。これが満ち欠けです。")
        self.play(*self.ask_lines(col, "③ 位置が変わる → 見える形が変わる（満ち欠け）", 18), run_time=0.6)
        self.sync(0.5)
        mk.clear_updaters(); disc.clear_updaters()
        self.play(FadeOut(col.items), FadeOut(view.group), FadeOut(mk), FadeOut(disc), FadeOut(cap))
        # ---- 基本演習 1
        L = "基本演習 1"
        self.vocab(f"{L}(1)　p.200", "(1) 月は、何の光を反射して輝いているか。", "太陽の光",
                   "月は自分では光らない。太陽の光を反射している。",
                   say_q="一問目。月は、何の光を反射して輝いているでしょうか。",
                   why_say="月は自分では光りません。太陽の光を反射しているのです。")
        self.vocab(f"{L}(2)　p.200", "(2) 同じ時刻に見える月は、どの方角からどの方角へ移動していくか。", "西から東",
                   "月は公転しているので、日がたつと同じ時刻の月は西から東へ動く。",
                   say_q="二問目。同じ時刻に見える月は、どの方角からどの方角へ、移動していくでしょうか。",
                   why_say="月の公転は西から東。同じ時刻の月も西から東へ動きます。")
        self.vocab(f"{L}(3)　p.200", "(3) 月の形が毎日少しずつ変わって見える。この見かけの変化を何というか。", "月の満ち欠け",
                   "月の形が日ごとに変わって見えること。",
                   say_q="三問目。月の形が毎日少しずつ変わって見える、この見かけの変化を、月の何というでしょうか。",
                   why_say="形が日ごとに変わって見えることを、満ち欠けといいます。")
        fig = moon_disc(90.0, 0.7, [3.6, -0.7, 0])
        self.vocab(f"{L}(4)　p.200", "(4) 図のように見える半月を何というか。", "上弦の月",
                   "右半分が光る半月。これから満ちていく。",
                   say_q="四問目。図のように、右半分が光って見える半月を、何というでしょうか。",
                   why_say="右半分が光る半月は、上弦の月です。これから満ちていきます。", fig=fig, fig_pos=2.55, why_n=12)
        self.vocab(f"{L}(5)　p.200", "(5) 太陽と同じ方向にあるため、輝いている部分が見えない月を何というか。", "新月",
                   "月が太陽と同じ方向にあると、光る面は裏側になる。",
                   say_q="五問目。太陽と同じ方向にあるため、輝いている部分が見えない月は、何というでしょうか。",
                   why_say="月が太陽の方向にあると、光る面が地球の反対を向きます。")
        self.vocab(f"{L}(6)　p.200", "(6) 月の満ち欠けは、地球と月と何の位置関係が変わることで起こるか。", "太陽",
                   "地球・月・太陽の位置関係が変わるから。",
                   say_q="六問目。月の満ち欠けは、地球と月と、何の位置関係が変わることによって起こるでしょうか。",
                   why_say="地球、月、太陽の位置関係が変わるからです。")
        self.vocab(f"{L}(7)　p.200", "(7) 月の満ち欠けは、月の何によって起こるか。", "月の公転",
                   "月が地球のまわりを回ると、太陽との位置関係が変わる。",
                   say_q="七問目。月の満ち欠けは、月の何によって起こるでしょうか。",
                   why_say="月が地球のまわりを公転するからです。", why_read=None)

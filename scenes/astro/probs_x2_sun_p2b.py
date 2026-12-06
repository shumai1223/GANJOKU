"""章5「太陽と太陽系」(6/7)：練習問題2 (3)黒点の移動＝太陽の自転 (4)周辺でだ円形＝球形（p.209）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

CHO = P.SUN_P2_CHOICES
C, R = (3.7, 0.15), 1.75
SPOTS = [(-20, 0), (14, -58), (4, -50)]
DEG2D = P.SUN_ROTATION_DEG_PER_DAY * 2.0      # スケッチは2日ごと


class ProbsX2SunP2b(SciScene, QuizMixin):
    def construct(self):
        a = P.sun_p2()
        self.set_chip("練習問題2 (3)　p.209")
        col = self.new_col()
        n = ValueTracker(0.0)
        self.track("sketch_no", n, "inc")
        img = always_redraw(lambda: sun_disc(C, R, spots=SPOTS, lon_shift=n.get_value() * DEG2D, spot_size=0.4, fill="#FFC93A", board=True))
        day = always_redraw(lambda: T(f"{int(round(n.get_value())) * 2 + 1}日目", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(v3(C[0], C[1] + R + 1.3)))
        dirs = VGroup(T("北", th.SIZE_NOTE, th.MUTED).move_to(v3(C[0], C[1] + R + 0.42)), T("南", th.SIZE_NOTE, th.MUTED).move_to(v3(C[0], C[1] - R - 0.42)),
                      T("西", th.SIZE_NOTE, th.MUTED).move_to(v3(C[0] - R - 0.62, C[1])), T("東", th.SIZE_NOTE, th.MUTED).move_to(v3(C[0] + R + 0.62, C[1])))
        self.say("観察2です。同じ場所で、2日ごとに、同じ時刻に、太陽の表面をスケッチしました。")
        self.play(FadeIn(img), FadeIn(day), FadeIn(dirs), run_time=0.9)
        self.sync(0.1)
        self.say("1日目、3日目、5日目と、黒点の位置が、変わっていきました。")
        self.play(n.animate.set_value(1.0), run_time=2.5, rate_func=smooth)
        self.play(n.animate.set_value(2.0), run_time=2.5, rate_func=smooth)
        self.sync(0.1)
        # ---------- (3)
        ch = VGroup(*[T(f"{k}　{v}", th.SIZE_BODY, th.TEXT) for k, v in CHO.items()]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        ch.move_to(v3(-3.6, -1.3))
        ch.shift(RIGHT * (-6.7 - ch.get_left()[0]))
        self.say("(3)です。黒点の位置が変わっていったのは、なぜでしょうか。(2)のア〜エから選びましょう。")
        self.play(*self.ask_lines(col, "(3) 観察2で、図4のように黒点の位置が変わっていたのはなぜか。(2)のア〜エから選べ。", 18), FadeIn(ch), run_time=0.9)
        self.sync()
        self.q_think(7, pos=(-0.5, -1.7))
        self.play(col.clear(), run_time=0.3)
        self.say("2日ごとのスケッチでは、地球の自転の影響は、そろえてあります。それでも、黒点は動いています。")
        self.sync(0.2)
        self.say("黒点が、東から西へ動くのは、太陽そのものが、自転しているからです。")
        arr = Arrow(v3(C[0] + 1.0, C[1] + R + 0.85), v3(C[0] - 1.0, C[1] + R + 0.85), color=th.HINT, stroke_width=5, buff=0)
        self.play(Create(arr), run_time=0.8)
        self.play(col.push(T("黒点が 東→西 へ移動", th.SIZE_NOTE)), col.push(T("→ 太陽が自転している", th.SIZE_NOTE, th.HINT)), run_time=0.7)
        self.sync(0.2)
        self.say("太陽の自転は、約27日で1周です。")
        self.play(col.push(M(f"太陽の自転周期　約{P.SUN_ROTATION_DAYS:.0f}日", th.SIZE_NOTE, th.MUTED)), run_time=0.5)
        self.sync(0.2)
        bx = SurroundingRectangle(ch[0], color=th.OK, buff=0.08, stroke_width=4)
        self.play(Create(bx), run_time=0.5)
        self.ans_box(col, f"答え  {a['c3']}", px=64)
        self.sync(0.6)
        self.play(*[FadeOut(x) for x in (col.items, ch, bx, arr)], run_time=0.5)
        # ---------- (4)
        self.set_chip("練習問題2 (4)　p.209")
        col = self.new_col()
        self.say("(4)です。図4で、中央にあるとき円形だった黒点が、周辺へ移動すると、細長く見えました。")
        self.play(*self.ask_lines(col, "(4) 図4で、中央部で円形に見えた黒点が、周辺部へ移動するとだ円形に見えた。このことからわかることを簡単に答えなさい。", 18), run_time=0.9)
        self.sync()
        self.q_think(6, pos=(-3.6, -1.7))
        self.play(col.clear(), run_time=0.3)
        self.say("もう一度、黒点の動きを、見てみましょう。端に近づくほど、横に、つぶれていきます。")
        self.play(n.animate.set_value(2.5), run_time=3.0, rate_func=linear)
        sx, sy, sz = P.sunspot_xy(-20, 2.5 * DEG2D)
        ring = Circle(radius=0.4, stroke_color=th.WARN, stroke_width=4).move_to(v3(C[0] - R * sx, C[1] + R * sy))
        self.play(Create(ring), run_time=0.6)
        self.sync(0.2)
        self.say("黒点は、太陽の球面の上にあります。球の端のほうを、斜めから見るので、細長く見えるのです。")
        self.play(col.push(T("中央：真上から見る → 円形", th.SIZE_NOTE)), col.push(T("周辺：斜めから見る → だ円形", th.SIZE_NOTE)), run_time=0.8)
        self.sync(0.2)
        self.ans_box(col, "答え\n太陽は球形である", px=52, markup=True)
        self.sync(0.6)
        img.clear_updaters(); day.clear_updaters()
        self.play(*[FadeOut(x) for x in (col.items, img, day, dirs, ring)], run_time=0.5)

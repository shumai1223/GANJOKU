"""章3「金星の問題」(3/5)：練習問題4 金星の観察 (1)輝く理由 (2)像がずれる理由 (3)動く向き（p.203）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

ARROWS = {"a": 135.0, "d": 45.0, "b": 225.0, "c": 315.0}      # 図の矢印の向き（画面）
LIT_ROT = -54.0                                                 # 太陽は右下（地平線の下）。輝く側は右下を向く
V0 = np.array([2.3, 0.35, 0.0])


class ProbsX2VenusP4a(SciScene, QuizMixin):
    def construct(self):
        a4 = P.p4_answers()
        # ---- 図：西の空の金星と、望遠鏡で見た拡大図
        sky = Rectangle(width=6.5, height=4.4, stroke_width=0, fill_color="#16213B", fill_opacity=1).move_to([3.7, 0.1, 0])
        hills = Polygon([0.45, -2.1, 0], [2.4, -1.5, 0], [3.8, -1.25, 0], [5.4, -1.55, 0], [6.95, -2.1, 0], stroke_width=0, fill_color="#3A4A33", fill_opacity=1)
        west = T("西", th.SIZE_NOTE, th.MUTED).move_to([4.3, -1.8, 0])
        drift = ValueTracker(0.0)
        self.track("drift", drift, "inc")
        d_c = np.array([math.cos(d2r(ARROWS["c"])), math.sin(d2r(ARROWS["c"])), 0.0])
        ven_live = always_redraw(lambda: Circle(radius=0.11, stroke_width=0, fill_color=th.VENUS, fill_opacity=1).move_to(V0 + d_c * drift.get_value()))
        arrs = VGroup()
        for k, ang in ARROWS.items():
            u = np.array([math.cos(d2r(ang)), math.sin(d2r(ang)), 0.0])
            arrs.add(Arrow(V0 + u * 0.18, V0 + u * 0.95, color=th.TEXT, stroke_width=4, buff=0, tip_length=0.18),
                     T(k, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(V0 + u * 1.3))
        box = RoundedRectangle(corner_radius=0.1, width=2.5, height=2.0, stroke_color=th.LINE, stroke_width=3, fill_color="#0E1424", fill_opacity=1).move_to([5.35, 1.35, 0])
        half = phase_disc(0.5, "R", 0.62, [5.35, 1.35, 0], lit=th.VENUS, rot=LIT_ROT)
        blab = T("拡大図", th.SIZE_NOTE, th.MUTED).move_to([5.35, 2.55 - 0.0, 0])
        panel = VGroup(sky, hills, west, box, half, blab)
        # ---------- (1)
        self.set_chip("練習問題4 (1)　p.203")
        col = self.new_col()
        self.play(FadeIn(panel), FadeIn(arrs), FadeIn(ven_live), run_time=0.8)
        self.say("練習問題4。日没一時間後、西の空に、明るく輝く金星が見えました。")
        self.sync(0.1)
        self.say("一問目。金星が輝いて見えるのは、なぜでしょうか。")
        self.play(*self.ask_lines(col, "(1) 金星が輝いて見えるのはなぜか。簡単に答えよ。", 18), run_time=0.7)
        self.sync()
        self.q_think(5)
        sun_ar = Arrow([6.4, -1.0, 0], [2.65, 0.3, 0], color=th.SUN, stroke_width=6, buff=0)
        self.say("金星は、自分で光っているのではありません。太陽の光を、反射しているからです。")
        self.play(GrowArrow(sun_ar), run_time=1.0)
        self.play(Indicate(half, color=th.VENUS, scale_factor=1.15), run_time=0.8)
        self.ans_box(col, "答え\n太陽の光を反射しているから", px=44, markup=True)
        self.sync(0.5)
        self.play(FadeOut(col.items), FadeOut(sun_ar), run_time=0.4)
        # ---------- (2)
        self.set_chip("練習問題4 (2)　p.203")
        col = self.new_col()
        fov = Circle(radius=0.6, stroke_color=th.HINT, stroke_width=4).move_to(V0)
        fl = T("望遠鏡の視野", th.SIZE_NOTE, th.HINT).move_to(V0 + v3(-0.1, 0.95))
        self.say("二問目。望遠鏡の向きを、固定して観察すると、金星の像が、視野の中心から、ずれていきました。")
        self.play(*self.ask_lines(col, "(2) 望遠鏡の向きを固定して観察すると、金星の像はしだいに視野の中心からずれていった。それはなぜか。", 18), run_time=0.8)
        self.sync()
        self.q_think(6)
        self.play(FadeOut(arrs), FadeIn(fov), FadeIn(fl), run_time=0.5)
        self.say("望遠鏡は、動かしていません。金星の像が動くのは、地球が自転しているからです。")
        self.play(drift.animate.set_value(0.9), run_time=4.0, rate_func=linear)
        self.play(col.push(T("星は 東 → 西 へ動いて見える", th.SIZE_NOTE, th.MUTED)), run_time=0.4)
        self.sync(0.2)
        self.ans_box(col, "答え\n地球が自転しているから", px=44, markup=True)
        self.sync(0.5)
        self.play(FadeOut(col.items), FadeOut(fl), run_time=0.4)
        # ---------- (3)
        self.set_chip("練習問題4 (3)　p.203")
        col = self.new_col()
        self.say("三問目。しばらく観察を続けると、金星の位置は、図のどの向きに動くでしょうか。")
        self.play(FadeIn(arrs), FadeOut(fov), *self.ask_lines(col, "(3) しばらく観察を続けると、金星の位置は図のどの向きに動くか。a〜dから選べ。", 18), run_time=0.8)
        self.sync()
        self.q_think(5)
        self.say("西の空の星は、地平線に向かって、しずんでいきます。つまり、右下へ動きます。")
        self.play(drift.animate.set_value(1.6), run_time=4.0, rate_func=linear)
        ring = Circle(radius=0.28, stroke_color=th.OK, stroke_width=5).move_to(V0 + d_c * 1.3)
        self.play(Create(ring), run_time=0.6)
        self.play(col.push(T("西の空 → 地平線へしずむ（右下）", th.SIZE_NOTE, th.MUTED)), run_time=0.4)
        self.ans_box(col, "答え  " + a4["motion"], px=64)
        self.sync(0.5)
        ven_live.clear_updaters()
        self.play(FadeOut(col.items), FadeOut(ring), FadeOut(panel), FadeOut(arrs), FadeOut(ven_live), run_time=0.4)

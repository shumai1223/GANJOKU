"""章4(4/7)：課題32 解説 同じ大きさに見える天体の「距離の比＝直径の比」（p.205）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


class ProbsX2K32Method(SciScene, QuizMixin):
    def construct(self):
        q4 = P.k32_q4()
        self.set_chip("課題32　p.205")
        col = self.new_col()
        f = cone_fig(0.8, 5.5, 0.7, 1.3, float(q4["d_over_c"]))
        # 左下：金星の太陽面通過（太陽の直径の1/33）
        sun_in = Circle(radius=0.85, stroke_width=0, fill_color=th.SUN, fill_opacity=1).move_to([-3.6, -1.15, 0])
        v_in = Circle(radius=0.85 / 33.0 * 1.6, stroke_width=0, fill_color=th.BG, fill_opacity=1).move_to([-3.6 + 0.3, -1.15 + 0.2, 0])
        cap_in = T("金星の太陽面通過", th.SIZE_NOTE, th.MUTED).move_to([-3.6, -2.3, 0])
        self.say("課題32です。同じ大きさに見える天体の、距離の比と、直径の比を使います。")
        self.play(FadeIn(f["group"]), run_time=0.8)
        self.sync(0.2)
        self.say("金星が太陽の前を通ると、金星の直径は、太陽の直径の33分の1に見えました。")
        self.play(*self.ask_lines(col, "金星の直径 ＝ 太陽の直径の 1/33 に見えた", 18), FadeIn(sun_in), FadeIn(v_in), FadeIn(cap_in), run_time=0.9)
        self.sync(0.3)
        self.say("地球から、太陽までの距離をaとします。金星までの距離は、bです。")
        self.play(FadeIn(f["br_a"]), FadeIn(f["br_b"]), FadeIn(f["dot"]), run_time=0.9)
        self.sync(0.3)
        self.say("もし金星が、太陽と同じ大きさに見えるなら、その直径は、この線分dです。")
        self.play(Create(f["seg_d"]), FadeIn(f["td"]), run_time=0.9)
        self.play(*self.ask_lines(col, "太陽と同じ大きさに見えると仮定した金星の直径 ＝ d", 18), run_time=0.7)
        self.sync(0.3)
        self.say("同じ大きさに見える天体は、距離の比と、直径の比が、等しくなります。")
        rule = T("距離a : 距離b ＝ 直径c : 直径d", th.SIZE_BODY, th.OK, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.15, width=rule.width + 0.6, height=rule.height + 0.4, stroke_color=th.OK, stroke_width=4, fill_color=th.BG, fill_opacity=0.95)
        rule.move_to(box)
        grp = VGroup(box, rule).move_to([3.7, -2.1, 0])
        self.play(FadeIn(grp, scale=0.92), run_time=0.7)
        self.sync(0.3)
        self.say("さっそく、太陽と月で、使ってみましょう。")
        self.sync(0.5)
        self.play(*[FadeOut(x) for x in (col.items, f["group"], f["br_a"], f["br_b"], f["dot"], f["seg_d"], f["td"], sun_in, v_in, cap_in, grp)], run_time=0.5)

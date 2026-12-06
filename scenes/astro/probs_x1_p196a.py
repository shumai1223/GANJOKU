"""章6(2/6)：練習問題6 太陽の動きと地軸の傾き (1)（p.196）。観測1(透明半球)・観測2(東側の真横から見た図)。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "練習問題6", "p.196"
LAT = 36.4


def side_view(center=(3.7, -1.1), R=2.5):
    """図2：東側の真横から見た透明半球（左=南、右=北）。目盛りの格子つき。"""
    hv = HemiView(center=center, R=R, el=0.0, lat=LAT)
    g = VGroup()
    for i in range(-5, 6):
        x = center[0] + i * R / 5
        g.add(Line(pt(x, center[1]), pt(x, center[1] + R), color=th.LINE, stroke_width=1.2, stroke_opacity=0.35))
    for j in range(1, 6):
        y = center[1] + j * R / 5
        g.add(Line(pt(center[0] - R, y), pt(center[0] + R, y), color=th.LINE, stroke_width=1.2, stroke_opacity=0.35))
    g.add(hv.base(), hv.dir_labels(which="SN"))
    g.add(T("天頂", th.SIZE_NOTE, th.MUTED).move_to(pt(center[0], center[1] + R + 0.35)))
    return g, hv


class ProbsX1P196A(AstroScene):
    def construct(self):
        q = P.p196()
        dec1, dec2 = A.EPS, 0.0                       # 観測1=夏至、観測2=3か月後=秋分
        hv = HemiView(center=(3.9, -0.3), R=2.5, el=22.0, lat=LAT)
        path1 = hv.path(dec1, th.SUN, 5)
        hrs = [9, 10, 11, 12, 13, 14, 15]
        dots1 = hv.hour_dots(dec1, hrs, th.TEXT, r=0.07, lat=LAT)
        tags = VGroup(*[T(f"{h}時", th.SIZE_NOTE, th.TEXT).move_to(hv.point(dec1, (h - 12) * 15.0, LAT) + pt(dx, dy)) for h, dx, dy in ((9, -0.62, 0.1), (15, 0.6, 0.25))])
        fig1 = VGroup(hv.base(), hv.dir_labels(), path1, dots1, tags)
        self.ask(K, PG, ["観測1：ある日、9時から15時", "までの太陽の位置を透明半球", "に記録し、なめらかな線で", "結んでふちまで延ばした。"], fig=fig1,
                 narr=["練習問題6、太陽の動きと、地軸の傾きです。日本のある地点で、観測を行いました。",
                       "観測1では、ある日の、9時から15時までの、太陽の位置を、透明半球に記録し、なめらかな線で結んで、ふちまで延ばしました。これを、この日の太陽の通り道とします。"], think=0)
        g2, hv2 = side_view()
        line2 = hv2.path(dec2, th.OK, 7)
        t2 = T("観測2の通り道", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(pt(1.9, 2.0))
        fig2 = VGroup(g2, line2, t2)
        self.add_q(fig2)
        self.sub(["観測2：観測1の3か月後に", "同じ記録をした。東側の", "真横から見ると、図2。"],
                 narr="観測2では、観測1を行った日から、3か月後に、同じ場所で、同じように記録しました。この透明半球を、東側の真横から見ると、太陽の通り道は、図2のようになっていました。", think=0)
        self.play(FadeOut(fig1), FadeIn(fig2), run_time=0.9)
        self._q_objs = [o for o in self._q_objs if o is not fig1]
        self.wait(0.5)
        # ---- (1)
        self.sub(["(1) 観測1、2を行った日は", "　いつか。ア〜エから選ぶ。", "ア 春分　イ 夏至", "ウ 秋分　エ 冬至"],
                 narr="1。観測1と、観測2を行った日は、いつと考えられるでしょうか。次の、アからエから、それぞれ選びましょう。", think=7,
                 recap=["(1) 観測1・2を行った日は", "ア 春分　イ 夏至", "ウ 秋分　エ 冬至"])
        self.say("まず、観測2です。東側の真横から見て、通り道が、まっすぐな線に見えています。")
        self.play(Indicate(line2, color=th.OK, scale_factor=1.05), run_time=1.4)
        self.sync(0.2)
        self.push(T("真横から見て 直線 → 昼夜が等しい日", th.SIZE_NOTE, th.OK, weight="BOLD"), "道すじが直線になるのは、真東から出て真西に沈む、春分か秋分の日です。")
        self.say("観測1は、その3か月前か、3か月後です。観測1の通り道は、とても高いところを通っています。")
        self.play(FadeOut(fig2), FadeIn(fig1), run_time=0.9)
        self.sync(0.2)
        self.push(T("観測1：高く 長い道すじ → 夏至", th.SIZE_NOTE, th.SUN, weight="BOLD"), "南中高度が高く、道すじの長いのは、夏至の日です。")
        self.push(T("夏至の 3か月後 ＝ 秋分", th.SIZE_NOTE, th.OK, weight="BOLD"), "夏至から3か月後は、秋分です。春分は、夏至の3か月前です。")
        self.finish(f"答え  観測1 {q['1'][0]}  観測2 {q['1'][1]}", "答えは、観測1がイの夏至、観測2がウの秋分です。")
        self.clear_q()

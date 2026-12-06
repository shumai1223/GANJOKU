"""章4(5/7)：課題32 問3 太陽と月が同じ大きさに見える → 月までの距離（p.205）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


class ProbsX2K32Q3(SciScene, QuizMixin):
    def construct(self):
        q = P.k32_q3()
        a_man = int(P.k32_q4()["a"])            # 15000万km
        moon_man = float(q["moon_man_km"])      # 37.5万km
        self.set_chip("課題32 問3　p.205")
        col = self.new_col()
        f = cone_fig(0.8, 5.5, 0.7, 1.3, 0.25, body_col=th.MOON, la="距離 a ＝ 1.5億km", lb="距離 b ＝ ？", lc="太陽", ld="月")
        el = T("地球", th.SIZE_NOTE, th.EARTH).move_to(v3(0.8, 0.7 + 0.45))
        self.play(FadeIn(f["group"]), FadeIn(el), run_time=0.8)
        self.say("課題32の問3です。地球から見ると、太陽と月は、ほぼ同じ大きさに見えます。")
        self.sync(0.1)
        self.say("太陽の直径は、月の400倍、地球から太陽までは、1.5億kmです。", "たいようの ちょっけいは、つきの 400ばい、ちきゅうから たいようまでは、1.5おく キロメートルです。")
        self.play(*self.ask_lines(col, "(問3) 地球から見て太陽と月はほぼ同じ大きさ。太陽の直径は月の400倍、地球から太陽までは1.5億km。地球から月までは約何万km。", 18), FadeIn(f["br_a"]), run_time=0.9)
        self.sync()
        self.q_think(8, pos=(-3.6, -1.9))
        self.play(col.clear(), FadeIn(f["br_b"]), Create(f["seg_d"]), FadeIn(f["td"]), run_time=0.6)
        self.say("同じ大きさに見えるので、距離の比は、直径の比と、等しくなります。")
        self.play(col.push(T("同じ大きさに見える天体", th.SIZE_BODY)), col.push(T("距離の比 ＝ 直径の比", th.SIZE_BODY, th.OK)), run_time=0.7)
        self.sync(0.2)
        self.say("太陽の直径は、月の400倍なので、距離も、400倍です。")
        self.play(col.push(M(f"太陽までの距離 ： 月までの距離 ＝ <b>{int(q['ratio'])} ： 1</b>", th.SIZE_BODY)), run_time=0.7)
        self.sync(0.2)
        self.say("だから、月までの距離は、1.5億kmを、400で割れば、求まります。", "だから、つきまでの きょりは、1.5おく キロメートルを、400で われば、もとまります。")
        self.play(col.push(M(f"{a_man}万km ÷ {int(q['ratio'])} ＝ <b>{moon_man:g}万km</b>", th.SIZE_BODY, th.HINT)), run_time=0.7)
        self.sync(0.2)
        self.ans_box(col, f"答え  約{moon_man:g}万km", px=56)
        self.say("答えは、約37.5万kmです。", "こたえは、やく さんじゅうななてんご まん キロメートルです。")
        self.sync(0.6)
        self.play(*[FadeOut(x) for x in (col.items, f["group"], f["br_a"], f["br_b"], f["seg_d"], f["td"], el)], run_time=0.5)

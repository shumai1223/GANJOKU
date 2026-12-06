"""章1(4/4)：練習問題3 地球の公転による星座の動き（p.185）。真夜中の東・南・西。夕方・明け方の南中。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

CEN = (3.55, 0.3)


class ProbsX1P185C(AstroScene):
    def construct(self):
        ring = zodiac_ring(P.ARR_185, P.EARTH_185, center=CEN, orbit_arrow=True, arrow_theta=250.0)
        K, pg = "練習問題3", "p.185"
        self.ask(K, pg, ["図は、北極側から見た太陽と、", "4つの星座の位置関係。", "(1) Aのとき、真夜中に", "　東・南・西の空に見える星座は？", "(2) Bのとき、夕方と明け方に", "　南中する星座は？"],
                 fig=ring.group, narr=["練習問題3。北極側から見た、太陽と4つの星座の図です。",
                                       "1。地球がAにあるとき、真夜中に、東、南、西の空に見える星座は、どれでしょうか。",
                                       "2。地球がBにあるとき、夕方と明け方に南中する星座は、どれでしょうか。"],
                 think=8, recap=["(1) Aのとき真夜中に見える", "　東・南・西の星座は？"])
        self.push(T("真夜中の 南 ＝ 太陽の反対側", th.SIZE_BODY, th.OK, weight="BOLD"), "真夜中に南中する星座は、太陽の反対側にあります。")
        a_south = dir_arrow(ring, 180.0, 180.0, th.OK, "南")
        self.add_q(a_south)
        self.say("Aは、太陽の左。太陽と反対の左を向く先が、南の空です。うお座です。")
        self.play(Create(a_south), ring.hl("うお座", th.OK), run_time=1.2)
        self.sync(0.2)
        self.push(T("東 ＝ 南から反時計回りに 90°", th.SIZE_BODY, th.HINT), "東は、南から見て、反時計回りに90°。公転の向きです。")
        a_east = dir_arrow(ring, 180.0, 270.0, th.HINT, "東", side=-1)
        self.add_q(a_east)
        self.play(Create(a_east), ring.hl("ふたご座", th.HINT), run_time=1.2)
        self.sync(0.2)
        self.push(T("西 ＝ 南から時計回りに 90°", th.SIZE_BODY, th.WARN), "西は、反対の、時計回りに90°です。")
        a_west = dir_arrow(ring, 180.0, 90.0, th.WARN, "西")
        self.add_q(a_west)
        self.play(Create(a_west), ring.hl("いて座", th.WARN), run_time=1.2)
        self.sync(0.2)
        self.finish("答え  東 ふたご座 ／ 南 うお座 ／ 西 いて座", "答えは、東がふたご座、南がうお座、西がいて座です。")
        # (2)
        self.drop(a_south, a_east, a_west)
        self.play(*[ring.labels[n].animate.set_color(th.MUTED) for n in ("うお座", "ふたご座", "いて座")], run_time=0.4)
        self.sub(["(2) Bのとき、夕方と明け方に", "　南中する星座は？"], narr="次は、二問目です。地球がBにあるときです。", think=5, prompt="考えてみましょう。")
        self.push(T("夕方の南中 ＝ 真夜中の「西」", th.SIZE_BODY, th.WARN), "夕方に南中する星座は、真夜中には、西の空に見える星座です。")
        self.push(T("明け方の南中 ＝ 真夜中の「東」", th.SIZE_BODY, th.HINT), "明け方に南中する星座は、真夜中には、東の空に見える星座です。")
        self.push(T("Bの真夜中の南 ＝ 右（おとめ座）", th.SIZE_BODY, th.OK), "Bは、太陽の右です。真夜中の南は、右のおとめ座です。")
        b_south = dir_arrow(ring, 0.0, 0.0, th.OK, "南")
        self.add_q(b_south)
        self.play(Create(b_south), ring.hl("おとめ座", th.OK), run_time=1.0)
        b_west = dir_arrow(ring, 0.0, 270.0, th.WARN, "西")
        self.add_q(b_west)
        self.say("そこから時計回りに90°の、下を向く先が、西。ふたご座。夕方に南中します。")
        self.play(Create(b_west), ring.hl("ふたご座", th.WARN), run_time=1.2)
        self.sync(0.2)
        b_east = dir_arrow(ring, 0.0, 90.0, th.HINT, "東", at=0.85)
        self.add_q(b_east)
        self.say("反時計回りに90°の、上を向く先が、東。いて座。明け方に南中します。")
        self.play(Create(b_east), ring.hl("いて座", th.HINT), run_time=1.2)
        self.sync(0.2)
        self.finish("答え  夕方 ふたご座 ／ 明け方 いて座", "答えは、夕方がふたご座、明け方がいて座です。")
        # 章のまとめ
        self.clear_q()
        self.close_chapter(
            [("星は 1か月で 30° 東へ動く", "星は 1か月で 30° 西へ動く（東から西）"),
             ("真夜中の南は 太陽と同じ側", "真夜中の南は 太陽の反対側")],
            ["星は 1か月 30°、1時間 15°、東から西へ", "1か月で 2時間早く 同じ位置に来る", "真夜中の南は 太陽の反対側", "夕方の南中は 真夜中の西、明け方は 東"],
            narr_x="よくある間違いです。星が動く向きは、東から西です。真夜中の南は、太陽の反対側です。",
            narr_m="まとめです。星は1か月で30°、1時間で15°、東から西へ動きます。真夜中の南は太陽の反対側。夕方の南中は真夜中の西、明け方は東です。")

"""章2(3/4)：練習問題5 地球の公転による星座の動き（p.186）。(1)〜(6)。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

E = P.EARTH_186          # A=120, B=210, C=300, D=30
ANS = P.p186_5()


class ProbsX1P186B(AstroScene):
    def construct(self):
        ring = zodiac_ring(P.ARR_186, E, sun_label=False)
        arr = P.ARR_186
        K, pg = "練習問題5", "p.186"
        self.ask(K, pg, ["図は太陽を中心にした地球の公転と", "星座。A〜Dは春夏秋冬のどれか。", "(1) ① Aのとき真夜中に南中", "　　② Bのとき日の入り直後に真東", "　　③ Cのとき日の出直前に真西", "　　に見られる星座は？"],
                 fig=ring.group, narr=["練習問題5。太陽を中心にした、地球の公転と、星座の図です。A〜Dは、春夏秋冬のいずれかです。",
                                       "1。Aのとき真夜中に南中する星座。Bのとき日の入り直後に真東に見える星座。Cのとき日の出直前に真西に見える星座は、どれでしょうか。"],
                 think=8, recap=["(1) ① A 真夜中に南中", "　② B 日の入り直後の真東", "　③ C 日の出直前の真西"])
        self.push(T("太陽の反対側の星座が…", th.SIZE_BODY, th.OK, weight="BOLD"), "この三つは、どれも、太陽の反対側にある星座です。")
        self.push(T("真夜中 南／日没直後 東／日の出前 西", th.SIZE_NOTE, th.TEXT), "真夜中には南、日の入り直後には東、日の出直前には西に、見えます。")
        outs = {}
        for k, nm in (("A", "しし座"), ("B", "さそり座"), ("C", "みずがめ座")):
            a = dir_arrow(ring, E[k], E[k], th.OK)
            outs[k] = a
            self.add_q(a)
            self.say(f"{k}の地球から、太陽と反対側をたどると、{nm}です。")
            self.play(Create(a), ring.hl(nm, th.OK), run_time=1.2)
            self.sync(0.2)
        self.finish("答え ① しし座 ② さそり座 ③ みずがめ座", f"答えは、{ANS['1_1']}、{ANS['1_2']}、{ANS['1_3']}です。")
        # (2)
        self.drop(*outs.values())
        self.play(*[ring.labels[n].animate.set_color(th.MUTED) for n in ("しし座", "さそり座", "みずがめ座")], run_time=0.4)
        self.sub(["(2) 日の入り直後、南の空に", "おうし座が見えた。", "地球の位置はA〜Dのどれか。"], narr="2。日の入り直後、南の空に、おうし座が見えました。このときの地球の位置は、A〜Dのどれでしょうか。", think=6, prompt="考えてみましょう。")
        self.push(T("夕方の南中 ＝ 真夜中の「西」", th.SIZE_BODY, th.WARN), "夕方に南に見える星座は、真夜中には、西に見える星座です。")
        self.push(T("おうし座が 西に見える地球は？", th.SIZE_BODY, th.TEXT), "おうし座が、真夜中に西に見えるのは、どの地球でしょうか。")
        w = dir_arrow(ring, E["A"], arr["おうし座"], th.WARN, "西")
        s_ = dir_arrow(ring, E["A"], E["A"], th.OK, "南", side=-1)
        self.add_q(w, s_)
        self.say("Aの地球です。南がしし座、そこから時計回りに90°の西が、おうし座です。")
        self.play(Create(s_), Create(w), ring.hl("おうし座", th.WARN), ring.hl("しし座", th.OK), run_time=1.6)
        self.sync(0.2)
        self.finish(f"答え  {ANS['2']}", f"答えは、{ANS['2']}です。")
        # (3)
        self.drop(w, s_)
        self.play(*[ring.labels[n].animate.set_color(th.MUTED) for n in ("おうし座", "しし座")], run_time=0.4)
        self.sub(["(3) 見える星座の移り変わりから、", "日本が春のときの地球の位置は？"], narr="3。見える星座の移り変わりから、日本が春のときの、地球の位置は、どれでしょうか。", think=5, prompt="考えてみましょう。")
        self.push(T("春の真夜中は しし座が南中", th.SIZE_BODY, th.TEXT), "春の真夜中には、しし座が、南に見えます。")
        s3 = dir_arrow(ring, E["A"], E["A"], th.OK, "南")
        self.add_q(s3)
        self.say("Aの地球は、真夜中の南がしし座です。春はAです。")
        self.play(Create(s3), ring.hl("しし座", th.OK), run_time=1.2)
        self.sync(0.2)
        self.push(T("春A → 夏B → 秋C → 冬D", th.SIZE_BODY, th.TEXT), "公転は反時計回りですから、春A、夏B、秋C、冬Dの順です。")
        self.finish(f"答え  {ANS['3']}", f"答えは、{ANS['3']}です。")
        # (4)
        self.drop(s3)
        self.play(ring.hl("しし座", th.MUTED), run_time=0.3)
        self.sub(["(4) 冬の地球からは、1日中、", "さそり座を見ることができない。", "その理由は？"], narr="4。冬の地球からは、1日中、さそり座を見ることができません。その理由を、答えましょう。", think=5, prompt="考えてみましょう。")
        self.push(T("冬は D の位置", th.SIZE_BODY, th.TEXT), "冬の地球は、Dの位置です。")
        r4 = DashedLine(ring.at(E["D"]), ring.at(E["D"] + 180.0, "star"), color=th.SUN, stroke_width=5)
        self.add_q(r4)
        self.say("Dから、太陽を通って、延長線の先は、さそり座です。")
        self.play(Create(r4), ring.hl("さそり座", th.SUN), run_time=1.6)
        self.sync(0.2)
        self.push(T("さそり座は 太陽と同じ方向", th.SIZE_BODY, th.SUN), "さそり座は、太陽と同じ方向にあります。")
        self.push(T("昼の空にあるので 見えない", th.SIZE_BODY, th.OK), "昼の空にあって、夜には、見えないのです。")
        self.finish("答え  太陽と同じ方向にあるから", "答えは、太陽と同じ方向にあって、昼の空にあるから、です。")
        # (5)
        self.drop(r4)
        self.play(ring.hl("さそり座", th.MUTED), run_time=0.3)
        self.sub(["(5) Aのとき真夜中に南中した星座は、", "Bのときの真夜中には、東西南北の", "どの方向の空に見えるか。"], narr="5。Aのとき、真夜中に南中した星座は、Bのときの真夜中には、東西南北の、どの方向の空に見えるでしょうか。", think=6, prompt="考えてみましょう。")
        self.push(T("Aの真夜中の南 ＝ しし座", th.SIZE_BODY, th.TEXT), "Aのとき、真夜中に南中したのは、しし座です。")
        self.push(T("Bの真夜中の南 ＝ さそり座", th.SIZE_BODY, th.OK), "Bの真夜中の南は、さそり座です。")
        b_s = dir_arrow(ring, E["B"], E["B"], th.OK, "南", side=-1)
        b_w = dir_arrow(ring, E["B"], arr["しし座"], th.WARN, "西")
        b_e = dir_arrow(ring, E["B"], arr["いて座"], th.HINT, "東")
        self.add_q(b_s, b_w, b_e)
        self.say("南から時計回りに90°が西。しし座は、西です。")
        self.play(Create(b_s), Create(b_w), ring.hl("しし座", th.WARN), ring.hl("さそり座", th.OK), run_time=1.6)
        self.sync(0.2)
        self.finish(f"答え  {ANS['5']}", f"答えは、{ANS['5']}の空です。")
        # (6)
        self.drop(b_s, b_w, b_e)
        self.play(*[ring.labels[n].animate.set_color(th.MUTED) for n in ("しし座", "さそり座")], run_time=0.4)
        self.sub(["(6) Cのとき明け方に南中した", "星座は、3か月後、いつごろ", "南中するか。"], narr="6。Cのとき、明け方に南中した星座は、3か月後、いつごろ南中するでしょうか。", think=6, prompt="考えてみましょう。")
        self.push(T("明け方の南中 ＝ 真夜中の「東」", th.SIZE_BODY, th.HINT), "明け方に南中する星座は、真夜中には、東に見える星座です。")
        c_e = dir_arrow(ring, E["C"], arr["おうし座"], th.HINT, "東")
        self.add_q(c_e)
        self.play(Create(c_e), ring.hl("おうし座", th.HINT), run_time=1.0)
        self.push(T("3か月後 ＝ 90°進んで D", th.SIZE_BODY, th.TEXT), None)
        self.drop(c_e)
        tr, objs = self.sweep(ring, E["C"], 90.0, run_time=3.0, arrow_t=24, star_dir=arr["おうし座"], say="3か月で90°公転して、Dに来ます。")
        self.freeze(objs)
        self.push(T("Dの真夜中の南 ＝ おうし座", th.SIZE_BODY, th.OK, weight="BOLD"), "Dの真夜中の南は、おうし座です。ちょうど、真夜中に南中します。")
        self.finish("答え  午前0時（真夜中）ごろ", "答えは、午前0時、つまり、真夜中ごろです。")
        self.clear_q()

"""章3(3/4)：課題28 の解説（地球を中心にして考える）と問4(1)(2)（p.189）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

A28 = P.ARR_189_28
A4, E4 = P.ARR_189_4, P.EARTH_189_4
ANS4 = P.k28_4()


class ProbsX1K28A(AstroScene):
    def construct(self):
        K, pg = "課題28", "p.189"
        w = earth_wheel(A28)
        th0 = A28["おうし座"]                        # おうし座が真夜中に南中 → 南の向き
        s = P.south_dir(th0, 24.0)
        south = Arrow(w.at(s, 0.18), w.at(s, 0.68), buff=0, color=th.OK, stroke_width=6, max_tip_length_to_length_ratio=0.25)
        south_t = T("南", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(w.at(s, 0.43) + pt(0.3, 0))
        self.ask(K + " 解説", pg, ["黄道12星座の各星座の間の角度と", "位置関係から、星座の見え方を", "考える。", "● 地球を中心にして考える"],
                 fig=w.group, narr=["課題28。黄道12星座の、各星座の間の角度と、位置関係から、黄道12星座の見え方を考えます。",
                                    "太陽と星座の位置関係は、地球を中心にして、考えることができます。"], think=0)
        self.push(T("星座は非常に遠い → 地球を中心にして考えてよい", th.SIZE_NOTE, th.TEXT), "星座は、太陽に比べて非常に遠くにあるので、地球を中心に考えても、位置関係は変わりません。")
        arc = Arc(radius=0.9, start_angle=math.radians(A28["おうし座"]), angle=math.radians(30), stroke_color=th.HINT, stroke_width=5).shift(pt(*w.center))
        a30 = T("30°", th.SIZE_NOTE, th.HINT, weight="BOLD").move_to(w.at(A28["おうし座"] + 15, 0.4))
        self.add_q(arc, a30)
        self.push(T("12星座は等間隔 → となり同士 360°÷12 ＝ 30°", th.SIZE_NOTE, th.TEXT), "12星座は等間隔に並んでいると考えると、となりの星座との間は、360°わる12で、30°です。",
                  anims=[Create(arc), FadeIn(a30)])
        self.push(T("30° ÷ 15°/時間 ＝ 2 時間", th.SIZE_BODY, th.OK, weight="BOLD"), "ある星座が南中してから、次の星座が南中するまで、30°わる15°で、2時間かかります。")
        self.add_q(south, south_t)
        self.say("おうし座が、真夜中に南中するとします。南の向きは、おうし座です。")
        self.play(Create(south), FadeIn(south_t), w.labels["おうし座"].animate.set_color(th.OK), run_time=1.4)
        self.sync(0.2)
        tags = {}
        for h in (18, 20, 22, 24, 26):
            nm = P.south_const(A28, th0, h)
            lbl = T(f"{h % 24}時", th.SIZE_NOTE, th.WARN if h != 24 else th.OK, weight="BOLD")
            a_ = math.radians(A28[nm])
            lbl.move_to(w.at(A28[nm], 0.76))
            tags[h] = (nm, lbl)
        self.add_q(*[v[1] for v in tags.values()])
        self.say("2時間前の22時はおひつじ座、夕方の18時はみずがめ座。2時間後の2時はふたご座です。")
        self.play(*[FadeIn(v[1]) for v in tags.values()], *[w.labels[v[0]].animate.set_color(th.WARN) for h, v in tags.items() if h != 24], run_time=1.5)
        self.sync(0.2)
        self.finish("2時間ごとに 隣の星座へ（東向きに）", "つまり、2時間ごとに、となりの星座が南中します。夕方なら西側、明け方なら東側の星座です。")
        # 問4
        ring = zodiac_ring(A4, E4, sun_label=False)
        self.clear_q()
        self.ask(K + " 問4", pg, ["図は地球・太陽・黄道12星座の位置。", "星座は等間隔に並ぶとする。", "(1) Aのとき午前2時ごろに南中する", "　　星座は？", "(2) Bのとき午後10時ごろに南中する", "　　星座は？"],
                 fig=ring.group, narr=["問4。地球、太陽、黄道付近にある、12の星座の位置を、模式的に表したものです。ただし、これらの星座は、等間隔に並んでいるものとします。",
                                       "1つ目。地球がAの位置にあるとき、午前2時ごろに南中する星座は、どれでしょうか。",
                                       "2つ目。地球がBの位置にあるとき、午後10時ごろに南中する星座は、どれでしょうか。"],
                 think=8, recap=["(1) Aのとき午前2時ごろに", "　　南中する星座は？"])
        self.push(T("① 真夜中の南 ＝ 太陽の反対側", th.SIZE_BODY, th.OK), "まず、真夜中に南中する星座は、太陽の反対側です。")
        s0 = dir_arrow(ring, E4["A"], P.south_dir(E4["A"], 24.0), th.OK, "0時", side=-1)
        self.add_q(s0)
        self.say(f"Aの真夜中の南は、{P.south_const(A4, E4['A'], 24)}です。")
        self.play(Create(s0), ring.hl(P.south_const(A4, E4["A"], 24), th.OK), run_time=1.2)
        self.sync(0.2)
        self.push(T("② 2時から 2時間ごとに 隣へ（反時計回り）", th.SIZE_NOTE, th.TEXT), "午前2時は、真夜中の2時間後です。となりの星座へ、反時計回りに、30°進みます。")
        s2 = dir_arrow(ring, E4["A"], P.south_dir(E4["A"], 26.0), th.WARN, "2時")
        self.add_q(s2)
        self.play(Create(s2), ring.hl(ANS4["1"], th.WARN), run_time=1.2)
        self.sync(0.2)
        self.finish(f"答え  (1) {ANS4['1']}", f"答えは、{ANS4['1']}です。")
        self.drop(s0, s2)
        self.play(*[ring.hl(n, th.MUTED) for n in (P.south_const(A4, E4["A"], 24), ANS4["1"])], run_time=0.3)
        self.sub(["(2) Bのとき午後10時ごろに", "　　南中する星座は？"], narr="次は、二つ目です。地球がBのときの、午後10時です。", think=5, prompt="考えてみましょう。")
        self.push(T("Bの真夜中の南 ＝ 太陽の反対側", th.SIZE_BODY, th.OK), "Bの真夜中の南は、太陽の反対側です。")
        b0 = dir_arrow(ring, E4["B"], P.south_dir(E4["B"], 24.0), th.OK, "0時", side=1)
        self.add_q(b0)
        self.play(Create(b0), ring.hl(P.south_const(A4, E4["B"], 24), th.OK), run_time=1.2)
        self.push(T("22時 ＝ 2時間前 ＝ 時計回りに 30°", th.SIZE_BODY, th.WARN), "午後10時は、真夜中の2時間前。となりの星座へ、時計回りに30°戻ります。")
        b22 = dir_arrow(ring, E4["B"], P.south_dir(E4["B"], 22.0), th.WARN, "22時", side=-1)
        self.add_q(b22)
        self.play(Create(b22), ring.hl(ANS4["2"], th.WARN), run_time=1.2)
        self.sync(0.2)
        self.finish(f"答え  (2) {ANS4['2']}", f"答えは、{ANS4['2']}です。")
        self.clear_q()

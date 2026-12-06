"""章3(4/4)：課題28 問4(3)(4)・問5(1)(2)（p.189）＋章のまとめ。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

A4, E4 = P.ARR_189_4, P.EARTH_189_4
A5, E5 = P.ARR_189_5, P.EARTH_189_5
ANS4, ANS5 = P.k28_4(), P.k28_5()


class ProbsX1K28B(AstroScene):
    def construct(self):
        K, pg = "課題28", "p.189"
        ring = zodiac_ring(A4, E4, sun_label=False)
        th_c = P.earth_angle_for(A4, "おとめ座")        # おとめ座の方向に太陽 → 地球の位置
        self.ask(K + " 問4", pg, ["(3) おとめ座の方向に太陽があるとき、", "　　午前4時ごろに南中する星座は？", "(4) 地球がDのとき、午後10時ごろ", "　　西の地平線に見られる星座は？"],
                 fig=ring.group, narr=["問4の続きです。3つ目。地球から見て、おとめ座の方向に太陽があるとき、午前4時ごろに南中する星座は、どれでしょうか。",
                                       "4つ目。地球がDの位置にあるとき、午後10時ごろに西の地平線に見られる星座は、どれでしょうか。"],
                 think=8, recap=["(3) おとめ座の方向に太陽がある。", "　　午前4時ごろ南中する星座は？"])
        self.push(T("① 太陽の反対側が 真夜中の南", th.SIZE_BODY, th.OK), "まず、太陽は、おとめ座の方向です。真夜中の南は、その反対側です。")
        rs = DashedLine(ring.at(A4["おとめ座"], "star"), ring.at(A4["おとめ座"] + 180.0, "star"), color=th.SUN, stroke_width=5)
        self.add_q(rs)
        mid = P.south_const(A4, th_c, 24)
        self.say(f"おとめ座から太陽を通って反対側は、{mid}です。地球は、その方向と反対側、Cの位置にあります。")
        self.play(Create(rs), ring.hl("おとめ座", th.SUN), ring.hl(mid, th.OK), run_time=1.6)
        self.sync(0.2)
        self.push(T("② 4時 ＝ 真夜中の 4時間後 ＝ 60°", th.SIZE_BODY, th.WARN), "午前4時は、真夜中の4時間後。15°かける4で、反時計回りに60°、となりへ2つ進みます。")
        s4 = dir_arrow(ring, th_c, P.south_dir(th_c, 28.0), th.WARN, "4時")
        s0 = dir_arrow(ring, th_c, P.south_dir(th_c, 24.0), th.OK, "0時", side=-1)
        self.add_q(s0, s4)
        self.play(Create(s0), Create(s4), ring.hl(ANS4["3"], th.WARN), run_time=1.6)
        self.sync(0.2)
        self.finish(f"答え  (3) {ANS4['3']}", f"答えは、{ANS4['3']}です。")
        # (4)
        self.drop(rs, s0, s4)
        self.play(*[ring.hl(n, th.MUTED) for n in ("おとめ座", mid, ANS4["3"])], run_time=0.3)
        self.sub(["(4) 地球がDのとき、午後10時ごろ", "　　西の地平線に見られる星座は？"], narr="次は、4つ目です。地球がDの位置のときです。", think=5, prompt="考えてみましょう。")
        self.push(T("① 22時に南中する向きを求める", th.SIZE_BODY, th.TEXT), "まず、午後10時に、南中する向きを求めます。")
        s22 = dir_arrow(ring, E4["D"], P.south_dir(E4["D"], 22.0), th.OK, "22時", side=-1)
        self.add_q(s22)
        self.play(Create(s22), ring.hl(P.south_const(A4, E4["D"], 22), th.OK), run_time=1.2)
        self.push(T("② 西 ＝ 南から時計回りに 90°", th.SIZE_BODY, th.WARN), "西は、南から、時計回りに90°。")
        w22 = dir_arrow(ring, E4["D"], P.west_dir(P.south_dir(E4["D"], 22.0)), th.WARN, "西")
        self.add_q(w22)
        self.play(Create(w22), ring.hl(ANS4["4"], th.WARN), run_time=1.2)
        self.sync(0.2)
        self.finish(f"答え  (4) {ANS4['4']}", f"答えは、{ANS4['4']}です。")
        # ---- 問5
        self.clear_q()
        ring5 = zodiac_ring(A5, E5, sun_label=False, orbit_arrow=True, arrow_theta=200.0, lab=(2.75, 2.32))
        self.ask(K + " 問5", pg, ["図は太陽のまわりを公転する地球と", "黄道12星座の一部。", "(1) aのとき午後10時ごろ南中する", "　　星座は？", "(2) bのとき午前4時ごろ西の空の", "　　地平線付近に見える星座は？"],
                 fig=ring5.group, narr=["問5。太陽のまわりを公転する地球と、黄道12星座の一部を示した図です。",
                                        "1つ目。地球がaの位置にあるとき、午後10時ごろに南中する星座は、どれでしょうか。",
                                        "2つ目。地球がbの位置にあるとき、午前4時ごろに、西の空の地平線付近に見える星座は、どれでしょうか。"],
                 think=8, recap=["(1) aのとき午後10時ごろに", "　　南中する星座は？"])
        self.push(T("真夜中の南 ＝ 太陽の反対側（a は 左）", th.SIZE_NOTE, th.OK), "aの真夜中の南は、太陽の反対側です。")
        a0 = dir_arrow(ring5, E5["a"], P.south_dir(E5["a"], 24.0), th.OK, "0時", side=1)
        a22 = dir_arrow(ring5, E5["a"], P.south_dir(E5["a"], 22.0), th.WARN, "22時", side=-1)
        self.add_q(a0, a22)
        self.say(f"真夜中の南は、{P.south_const(A5, E5['a'], 24)}。午後10時は2時間前ですから、時計回りに30°戻って、{ANS5['1']}です。")
        self.play(Create(a0), ring5.hl(P.south_const(A5, E5["a"], 24), th.OK), run_time=1.0)
        self.play(Create(a22), ring5.hl(ANS5["1"], th.WARN), run_time=1.2)
        self.sync(0.2)
        self.finish(f"答え  (1) {ANS5['1']}", f"答えは、{ANS5['1']}です。")
        self.drop(a0, a22)
        self.play(*[ring5.hl(n, th.MUTED) for n in (P.south_const(A5, E5["a"], 24), ANS5["1"])], run_time=0.3)
        self.sub(["(2) bのとき午前4時ごろ、西の空の", "　　地平線付近に見える星座は？"], narr="次は、二つ目です。地球がbの位置のときです。", think=5, prompt="考えてみましょう。")
        self.push(T("午前4時に南中する向きを求める", th.SIZE_BODY, th.TEXT), "まず、午前4時に南中する向きを、求めます。")
        b4 = dir_arrow(ring5, E5["b"], P.south_dir(E5["b"], 28.0), th.OK, "4時", side=1)
        self.add_q(b4)
        self.play(Create(b4), ring5.hl(P.south_const(A5, E5["b"], 28), th.OK), run_time=1.2)
        self.push(T("西 ＝ 南から時計回りに 90°", th.SIZE_BODY, th.WARN), "西の空は、南から、時計回りに90°です。")
        bw = dir_arrow(ring5, E5["b"], P.west_dir(P.south_dir(E5["b"], 28.0)), th.WARN, "西", side=-1)
        self.add_q(bw)
        self.play(Create(bw), ring5.hl(ANS5["2"], th.WARN), run_time=1.2)
        self.sync(0.2)
        self.finish(f"答え  (2) {ANS5['2']}", f"答えは、{ANS5['2']}です。")
        self.clear_q()
        self.close_chapter(
            [("2時間たつと 南中は 30°ぶん戻る", "2時間後 → 東どなり（反時計回り）に30°、前 → 時計回り"),
             ("太陽と同じ側が 真夜中の南", "真夜中の南は 太陽の反対側")],
            ["15°/時間、30°/月 で時間と月数に直す", "12星座は等間隔 → 2時間で隣の星座", "真夜中の南 ＝ 太陽の反対側", "西は南から時計回りに 90°"],
            narr_x="よくある間違いです。2時間後は、東どなりの星座、2時間前は、西どなりです。真夜中の南は、太陽の反対側です。",
            narr_m="まとめです。角度を、15°で1時間、30°で1か月に直します。12星座は等間隔なので、2時間で、となりの星座。西は、南から時計回りに90°です。")

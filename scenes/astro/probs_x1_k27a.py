"""章3「角度の計算（課題27・28）」(1/4)：今日のゴール・ルール、課題27の解説（①日周 ②年周）と問1（p.188）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

CEN = (3.6, 0.4)


class ProbsX1K27A(AstroScene):
    def construct(self):
        self.open_chapter("天体　問題解説 3", "角度の計算（課題27・28）", "ゴール：角度から「何時間・何か月」を出す",
                          "日周運動 15°／時間、年周運動 30°／月",
                          narration="次は、入試対策演習、課題27と28です。角度を読みとって、時間や月数に直します。",
                          narr_rule="ルールはこの一行です。日周運動は1時間に15°、年周運動は1か月に30°です。")
        K, pg = "課題27", "p.188"
        # ① 日周運動
        marks = {"18時": 135.0, "21時": 90.0, "0時": 45.0, "3時": 0.0, "6時": -45.0}
        g, cas, labs = cas_wheel(CEN, marks=marks)
        arc = Arc(radius=1.0, start_angle=math.radians(0), angle=math.radians(45), stroke_color=th.HINT, stroke_width=5).shift(pt(*CEN))
        x_lab = T("x", th.SIZE_NOTE, th.HINT, weight="BOLD").move_to(pt(CEN[0] + 1.25, CEN[1] + 0.5))
        fig = VGroup(g, T("北の空：3時間ごとのカシオペヤ座", th.SIZE_NOTE, th.MUTED).move_to(pt(CEN[0], CEN[1] - 2.7 + 0.05)))
        self.ask(K + " 解説①", pg, ["① 日周運動から星座の", "　動いた角度を読みとる。", "● 3時間ごとのカシオペヤ座", "　（図）"],
                 fig=fig, narr=["課題27、解説の1つ目です。日周運動から、星座の動いた角度を読みとります。", "3時間ごとの、カシオペヤ座の位置です。"], think=0)
        self.push(T("北の空の星は 1時間で約 15°", th.SIZE_BODY, th.TEXT), "北の空の星は、1時間で約15°、北極星を中心に、反時計回りに回ります。")
        self.add_q(arc, x_lab)
        self.play(Create(arc), FadeIn(x_lab), run_time=1.0)
        self.push(T("x ＝ 15° × 3 ＝ 45°", th.SIZE_BODY, th.OK, weight="BOLD"), "3時間では、15°かける3で、45°。これが、図のxです。")
        self.push(T("45日（1か月半）の角度と同じ", th.SIZE_NOTE, th.TEXT), "年周運動なら、1か月に30°ですから、約1か月半で回る角度と同じです。")
        self.wait(0.5)
        # ② 年周運動
        sp = SkyPanel(center=(3.6, 0.45), size=(6.6, 4.5), az_span=95.0, alt_max=62.0)
        H = {"11月": -60.0, "1月": 0.0, "3月": 60.0}
        ori = {k: sp.const_at_hour_angle("Ori", h, th.TEXT) for k, h in H.items()}
        tags = VGroup(*[T(k, th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(sp.center_of("Ori", h)[0], 2.4)) for k, h in H.items()])
        fig2 = VGroup(sp.frame, *ori.values(), tags)
        self.drop(fig)
        self.remove(arc, x_lab)
        self.add_q(fig2)
        self.sub(["② 年周運動から星座の", "　動いた角度を読みとる。", "● 2か月ごとのオリオン座", "　（図・南の空）"], narr="2つ目です。年周運動から、星座の動いた角度を読みとります。2か月ごとの、オリオン座です。")
        self.play(FadeIn(fig2), run_time=0.8)
        self.push(T("南の空の星は 1か月で約 30° 西へ", th.SIZE_BODY, th.TEXT), "南の空の星は、1か月で約30°、東から西へ動きます。")
        self.push(T("y ＝ 30° × 2 ＝ 60°", th.SIZE_BODY, th.OK, weight="BOLD"), "2か月ごとですから、30°かける2で、60°。これが、図のyです。")
        self.push(T("60° ÷ 15° ＝ 約4時間ぶん", th.SIZE_BODY, th.OK), "1時間15°で動くのですから、60°は、約4時間で移動する角度と同じです。")
        self.finish("角度の基本  15°／時間  30°／月", "星の動きは、角度に直せば、時間と月に、いつでも、換算できます。")
        # 問1
        self.drop(fig2)
        sp2 = SkyPanel(center=(3.6, 0.45), size=(6.6, 4.5), az_span=95.0, alt_max=62.0)
        # 問1：a=1/15 20時（東・−30°）、中央=2/15 20時（南中）、b=3/15 20時（西・+30°）
        bx = VGroup()
        for h, nm in ((-30.0, "a"), (30.0, "b")):
            cx_, cy_ = sp2.center_of("Ori", h)
            bx.add(DashedVMobject(Rectangle(width=1.2, height=1.8, stroke_color=th.MUTED, stroke_width=2.5).move_to(pt(cx_, cy_)), num_dashes=24),
                   T(nm, th.SIZE_NOTE, th.MUTED, weight="BOLD").move_to(pt(cx_, cy_ + 1.2)))
        o_mid = sp2.const_at_hour_angle("Ori", 0.0)
        fig3 = VGroup(sp2.frame, bx, o_mid)
        self.ask(K + " 問1", pg, ["図は2月15日20時に南中した", "オリオン座。a＝1月15日20時、", "b＝3月15日20時の位置。", "(1) aにあるオリオン座がbまで", "　　移動するのに約何時間か。", "(2) bにあるのは何時ごろ南中か。"],
                 fig=fig3, narr=["問1。図は、2月15日の20時に、南中したオリオン座の位置です。オリオン座は、1月15日の20時にはa、3月15日の20時にはbの位置にありました。",
                                 "1つ目。2月15日、aにあるオリオン座が、bの位置まで移動するのに、約何時間かかるか。",
                                 "2つ目。3月15日、bにあるオリオン座が南中したのは、何時ごろでしょうか。"],
                 think=8, recap=["(1) aからbまで約何時間か。", "(2) 3月15日、bのオリオン座が", "　　南中したのは何時ごろか。"])
        self.push(T("a → b ＝ 2か月 ＝ 30° × 2 ＝ 60°", th.SIZE_BODY, th.TEXT), "aは1月15日、bは3月15日。2か月ですから、30°かける2で、60°です。")
        h1 = ValueTracker(-30.0)
        self.track("ori_k27", h1, "inc")
        mv = always_redraw(lambda: sp2.const_at_hour_angle("Ori", h1.get_value(), th.OK))
        self.add(mv)
        self.add_q(mv)
        self.say("オリオン座が、aから、bまで、60°動きます。")
        self.play(h1.animate.set_value(30.0), run_time=2.5)
        self.sync(0.2)
        mv.clear_updaters()
        self.push(T("60° ÷ 15°/時間 ＝ 4 時間", th.SIZE_BODY, th.OK, weight="BOLD"), "60°を、1時間15°でわって、4時間です。")
        self.finish(f"答え  (1) {P.k27_1()['1']:.0f}時間", "答えは、約4時間です。")
        self.sub(["(2) 3月15日、bにあるオリオン座が", "　　南中したのは何時ごろか。"])
        self.push(T("3月15日 20時に b（南中より 30° 西）", th.SIZE_NOTE, th.TEXT), "3月15日の20時に、bの位置は、南中の位置から、30°西です。")
        self.push(T("30° ÷ 15° ＝ 2 時間前に南中", th.SIZE_BODY, th.OK), "30°は、2時間ぶん。つまり、20時の2時間前に、南中していました。")
        self.finish(f"答え  (2) {P.k27_1()['2']:.0f}時ごろ", "答えは、18時ごろ、午後6時ごろです。")
        self.clear_q()

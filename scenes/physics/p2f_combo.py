"""第2章 仕事の原理（10〜11/11）組み合わせ滑車：課題19（p.147）"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_pulley import Rig, force_arrows, count_marks
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph

LBL = 40          # 図の中のラベル(px)

SC = 0.03
DRAW_S = 0.45


class P2ComboSame(PhysScene):
    def construct(self):
        k = ph.combo_same_rope(24, "0.5", 3)
        W, F, dist, n = 24.0, float(k["F"]), float(k["dist"]), k["strands"]
        title = Title("動滑車を組み合わせる①　ひもが1本")
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        rig = Rig("same", 3, origin=(0.6, 2.9), scale=0.85, load_label="W")
        self.track("lift", rig.s, "inc")
        arrows = force_arrows(rig, W, F, SC, labels=False)
        key = scale_key(SC, ref_N=10).move_to([3.0, -2.35, 0])
        self.new_col()
        self.n("動滑車を、いくつも組み合わせる問題です。まずは、動滑車が3個で、ひもが1本の場合です。",
               FadeIn(rig.dyn), FadeIn(rig.load), run_time=1.2)
        hl, labs = count_marks(rig)
        self.n_with("物体を支えているひもを、数えましょう。1本、2本、3本、4本、5本、6本です。",
                    [[], [Create(hl[0]), FadeIn(labs[0])], [Create(hl[1]), FadeIn(labs[1])], [Create(hl[2]), FadeIn(labs[2])],
                     [Create(hl[3]), FadeIn(labs[3])], [Create(hl[4]), FadeIn(labs[4])], [Create(hl[5]), FadeIn(labs[5])]])
        self.line(T(f"支えるひも ＝ 動滑車 3 個 × 2 ＝ {n} 本", th.SIZE_BODY, th.HINT), f"動滑車1個につき、ひもは2本。3個で、{n}本が、物体を支えています。")
        self.play(FadeOut(VGroup(*hl, *labs)), run_time=0.4)
        self.line(T(f"例：W ＝ 24 N のとき", th.SIZE_BODY, th.MUTED), "例として、物体の重さを、24ニュートンとします。")
        self.n("引く力を、矢印で比べます。", *[FadeIn(a) for a in arrows], FadeIn(key), run_time=1.0)
        self.line(T(f"力 ＝ 24 ÷ {n} ＝ {num(F)} N", th.SIZE_BODY, th.OK), f"力は、24わる{n}で、{num(F)}ニュートン。重さの、6分の1です。")
        self.n("物体を、0.5メートル持ち上げてみます。", rig.s.animate.set_value(DRAW_S), run_time=5.0, rate_func=smooth)
        self.line(T(f"引く距離 ＝ 0.5 × {n} ＝ {num(dist)} m", th.SIZE_BODY, th.OK), f"ひもを引く距離は、0.5かける{n}で、{num(dist)}メートルです。6倍ですね。")
        self.line(XT(rf"{nu(24,'N')} \times {nu(0.5,'m')} = {nu(F,'N')} \times {nu(dist,'m')} = {nu(12,'J')}", th.SIZE_BODY, th.HINT), "仕事は、どちらも12ジュールで、変わりません。")
        self.clear_col()
        self.play(FadeOut(VGroup(rig.dyn, rig.load, key, *arrows)), run_time=0.4)
        rule = self.rule_box(["ひも1本・動滑車 n 個", "支えるひも ＝ 2n 本", "力 ＝ 重さ ÷ 2n", "距離 ＝ 高さ × 2n"], color=th.HINT)
        rule.move_to([3.1, 0.2, 0])
        self.n("ひもが1本で、動滑車がn個のときは、支えるひもが、2n本です。力は、重さを2nで割り、引く距離は、高さの、2n倍です。",
               FadeIn(rule, shift=UP * 0.2), run_time=1.0)
        self.sync(0.4)


class P2ComboSep(PhysScene):
    def construct(self):
        k = ph.combo_separate(24, "0.5", 3)
        W, F, dist = 24.0, float(k["F"]), float(k["dist"])
        title = Title("動滑車を組み合わせる②　ひもが別々")
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        rig = Rig("separate", 3, origin=(0.8, 2.9), scale=0.85, load_label="W")
        self.track("lift", rig.s, "inc")
        arrows = force_arrows(rig, W, F, SC, labels=False)
        key = scale_key(SC, ref_N=10).move_to([3.0, -2.35, 0])
        self.new_col()
        self.n("つぎは、動滑車が3個で、ひもが、別々の場合です。それぞれの動滑車を、別のひもで支えます。",
               FadeIn(rig.dyn), FadeIn(rig.load), run_time=1.2)
        self.line(T("動滑車 1 個ごとに、力が 1/2 倍", th.SIZE_BODY, th.HINT), "動滑車を1個通るたびに、力は、2分の1倍になります。")
        self.line(T("1/2 × 1/2 × 1/2 ＝ 1/8", th.SIZE_BODY), "3個なので、2分の1を3回かけて、8分の1です。")
        self.line(T(f"例：W ＝ 24 N → 力 ＝ 24 ÷ 8 ＝ {num(F)} N", th.SIZE_BODY, th.OK), f"重さ24ニュートンなら、24わる8で、{num(F)}ニュートンです。")
        self.n("矢印で確かめます。", *[FadeIn(a) for a in arrows], FadeIn(key), run_time=1.0)
        self.n("物体を、0.5メートル持ち上げてみます。", rig.s.animate.set_value(DRAW_S), run_time=5.0, rate_func=smooth)
        self.line(T(f"引く距離 ＝ 0.5 × 8 ＝ {num(dist)} m", th.SIZE_BODY, th.OK), f"力が8分の1なので、距離は8倍、{num(dist)}メートルです。")
        self.line(XT(rf"{nu(24,'N')} \times {nu(0.5,'m')} = {nu(F,'N')} \times {nu(dist,'m')} = {nu(12,'J')}", th.SIZE_BODY, th.HINT), "仕事は、やはり12ジュールで、同じです。")
        self.clear_col()
        self.play(FadeOut(VGroup(rig.dyn, rig.load, key, *arrows)), run_time=0.4)
        rule = self.rule_box(["ひも別々・動滑車 n 個", "力 ＝ 重さ ÷ 2 の n 乗", "距離 ＝ 高さ × 2 の n 乗"], color=th.HINT)
        rule.move_to([3.1, 0.2, 0])
        self.n("ひもが別々で、動滑車がn個のときは、力は、重さを、2のn乗で割ります。距離は、高さの、2のn乗倍です。",
               FadeIn(rule, shift=UP * 0.2), run_time=1.0)
        self.sync(0.4)


class P2Q19(PhysScene):
    def construct(self):
        d = ph.k19_3()
        f1, f2 = d["fig1"], d["fig2"]
        h = float(d["h"])
        self.say("課題19の、問3です。")
        self.sync(0.2)
        r1 = Rig("same", 3, origin=(0.8, 2.9), scale=0.85, load_label="物体")
        r2 = Rig("separate", 3, origin=(0.8, 2.9), scale=0.85, load_label="物体")
        t1 = T("図1：ひもが1本", LBL, th.HINT).move_to([3.0, 3.0, 0])
        t2 = T("図2：ひもが3本（A〜C）", LBL, th.HINT).move_to([3.0, 3.0, 0])
        self.ask("課題19 問3 (1)", "p.147", ["図1の滑車で、物体を0.5m持ち上げる。", "引く力は物体の重さの何分の1か。", "ひもを何m引くか。"],
                 narr="問3です。図1の、動滑車を3個使った滑車で、物体を、0.5メートル持ち上げます。引く力は、物体の重さの、何分の1でしょう。また、ひもを、何メートル引くでしょう。",
                 fig=VGroup(r1.dyn, r1.load, t1), place=False)
        self.think(8, prompt="支えるひもの本数を数えましょう。")
        self.line(T("動滑車 3 個 → 支えるひも 6 本", th.SIZE_BODY), f"動滑車が3個で、支えるひもは、{f1['strands']}本です。")
        self.line(T("力 ＝ 重さの 1/6", th.SIZE_BODY, th.OK), "力は、重さの、6分の1です。")
        self.line(T(f"距離 ＝ 0.5 × 6 ＝ {num(f1['dist'])} m", th.SIZE_BODY, th.OK), f"距離は、0.5かける6で、{num(f1['dist'])}メートルです。")
        self.ans(f"答え　1/6　{num(f1['dist'])} m", f"答えは、6分の1、{num(f1['dist'])}メートルです。")
        self.ask("課題19 問3 (2)", "p.147", ["図2の滑車で、物体を0.5m持ち上げる。", "引く力は物体の重さの何分の1か。", "ひもを何m引くか。"],
                 narr="つぎに、図2です。ひもが3本の、滑車で、同じく、0.5メートル持ち上げます。引く力は、重さの何分の1か、ひもを何メートル引くかを答えましょう。",
                 fig=VGroup(r2.dyn, r2.load, t2), place=False)
        self.think(8, prompt="動滑車1個ごとに、力は何倍になるでしょう。")
        self.line(T("1/2 × 1/2 × 1/2 ＝ 1/8", th.SIZE_BODY), "動滑車を通るたびに、2分の1なので、3個で、8分の1です。")
        self.line(T(f"距離 ＝ 0.5 × 8 ＝ {num(f2['dist'])} m", th.SIZE_BODY, th.OK), f"距離は、0.5かける8で、{num(f2['dist'])}メートルです。")
        self.ans(f"答え　1/8　{num(f2['dist'])} m", f"答えは、8分の1、{num(f2['dist'])}メートルです。")
        self.sync(0.4)

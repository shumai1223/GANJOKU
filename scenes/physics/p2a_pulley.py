"""第2章 仕事の原理（1/9）定滑車・動滑車、仕事の原理のルール"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_pulley import Rig, force_arrows, count_marks
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph

SC = 0.03
DRAW_S = 0.45          # 物体が上がったときの図の上昇量（局所単位。2 m を表す）


class P2Fixed(PhysScene):
    def construct(self):
        d = ph.r143_2()
        W, h = float(d["Wt"]), float(d["h"])
        self.chapter_card("物理 第2章", "仕事の原理", "今日のゴール：道具を使っても仕事は変わらない",
                          narration="第2章は、仕事の原理です。")
        title = Title("定滑車")
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        rig = Rig("fixed", origin=(3.4, 2.8), scale=1.05, load_label=f"{num(d['m'])} kg")
        self.track("lift", rig.s, "inc")
        arrows = force_arrows(rig, W, W, SC)
        key = scale_key(SC, ref_N=10).move_to([-3.4, -2.2, 0])
        self.col = None
        self.new_col()
        self.n("滑車などの道具を使うと、力と距離がどう変わるのか、確かめていきましょう。まず、定滑車です。天井に固定された滑車で、3キログラムの物体を持ち上げます。",
               FadeIn(rig.dyn), FadeIn(rig.load), *[FadeIn(a) for a in arrows], FadeIn(key), run_time=1.2)
        t1 = T("重力 ＝ 10 × 3 ＝ 30 N", th.SIZE_BODY)
        self.line(t1, "100グラムで1ニュートンなので、3キログラムの重力は、10かける3で、30ニュートンです。")
        self.n(f"このひもを引いて、物体を{num(h)}メートル持ち上げてみましょう。", rig.s.animate.set_value(DRAW_S), run_time=5.0, rate_func=smooth)
        self.line(T(f"物体 ↑ {num(h)} m　ひも ↓ {num(h)} m", th.SIZE_BODY, th.HINT), f"物体が{num(h)}メートル上がるとき、ひもも、{num(h)}メートル引くことになります。")
        self.line(T(f"必要な力 ＝ {num(d['B']['F'])} N（重力と同じ）", th.SIZE_BODY), f"力は、重力と同じ、{num(d['B']['F'])}ニュートンです。力の大きさは、変わりません。")
        self.n("定滑車は、力の向きを、変えるための道具です。上に持ち上げたいときに、下向きに引けるので、使いやすいんですね。")
        self.line(Tex(rf"W = {nu(d['B']['F'],'N')} \times {nu(d['B']['dist'],'m')} = {nu(d['B_work'],'J')}", th.SIZE_BODY, th.OK),
                  f"手がした仕事は、{num(d['B']['F'])}かける{num(d['B']['dist'])}で、{num(d['B_work'])}ジュールです。直接持ち上げたときの{num(d['A_work'])}ジュールと、同じですね。")
        self.sync(0.5)


class P2Movable(PhysScene):
    def construct(self):
        d = ph.r143_2()
        W, h = float(d["Wt"]), float(d["h"])
        C = d["C"]
        title = Title("動滑車")
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        rig = Rig("movable", origin=(3.4, 2.8), scale=1.05, load_label=f"{num(d['m'])} kg")
        self.track("lift", rig.s, "inc")
        arrows = force_arrows(rig, W, float(C["F"]), SC)
        key = scale_key(SC, ref_N=10).move_to([-3.4, -2.2, 0])
        self.new_col()
        self.n("次は、動滑車です。物体といっしょに動く滑車を使います。",
               FadeIn(rig.dyn), FadeIn(rig.load), *[FadeIn(a) for a in arrows], FadeIn(key), run_time=1.2)
        hl, labs = count_marks(rig)
        self.n_with("物体を支えているひもは、何本あるでしょう。数えてみます。1本、2本、2本です。",
                    [[], [Create(hl[0]), FadeIn(labs[0])], [Create(hl[1]), FadeIn(labs[1])]])
        self.line(T(f"支えるひもは {C['n']} 本", th.SIZE_BODY, th.HINT), f"物体を支えるひもは、{C['n']}本です。")
        self.line(T(f"力 ＝ {num(W)} ÷ {C['n']} ＝ {num(C['F'])} N", th.SIZE_BODY), f"{num(W)}ニュートンの重さを、{C['n']}本で支えるので、手の力は、{num(C['F'])}ニュートンで済みます。矢印も、半分の長さですね。")
        self.play(*[FadeOut(x) for x in hl + labs], run_time=0.4)
        self.n(f"では、物体を{num(h)}メートル持ち上げてみましょう。ひもの動きに注目です。",
               rig.s.animate.set_value(DRAW_S), run_time=5.0, rate_func=smooth)
        self.line(T(f"物体 ↑ {num(h)} m　ひも ↓ {num(C['dist'])} m", th.SIZE_BODY, th.HINT), f"物体が{num(h)}メートル上がる間に、手は、{num(C['dist'])}メートル引いています。2倍です。")
        self.clear_col()
        self.line(T("力 ＝ 1/2 倍", th.SIZE_BODY), "動滑車を使うと、力は、2分の1倍になります。")
        self.line(T("距離 ＝ 2 倍", th.SIZE_BODY), "そのかわり、ひもを引く距離は、2倍になります。")
        self.line(Tex(rf"W = {nu(C['F'],'N')} \times {nu(C['dist'],'m')} = {nu(d['C_work'],'J')}", th.SIZE_BODY, th.OK),
                  f"手がした仕事は、{num(C['F'])}かける{num(C['dist'])}で、{num(d['C_work'])}ジュールです。")
        self.play(FadeOut(VGroup(rig.dyn, rig.load, key, *arrows)), run_time=0.5)
        rule = self.rule_box(["仕事の原理", "道具を使っても、", "仕事の大きさは変わらない"], color=th.HINT)
        rule.move_to([3.1, 0.2, 0])
        self.n("直接持ち上げても、定滑車でも、動滑車でも、仕事は、60ジュールで、同じです。これを、仕事の原理といいます。道具を使っても、仕事の大きさは、変わらないんですね。",
               FadeIn(rule, shift=UP * 0.2), run_time=1.0)
        self.line(T("力が 1/n 倍 → 距離は n 倍", th.SIZE_BODY, th.WARN), "力が、何分の1かになるとき、距離は、何倍かになる。これが、仕事の原理の使い方です。")
        self.sync(0.6)

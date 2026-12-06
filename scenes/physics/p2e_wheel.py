"""第2章 仕事の原理（9/11）輪軸：ルール・課題18（p.146）"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_mech import WheelAxle
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph

LBL = 40          # 図の中のラベル(px)


class P2Wheel(PhysScene):
    def construct(self):
        d = ph.k18_2()
        a, b, W, h, F, dist = float(d["a"]), float(d["b"]), float(d["W"]), float(d["h"]), float(d["F"]), float(d["d"])
        title = Title("輪軸")
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        wa = WheelAxle(a, b, u=0.06, center=(3.6, 1.0))
        self.track("phi", wa.phi, "inc")
        SC = 0.02
        c = wa.c
        aw = force_arrow([c[0] - wa.a, c[1] - wa.L0 - 0.55, 0], DOWN, W, SC, th.WEIGHT)
        af = force_arrow([c[0] + wa.b, c[1] - wa.L0, 0], DOWN, F, SC, th.FORCE)
        lw = T(f"重力 {num(W)} N", LBL, th.WEIGHT).move_to([c[0] - wa.a - 0.2 - 0.6, c[1] - wa.L0 - 1.0, 0])
        lf = T(f"引く力 {num(F)} N", LBL, th.FORCE).move_to([c[0] + wa.b + 0.15 + 0.75, c[1] - wa.L0 - 0.3, 0])
        ra = Line(c, c + np.array([-wa.a, 0, 0]), stroke_width=5, color=th.HINT)
        rb = Line(c + np.array([0, -0.0, 0]), c + np.array([wa.b, 0, 0]), stroke_width=5, color=th.HINT)
        la = T(f"{num(a)} cm", LBL, th.HINT).move_to(c + np.array([-wa.a / 2, 0.22, 0]))
        lb = T(f"{num(b)} cm", LBL, th.HINT).move_to(c + np.array([wa.a + (wa.b - wa.a) / 2, 0.22, 0]))
        key = scale_key(SC, ref_N=20).move_to([3.0, -2.35, 0])
        self.new_col()
        self.n("つぎは、輪軸です。大きい円盤と、小さい円盤が、同じ軸で、いっしょに回る道具です。ドアノブや、ハンドルが、そうですね。",
               FadeIn(wa.group()), run_time=1.2)
        self.n("小さい円盤のひもに、重さ30ニュートンの物体をつるし、大きい円盤のひもを引いて、持ち上げます。",
               FadeIn(VGroup(aw, lw, af, lf, key)), run_time=1.0)
        self.line(T(f"小さい円盤の半径　{num(a)} cm", th.SIZE_BODY, th.HINT), f"小さい円盤の半径は{num(a)}センチ、")
        self.line(T(f"大きい円盤の半径　{num(b)} cm", th.SIZE_BODY, th.HINT), f"大きい円盤の半径は{num(b)}センチです。")
        self.n("輪軸は、回転するてこです。半径が、支点からの距離にあたります。大きい円盤のほうが、遠いので、小さい力で、すみます。",
               FadeIn(VGroup(ra, rb, la, lb)), run_time=1.0)
        self.line(T("力 ＝ 重さ × 小さい半径 ÷ 大きい半径", th.SIZE_BODY, th.HINT), "力は、重さかける、小さい半径わる、大きい半径です。")
        self.line(T(f"力 ＝ {num(W)} × {num(a)} ÷ {num(b)} ＝ {num(F)} N", th.SIZE_BODY, th.OK), f"{num(W)}かける{num(a)}わる{num(b)}で、{num(F)}ニュートン。半分で済みます。")
        self.play(FadeOut(VGroup(aw, lw, af, lf, key, ra, rb, la, lb)), run_time=0.4)
        self.n("では、円盤を回して、ひもの動きを見てみましょう。", wa.phi.animate.set_value(0.5), run_time=5.0, rate_func=smooth)
        self.line(T("上がり : 引き = 20 : 40 = 1 : 2", th.SIZE_BODY, th.HINT), "物体が上がる長さと、手が引く長さの比は、半径と同じ、1対2です。")
        self.line(T("力 1/2 倍 → 距離 2 倍", th.SIZE_BODY, th.WARN), "力が2分の1になるので、引く距離は、2倍になります。")
        self.clear_col()
        self.play(FadeOut(wa.group()), run_time=0.4)
        rule = self.rule_box(["輪軸のルール", "力 ＝ 重さ × 小さい半径 ÷ 大きい半径", "距離 ＝ 持ち上げる高さ", "　　　× 大きい半径 ÷ 小さい半径"], color=th.HINT)
        rule.move_to([3.1, 0.2, 0])
        self.n("輪軸のルールです。力は、小さい半径を、大きい半径で割った分だけ、小さくなります。そのかわり、引く距離は、その逆の比で、長くなります。",
               FadeIn(rule, shift=UP * 0.2), run_time=1.0)
        self.sync(0.4)


class P2Q18(PhysScene):
    def construct(self):
        d = ph.k18_2()
        a, b, W, h, F, dist = float(d["a"]), float(d["b"]), float(d["W"]), float(d["h"]), float(d["F"]), float(d["d"])
        wa = WheelAxle(a, b, u=0.06, center=(3.6, 1.0))
        self.track("phi", wa.phi, "inc")
        self.say("課題18は、輪軸の問題です。")
        self.sync(0.2)
        self.ask("課題18 問2 (1)", "p.146", ["輪軸の小さい円盤の半径は20cm、大きい円盤の", "半径は40cmである。小さい円盤にかけたひもで、", "30Nの物体を2m持ち上げる。", "大きい円盤のひもを引く力は何Nか。"],
                 narr="課題18です。輪軸の、小さい円盤の半径は20センチ、大きい円盤の半径は40センチです。小さい円盤にかけたひもで、30ニュートンの物体を、2メートル持ち上げます。大きい円盤のひもを引く力は、何ニュートンでしょう。",
                 fig=wa.group(), place=False)
        self.think(8, prompt="半径の比を使いましょう。")
        self.line(T(f"半径の比 ＝ {num(a)} : {num(b)} ＝ 1 : 2", th.SIZE_BODY), f"半径の比は、{num(a)}対{num(b)}で、1対2です。")
        self.line(T(f"力 ＝ {num(W)} × {num(a)} ÷ {num(b)}", th.SIZE_BODY), f"力は、{num(W)}かける{num(a)}わる{num(b)}です。")
        self.line(T(f"＝ {num(F)} N", th.SIZE_BODY, th.OK), f"{num(F)}ニュートンです。")
        self.ans(f"答え　{num(F)} N", f"答えは、{num(F)}ニュートンです。")
        self.ask("課題18 問2 (2)", "p.146", ["(1)のとき、物体を2m持ち上げるには、", "大きい円盤のひもを何m引く必要があるか。"],
                 narr="2番です。1番のとき、物体を2メートル持ち上げるには、大きい円盤のひもを、何メートル引く必要があるでしょう。",
                 fig=wa.group(), place=False)
        self.think(7, prompt="力が半分なら、距離は？")
        self.n("回してみます。", wa.phi.animate.set_value(0.5), run_time=4.0, rate_func=smooth)
        self.line(T("力 1/2 倍 → 距離 2 倍", th.SIZE_BODY, th.HINT), "力が2分の1倍なので、距離は、2倍です。")
        self.line(T(f"{num(h)} × {num(b)} ÷ {num(a)} ＝ {num(dist)} m", th.SIZE_BODY, th.OK), f"{num(h)}かける{num(b)}わる{num(a)}で、{num(dist)}メートルです。")
        self.ans(f"答え　{num(dist)} m", f"答えは、{num(dist)}メートルです。")
        self.line(XT(rf"{nu(W,'N')} \times {nu(h,'m')} = {nu(d['work_load'],'J')}", th.SIZE_BODY, th.HINT), f"仕事を確かめましょう。{num(W)}かける{num(h)}で、{num(d['work_load'])}ジュール。")
        self.line(XT(rf"{nu(F,'N')} \times {nu(dist,'m')} = {nu(d['work_load'],'J')}", th.SIZE_BODY, th.HINT), f"{num(F)}かける{num(dist)}も、{num(d['work_load'])}ジュール。仕事の原理が成り立っています。")
        self.sync(0.4)

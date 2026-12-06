"""章2「太陽の年周運動と黄道」(1/4)：今日のゴール・ルール・基本演習② 太陽の1年の動きと地球の公転 (1)〜(5)（p.184）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

CEN = (3.6, 0.15)


class ProbsX1P184B(AstroScene):
    def construct(self):
        self.open_chapter("天体　問題解説 2", "太陽の年周運動と黄道", "ゴール：太陽がどの星座の向きにあるか読む",
                          "太陽の向き ＝ 地球から太陽を結んだ線の先の星座",
                          narration="次は、太陽の年周運動と、黄道の問題です。",
                          narr_rule="ルールはこの一行です。太陽の向きは、地球から太陽を結んだ線の、先にある星座です。")
        K, pg = "基本演習②", "p.184"
        ring0 = zodiac_ring(P.ARR_186, {"地": 150.0}, center=CEN)
        # (1)
        self.ask(K + "(1)", pg, ["(1) 地球から見た太陽は、", "星座の星の間を、どの方向から", "どの方向へ移動していくか。"],
                 fig=ring0.group, narr="一問目。地球から見た太陽は、星座の星の間を、どの方向からどの方向へ、移動していくように見えるでしょうか。",
                 think=5, recap=["(1) 太陽は星座の間を", "　どの方向へ動くか。"])
        th_e = ValueTracker(150.0)
        self.track("earth_theta_b", th_e, "inc")
        ring0.earth["地"].set_opacity(0)
        ed = always_redraw(lambda: Circle(radius=0.14, stroke_color=th.BG, stroke_width=2, fill_color=th.EARTH, fill_opacity=1).move_to(ring0.at(th_e.get_value())))
        sray = always_redraw(lambda: DashedLine(ring0.at(th_e.get_value()), ring0.at(th_e.get_value() + 180.0, "star"), color=th.SUN, stroke_width=4))
        sdot = always_redraw(lambda: Dot(ring0.at(th_e.get_value() + 180.0, "star"), radius=0.13, color=th.SUN))
        self.add(ed, sray, sdot)
        self.add_q(ed, sray, sdot)
        self.push(T("太陽の向き ＝ 地球と反対側の星座", th.SIZE_BODY, th.TEXT), "太陽の向きは、地球から太陽を通って、先にある星座です。")
        self.say("地球が公転すると、太陽の向きも、星座の間を、反時計回りに進みます。")
        self.play(th_e.animate.set_value(240.0), run_time=3.5)
        self.sync(0.2)
        self.push(T("反時計回り ＝ 西から東", th.SIZE_BODY, th.OK, weight="BOLD"), "反時計回りは、西から東の向きです。")
        self.finish("答え  西から東", "答えは、西から東です。")
        for m in (ed, sray, sdot):
            m.clear_updaters()
        # (2)(3)
        self.drop(ed, sray, sdot)
        self.sub(["(2) 天球上の太陽の見かけの", "　　通り道を何というか。"], narr="二問目。天球上の、太陽の見かけの通り道を、何というでしょうか。", think=3.5, prompt="考えてみましょう。")
        circle = Circle(radius=2.0, stroke_color=th.SUN, stroke_width=6).move_to(pt(*CEN))
        self.add_q(circle)
        self.say("太陽が、一年かけて通る、星座の円。これが黄道です。")
        self.play(Create(circle), run_time=2.0)
        self.sync(0.2)
        self.finish("答え  黄道", "答えは、黄道です。")
        self.sub(["(3) 黄道付近にある12の星座を", "　　何というか。"], narr="三問目。黄道付近にある、十二の星座を、何というでしょうか。", think=3.5, prompt="考えてみましょう。")
        self.play(*[ring0.labels[n].animate.set_color(th.SUN) for n in ring0.labels], run_time=0.8)
        self.finish("答え  黄道12星座", "答えは、黄道十二星座です。")
        self.drop(circle)
        self.sub(["(4) 太陽の年周運動は、地球の", "　　何という運動による", "　　見かけの動きか。"], narr="四問目。太陽の年周運動は、地球の何という運動による、見かけの動きでしょうか。", think=3.5, prompt="考えてみましょう。")
        self.push(T("地球が 1年で 1周 ＝ 公転", th.SIZE_BODY, th.TEXT), "地球が、一年で太陽のまわりを一周する運動です。")
        self.finish("答え  公転", "答えは、公転です。")
        # (5)
        self.clear_q()
        ring = zodiac_ring(P.ARR_184, {"A": 90.0, "B": 180.0, "C": 270.0, "D": 0.0}, center=CEN,
                           orbit=(1.05, 1.05), star=(2.0, 2.0), lab=(2.55, 2.12), sun_label_at=(0.55, 0.45),
                           outer={"A": "（春）", "B": "（夏）", "C": "（秋）", "D": "（冬）"})
        self.ask(K + "(5)", pg, ["(5) 図は地球の公転と、", "黄道上の4つの星座。", "地球がA、Dの位置にあるとき、", "太陽はどの星座の方向にあるか。"],
                 fig=ring.group, narr="五問目。図は、地球の公転と、黄道上の四つの星座です。地球がAと、Dの位置にあるとき、太陽は、それぞれどの星座の方向にあるでしょうか。",
                 think=6, recap=["(5) 地球がA、Dのとき、", "　太陽はどの星座の方向か。"])
        self.push(T("地球 → 太陽 → その先の星座", th.SIZE_BODY, th.OK), "地球から太陽へ線を引いて、その先の星座を読みます。")
        for k, th_e_, nm, col in (("A", 90.0, "みずがめ座", th.HINT), ("D", 0.0, "さそり座", th.WARN)):
            r_ = DashedLine(ring.at(th_e_), ring.at(th_e_ + 180.0, "star"), color=col, stroke_width=4)
            self.add_q(r_)
            self.say(f"{k}の地球から、太陽を通って、{nm}の方向です。")
            self.play(Create(r_), ring.hl(nm, col), run_time=1.4)
            self.sync(0.2)
        self.finish("答え  A みずがめ座 ／ D さそり座", "答えは、Aがみずがめ座、Dがさそり座です。")
        self.clear_q()

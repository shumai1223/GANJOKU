"""章2(2/4)：練習問題4 太陽の年周運動（p.186）。11/20・12/20・1/20 の午後6時の西の空。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

DOY = {"11月20日": 324, "12月20日": 354, "1月20日": 20 + 365}
COL = {"11月20日": th.TEXT, "12月20日": th.HINT, "1月20日": th.WARN}


class ProbsX1P186A(AstroScene):
    def construct(self):
        sp = SkyPanel(center=(3.6, 0.45), size=(6.6, 4.5), facing="W", az_span=62.0, alt_max=60.0, az_center=232.0)
        H = {d: hour_angle_at("Cap", doy, 18.0) for d, doy in DOY.items()}
        cap = {d: sp.const_at_hour_angle("Cap", H[d], COL[d]) for d in DOY}
        tags = VGroup()
        for d in DOY:
            cx_, cy_ = sp.center_of("Cap", H[d])
            tags.add(T(d, th.SIZE_NOTE, COL[d]).move_to(pt(cx_, 2.4)))
        fig = VGroup(sp.frame, *cap.values(), tags)
        K, pg = "練習問題4", "p.186"
        self.ask(K, pg, ["1か月ごとの午後6時の西の空（図）。", "(1) 11月20日に、やぎ座が", "　12月20日と同じ位置に見える", "　時刻は？", "　ア 5時　イ 7時　ウ 8時　エ 9時"],
                 fig=fig, narr=["練習問題4。11月20日から1か月ごとに、日没後の午後6時に、西の空の星座を記録しました。",
                                "1。11月20日に、やぎ座が、12月20日の記録と同じ位置に見える時刻は、次のア〜エのどれでしょうか。"],
                 think=7, recap=["(1) 11月20日に、やぎ座が", "　12月20日と同じ位置に見える", "　時刻は？"])
        self.push(T("星は 1か月で 30° 西へ", th.SIZE_BODY, th.TEXT), "星は、同じ時刻なら、1か月で30°、西へ動きます。")
        self.say("図の、11月20日の やぎ座は、12月20日より、30°東にあります。")
        self.play(*[Indicate(cap["11月20日"], color=th.WARN, scale_factor=1.05)], run_time=1.2)
        self.sync(0.2)
        self.push(T("追いつくには 西へ 30° 動かす", th.SIZE_BODY, th.TEXT), "同じ位置にするには、30°、西へ動かせばよいのです。")
        self.push(T("30° ÷ 15°/時間 ＝ 2時間", th.SIZE_BODY, th.OK, weight="BOLD"), "星は1時間に15°動きますから、30°は2時間です。")
        h = ValueTracker(H["11月20日"])
        self.track("cap_H", h, "inc")
        mv = always_redraw(lambda: sp.const_at_hour_angle("Cap", h.get_value(), th.OK))
        self.add(mv)
        self.add_q(mv)
        self.say("午後6時の2時間後、午後8時に、12月20日と同じ位置になります。")
        self.play(h.animate.set_value(H["11月20日"] + 30.0), run_time=2.5)
        self.sync(0.2)
        mv.clear_updaters()
        self.finish("答え  (1) ウ（午後8時ごろ）", "答えは、ウ、午後8時ごろです。")
        # (2) 太陽の動き
        ring = zodiac_ring(P.ARR_186, {"地": 150.0}, sun_label=False, orbit_arrow=False)
        ring.earth["地"].tag.set_opacity(0)
        self.drop(mv)
        self.play(FadeOut(fig), run_time=0.4)
        self._q_objs.remove(fig)
        self.play(FadeIn(ring.group), run_time=0.5)
        self.add_q(ring.group)
        self.sub(["(2) 太陽は地平線付近にある。", "星座を基準にした太陽の位置は、", "太陽は（①）から（②）の", "方角へ動いていくように見える。", "太陽が星座の間を移動する", "道すじを（③）という。"],
                 narr=["次は、二問目です。図を記録したとき、太陽は地平線付近にあります。", "星座を基準にした太陽の位置を考えると、太陽は、どの方角から、どの方角へ動いていくように見えるでしょうか。", "また、太陽が星座の間を移動する道すじを、何というでしょうか。"],
                 think=6, prompt="考えてみましょう。", recap=["(2) 太陽は星座の間を", "　（①）から（②）へ動く。", "　その道すじは（③）。"])
        th_e = ValueTracker(150.0)
        self.track("earth_theta_186", th_e, "inc")
        ring.earth["地"].dot.set_opacity(0)
        ed = always_redraw(lambda: Circle(radius=0.15, stroke_color=th.BG, stroke_width=2, fill_color=th.EARTH, fill_opacity=1).move_to(ring.at(th_e.get_value())))
        sray = always_redraw(lambda: DashedLine(ring.at(th_e.get_value()), ring.at(th_e.get_value() + 180.0, "star"), color=th.SUN, stroke_width=4))
        sdot = always_redraw(lambda: Dot(ring.at(th_e.get_value() + 180.0, "star"), radius=0.14, color=th.SUN))
        self.add(ed, sray, sdot)
        self.add_q(ed, sray, sdot)
        self.say("地球が公転すると、太陽の向きは、星座の間を、反時計回りに進みます。")
        self.play(th_e.animate.set_value(240.0), run_time=3.5)
        self.sync(0.2)
        for m in (ed, sray, sdot):
            m.clear_updaters()
        self.push(T("太陽は 星座の間を 西 → 東", th.SIZE_BODY, th.OK), "反時計回りは、西から東の向きです。")
        self.push(T("通り道 ＝ 黄道", th.SIZE_BODY, th.SUN), "この太陽の通り道を、黄道といいます。")
        circle = Circle(radius=2.15, stroke_color=th.SUN, stroke_width=6).move_to(pt(*ring.center))
        self.add_q(circle)
        self.play(Create(circle), run_time=1.5)
        self.finish("答え  ① 西 ② 東 ③ 黄道", "答えは、1が西、2が東、3が黄道です。")
        self.clear_q()

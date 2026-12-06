"""章1(3/4)：練習問題2 北の空の星の年周運動（p.185）。カシオペヤ座と北極星。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_x1 import _lines
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

C = (3.6, 0.4)
R = 2.2
SC = 0.053                    # 1°あたりの長さ


def cas_group(psi_cw, color=th.TEXT):
    """カシオペヤ座を、北極星のまわりの位置角 psi_cw（真上から時計回り[°]）に置いて描く"""
    ra_c, _ = const_center("Cas")
    H0 = ra_c - psi_cw           # 反時計回りの位置角 = −psi_cw

    def proj(ra, dec):
        H = H0 - ra + 0.0
        # 位置角(反時計回り) = H − (H0 − ra_c)... を ψ_ccw = −psi_cw に合わせる
        ang = math.radians(-psi_cw + (ra_c - ra))
        r = (90.0 - dec) * SC
        return C[0] - r * math.sin(ang), C[1] + r * math.cos(ang)
    return draw_lines(_lines("Cas"), proj, color, 3.0)


def base_fig():
    g = VGroup(Circle(radius=R, stroke_color=th.LINE, stroke_width=3, fill_color="#101A33", fill_opacity=1).move_to(pt(*C)))
    names = {0: "a", 30: "b", 60: "c", 120: "d", 150: "e", 180: "f"}
    labs = {}
    for k in range(12):
        a = math.radians(90 - 30 * k)               # 真上から時計回り
        g.add(DashedLine(pt(*C), pt(C[0] + R * math.cos(a), C[1] + R * math.sin(a)), color=th.MUTED, stroke_width=1.8, stroke_opacity=0.8))
    for cw, n in names.items():
        a = math.radians(90 - cw)
        t = T(n, th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(C[0] + (R + 0.3) * math.cos(a), C[1] + (R + 0.3) * math.sin(a)))
        g.add(t)
        labs[n] = t
    g.add(Dot(pt(*C), radius=0.07, color=th.SUN), T("● 中心は北極星", th.SIZE_NOTE, th.SUN).move_to(pt(C[0] - 2.0, C[1] - R - 0.25)))
    return g, labs


class ProbsX1P185B(AstroScene):
    def construct(self):
        g, labs = base_fig()
        cas0 = cas_group(90.0)
        lab_c = T("カシオペヤ座", th.SIZE_NOTE, th.TEXT).move_to(pt(C[0] + R + 0.65, C[1] - 0.45))
        lab_c.set_x(min(lab_c.get_x(), 6.2))
        fig = VGroup(g, cas0, lab_c)
        K, pg = "練習問題2", "p.185"
        self.ask(K, pg, ["図は22時の北の空（点線は30°ごと）。", "(1) 1か月後、ほぼ同じ位置に", "　　くるのは何時ごろか。", "(2) a〜f のどの位置か。", "　① 1か月前の20時", "　② 2か月後の22時"],
                 fig=fig, narr=["練習問題2。北の空の星の動きです。", "図は、22時のカシオペヤ座と北極星です。点線は、30°ごとの線です。",
                                "1か月後に、ほぼ同じ位置にくるのは何時ごろか。次に、1か月前の20時と、2か月後の22時には、a から f のどこでしょうか。"],
                 think=7, recap=["(1) 1か月後、同じ位置になる", "　　のは何時ごろ？"])
        self.push(T("北の空の星は 反時計回り", th.SIZE_BODY, th.TEXT), "北の空の星は、北極星を中心に、反時計回りに回ります。")
        self.push(T("1か月で 30°、1時間で 15°", th.SIZE_BODY, th.TEXT), "同じ時刻なら1か月で30°、同じ日なら1時間で15°です。")
        psi = ValueTracker(0.0)
        self.track("cas_month", psi, "inc")
        mv = always_redraw(lambda: cas_group(90.0 - psi.get_value(), th.OK))
        self.add(mv)
        self.add_q(mv)
        self.say("1か月後の22時、カシオペヤ座は反時計回りに30°進みます。")
        self.play(psi.animate.set_value(30.0), run_time=2.0)
        self.sync(0.2)
        mv.clear_updaters()
        self.push(T("1か月後の22時 ＝ 30°進む", th.SIZE_BODY, th.OK), None)
        self.push(T("もとの位置まで 30° 戻したい", th.SIZE_BODY, th.TEXT), "もとの位置に見えるのは、この30°を、戻した時刻です。")
        back = ValueTracker(30.0)
        self.track("cas_back", back, "dec")
        mb = always_redraw(lambda: cas_group(90.0 - back.get_value(), th.HINT))
        self.remove(mv)
        self.add(mb)
        self.add_q(mb)
        self.say("星は1時間で15°進みますから、30°戻すのは2時間前です。")
        self.play(back.animate.set_value(0.0), run_time=2.0)
        self.sync(0.2)
        mb.clear_updaters()
        self.push(T("30° ÷ 15° ＝ 2時間前", th.SIZE_BODY, th.OK, weight="BOLD"), None)
        self.finish("答え  (1) 20時ごろ", "22時の2時間前ですから、答えは、20時ごろです。")
        # (2)
        self.drop(mb)
        self.sub(["(2) 1か月前の20時、", "　　2か月後の22時は、", "　　図の a〜f のどれか。"], narr="次は、二問目です。a から f のどれになるでしょうか。", think=5, prompt="考えてみましょう。")
        # ①
        self.push(T("① 1か月前の20時", th.SIZE_BODY, th.WARN, weight="BOLD"), None)
        c1 = ValueTracker(0.0)
        self.track("cas_c1", c1, "dec")
        m1 = always_redraw(lambda: cas_group(90.0 - c1.get_value(), th.WARN))
        self.add(m1)
        self.add_q(m1)
        self.say("1か月前ですから、時計回りに30°。")
        self.play(c1.animate.set_value(-30.0), run_time=1.6)
        self.sync(0.2)
        self.say("20時は、22時の2時間前ですから、さらに時計回りに30°。")
        self.play(c1.animate.set_value(-60.0), run_time=1.6)
        self.sync(0.2)
        m1.clear_updaters()
        self.play(labs["e"].animate.set_color(th.OK), run_time=0.5)
        self.push(T("時計回りに 30°＋30° ＝ 60° → e", th.SIZE_BODY, th.OK), "合わせて、時計回りに60°。真横の90°から、150°のe です。")
        self.drop(m1)
        self.sub(["② 2か月後の22時"])
        c2 = ValueTracker(0.0)
        self.track("cas_c2", c2, "inc")
        m2 = always_redraw(lambda: cas_group(90.0 - c2.get_value(), th.HINT))
        self.add(m2)
        self.add_q(m2)
        self.say("2か月後の22時は、反時計回りに30°を2回、60°進みます。")
        self.play(c2.animate.set_value(60.0), run_time=2.4)
        self.sync(0.2)
        m2.clear_updaters()
        self.play(labs["b"].animate.set_color(th.OK), run_time=0.5)
        self.push(T("反時計回りに 60° → 30° の b", th.SIZE_BODY, th.OK), "真横の90°から、反時計回りに60°で、上向きの30°、b です。")
        self.finish("答え  ① e　② b", "答えは、1か月前の20時がe、2か月後の22時がb です。")
        self.clear_q()

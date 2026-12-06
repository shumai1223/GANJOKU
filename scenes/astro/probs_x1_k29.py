"""章6(4/6)：入試対策演習 課題29「季節や緯度のちがいと昼の長さ」＋ 問1（p.197）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "課題29", "p.197"
TAGS = {"A": "A", "B": "D", "C": "C", "D": "B"}      # 位置(左A・上D・右C・下B)の文字
POS_OF = {"A": "A", "B": "D", "C": "C", "D": "B"}


def lat_chart(x0=1.0, y0=-1.6, w=5.5, h=3.8):
    """緯度（横軸 0〜66°）と昼の長さ（縦軸 0〜24時間）。夏至・春秋分・冬至。仙台・那覇の位置に縦線。"""
    ch = Chart(x0, y0, w, h, (0, 66.0), (0, 24.0))
    g = VGroup(Rectangle(width=w, height=h, stroke_color=th.LINE, stroke_width=3, fill_color="#101A33", fill_opacity=1).move_to(pt(x0 + w / 2, y0 + h / 2)))
    for hh in (6, 12, 18):
        g.add(Line(ch.p(0, hh), ch.p(66, hh), color=th.LINE, stroke_width=1.5, stroke_opacity=0.5), T(f"{hh}", th.SIZE_NOTE, th.MUTED).move_to(ch.p(0, hh) + pt(-0.3, 0)))
    for la in (0, 20, 40, 60):
        g.add(T(f"{la}", th.SIZE_NOTE, th.MUTED).move_to(ch.p(la, 0) + pt(0, -0.3)))
    g.add(T("緯度(°)", th.SIZE_NOTE, th.MUTED).move_to(ch.p(33, 0) + pt(0, -0.65)), T("昼の長さ(時間)", th.SIZE_NOTE, th.MUTED).move_to(pt(x0 + 1.3, y0 + h + 0.3)))
    curves = {}
    for nm, dec, col in (("夏至", A.EPS, th.SUN), ("春分・秋分", 0.0, th.OK), ("冬至", -A.EPS, th.HINT)):
        pts = [ch.p(la, A.day_length(la, dec)) for la in np.arange(0, 64.1, 2.0)]
        c = VMobject(stroke_color=col, stroke_width=5)
        c.set_points_smoothly(pts)
        curves[nm] = c
        g.add(c)
    return g, ch, curves


class ProbsX1K29(AstroScene):
    def construct(self):
        q = P.k29()
        g, ch, curves = lat_chart()
        tg = VGroup(g)
        self.ask(K, PG, ["季節や緯度のちがいで、", "昼の長さが変化する", "しくみを理解する。"], fig=tg,
                 narr=["入試対策演習、課題29です。季節や緯度のちがいによって、昼の長さが変化するしくみを、理解しましょう。",
                       "図は、緯度と、昼の長さの関係です。"], think=0)
        for nm, col, txt, nar in (("夏至", th.SUN, "夏至：高緯度ほど昼が長い", "夏至の日は、緯度が高い地点ほど、昼が長くなります。北緯66.6度より北では、1日中、太陽の光が当たります。"),
                                  ("冬至", th.HINT, "冬至：高緯度ほど昼が短い", "冬至の日は、反対に、緯度が高い地点ほど、昼が短くなります。"),
                                  ("春分・秋分", th.OK, "春分・秋分：どこでも約12時間", "春分と秋分の日は、どの緯度でも、昼の長さは、ほぼ12時間です。")):
            self.say(nar)
            self.play(Indicate(curves[nm], color=col, scale_factor=1.03), run_time=1.5)
            self.sync(0.2)
            self.push(T(txt, th.SIZE_NOTE, col, weight="BOLD"), None)
        # 仙台・那覇の縦線
        sx, nx = ch.p(A_LAT := P.LAT_SENDAI, 0)[0], ch.p(P.LAT_NAHA, 0)[0]
        ls = Line(pt(sx, -1.6), pt(sx, 2.2), color=th.WARN, stroke_width=3)
        ln = Line(pt(nx, -1.6), pt(nx, 2.2), color=th.VENUS, stroke_width=3)
        ts = T("仙台", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(sx + 0.45, -1.25))
        tn = T("那覇", th.SIZE_NOTE, th.VENUS, weight="BOLD").move_to(pt(nx - 0.45, -1.25))
        self.add_q(ls, ln, ts, tn)
        self.say("仙台は、北緯38.3度、那覇は、北緯26.2度です。仙台のほうが、北にあります。")
        self.play(Create(ls), Create(ln), FadeIn(ts), FadeIn(tn), run_time=1.6)
        self.sync(0.2)
        # ---- 問1
        so = SeasonOrbit(center=(3.6, 0.3), rx=2.3, ry=1.5, r_earth=0.42, arrow=True, tags=TAGS)
        self.add_q(so.group)
        self.ask(K, PG, ["問1 図は、春分・夏至・秋分・", "冬至の地球の位置。仙台と", "那覇の昼の長さを比べたとき、", "仙台のほうが昼が長くなる", "期間はどれか。"], fig=so.group,
                 narr=["1。図は、春分、夏至、秋分、冬至の日の、地球の位置を表したものです。仙台と、那覇の昼の長さを比べたとき、仙台のほうが、昼が長くなる期間を、選びましょう。"],
                 think=0)
        self.sub(["ア A→C の期間", "イ B→D の期間", "ウ C→A の期間", "エ D→B の期間"], narr="次の、アからエから、選びましょう。", think=7)
        E = P.EARTH_197_1
        cols = {"春分": th.OK, "夏至": th.SUN, "秋分": th.WARN, "冬至": th.HINT}
        rings = {s_: Circle(radius=0.52, stroke_color=cols[s_], stroke_width=5).move_to(so.pos(POS_OF[E[s_]])) for s_ in cols}
        self.say("まず、図の季節を読みます。地軸の北が、太陽側に傾くAが、夏至。反対のCが、冬至です。")
        self.add_q(*rings.values())
        self.play(Create(rings["夏至"]), Create(rings["冬至"]), run_time=1.4)
        self.sync(0.2)
        self.say("矢印の向き、反時計回りに見ると、夏至の次が、Bの秋分。冬至の次が、Dの春分です。")
        self.play(Create(rings["秋分"]), Create(rings["春分"]), Indicate(so.group[-1], color=th.EARTH, scale_factor=1.4), run_time=1.6)
        self.sync(0.2)
        self.push(T("公転の順  D春分 → A夏至 → B秋分 → C冬至", th.SIZE_NOTE, th.TEXT), None)
        # 仙台が長い期間：赤緯が北の期間 = 春分〜秋分
        def ell(t):
            a = math.radians(t)
            return pt(so.cx + so.rx * math.cos(a), so.cy + so.ry * math.sin(a))
        span = ParametricFunction(lambda t: ell(t), t_range=[90, 270], color=th.OK, stroke_width=9)
        self.add_q(span)
        self.say("仙台のほうが、昼が長いのは、夏至を含む、半年です。太陽が北半球側を照らす、春分から秋分までの期間です。")
        self.play(Create(span), run_time=2.5)
        self.sync(0.2)
        self.push(T("春分 → 秋分 ＝ 仙台のほうが昼が長い", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.push(T("D → A → B ＝ D→Bの期間", th.SIZE_NOTE, th.OK, weight="BOLD"), "図では、DからAを通って、Bまでの期間です。")
        self.say("逆に、秋分から春分の冬の半年は、緯度が高い仙台のほうが昼が短くなります。")
        self.sync(0.2)
        self.finish(f"答え  {q['answer']}", "答えは、エ、DからBの期間です。")
        self.clear_q()

"""章4(4/6)：基本演習② 地軸の傾き (1)〜(5)（p.192）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "基本演習② 地軸の傾き", "p.192"
SCOL = {"夏至": th.SUN, "冬至": th.HINT, "春分": th.OK, "秋分": th.WARN}


class ProbsX1P192B(AstroScene):
    def construct(self):
        E = P.EARTH_192                                       # 季節→図の文字
        so = SeasonOrbit(center=(3.6, 0.3), rx=2.3, ry=1.5, r_earth=0.42, arrow=True)
        # ---- (1)(2)
        self.ask(K, PG, ["(1) 地球が公転する軌道を", "　含む平面を何というか。"], fig=so.group,
                 narr=["基本演習、地軸の傾きです。", "1。地球が公転する軌道を、ふくむ平面を、何というでしょうか。"], think=3.5)
        self.say("地球が太陽のまわりを回る軌道は、図の青い楕円です。この軌道をふくむ平面を、公転面といいます。")
        self.play(Indicate(so.group[0], color=th.EARTH, scale_factor=1.04), run_time=1.5)
        self.sync(0.2)
        self.finish("答え  (1) 公転面", "答えは、公転面です。")
        pA = so.pos("B")
        vline = DashedLine(pA + pt(0, -0.95), pA + pt(0, 0.6), color=th.MUTED, stroke_width=3)
        arc = Arc(radius=0.62, start_angle=math.radians(90 - A.EPS), angle=math.radians(A.EPS), stroke_color=th.WARN, stroke_width=5)
        arc.shift(pA - arc.get_arc_center())
        tilt = T("23.4°", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pA + pt(0.85, 0.35))
        self.add_q(vline, arc, tilt)
        self.sub(["(2) 地球の地軸は、公転面に", "　垂直な方向に対して、", "　約何度傾いているか。"],
                 narr="2。地球の地軸は、公転面に垂直な方向に対して、約何度傾いているでしょうか。", think=3.5)
        self.say("垂直な点線と、赤い地軸の間の角が、傾きです。約23.4度です。")
        self.play(Create(vline), Create(arc), FadeIn(tilt), run_time=1.5)
        self.sync(0.2)
        self.finish("答え  (2) 約23.4°", "答えは、約23.4度です。")
        self.drop(vline, arc, tilt)
        # ---- (3)
        self.sub(["(3) 図で、春分・夏至・秋分・", "　冬至の日の地球の位置は、", "　A〜Dのどれか。"],
                 narr="3。図で、春分、夏至、秋分、冬至の日の、地球の位置は、AからDのどれでしょうか。", think=5)
        rings = {}
        for s_ in ("夏至", "冬至"):
            rings[s_] = Circle(radius=0.52, stroke_color=SCOL[s_], stroke_width=5).move_to(so.pos(E[s_]))
        self.add_q(*rings.values())
        self.say("夏至は、北半球が、太陽の方向に傾いている位置です。左のAです。")
        self.play(Create(rings["夏至"]), run_time=1.0)
        self.sync(0.2)
        self.push(T("夏至：北極側が太陽に傾く → A", th.SIZE_NOTE, th.SUN, weight="BOLD"), None)
        self.say("冬至は、反対に、北半球が、太陽と反対の方向に傾いている位置です。右のCです。")
        self.play(Create(rings["冬至"]), run_time=1.0)
        self.sync(0.2)
        self.push(T("冬至：太陽と反対に傾く → C", th.SIZE_NOTE, th.HINT, weight="BOLD"), None)
        self.say("地球は、図の矢印の向き、つまり、Aから、D、C、Bの順に回ります。夏至の次が秋分、冬至の次が春分です。")
        self.play(Indicate(so.group[-1], color=th.EARTH, scale_factor=1.4), run_time=1.5)
        self.sync(0.2)
        self.push(T("公転の順：A → D → C → B", th.SIZE_NOTE, th.TEXT), None)
        for s_ in ("秋分", "春分"):
            rings[s_] = Circle(radius=0.52, stroke_color=SCOL[s_], stroke_width=5).move_to(so.pos(E[s_]))
        self.add_q(rings["秋分"], rings["春分"])
        self.say("夏至の次の、Dが秋分。冬至の次の、Bが春分です。")
        self.play(Create(rings["秋分"]), Create(rings["春分"]), run_time=1.2)
        self.sync(0.2)
        # 季節名を、地球と太陽の間に出す
        names = VGroup()
        for s_ in ("夏至", "秋分", "冬至", "春分"):
            p = so.pos(E[s_])
            c = pt(so.cx, so.cy)
            v = (c - p) / np.linalg.norm(c - p)
            names.add(T(s_, th.SIZE_NOTE, SCOL[s_], weight="BOLD").move_to(p + v * (0.95 if abs(v[0]) < 0.5 else 1.0)))
        self.add_q(names)
        self.play(FadeIn(names), run_time=0.6)
        self.finish(f"答え  春分{E['春分']}  夏至{E['夏至']}  秋分{E['秋分']}  冬至{E['冬至']}", "答えは、春分がB、夏至がA、秋分がD、冬至がCです。")
        # ---- (4)
        self.drop(*rings.values(), names)
        self.sub(["(4) 地球が（①）を傾けたまま", "　太陽のまわりを（②）する", "　ため、南中高度や（③）が", "　周期的に変化する。"],
                 narr=["4。季節の変化が生じる理由です。", "地球が、何を、公転面に対して一定の方向に傾けたまま、太陽のまわりを、何しているため、太陽の南中高度や、何が、周期的に変化するからでしょうか。"],
                 think=6)
        self.say("回転の軸が、地軸です。その地軸を傾けたまま、太陽のまわりを回るのは、公転です。")
        self.sync(0.2)
        self.push(T("① 地軸　② 公転", th.SIZE_BODY, th.OK, weight="BOLD"), None)
        self.say("そして、南中高度と一緒に、周期的に変わるのは、昼の長さです。")
        self.sync(0.2)
        self.push(T("③ 昼の長さ", th.SIZE_BODY, th.OK, weight="BOLD"), None)
        self.finish("答え  ① 地軸 ② 公転 ③ 昼の長さ", "答えは、1が地軸、2が公転、3が昼の長さです。")
        # ---- (5)
        self.clear_q()
        hv = HemiView(center=(3.6, -0.2), R=2.5, el=22.0, lat=90.0)
        fig5 = VGroup(hv.base(), hv.path(A.EPS, th.SUN, 6), hv.path(0.0, th.OK, 6))
        fig5.add(T("夏至", th.SIZE_NOTE, th.SUN, weight="BOLD").move_to(hv.p(0.0, 0.0, math.sin(math.radians(A.EPS))) + pt(0.0, 0.95)),
                 T("北極付近の図", th.SIZE_NOTE, th.MUTED).move_to(pt(3.6, 2.7)))
        self.ask(K, PG, ["(5) 次のことが起こるのは、", "　北極付近・南極付近・", "　赤道付近のどこか。", "①夏至のころ、1日中", "　太陽が沈まない。"], fig=fig5,
                 narr=["5。次のことが起こるのは、北極付近、南極付近、赤道付近の、どこでしょうか。", "1つめは、夏至のころ、1日中、太陽が沈まない、です。"],
                 think=4)
        self.say("北極付近では、夏至のころ、太陽は地平線の上をぐるりと一周し、1日中、沈みません。")
        self.sync(0.2)
        self.finish("答え  ① 北極付近", "答えは、北極付近です。")
        self.sub(["②冬至のころ、1日中", "　太陽が昇らない。"], narr="2つめは、冬至のころ、1日中、太陽が昇らない、です。", think=4)
        self.say("北極付近では、冬至のころ、太陽の道すじが、地平線の下に隠れて、1日中、太陽が昇りません。")
        self.sync(0.2)
        self.finish("答え  ② 北極付近", "答えは、北極付近です。")
        hv2 = HemiView(center=(3.6, -0.3), R=2.5, el=22.0, lat=0.0)
        fig2 = VGroup(hv2.base(), hv2.dir_labels(which="SNE"), hv2.path(A.EPS, th.SUN, 5), hv2.path(0.0, th.OK, 5), hv2.path(-A.EPS, th.HINT, 5))
        self.add_q(fig2)
        self.play(FadeOut(fig5), FadeIn(fig2), run_time=0.8)
        if fig5 in self._q_objs:
            self._q_objs.remove(fig5)
        self.sub(["③昼と夜の長さが", "　1年中等しい。"], narr="3つめは、昼と夜の長さが、1年中等しい、です。", think=4)
        self.say("赤道付近では、どの季節も、道すじは、地平線で、ちょうど半分に分けられます。昼と夜の長さは、1年中、同じです。")
        self.sync(0.2)
        self.finish("答え  ③ 赤道付近", "答えは、赤道付近です。")
        self.clear_q()

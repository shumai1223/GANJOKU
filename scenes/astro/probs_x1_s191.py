"""章4「季節と地軸の問題」(2/6)：p.191 の解説（地軸の傾き・南中高度の求め方・緯度と日周運動）▼6〜▼8。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

LAT = A.LAT_JAPAN
COL = {"夏至": th.SUN, "春分・秋分": th.OK, "冬至": th.HINT}


def section_fig(kind: str):
    """▼7 の断面図。太陽は左。夏至=北が太陽側(左)へ傾く、冬至=右へ傾く、春秋分=傾きを太陽と直角に見る。"""
    td, eps = {"夏至": (-1, A.EPS), "冬至": (+1, A.EPS), "春分・秋分": (+1, 0.0)}[kind]
    es = EarthSection(center=(3.75, 0.1), R=1.75, lat=LAT, tilt_dir=td, sun_side=-1, eps=eps)
    X = es.v(es.g["X"])
    t = np.array([-es.g["X"][1], es.g["X"][0]])
    if t[0] > 0:                                   # 太陽側（左）を向く接線
        t = -t
    a_hor = es.dir_deg(t)
    a_ray = 180.0
    d = (a_ray - a_hor + 540.0) % 360.0 - 180.0    # a_hor から a_ray への符号つきの角
    arc = es.angle_arc(a_hor, a_hor + d, 0.62, color=COL[kind], at=X, width=5)
    mid = math.radians(a_hor + d / 2)
    lab = T(f"{es.g['culm']:.1f}°", th.SIZE_NOTE, COL[kind], weight="BOLD").move_to(X + pt(0.98 * math.cos(mid), 0.98 * math.sin(mid)))
    g = VGroup(es.circle(), es.orbit_plane(1.28), es.axis(1.3), es.equator(1.0), es.sun_rays(3, span=0.95, length=1.0), es.ray_to_observer(length=1.6),
               es.horizon(0.95), es.observer(), arc, lab)
    n = es.g["n"]
    g.add(T("太陽の光", th.SIZE_NOTE, th.SUN).move_to(pt(1.6, -1.45)))
    g.add(T("地軸", th.SIZE_NOTE, th.AXIS).move_to(es.v(n, 1.3) + pt(0.0, 0.3)))
    e = es.g["e"]
    g.add(T("赤道", th.SIZE_NOTE, th.WARN).move_to(es.v((-e[0], -e[1]), 1.0) + pt(0.5, 0.3 if abs(e[1]) < 0.01 else -0.1 * (1 if e[1] > 0 else -1))))
    return g, es


class ProbsX1S191(AstroScene):
    def construct(self):
        # ---------- ▼6 地軸の傾きと季節
        so = SeasonOrbit(center=(3.6, 0.3), rx=2.3, ry=1.5, r_earth=0.42, tags={"A": "夏至", "B": "春分", "C": "冬至", "D": "秋分"}, arrow=True)
        self.ask("解説 ▼6", "p.191", ["(1) 地軸は、公転面に", "　垂直な方向に対して", "　約23.4°傾いている。", "(2) 季節の変化が生じる", "　理由を、図で確かめる。"],
                 fig=so.group, narr=["解説、地軸の傾きです。", "地球の地軸は、公転面に垂直な方向に対して、約23.4度傾いています。",
                                      "公転面とは、地球が公転する軌道を含む平面のことです。"], think=0)
        pA = so.pos("A")
        vline = DashedLine(pA + pt(0, -0.95), pA + pt(0, 0.95), color=th.MUTED, stroke_width=3)
        arc = Arc(radius=0.62, start_angle=math.radians(90 - A.EPS), angle=math.radians(A.EPS), stroke_color=th.WARN, stroke_width=5)
        arc.shift(pA - arc.get_arc_center())
        tilt = T("23.4°", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pA + pt(0.55, 0.78))
        self.add_q(vline, arc, tilt)
        self.say("図のように、地軸は、垂直な線から、23.4度、かたむいています。")
        self.play(Create(vline), Create(arc), FadeIn(tilt), run_time=1.6)
        self.sync(0.2)
        self.push(T("地軸は 垂直から 約23.4°", th.SIZE_BODY, th.WARN, weight="BOLD"), "地軸は、いつも同じ向きに傾いたまま、公転します。")
        self.drop(vline, arc, tilt)
        ringA = Circle(radius=0.5, stroke_color=th.SUN, stroke_width=5).move_to(pA)
        ringC = Circle(radius=0.5, stroke_color=th.HINT, stroke_width=5).move_to(so.pos("C"))
        self.add_q(ringA, ringC)
        self.sub(["(2) 季節が変わる理由"], think=0)
        self.say("左の夏至の位置では、北半球が太陽の方向に傾き、北半球では、太陽の南中高度が高くなります。")
        self.play(Create(ringA), run_time=1.2)
        self.sync(0.2)
        self.push(T("夏至  北半球が太陽側に傾く", th.SIZE_NOTE, th.SUN), None)
        self.say("右の冬至の位置では、北半球が、太陽と反対の方向に傾き、南中高度が低くなります。")
        self.play(Create(ringC), run_time=1.2)
        self.sync(0.2)
        self.push(T("冬至  太陽と反対側に傾く", th.SIZE_NOTE, th.HINT), None)
        self.push(T("傾けたまま公転 → 季節が生じる", th.SIZE_BODY, th.OK, weight="BOLD"),
                  "地軸を傾けたまま、太陽のまわりを公転するため、南中高度や昼の長さが、周期的に変化し、季節の変化が生じます。")
        self.push(T("傾きがなければ 季節は生じない", th.SIZE_NOTE, th.NG), "もし、地軸が傾いていなければ、南中高度や昼の長さは変化せず、季節の変化は生じません。")
        self.wait(0.4)
        # ---------- ▼7 南中高度の求め方
        self.clear_q()
        g0, es0 = section_fig("春分・秋分")
        self.ask("解説 ▼7", "p.191", ["▼7 南中高度の求め方", "北緯36°の地点で考える。", "地平面は、地球の円に", "接する線で表す。"],
                 fig=g0, narr=["▼7、南中高度の求め方です。北緯36度の地点で、考えます。",
                               "春分と秋分は、地軸に対して垂直な方向から、太陽の光が当たります。"], think=0)
        self.say("このとき、南中高度は、90度ひく緯度で、90ひく36で、54度です。")
        self.sync(0.2)
        self.push(T("春分・秋分  90° − 36° ＝ 54°", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        cur = g0
        for kind, expr, nar in (("夏至", "夏至  90° −(36°−23.4°) ＝ 77.4°", "夏至は、北半球が太陽側に傾くので、緯度から23.4度をひいた角を、90度からひいて、77.4度です。"),
                                ("冬至", "冬至  90° −(36°＋23.4°) ＝ 30.6°", "冬至は、太陽と反対側に傾くので、緯度に23.4度をたした角を、90度からひいて、30.6度です。")):
            g1, es1 = section_fig(kind)
            self.add_q(g1)
            self.play(FadeOut(cur), FadeIn(g1), run_time=0.8)
            if cur in self._q_objs:
                self._q_objs.remove(cur)
            cur = g1
            self.push(T(expr, th.SIZE_NOTE, COL[kind], weight="BOLD"), nar)
        self.sub(["南中高度の求め方"], think=0)
        self.push(T("90° − 緯度 ＋ 太陽の赤緯", th.SIZE_BODY, th.OK, weight="BOLD"), "まとめると、南中高度は、90度ひく緯度、たす太陽の赤緯です。")
        self.push(T("赤緯：夏至＋23.4°　春秋分0°　冬至−23.4°", th.SIZE_NOTE, th.TEXT), "赤緯は、夏至がプラス23.4度、春分と秋分が0度、冬至がマイナス23.4度です。")
        self.wait(0.4)
        # ---------- ▼8 北極・赤道付近での太陽の動き
        self.clear_q()
        hv = HemiView(center=(3.6, -0.2), R=2.5, el=22.0, lat=90.0)
        paths = VGroup(hv.path(A.EPS, th.SUN, 6), hv.path(0.0, th.OK, 6))
        tags = VGroup(T("夏至", th.SIZE_NOTE, th.SUN, weight="BOLD").move_to(hv.p(0.0, 0.0, math.sin(math.radians(A.EPS))) + pt(0.0, 0.95)),
                      T("春分・秋分", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(hv.p(1.0, 0.0, 0.0) + pt(0.0, -0.42)))
        fig8 = VGroup(hv.base(), paths, tags)
        self.ask("解説 ▼8", "p.191", ["▼8 緯度と日周運動", "①北極付近", "　夏至のころ：1日中", "　太陽が沈まない。", "　冬至のころ：1日中", "　太陽が昇らない。"],
                 fig=fig8, narr=["▼8、緯度と、太陽の日周運動です。", "まず、北極付近です。夏至のころは、太陽が、地平線の上を、ぐるりと一周し、1日中、沈みません。",
                                 "冬至のころは、1日中、太陽が昇りません。春分と秋分は、地平線にそって動きます。"], think=0)
        self.wait(0.3)
        self.sub(["②南極付近", "　北極付近とは逆で、", "　夏至のころ1日中", "　太陽が昇らず、", "　冬至のころ1日中", "　太陽が沈まない。"],
                 narr="次に、南極付近です。北極付近とは逆に、夏至のころは、1日中、太陽が昇らず、冬至のころは、1日中、沈みません。", think=0)
        self.wait(0.5)
        hv2 = HemiView(center=(3.6, -0.3), R=2.5, el=22.0, lat=0.0)
        fig2 = VGroup(hv2.base(), hv2.dir_labels(which='SNE'), hv2.path(A.EPS, th.SUN, 5), hv2.path(0.0, th.OK, 5), hv2.path(-A.EPS, th.HINT, 5))
        self.add_q(fig2)
        self.play(FadeOut(fig8), FadeIn(fig2), run_time=0.8)
        if fig8 in self._q_objs:
            self._q_objs.remove(fig8)
        self.sub(["③赤道付近", "　1年中、昼と夜の長さが", "　同じになる。"],
                 narr="最後に、赤道付近です。太陽は、1年中、真東から昇り、真西に沈みます。昼と夜の長さは、1年中、同じです。", think=0)
        self.say("夏至も、春分も、冬至も、道すじの長さは、同じになります。")
        self.sync(0.3)
        self.finish("北極は白夜あり　赤道は昼夜が等しい", "北極付近と南極付近は、季節で白夜になり、赤道付近は、1年中、昼と夜が同じです。")
        self.clear_q()

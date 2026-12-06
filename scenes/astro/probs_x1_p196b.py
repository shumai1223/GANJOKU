"""章6(3/6)：練習問題6 (2)〜(4)（p.196）。観測1の日の地球(図3)・昼夜と白夜の地域・赤道の通り道・地軸が垂直なとき。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "練習問題6", "p.196"
LAT = 36.4


def hatch_left(es, spacing=0.3, color=th.MUTED):
    """地球の左半分（夜）を斜線で埋める"""
    g = VGroup()
    cx, cy, R = es.cx, es.cy, es.R
    for c in np.arange(-2 * R, 2 * R, spacing):
        xs = np.linspace(cx - R, cx, 200)
        ys = xs - cx - c + cy
        ok = [(x, y) for x, y in zip(xs, ys) if (x - cx) ** 2 + (y - cy) ** 2 <= (R - 0.03) ** 2]
        if len(ok) > 2:
            g.add(Line(pt(*ok[0]), pt(*ok[-1]), color=color, stroke_width=2.5))
    return g


def earth3(R=2.0, center=(3.3, 0.3)):
    es = EarthSection(center=center, R=R, lat=LAT, tilt_dir=+1, sun_side=+1)
    g = es.g
    body = VGroup(es.circle(), es.orbit_plane(1.12), es.vertical(1.12), es.axis(1.28), es.equator(1.0), es.zenith_line(1.0),
                  es.sun_rays(2, span=1.2, length=0.5), es.horizon(0.8), es.observer())
    X = es.v(g["X"])
    tags = VGroup(T("P", th.SIZE_NOTE, th.SUN, weight="BOLD").move_to(X + pt(0.3, 0.3)),
                  T("地軸", th.SIZE_NOTE, th.AXIS).move_to(es.v(g["n"], 1.28) + pt(0.45, 0.0)),
                  T("赤道", th.SIZE_NOTE, th.WARN).move_to(es.v((-g["e"][0], -g["e"][1]), 1.0) + pt(0.45, 0.25)),
                  T("太陽の光", th.SIZE_NOTE, th.SUN).move_to(pt(center[0] + R + 0.9, center[1] - 1.1)))
    return VGroup(body, tags), es


def mini(cx, cy, R, a0, a1, letter):
    """選択肢の小さな地球。a0〜a1(度)の扇形を灰色に。"""
    c = pt(cx, cy)
    g = VGroup(Circle(radius=R, stroke_color=th.EARTH, stroke_width=3, fill_color="#14325A", fill_opacity=0.5).move_to(c))
    if a0 is not None:
        pts = [c] + [c + pt(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 12)]
        g.add(Polygon(*pts, stroke_width=0, fill_color="#B0B0B0", fill_opacity=0.9))
    g.add(DashedLine(c + pt(0, -R * 1.15), c + pt(0, R * 1.15), color=th.MUTED, stroke_width=2), DashedLine(c + pt(-R * 1.1, 0), c + pt(R * 1.1, 0), color=th.MUTED, stroke_width=2))
    n = pt(math.cos(math.radians(66.6)), math.sin(math.radians(66.6)))
    e = pt(math.cos(math.radians(156.6)), math.sin(math.radians(156.6)))
    g.add(Line(c - n * R * 1.18, c + n * R * 1.18, color=th.AXIS, stroke_width=3), Line(c - e * R, c + e * R, color=th.WARN, stroke_width=2.5))
    g.add(T(letter, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(c + pt(-R - 0.4, R * 0.8)))
    return g


class ProbsX1P196B(AstroScene):
    def construct(self):
        q = P.p196()
        f3, es = earth3()
        arc23 = es.angle_arc(66.6, 90.0, 0.85, color=th.WARN, at=es.c(), width=5)
        t23 = T("23.4°", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(es.c() + pt(-0.62, 1.45))
        fig3 = VGroup(f3, arc23, t23)
        self.ask(K, PG, ["(2) 図3は、観測1を行った日の", "　北緯36.4°の地点Pでの", "　太陽の光の当たり方。", "① この日の地点Pでの太陽の", "　南中高度は何度か。"], fig=fig3,
                 narr=["2。図3は、観測1を行った日の、北緯36.4度の地点Pでの、太陽の光の当たり方を表そうとしたものです。",
                       "1つめ。この日の、地点Pでの、太陽の南中高度は、何度でしょうか。"], think=6, recap=["① 観測1の日の地点Pでの", "　太陽の南中高度は何度か。"])
        self.push(T("観測1の日 ＝ 夏至（地軸が太陽側へ）", th.SIZE_NOTE, th.SUN), "観測1を行った日は、夏至です。地軸の北が、太陽の方向に傾いています。")
        self.push(T("90° − 36.4° ＋ 23.4° ＝ 77.0°", th.SIZE_BODY, th.OK, weight="BOLD"), "南中高度は、90度ひく36.4度、たす23.4度で、77度です。")
        self.say("図でも、地点Pの天頂は、太陽の光より、わずか13度上を向いていて、光と地平面の角は、77度です。")
        self.sync(0.2)
        self.finish(f"答え  ① {q['2_1']:.1f}°", "答えは、77.0度です。")
        # ---- ②
        hat = hatch_left(es)
        self.add_q(hat)
        self.sub(["② 図3の地球上で、夜に", "　なっている地域を、", "　斜線で示す。"],
                 narr="2つめ。図3の地球上で、夜になっている地域を、斜線で示しましょう。", think=5)
        self.say("太陽の光は、右から当たります。光の当たらない、左半分が夜です。昼と夜の境目は、光に垂直な、この縦の線です。")
        self.play(Indicate(es.vertical(1.12), color=th.HINT, scale_factor=1.0), Create(hat, lag_ratio=0.05), run_time=2.5)
        self.sync(0.2)
        self.push(T("光に垂直な線の 反対側（左半分）が夜", th.SIZE_NOTE, th.HINT, weight="BOLD"), None)
        self.finish("答え  ② 左半分に斜線", "答えは、地球の左半分に、斜線をかきます。")
        # ---- ③
        cells = {"ア": (1.95, 1.35, 246.6, 270.0), "イ": (5.15, 1.35, 66.6, 90.0), "ウ": (1.95, -1.3, None, None), "エ": (5.15, -1.3, 61.6, 66.6)}
        ch = VGroup(*[mini(cx, cy, 1.0, a0, a1, L) for L, (cx, cy, a0, a1) in cells.items()])
        self.add_q(ch)
        self.play(FadeOut(fig3), FadeOut(hat), FadeIn(ch), run_time=0.9)
        self._q_objs = [o for o in self._q_objs if o not in (fig3, hat, f3)]
        self.sub(["③ 図3の地球上で、1日中", "　太陽が沈まない地域を黒く", "　ぬりつぶした図は、", "　ア〜エのどれか。"],
                 narr="3つめ。図3の地球上で、1日中、太陽が沈まない地域を、黒くぬりつぶした図として、正しいものは、どれでしょうか。アからエから選びましょう。", think=7,
                 recap=["③ 1日中太陽が沈まない", "　地域を黒くぬった図は", "　ア〜エのどれか。"])
        self.say("夏至は、北半球が太陽側に傾いています。北極のまわりは、地球が自転しても、ずっと、光の当たる側にあります。")
        self.play(Indicate(ch[1], color=th.OK, scale_factor=1.05), run_time=1.5)
        self.sync(0.2)
        self.push(T("北極側（北緯66.6°以北）は ずっと昼", th.SIZE_NOTE, th.OK, weight="BOLD"), "つまり、北緯66.6度より北は、1日中、太陽が沈みません。")
        self.say("アは、南極側で、夜の側にあるので、1日中昇りません。ウは、ぬりつぶしがありません。エは、場所がずれています。")
        self.play(Indicate(ch[0], color=th.NG, scale_factor=1.05), run_time=1.3)
        self.sync(0.2)
        self.push(T("ア：南極側は 1日中夜", th.SIZE_NOTE, th.NG), None)
        self.finish("答え  ③ イ", "答えは、イです。")
        # ---- (3)
        g2, hv2 = side_view_local()
        line_obs2 = hv2[0].path(0.0, th.OK, 5)
        line_eq = HemiView(center=(3.7, -1.1), R=2.5, el=0.0, lat=0.0).path(0.0, th.SUN, 8)
        t_eq = T("赤道上の通り道", th.SIZE_NOTE, th.SUN, weight="BOLD").move_to(pt(1.9, 2.0))
        t_o = T("日本（観測2）", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(pt(5.5, 2.0))
        self.add_q(g2, line_obs2, t_o)
        self.play(FadeOut(ch), FadeIn(g2), FadeIn(line_obs2), FadeIn(t_o), run_time=0.9)
        self._q_objs = [o for o in self._q_objs if o is not ch]
        self.sub(["(3) 観測2を行った日に、赤道上", "　の場所で太陽の位置を記録", "　して、東側の真横から見ると、", "　通り道はどう見えるか。", "　図2に線をかく。"],
                 narr="3。観測2を行った日に、赤道上の場所で、太陽の位置を、透明半球上に記録して、東側の真横から見ると、太陽の通り道は、どのように見えるでしょうか。図2に線をかきましょう。", think=7,
                 recap=["(3) 観測2の日に、赤道上で", "　記録した通り道は、東側の", "　真横から見るとどう見えるか。"])
        self.push(T("観測2の日 ＝ 秋分", th.SIZE_NOTE, th.OK), "観測2を行った日は、秋分です。太陽の赤緯は0度です。")
        self.push(T("赤道では 太陽は 真上(天頂)を通る", th.SIZE_NOTE, th.SUN, weight="BOLD"), "赤道上の場所では、秋分の日に、太陽は、真東から出て、真上を通り、真西に沈みます。")
        self.say("東側の真横から見ると、通り道は、中心から、真上に向かう、垂直な線になります。")
        self.add_q(line_eq, t_eq)
        self.play(Create(line_eq), FadeIn(t_eq), run_time=2.0)
        self.sync(0.2)
        self.push(T("南中高度 ＝ 90° − 0° ＝ 90°", th.SIZE_NOTE, th.TEXT), "南中高度は、90度ひく、緯度0度で、90度です。")
        self.finish("答え  (3) 中心から真上への垂直な線", "答えは、中心から、真上の天頂へ向かう、垂直な線です。")
        # ---- (4)
        es4 = EarthSection(center=(3.9, 0.1), R=2.0, lat=36.0, tilt_dir=+1, sun_side=-1, eps=0.0)
        g4 = es4.g
        X4 = es4.v(g4["X"])
        t4 = np.array([-g4["X"][1], g4["X"][0]])
        if t4[0] > 0:
            t4 = -t4
        a_hor = es4.dir_deg(t4)
        d4 = (180.0 - a_hor + 540.0) % 360.0 - 180.0
        arc4 = es4.angle_arc(a_hor, a_hor + d4, 0.62, color=th.OK, at=X4, width=5)
        mid = math.radians(a_hor + d4 / 2)
        l4 = T("54°", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(X4 + pt(0.95 * math.cos(mid), 0.95 * math.sin(mid)))
        f4 = VGroup(es4.circle(), es4.orbit_plane(1.2), es4.axis(1.3), es4.equator(1.0), es4.sun_rays(3, span=0.95, length=0.9), es4.ray_to_observer(length=1.4),
                    es4.horizon(0.9), es4.observer(), arc4, l4, T("地軸は公転面に垂直", th.SIZE_NOTE, th.AXIS).move_to(pt(2.0, 2.6)))
        self.add_q(f4)
        self.play(FadeOut(g2), FadeOut(line_obs2), FadeOut(line_eq), FadeOut(t_eq), FadeOut(t_o), FadeIn(f4), run_time=0.9)
        self._q_objs = [o for o in self._q_objs if o not in (g2, line_obs2, line_eq, t_eq, t_o)]
        self.sub(["(4) もし地球が地軸を公転面", "　に垂直に保ったまま公転", "　するとしたら、日本での", "　南中高度と昼の長さは、", "　1年を通してどうなるか。"],
                 narr="4。もし、地球が、地軸を、公転面に対して垂直に保ったまま、公転しているとすると、日本での、太陽の南中高度と、昼の長さは、1年を通して、それぞれ、どうなるでしょうか。簡単に答えましょう。", think=7,
                 recap=["(4) 地軸が公転面に垂直なら、", "　南中高度と昼の長さは、", "　1年を通してどうなるか。"])
        self.say("地軸が垂直なら、太陽の光は、いつも赤道に垂直に当たります。どの季節も、太陽の赤緯は0度です。")
        self.sync(0.2)
        self.push(T("赤緯 ＝ 0° のまま", th.SIZE_NOTE, th.TEXT), None)
        self.push(T("南中高度 ＝ 90° − 36° ＝ 54°（一定）", th.SIZE_NOTE, th.OK, weight="BOLD"), "北緯36度なら、南中高度は、1年中、90度ひく36度で、54度のままです。")
        self.push(T("昼の長さ ＝ 12時間（一定）", th.SIZE_NOTE, th.OK, weight="BOLD"), "昼の長さも、1年中、12時間のままです。季節の変化は、生じません。")
        self.finish("答え  (4) どちらも1年中変化しない", "答えは、南中高度も、昼の長さも、1年を通して、変化しない、です。")
        self.clear_q()


def side_view_local(center=(3.7, -1.1), R=2.5):
    hv = HemiView(center=center, R=R, el=0.0, lat=LAT)
    g = VGroup()
    for i in range(-5, 6):
        x = center[0] + i * R / 5
        g.add(Line(pt(x, center[1]), pt(x, center[1] + R), color=th.LINE, stroke_width=1.2, stroke_opacity=0.35))
    for j in range(1, 6):
        y = center[1] + j * R / 5
        g.add(Line(pt(center[0] - R, y), pt(center[0] + R, y), color=th.LINE, stroke_width=1.2, stroke_opacity=0.35))
    g.add(hv.base(), hv.dir_labels(which="SN"))
    g.add(T("天頂", th.SIZE_NOTE, th.MUTED).move_to(pt(center[0], center[1] + R + 0.35)))
    return g, (hv,)

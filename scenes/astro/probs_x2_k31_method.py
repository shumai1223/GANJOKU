"""章4「最大離角・距離比・公転周期（課題31〜33）」(1/7)：章カード・課題31 解説（接線で最大離角、A〜D の形と大きさ）（p.204）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

PHI_E = 270.0
VC, VS = (2.5, 0.35), 1.95


class ProbsX2K31Method(SciScene, QuizMixin):
    def construct(self):
        m = P.k31_method()
        info, phis = m["info"], P.K31_METHOD_PHI
        self.chapter_card("天体　問題解説 4", "最大離角・距離比・公転周期", "ゴール：図から金星の形・大きさ・位置を求める",
                          narration="次は、入試対策演習です。最大離角、距離の比、公転周期を使って、金星の見え方を求めます。")
        self.set_chip("課題31　p.204")
        col = self.new_col()
        v = VenusOrbitView(center=VC, scale=VS, planet_r=0.1, sun_r=0.17)
        em = v.earth_mark(PHI_E)
        el = T("地球", th.SIZE_NOTE, th.EARTH).move_to(v.epos(PHI_E) + v3(-0.8, -0.05))
        sl = T("太陽", th.SIZE_NOTE, th.SUN).move_to(v.c + v3(0.7, -0.05))
        self.play(FadeIn(VGroup(v.group, em, el, sl)), run_time=0.8)
        # ① 接線
        tA = P.K31_METHOD_PHI["A"]
        pt = v.vpos(tA)
        e = v.epos(PHI_E)
        u = (pt - e) / np.linalg.norm(pt - e)
        l_east = Line(e, e + u * 2.6, color=th.HINT, stroke_width=4)
        mirror = lambda p_: v3(2 * v.c[0] - p_[0], p_[1])
        l_west = Line(e, mirror(e + u * 2.6), color=th.HINT, stroke_width=4)
        sline = DashedLine(e, v.c + UP * 1.3, color=th.LINE, stroke_width=3)
        self.say("課題31です。まず、地球から、金星の軌道に、接線を引きます。")
        self.play(*self.ask_lines(col, "① 地球から金星の軌道に接線を引く", 18), Create(l_east), Create(l_west), run_time=1.2)
        self.sync(0.2)
        # 地球から太陽方向(真上)と接線のなす角
        ang = Arc(radius=0.9, start_angle=PI / 2, angle=math.acos(np.dot(u, UP)) * (1 if u[0] < 0 else -1), arc_center=e, color=th.WARN, stroke_width=5)
        lab = T(f"最大離角 約{m['book_max_elong']}°", th.SIZE_NOTE, th.WARN).move_to(e + v3(0.0, -0.62))
        self.say("接線と、太陽の向きとの角を、最大離角といいます。約47度です。", "せっせんと、たいようの むきとの かくを、さいだい りかくと いいます。やく よんじゅうなな どです。")
        self.play(Create(ang), FadeIn(lab), run_time=0.9)
        self.sync(0.3)
        # discs & markers
        marks, discs = {}, {}
        cols = {"A": 0.0, "B": 0.0, "C": 0.0}
        ys = {"A": 1.75, "B": 0.55, "C": -1.0}
        for k in "ABCD":
            marks[k] = VGroup(v.venus_mark(phis[k]), T(k, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(polar(v.c, VS * A.VENUS_A + 0.3, phis[k])))
        for k in "ABC":
            i = info[k]
            d = venus_disc(i, min(0.3 * i["size"], 0.95), [6.0, ys[k], 0])
            discs[k] = VGroup(d, T(k, th.SIZE_NOTE, th.WARN, weight="BOLD").move_to([4.95, ys[k], 0]))
        steps = [("A", "A：接点（最大離角）→ 半月", "接点の位置Aの金星は、半月に見えます。地球から見て、ちょうど半分が光ります。"),
                 ("B", "B：Aより遠い → 欠けが小さく、小さく見える", "Aより遠いBは、半月より、欠け方が小さく、小さく見えます。"),
                 ("C", "C：Aより近い → 欠けが大きく、大きく見える", "Aより近いCは、半月より、欠け方が大きく、大きく見えます。")]
        for k, txt, sy in steps:
            self.say(sy)
            self.play(*self.ask_lines(col, txt, 18), FadeIn(marks[k]), FadeIn(discs[k]), run_time=1.0)
            self.sync(0.3)
        self.say("そして、地球と太陽を通る直線上のDは、見えません。")
        self.play(*self.ask_lines(col, "② 地球と太陽を通る直線上 D：見えない", 18), Create(sline), FadeIn(marks["D"]), run_time=1.0)
        self.sync(0.3)
        self.say("金星は、いつも、太陽がある側が、光って見えます。")
        self.play(*[Indicate(discs[k][0], color=th.VENUS, scale_factor=1.1) for k in "ABC"], run_time=1.0)
        self.sync(0.5)
        self.play(*[FadeOut(x) for x in (col.items, v.group, em, el, sl, l_east, l_west, ang, lab, sline, *marks.values(), *discs.values())], run_time=0.5)

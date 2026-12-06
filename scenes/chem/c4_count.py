from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib.chem_fixed import Slots
from lib import theme as th
from lib.text import T, M
from model import chem as C

YEL, GRN, BLU = "#F2D64B", "#6FBF73", "#4C7BEA"
COL = {"黄": YEL, "緑": GRN, "青": BLU}


def status(h, oh, extra=None):
    """左カラムの状態表示。h, oh は model の個数。"""
    nt = C.nature(h, oh)
    tc = {"酸性": th.NG, "中性": th.OK, "アルカリ性": th.HINT}[nt]
    rows = [M(f"H<sup>+</sup>：{h}個", th.SIZE_BODY, "#FF8A8A"), M(f"OH<sup>−</sup>：{oh}個", th.SIZE_BODY, "#8FB5FF")]
    if extra:
        rows.append(extra)
    why = {"酸性": "H⁺が余る → 酸性", "中性": "どちらも0 → 中性", "アルカリ性": "OH⁻が余る → アルカリ性"}[nt]
    rows.append(T(why, th.SIZE_BODY, tc, weight="BOLD"))
    return VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([-4.5, 0.2, 0]).align_to([-6.7, 0, 0], LEFT)


class C4Count(ChemScene):
    """HCl ＋ NaOH：加えるたびにイオンの数がどう変わるか（p.65 ▼6）。"""

    def construct(self):
        self.goal_screen("化学 第4章", "中和とイオンの数", "今日のゴール：イオンの数で液の性質を言い当てる",
                         "第四章は、中和とイオンの数です。ビーカーの中のイオンを数えて、酸性か中性かアルカリ性かを、言い当てましょう。")
        self.title("塩酸に水酸化ナトリウム水溶液を加える")
        b = Beaker(8.6, 4.5, 0.8, color=YEL, opacity=0.5).move_to([2.4, -0.2, 0])
        sl = Slots(b, 5, 1.7, scale=1.45, y_pad=0.85)
        g0 = sl.fill([("H+", 0, 0), ("H+", 1, 0), ("Cl-", 2, 0), ("Cl-", 3, 0)])
        assert sl.counts() == {k: v for k, v in C.mix_hcl_naoh(2, 0).items() if v and k != "H2O"}
        st = status(2, 0)
        self.say("塩酸は、H⁺ が二個と、Cl⁻ が二個です。酸性なので、BTB溶液は黄色です。")
        self.play(FadeIn(b), FadeIn(g0), FadeIn(st), run_time=1.2)
        self.sync()
        steps = [(0, "水酸化ナトリウム水溶液を、一回目加えます。Na⁺ と OH⁻ が一個ずつ入ります。OH⁻ は H⁺ と結びついて、水になります。"),
                 (1, "二回目を加えます。OH⁻ がもう一個の H⁺ と結びついて、水になりました。"),
                 (2, "三回目を加えます。もう結びつく H⁺ はないので、OH⁻ は余ります。")]
        for k, sd in steps:
            rest = self.say_first(sd)
            n = k + 1
            if k == 0:
                na, a1 = sl.drop("Na+", 4, 0)
                oh, a2 = sl.drop("OH-", 0, 1)
            elif k == 1:
                na, a1 = sl.drop("Na+", 4, 1)
                oh, a2 = sl.drop("OH-", 1, 1)
            else:
                na, a1 = sl.drop("Na+", 3, 1)
                oh, a2 = sl.drop("OH-", 2, 1)
            self.add(na, oh)
            self.play(a1, a2, run_time=1.3)
            if k < 2:
                self.say_rest(rest)
                ap, fu, w = sl.merge(k, 0, k, 1, "H2O")
                self.play(ap)
                self.play(fu)
            else:
                self.say_rest(rest)
            exp = C.mix_hcl_naoh(2, n)
            got = sl.counts()
            assert got == {kk: v for kk, v in exp.items() if v}, (got, exp)
            new_st = status(exp["H+"], exp["OH-"])
            newcol = COL[C.btb_color(exp["H+"], exp["OH-"])]
            self.play(FadeOut(st), FadeIn(new_st), b.liquid_anim(color=newcol, opacity=0.5), run_time=1.0)
            st = new_st
            self.sync()
        self.rule_screen(["m:H<sup>+</sup> ＞ OH<sup>−</sup> → 酸性　　H<sup>+</sup> ＝ OH<sup>−</sup> → 中性", "m:H<sup>+</sup> ＜ OH<sup>−</sup> → アルカリ性"],
                         "H⁺ の方が多ければ酸性、同じなら中性、OH⁻ の方が多ければアルカリ性です。混ぜる前の、イオンの数で決まります。", px=th.SIZE_BODY - 2)


class C4Ba(ChemScene):
    """H₂SO₄ ＋ Ba(OH)₂：沈殿ができる中和（p.65 ▼6）。"""

    def construct(self):
        self.title("硫酸に水酸化バリウム水溶液を加える")
        b = Beaker(9.0, 4.6, 0.8, color=YEL, opacity=0.5).move_to([2.3, -0.2, 0])
        sl = Slots(b, 6, 1.7, scale=1.05, y_pad=0.9)
        g0 = sl.fill([("H+", 0, 0), ("H+", 1, 0), ("SO4 2-", 2, 0), ("H+", 3, 0), ("H+", 4, 0), ("SO4 2-", 5, 0)])
        base = lambda ex: M("BaSO<sub>4</sub>（沈殿）：{}個".format(ex), th.SIZE_BODY, "#F2F4F8")

        def stat(a, bb):
            d = C.mix_h2so4_baoh2(a, bb)
            return status(d["H+"], d["OH-"], base(d["BaSO4"])), d
        st, d0 = stat(2, 0)
        assert sl.counts() == {k: v for k, v in d0.items() if v and k not in ("H2O", "BaSO4")}
        self.say("硫酸は、H⁺ が四個と、SO₄²⁻ が二個です。")
        self.play(FadeIn(b), FadeIn(g0), FadeIn(st), run_time=1.2)
        self.sync()
        plans = [
            ("水酸化バリウムを一回目加えます。Ba²⁺ は SO₄²⁻ と、二個の OH⁻ は H⁺ と結びつきます。",
             [("Ba2+", 2, 1), ("OH-", 1, 1), ("OH-", 3, 1)], [((2, 0), (2, 1), "BaSO4"), ((1, 0), (1, 1), "H2O"), ((3, 0), (3, 1), "H2O")]),
            ("二回目です。残りの H⁺ と SO₄²⁻ も、同じように結びつきます。",
             [("Ba2+", 5, 1), ("OH-", 4, 1), ("OH-", 0, 1)], [((5, 0), (5, 1), "BaSO4"), ((4, 0), (4, 1), "H2O"), ((0, 0), (0, 1), "H2O")]),
            ("三回目です。結びつく相手がないので、Ba²⁺ と OH⁻ が余ります。", [("Ba2+", 2, 1), ("OH-", 1, 1), ("OH-", 3, 1)], []),
        ]
        for i, (sd, drops, merges) in enumerate(plans):
            rest = self.say_first(sd)
            ms, an = [], []
            for kind, c, r in drops:
                m, a = sl.drop(kind, c, r)
                ms.append(m)
                an.append(a)
            self.add(*ms)
            self.play(*an, run_time=1.3)
            self.say_rest(rest)
            for p1, p2, prod in merges:
                ap, fu, w = sl.merge(*p1, *p2, prod)
                self.play(ap)
                self.play(fu)
            d = C.mix_h2so4_baoh2(2, i + 1)
            got = sl.counts()
            assert got == {k: v for k, v in d.items() if v}, (got, d)
            new_st, _ = stat(2, i + 1)
            col = COL[C.btb_color(d["H+"], d["OH-"])]
            self.play(FadeOut(st), FadeIn(new_st), b.liquid_anim(color=col, opacity=0.5), run_time=1.0)
            st = new_st
            self.sync()
        self.rule_screen(["m:BaSO<sub>4</sub> 1個ができるとき、H<sub>2</sub>O は 2個できる", "m:H<sup>+</sup> と SO<sub>4</sub><sup>2−</sup> は 2：1 で減る"],
                         "硫酸バリウムが一個できるとき、水は二個できます。H⁺ と SO₄²⁻ は、二対一の割合で減ります。", px=th.SIZE_BODY - 2)


class C4Graph(ChemScene):
    """イオンの数の変化をグラフで見る（HCl に NaOH を加える）。"""

    def construct(self):
        self.title("イオンの数の変化をグラフにすると")
        P = Plot((-6.4, -1.5), 9.0, 4.2, (0, 4, 1), (0, 4, 1), xlabel="加えたNaOH水溶液（組）", ylabel="イオンの数（個）")
        self.say("塩酸に加えた水酸化ナトリウムの量と、イオンの数の関係を、グラフにします。")
        self.play(FadeIn(P), run_time=1.0)
        self.sync()
        xs = [0, 1, 2, 3, 4]
        lines = [("H+", "#FF6B6B", "H<sup>+</sup>", "H⁺ は 2個から減って、2組でゼロ"), ("Cl-", "#4FD18B", "Cl<sup>−</sup>", "Cl⁻ は変わらず 2個"),
                 ("Na+", "#FFA64D", "Na<sup>+</sup>", "Na⁺ は加えた分だけ増える"), ("OH-", "#5B9BFF", "OH<sup>−</sup>", "OH⁻ は 2組をこえてから増える")]
        legend = VGroup()
        for i, (k, col, mk_, sd) in enumerate(lines):
            pts = [(x, C.curve_hcl_naoh(2, x)[k]) for x in xs]
            ln = P.polyline([(float(x), float(y)) for x, y in pts], col, 7, dashed=(k == "Na+"))
            lab = VGroup(Circle(radius=0.17, stroke_width=0, fill_color=col, fill_opacity=1), M(mk_, th.SIZE_NOTE, th.TEXT)).arrange(RIGHT, buff=0.15)
            legend.add(lab)
            legend.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([5.4, 0.8, 0])
            self.say(sd)
            self.play(Create(ln), FadeIn(lab), run_time=1.6)
            self.sync()
        pk = P.dot(2, 0, th.WARN, 0.13)
        t = T("中和点：H⁺ と OH⁻ が ともに 0", th.SIZE_NOTE, th.OK).move_to([3.0, -1.2, 0]) if False else None
        self.say("H⁺ がゼロになる、二組のところが、ちょうど中和した点です。")
        self.play(FadeIn(pk, scale=2.0), Indicate(pk, color=th.WARN, scale_factor=2.0), run_time=1.5)
        self.sync(0.5)

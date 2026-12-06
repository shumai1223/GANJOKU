from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M
from model import chem as C

F = C.F


def g70(s):
    P = Plot((0.9, -1.7), 5.6, 3.9, (0, 25, 5), (0, 4, 1), xlabel="加えたBa(OH)₂(cm³)", ylabel="BaSO₄(g)")
    ln = P.polyline([(0, 0), (17.5, 2.8), (25, 2.8)], th.HINT, 7)
    da, db = P.dot(10, 1.6), P.dot(20, 2.8)
    ta = T("A", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(P.pt(10, 1.6) + UP * 0.45 + LEFT * 0.35)
    tb = T("B", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(P.pt(20, 2.8) + UP * 0.45)
    s.P = P
    return VGroup(P, ln, da, db, ta, tb)


class C5P70A(ChemScene):
    """入試課題5 問1（p.70）"""

    def construct(self):
        K = dict(kind="課題5", page="p.70")
        q0 = ["硫酸25cm³にBa(OH)₂を加え、", "BaSO₄の沈殿の質量を調べた。"]
        a, b = C.k5_ions_at(10), C.k5_ions_at(20)
        assert (a["H+"] > 0, a["SO4 2-"] > 0, a["OH-"] == 0, a["Ba2+"] == 0) == (True,) * 4
        assert (b["Ba2+"] > 0, b["OH-"] > 0, b["H+"] == 0, b["SO4 2-"] == 0) == (True,) * 4

        def ionsA(s, f):
            g = VGroup(ion("H+", 0.7), ion("SO4 2-", 0.7)).arrange(RIGHT, buff=0.15).move_to(s.P.pt(8.5, 0.4) + UP * 0.2)
            s.add(s.extra(g))
            return [FadeIn(g)]

        def ionsB(s, f):
            g = VGroup(ion("Ba2+", 0.7), ion("OH-", 0.7)).arrange(RIGHT, buff=0.15).move_to(s.P.pt(19.0, 1.4))
            s.add(s.extra(g))
            return [FadeIn(g)]
        self.sub(tag="問1(1)", q=q0 + ["A点・B点の水溶液中の", "イオンを化学式ですべて。"], sq="入試課題五。硫酸に水酸化バリウム水溶液を加えて、沈殿の質量を調べました。一問目。A点とB点の水溶液の中にあるイオンを、化学式で、すべて答えましょう。",
                 fig=g70, thk=9, think_prompt="折れ点より前か、後かを見ましょう。",
                 steps=[("A：折れ点の前（中和の途中）", "A点は、折れ点の前で、まだ中和の途中です。水酸化バリウムが足りません。"),
                        ("m:→ H<sup>+</sup> と SO<sub>4</sub><sup>2−</sup> が残る", "ですから、H⁺ と SO₄²⁻ が残っています。", ionsA),
                        ("B：折れ点の後（Ba(OH)₂が余る）", "B点は、折れ点の後で、水酸化バリウムが余っています。"),
                        ("m:→ Ba<sup>2+</sup> と OH<sup>−</sup> が残る", "H⁺ と SO₄²⁻ はなくなり、Ba²⁺ と OH⁻ が残ります。", ionsB)],
                 ans="m:A：H<sup>+</sup>, SO<sub>4</sub><sup>2−</sup>　B：Ba<sup>2+</sup>, OH<sup>−</sup>", sa="答えは、Aが H⁺ と SO₄²⁻、Bが Ba²⁺ と OH⁻ です。", **K)
        v = C.k5_neutral_volume()
        assert v == F(35, 2)

        def mark(s, f):
            ln = DashedLine(s.P.pt(17.5, 0), s.P.pt(17.5, 2.8), color=th.OK, stroke_width=4)
            d = s.P.dot(17.5, 2.8, th.OK, 0.14)
            s.add(s.extra(ln), s.extra(d))
            return [Create(ln), FadeIn(d)]
        self.sub(tag="問1(2)", q=q0 + ["硫酸25cm³と完全に中和した", "Ba(OH)₂は何cm³か。"], sq="二問目。硫酸二十五立方センチメートルと、完全に中和した水酸化バリウム水溶液は、何立方センチメートルでしょう。",
                 fig=g70, thk=8,
                 steps=[("沈殿が最大 2.8 g（折れ点）で中和", "沈殿の質量が、最大になる折れ点が、ちょうど完全に中和した点です。"),
                        ("5cm³ ごとに 0.8g → 1cm³ で 0.16g", "グラフから、五立方センチメートルで〇・八グラム。一立方センチメートルあたり、〇・一六グラムです。"),
                        ("2.8 ÷ 0.16 ＝ 17.5 cm³", "二・八わる〇・一六で、十七・五立方センチメートルです。", mark)],
                 ans="17.5 cm³", sa="答えは、十七・五立方センチメートルです。", **K)


class C5P70B(ChemScene):
    """入試課題5 問2（p.70）"""

    def construct(self):
        K = dict(kind="課題5", page="p.70")
        names = list("ABCDE")
        vol = [f"{float(x):.1f}" for x in C.K5_Q2_V_H2SO4]
        mass = [f"{float(x):.1f}" for x in C.K5_Q2_MASS]
        ans = ["3n/4", "5n/4", "7n/4", "2n", "2n"]
        for i in range(5):
            w = 2 * C.K5_Q2_MASS[i] / C.K5_Q2_MASS[3]          # 水 ＝ BaSO₄ の 2 倍、BaSO₄ ＝ n × 質量/2.4
            assert w == C.k5q2_water(i)

        def tab(s):
            rows = [[""] + names, ["硫酸(cm³)"] + vol, ["沈殿(g)"] + mass]
            g = grid_table(rows, [2.0, 0.9, 0.9, 0.9, 0.9, 0.9], 0.75, px=th.SIZE_NOTE, first_col_color=th.TEXT).move_to([3.7, 1.35, 0])
            n = T("Ba(OH)₂ 100cm³（Ba²⁺は n 個）に加える", th.SIZE_NOTE, th.MUTED).move_to([3.7, 2.9, 0])
            s.tb = g
            return VGroup(g, n)
        q0 = ["同じ濃さのBa(OH)₂ 100cm³に", "硫酸を加え、沈殿の質量を", "調べた。（表）"]
        self.sub(tag="問2(1)", q=q0 + ["Ba²⁺をn個とすると、A〜Eの", "中和でできた水は何個か。"], sq="二問目の一。Ba²⁺ が n 個の水酸化バリウム水溶液に、硫酸を加えたとき、AからEで、中和でできた水の分子は、それぞれ何個でしょう。nを使って答えます。",
                 fig=tab, thk=10, think_prompt="沈殿の質量から考えましょう。",
                 steps=[("m:最大 2.4g ＝ Ba<sup>2+</sup> n 個が全部沈殿", "沈殿は、最大二・四グラム。Ba²⁺ の n 個が、全部沈殿した量です。"),
                        ("m:BaSO<sub>4</sub> の数 ＝ n × 質量 ÷ 2.4", "沈殿の数は、質量に比例します。"),
                        ("m:水 ＝ BaSO<sub>4</sub> の 2倍", "水は、沈殿の二倍できます。"),
                        ("m:A 0.9÷2.4 ×2 ＝ 3n/4　B 5n/4", "A は、〇・九わる二・四、かける二で、四分の三 n。B は、四分の五 n です。"),
                        ("m:C 7n/4　D, E 2n（最大）", "C は四分の七 n。D と E は、最大の二 n で、変わりません。")],
                 ans="A 3n/4　B 5n/4　C 7n/4　D 2n　E 2n", sa="答えは、A が四分の三 n、B が四分の五 n、C が四分の七 n、D と E が二 n 個です。", wide=False, **K)
        ba, sa_ = C.k5q2_for_mass(F(288, 100))
        assert (ba, sa_) == (120, F(24, 5))
        self.sub(tag="問2(2)", q=["沈殿は最大2.4g。2.88gに", "するには、Ba(OH)₂を（①）cm³、", "硫酸を（②）cm³にする。", "（濃さは変えず、最低限の量）"], sq="二問目の二。沈殿を、最大の二・四グラムから、二・八八グラムにするには、水酸化バリウム水溶液を何立方センチメートルにして、硫酸を何立方センチメートル加えればよいでしょう。濃さは変えません。",
                 thk=10,
                 steps=[("2.88 ÷ 2.4 ＝ 1.2倍", "二・八八は、二・四の、一・二倍です。"),
                        ("m:BaSO<sub>4</sub> の最大量は Ba<sup>2+</sup> の量で決まる", "沈殿の最大量は、水酸化バリウムの量で決まります。"),
                        ("① 100 × 1.2 ＝ 120 cm³", "水酸化バリウムは、百の一・二倍で、百二十立方センチメートル。"),
                        ("② 4.0 × 1.2 ＝ 4.8 cm³", "ちょうど中和する硫酸は、四の一・二倍で、四・八立方センチメートルです。")],
                 ans="① 120 cm³　② 4.8 cm³", sa="答えは、一が百二十立方センチメートル、二が四・八立方センチメートルです。", wide=True, **K)

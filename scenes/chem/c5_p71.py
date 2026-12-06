from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M
from model import chem as C

F = C.F
A_COL, B_COL = "#FFB04D", "#5CD6C2"


def g71(extra=()):
    def fig(s):
        P = Plot((0.9, -1.7), 5.6, 3.9, (0, 20, 5), (0, 30, 10), xlabel="塩酸の体積(cm³)", ylabel="NaOH水溶液(cm³)")
        la = P.polyline([(0, 0), (10, 20), (15, 30)], A_COL, 7)
        lb = P.polyline([(0, 0), (20, F(20, 3))], B_COL, 7)
        da, db = P.dot(5, 10, A_COL), P.dot(15, 5, B_COL)
        ta = T("塩酸A", th.SIZE_BODY, A_COL, weight="BOLD").move_to(P.pt(7.5, 25))
        tb = T("塩酸B", th.SIZE_BODY, B_COL, weight="BOLD").move_to(P.pt(16.5, 9))
        s.P = P
        return VGroup(P, la, lb, da, db, ta, tb)
    return fig


class C5P71(ChemScene):
    """入試課題6 酸・アルカリが完全に中和するときの体積の比（p.71）"""

    def construct(self):
        K = dict(kind="課題6", page="p.71")
        assert C.k6_ratio_q3() == F(5, 2)

        def bars(s):
            ra = Rectangle(width=4.0, height=0.7, stroke_width=0, fill_color=A_COL, fill_opacity=0.95).move_to([2.9, 1.2, 0]).align_to([0.8, 0, 0], LEFT)
            rb = Rectangle(width=1.6, height=0.7, stroke_width=0, fill_color=B_COL, fill_opacity=0.95).move_to([2.9, -0.5, 0]).align_to([0.8, 0, 0], LEFT)
            ta = T("塩酸A：NaOH 10cm³", th.SIZE_NOTE, th.TEXT).next_to(ra, UP, buff=0.15).align_to(ra, LEFT)
            tb = T("塩酸B：NaOH 4cm³", th.SIZE_NOTE, th.TEXT).next_to(rb, UP, buff=0.15).align_to(rb, LEFT)
            cap = T("どちらも塩酸 10cm³ を中和", th.SIZE_NOTE, th.MUTED).move_to([3.7, -1.7, 0])
            return VGroup(ra, rb, ta, tb, cap)
        self.sub(tag="問3", q=["濃さの異なる塩酸A,B 10cm³。", "A→NaOH 10cm³で中性。", "B→NaOH 4cm³で中性。", "Aの濃さはBの何倍か。"], sq="入試課題六。濃さの異なる塩酸AとB、それぞれ十立方センチメートルを、水酸化ナトリウム水溶液で中和します。Aは十立方センチメートル、Bは四立方センチメートルで中性になりました。Aの濃さは、Bの何倍でしょう。",
                 fig=bars, thk=8, think_prompt="考えてみましょう。",
                 steps=[("同じ体積 → 中和に必要な量 ∝ 濃さ", "塩酸の体積が同じなら、中和に必要な量は、濃さに比例します。"),
                        ("A : B ＝ 10 : 4", "必要な水酸化ナトリウムは、Aが十、Bが四です。"),
                        ("10 ÷ 4 ＝ 2.5 倍", "十わる四で、二・五倍です。")],
                 ans="2.5倍", sa="答えは、二・五倍です。", **K)
        q4 = ["図は、中性になるときの塩酸", "A,Bの体積とNaOH水溶液の", "体積の関係。"]
        assert C.k6_naoh_for(15, "A") == 30
        self.sub(tag="問4(1)", q=q4 + ["塩酸A 15cm³を完全に中和", "するNaOH水溶液は何cm³？"], sq="問四の一。塩酸A十五立方センチメートルを、完全に中和する水酸化ナトリウム水溶液は、何立方センチメートルでしょう。",
                 fig=g71(), thk=8,
                 steps=[("Aの点：(5, 10)、(10, 20)", "グラフから、Aは、塩酸五で十、塩酸十で二十です。"),
                        ("NaOH ＝ 塩酸 の 2倍", "水酸化ナトリウムは、塩酸の二倍の体積です。"),
                        ("15 × 2 ＝ 30 cm³", "十五かける二で、三十立方センチメートルです。", lambda s, f: [FadeIn(s.extra(s.P.dot(15, 30, th.OK, 0.15)))])],
                 ans="30 cm³", sa="答えは、三十立方センチメートルです。", **K)
        assert C.k6_conc_ratio_AB() == 6
        self.sub(tag="問4(2)", q=q4 + ["Aの濃さはBの何倍か。"], sq="二問目。Aの濃さは、Bの何倍でしょう。", fig=g71(), thk=9,
                 steps=[("A：NaOH ＝ 塩酸 × 2", "Aは、塩酸一に対して、水酸化ナトリウムが二です。"),
                        ("B：(15, 5) → NaOH ＝ 塩酸 × 1/3", "Bは、塩酸十五に対して五ですから、三分の一です。"),
                        ("濃さの比 ＝ 2 ÷ 1/3 ＝ 6", "同じ体積の塩酸を中和する量の比が、濃さの比です。二わる三分の一で、六倍です。")],
                 ans="6倍", sa="答えは、六倍です。", **K)
        assert C.k6_q4_3() == 10
        self.sub(tag="問4(3)", q=["塩酸A 10cm³に蒸留水10cm³を", "加え、濃さを1/2にした。", "この塩酸10cm³を完全に", "中和するNaOH水溶液は？"], sq="三問目。塩酸A十立方センチメートルに、蒸留水十立方センチメートルを加えて、濃さを二分の一にしました。この塩酸十立方センチメートルを、完全に中和する水酸化ナトリウム水溶液は、何立方センチメートルでしょう。",
                 fig=g71(), thk=10, think_prompt="薄めた液の濃さに注意しましょう。",
                 steps=[("薄めた液の濃さ ＝ A の 1/2", "薄めた液は、Aの二分の一の濃さです。"),
                        ("Aなら 10cm³ に NaOH 20cm³", "もしAのままなら、十立方センチメートルに、水酸化ナトリウム二十です。"),
                        ("濃さ 1/2 → 20 × 1/2 ＝ 10 cm³", "濃さが二分の一ですから、二十の二分の一で、十立方センチメートルです。")],
                 ans="10 cm³", sa="答えは、十立方センチメートルです。", **K)
        assert C.k6_q4_4() == F(3, 5)
        self.sub(tag="問4(4)", q=["塩酸B 15cm³にH⁺がn個。", "NaOH水溶液3cm³中の", "OH⁻は何個か。"], sq="四問目。塩酸B十五立方センチメートルに含まれる H⁺ を n 個とします。水酸化ナトリウム水溶液三立方センチメートルに含まれる OH⁻ は、何個でしょう。",
                 fig=g71(), thk=10,
                 steps=[("B 15cm³ は NaOH 5cm³ で中和", "グラフから、B十五立方センチメートルは、水酸化ナトリウム五立方センチメートルで中和します。", lambda s, f: [FadeIn(s.extra(s.P.dot(15, 5, th.OK, 0.15)))]),
                        ("m:H<sup>+</sup> n個 ＝ OH<sup>−</sup> n個 ＝ NaOH 5cm³", "このとき、H⁺ と OH⁻ は、同じ n 個です。五立方センチメートルに、OH⁻ が n 個。"),
                        ("m:3cm³ ならば n × 3/5", "三立方センチメートルなら、五分の三で、五分の三 n 個です。")],
                 ans="m:3n/5 個", sa="答えは、五分の三 n 個です。", **K)


class C5P71a(C5P71):
    """C5P71 前半（長いので分割）。"""
    SUB_RANGE = (0, 2)


class C5P71b(C5P71):
    """C5P71 後半。"""
    SUB_RANGE = (2, 99)

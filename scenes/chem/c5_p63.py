from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M
from model import chem as C

F = C.F
BLU = "#4C7BEA"


def beaker_fig(counts_left, level_right, counts_right, cap_left="図1", cap_right="図2"):
    """図1（元のビーカー）と、答えを入れる図2。counts_right は答えのイオン（最初は見えない）。"""
    def fig(s):
        b1 = Beaker(3.0, 3.6, 0.8, color=BLU, opacity=0.45).move_to([1.95, -0.1, 0])
        i1 = IonBeaker(b1, cell=1.1, scale=1.2)
        g1 = i1.fill(counts_left)
        b2 = Beaker(3.0, 3.6, level_right, color=BLU, opacity=0.45).move_to([5.3, -0.1, 0])
        i2 = IonBeaker(b2, cell=1.1, scale=1.2)
        g2 = i2.fill(counts_right)
        g2.set_opacity(0.0)
        s.ans_ions = g2
        l1 = T(cap_left, th.SIZE_BODY, th.TEXT).move_to([1.95, 2.05, 0])
        l2 = T(cap_right, th.SIZE_BODY, th.TEXT).move_to([5.3, 2.05, 0])
        ar = T("→", th.SIZE_BODY, th.MUTED).move_to([3.62, -0.1, 0])
        return VGroup(b1, g1, b2, g2, l1, l2)
    return fig


def reveal(s, f):
    return [FadeIn(s.ans_ions)] + [m.animate.set_opacity(1.0) for m in s.ans_ions]


def graph(s):
    P = Plot((0.9, -1.7), 5.6, 3.9, (0, 0.5, 0.1), (0, 500, 100), xlabel="Mgの質量(g)", ylabel="水素(cm³)", xtick_fmt=lambda v: f"{v:.1f}")
    ln = P.polyline([(0, 0), (0.3, 300), (0.5, 300)], th.HINT, 7)
    d = P.dot(0.3, 300)
    t = T("塩酸12cm³", th.SIZE_NOTE, th.HINT).move_to(P.pt(0.4, 300) + DOWN * 0.45)
    s.P = P
    return VGroup(P, ln, d, t)


class C5P63A(ChemScene):
    """入試課題3 体積・濃さとイオンの数（p.63）"""

    def construct(self):
        K = dict(kind="課題3", page="p.63")
        h = C.scale_ions(2, F(1, 2))
        t = C.scale_ions(2, 1, F(3, 2))
        assert (h, t) == (1, 3)
        self.sub(tag="問1①", q=["図1：NaOH水溶液に", "Na⁺ 2個、OH⁻ 2個。", "濃さはそのまま、体積を", "1/2にした（図2）。", "Na⁺、OH⁻は何個か。"], sq="入試課題三。図一の水酸化ナトリウム水溶液には、Na⁺ が二個、OH⁻ が二個あります。濃さはそのままで、体積を二分の一にした図二では、それぞれ何個でしょう。",
                 fig=beaker_fig({"Na+": 2, "OH-": 2}, 0.4, {"Na+": 1, "OH-": 1}), thk=7, think_prompt="考えてみましょう。",
                 steps=[("濃さが一定 → 数は体積に比例", "濃さが同じなら、イオンの数は、体積に比例します。"),
                        ("2個 × 1/2 ＝ 1個", "体積が二分の一ですから、二個かける二分の一で、一個ずつです。", reveal)],
                 ans="m:Na<sup>+</sup> 1個、OH<sup>−</sup> 1個", sa="答えは、Na⁺ が一個、OH⁻ が一個です。", **K)
        self.sub(tag="問1②", q=["体積はそのまま、濃さを", "1.5倍にした（図3）。", "Na⁺、OH⁻は何個か。"], sq="次に、体積はそのままで、濃さを一・五倍にした図三では、それぞれ何個でしょう。",
                 fig=beaker_fig({"Na+": 2, "OH-": 2}, 0.8, {"Na+": 3, "OH-": 3}, cap_right="図3"), thk=7,
                 steps=[("体積が一定 → 数は濃さに比例", "体積が同じなら、イオンの数は、濃さに比例します。"),
                        ("2個 × 1.5 ＝ 3個", "二個かける一・五で、三個ずつです。", reveal)],
                 ans="m:Na<sup>+</sup> 3個、OH<sup>−</sup> 3個", sa="答えは、Na⁺ が三個、OH⁻ が三個です。", **K)


class C5P63B(ChemScene):
    """入試課題4 マグネシウムと塩酸（p.63）"""

    def construct(self):
        K = dict(kind="課題4", page="p.63")
        h1 = C.h2_volume(18, F(1, 2))                      # Mg は十分
        assert h1 == 450
        v2, h2 = C.hcl_for_mg(F(3, 10), 3), C.h2_volume(C.hcl_for_mg(F(3, 10), 3), F(3, 10), 3)
        assert (v2, h2) == (4, 300)
        q0 = ["塩酸12cm³にMgを入れる。", "H₂の体積は図のグラフ。"]

        def add_line(s, f):
            ln = s.P.polyline([(0, 0), (0.45, 450), (0.5, 450)], th.WARN, 6, dashed=True)
            d = s.P.dot(0.45, 450, th.WARN)
            lab = T("18cm³", th.SIZE_NOTE, th.WARN).move_to(s.P.pt(0.5, 450) + UP * 0.35 + LEFT * 0.4)
            s.add(s.extra(ln), s.extra(d), s.extra(lab))
            return [Create(ln), FadeIn(d), FadeIn(lab)]
        self.sub(tag="問2(1)", q=q0 + ["同じ濃さの塩酸18cm³に", "Mgを十分入れた。H₂は？"], sq="入試課題四。塩酸十二立方センチメートルにマグネシウムを入れたときの、水素の体積が、グラフです。一問目。同じ濃さの塩酸十八立方センチメートルに、マグネシウムを十分入れると、水素は何立方センチメートルでしょう。",
                 fig=graph, thk=8, think_prompt="考えてみましょう。",
                 steps=[("12cm³ → 水素は 300 cm³（グラフ）", "十二立方センチメートルでは、グラフの最大の、三百立方センチメートルです。"),
                        ("18 ÷ 12 ＝ 1.5倍 → H⁺ も 1.5倍", "濃さが同じなので、体積が一・五倍なら、H⁺ も一・五倍です。"),
                        ("300 × 1.5 ＝ 450 cm³", "水素も一・五倍で、四百五十立方センチメートルです。", add_line)],
                 ans="450 cm³", sa="答えは、四百五十立方センチメートルです。", **K)

        def hl(s, f):
            d = Indicate(s.P.dot(0.3, 300, th.OK, 0.16), color=th.OK, scale_factor=2.0)
            return [d]
        self.sub(tag="問2(2)", q=q0 + ["濃さ3倍の塩酸に、Mg 0.30g", "を入れ、全部反応させる。", "塩酸の体積とH₂の体積は？"], sq="二問目。濃さが三倍の塩酸に、マグネシウム〇・三グラムを入れて、全部反応させます。必要な塩酸の体積と、発生する水素の体積は、それぞれいくつでしょう。",
                 fig=graph, thk=9,
                 steps=[("Mg 0.30g は 元の塩酸 12cm³ とちょうど反応", "グラフの折れ点から、〇・三グラムのマグネシウムは、元の濃さの塩酸十二立方センチメートルと、ちょうど反応します。", hl),
                        ("濃さ3倍 → 必要な体積は 1/3", "濃さが三倍なら、必要な体積は三分の一です。"),
                        ("12 ÷ 3 ＝ 4 cm³", "十二わる三で、四立方センチメートルです。"),
                        ("H₂ は Mg の量で決まる → 300 cm³", "水素の体積は、反応するマグネシウムの量で決まります。同じ〇・三グラムなので、三百立方センチメートルです。")],
                 ans="塩酸 4 cm³、水素 300 cm³", sa="答えは、塩酸が四立方センチメートル、水素が三百立方センチメートルです。", **K)


class C5End(ChemScene):
    def construct(self):
        self.xo([("m:濃さ3倍の塩酸なら、水素も3倍できる", "m:水素はMgの量が上限。塩酸は 1/3 の体積で足りる"),
                 ("m:体積2倍で、イオンの数は4倍になる", "m:濃さが一定なら、体積に比例（2倍）"),
                 ("m:グラフの折れ点の後も、反応が続く", "m:折れ点は、片方がなくなった点")],
                "間違いやすい点です。水素の量は、足りない方で決まります。濃さを三倍にしたら、必要な体積は三分の一です。")
        self.summary_screen(["イオンの数 ＝ 体積 × 濃さ に比例", "水素の体積は、反応するH⁺の数に比例（Mgは十分）", "BaSO₄が1個できると、H₂Oは2個",
                             "ちょうど中和する体積の比は、濃さが同じなら一定"],
                            "まとめです。イオンの数は、体積と濃さに比例します。水素の体積は、反応する水素イオンの数に比例します。中和する体積の比は、濃さが同じなら一定です。")

from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M
from model import chem as C

F = C.F


def table_fig(s):
    a = C.p69_analysis()
    rows = [["", "A", "B", "C", "D", "E"],
            ["P(cm³)"] + [f"{int(v)}" for v in C.P69_P_CM3],
            ["Mgの残り(g)"] + [f"{float(r):.2f}" for r in C.P69_REMAIN_G]]
    g = grid_table(rows, [2.4, 0.8, 0.8, 0.8, 0.8, 0.8], 0.75, px=th.SIZE_NOTE, first_col_color=th.TEXT).move_to([3.7, 1.2, 0])
    n = T("Q（5cm³）を加え、Mg 0.10g を入れた", th.SIZE_NOTE, th.MUTED).move_to([3.7, 2.45, 0])
    s.tb = g
    return VGroup(g, n)


def mini(letter, pts, correct=False):
    w, h = 1.8, 1.25
    o = np.array([0.0, 0.0, 0.0])
    ax = VGroup(Line(o, o + RIGHT * w, stroke_color=th.TEXT, stroke_width=3), Line(o, o + UP * h, stroke_color=th.TEXT, stroke_width=3))
    ln = VMobject(stroke_color=th.HINT, stroke_width=6, fill_opacity=0)
    ln.set_points_as_corners([o + np.array([w * x, h * y, 0]) for x, y in pts])
    lab = T(letter, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(o + np.array([-0.3, h, 0]))
    g = VGroup(ax, ln, lab)
    return g


def graphs_fig(s):
    opts = [("ア", [(0, .6), (1, .6)]), ("イ", [(0, 0), (1, 1)]), ("ウ", [(0, 1), (1, 0)]),
            ("エ", [(0, 0), (.6, .8), (1, .8)]), ("オ", [(0, .35), (.5, .35), (1, 1)]), ("カ", [(0, .8), (.5, 0), (1, .8)])]
    cells = []
    for i, (l, pts) in enumerate(opts):
        m = mini(l, pts)
        m.move_to([1.55 + 2.05 * (i % 3), 1.5 - 2.0 * (i // 3), 0])
        cells.append(m)
    s.gcells = cells
    cap = T("横軸：Qを加えた量　縦軸：Cl⁻の数", th.SIZE_NOTE, th.MUTED).move_to([3.6, -2.35, 0])
    return VGroup(*cells, cap)


def order_fig(s):
    opts = ["ア N1>N2>N3", "イ N1>N3>N2", "ウ N2>N1>N3", "エ N2>N3>N1", "オ N3>N1>N2", "カ N3>N2>N1"]
    g = VGroup(*[T(o, th.SIZE_BODY, th.TEXT) for o in opts]).arrange_in_grid(rows=3, cols=2, col_alignments="ll", buff=(0.5, 0.4)).move_to([3.6, 1.0, 0])
    cap = T("H⁺の数は、P 1cm³分を 1 として数える", th.SIZE_NOTE, th.MUTED).move_to([3.6, -0.7, 0])
    s.opts = VGroup(g, cap)
    return s.opts


def bars(s, f):
    a = C.p69_analysis()
    n3 = a["x_cm3"]
    n1 = a["k_g_per_cm3"] * (n3 - 1) - C.P69_MG_G
    n1 = n1 / a["k_g_per_cm3"]                  # P の 1cm³ 分を 1 とした H⁺ の数
    n2 = F(0)
    assert (n1, n2, n3) == (F(1, 3), F(0), F(14, 3))
    vals = [("N1", n1), ("N2", n2), ("N3", n3)]
    base = -1.9
    unit = 3.4 / float(n3)
    out = []
    for i, (nm, v) in enumerate(vals):
        x = 1.8 + 1.9 * i
        r = Rectangle(width=1.0, height=max(float(v) * unit, 0.03), stroke_width=0, fill_color="#FF6B6B", fill_opacity=0.95)
        r.move_to([x, base + r.height / 2, 0])
        t = T(nm, th.SIZE_NOTE, th.TEXT).move_to([x, base - 0.35, 0])
        vv = M({"N1": "1/3", "N2": "0", "N3": "14/3"}[nm], th.SIZE_NOTE, th.WARN).move_to([x, base + r.height + 0.35, 0])
        out += [r, t, vv]
    base_line = Line([0.8, base, 0], [6.6, base, 0], stroke_color=th.TEXT, stroke_width=3)
    grp = VGroup(base_line, *out)
    s.add(s.extra(grp))
    return [FadeOut(s.opts), FadeIn(grp)]


class C4P69(ChemScene):
    """練習問題5 中和と金属の反応・イオン数の変化（p.69）"""

    def construct(self):
        K = dict(kind="練習5", page="p.69")
        a = C.p69_analysis()
        assert a["k_g_per_cm3"] == F(3, 100) and a["x_cm3"] == F(14, 3)
        q0 = ["P, Qは塩酸かNaOH水溶液の", "どちらか。A〜EにP 1〜5cm³、", "Q 5cm³を加えてMg 0.10gを", "入れた。（表）"]
        self.sub(tag="(1)", q=q0 + ["Pは塩酸か、NaOH水溶液か。"], sq="練習五。PとQは、うすい塩酸か、うすい水酸化ナトリウム水溶液の、どちらかです。Pを一から五立方センチメートル入れた試験管に、Qを五立方センチメートル加え、マグネシウムを入れました。一問目。Pは、塩酸でしょうか、水酸化ナトリウム水溶液でしょうか。",
                 fig=table_fig, thk=8, think_prompt="表の変化に注目しましょう。",
                 steps=[("Pが増える → 残るMgが増える", "Pが増えるほど、残るマグネシウムが、増えています。", lambda s, f: [Create(s.extra(SurroundingRectangle(VGroup(*[s.tb.cells[2][j] for j in range(1, 6)]), color=th.OK, buff=0.1, stroke_width=5)))]),
                        ("Mg を溶かすのは H⁺", "マグネシウムを溶かすのは、酸の H⁺ です。"),
                        ("Pが増える → H⁺ が減る", "Pが増えるほど H⁺ が減るので、Pは H⁺ を打ち消す、アルカリです。")],
                 ans="NaOH水溶液", sa="答えは、水酸化ナトリウム水溶液です。Pが多いほど、H⁺ が減って、Mgが残るからです。", wide=False, **K)
        self.sub(tag="(2)", q=["Bに、Qを少しずつ加える。", "B中の塩化物イオンの数の", "変化を表すグラフは？", "ア〜カから選ぶ。"], sq="二問目。試験管Bに、Qを少しずつ加えるとき、Bの中の塩化物イオンの数の変化を表すグラフを、アからカから選びましょう。",
                 fig=graphs_fig, thk=8,
                 steps=[("Q ＝ 塩酸 → Cl⁻ を加えることになる", "Qは塩酸なので、加えるたびに、塩化物イオンが入ってきます。"),
                        ("Cl⁻ は反応しない → 消えない", "塩化物イオンは、反応しないので、減りません。"),
                        ("Bに最初 Cl⁻ はない → 原点から直線", "はじめ、Bには塩化物イオンがありません。加えた分だけ、直線で増えます。", lambda s, f: [Create(s.extra(SurroundingRectangle(s.gcells[1], color=th.OK, buff=0.12, stroke_width=5)))])],
                 ans="イ", sa="答えは、イです。", **K)
        self.sub(tag="(3)", q=["気体が出なくなった後の、", "A中のH⁺の数をN1、E中を", "N2、Q 5cm³中をN3とする。", "大小の関係は？"], sq="三問目。気体が発生しなくなったあとの、Aの水溶液中の H⁺ の数を N1、Eの H⁺ の数を N2、Q五立方センチメートルの中の H⁺ の数を N3とします。大小の関係は、どれでしょう。",
                 fig=order_fig, thk=10, think_prompt="N1, N2, N3 を順に求めましょう。",
                 steps=[("Eは Mg が残り、気体が出ない → N2 ＝ 0", "Eは、Mgが全部残って、気体が出ていません。H⁺ はないので、N2 は、ゼロです。"),
                        ("m:Q 5cm³中の H<sup>+</sup> ＝ N3 ＝ 14/3", "Q五立方センチメートルの H⁺ は、表から、Pの三分の十四立方センチメートル分です。これが N3 です。"),
                        ("m:A：H<sup>+</sup> 11/3 − Mg分 10/3 ＝ 1/3", "Aは、H⁺ が三分の十一あり、Mgが使った分が三分の十なので、三分の一が残ります。これが N1 です。", bars),
                        ("m:N3 ＞ N1 ＞ N2", None)],
                 ans="オ（N3 ＞ N1 ＞ N2）", sa="答えは、オです。", **K)

        def ans4(s, f):
            return []
        self.sub(tag="(4)", q=["Aに、Mg 0.10gをさらに", "加え、十分に時間がたった。", "残ったMgは何gか。"], sq="四問目。試験管Aに、マグネシウム〇・一グラムをさらに加えて、十分に時間がたちました。残ったマグネシウムは、何グラムでしょう。", thk=9,
                 steps=[("m:Aに残る H<sup>+</sup> ＝ 1/3", "Aには、H⁺ が三分の一残っています。"),
                        ("m:1/3 × 0.03g ＝ 0.01g が溶ける", "Pの一立方センチメートル分で、マグネシウム〇・〇三グラムですから、三分の一なら、〇・〇一グラム溶けます。"),
                        ("0.10 − 0.01 ＝ 0.09 g", "加えたのは〇・一グラムなので、残るのは、〇・〇九グラムです。")],
                 ans="0.09 g", sa="答えは、〇・〇九グラムです。", **K)


class C4End(ChemScene):
    def construct(self):
        self.xo([("m:中和すると Cl<sup>−</sup> も Na<sup>+</sup> も消える", "m:消えるのは H<sup>+</sup> と OH<sup>−</sup> だけ"),
                 ("m:ちょうど中和した液は、いつも電流が流れる", "m:BaSO<sub>4</sub> の沈殿ができると、流れない"),
                 ("m:グラフの折れ点は、加えた量が同じ所とは限らない", "m:折れ点＝ H<sup>+</sup> と OH<sup>−</sup> が同数")],
                "間違いやすい点です。中和で消えるのは、水素イオンと水酸化物イオンだけです。硫酸バリウムの沈殿ができると、イオンが減って電流は流れません。")
        self.summary_screen(["m:H<sup>+</sup> ＞ OH<sup>−</sup> 酸性、＝ 中性、＜ アルカリ性", "m:H<sup>+</sup> ＋ OH<sup>−</sup> → H<sub>2</sub>O で 1個ずつ減る",
                             "m:BaSO<sub>4</sub> 1個で H<sub>2</sub>O は 2個", "反応しない Cl⁻ や Na⁺ の数は変わらない"],
                            "まとめです。イオンの数を数えれば、酸性か中性かアルカリ性か分かります。結びつくのは一個ずつで、反応しないイオンは変わりません。")

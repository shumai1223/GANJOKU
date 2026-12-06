from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M
from model import chem as C
from scenes.chem.c6_common import *
from scenes.chem.c6_q100_101 import merge_fig, do_merge, ppt_fig, hand_icons104

F = C.F


def crystals104(s):
    prism = Polygon([-0.55, -0.3, 0], [-0.2, -0.55, 0], [0.5, -0.4, 0], [0.6, 0.2, 0], [0.25, 0.5, 0], [-0.5, 0.35, 0]).set_stroke("#9AA6BF", 3).set_fill("#EDEFF5", 0.85)
    prism.scale(1.7)
    items = [("ア", plate_crystal(1.5)), ("イ", prism), ("ウ", octa_crystal(1.5)), ("エ", cube_crystal(1.5))]
    g = VGroup()
    for i, (lab, cr) in enumerate(items):
        x, y = 2.1 + 3.3 * (i % 2), 1.2 - 2.5 * (i // 2)
        cr.move_to([x + 0.5, y, 0])
        g.add(VGroup(cr, T(lab, th.SIZE_BODY, th.TEXT, weight="BOLD").move_to([x - 1.0, y + 0.5, 0])))
    s.cr = g
    return g


def drip_fig(s):
    """資料の図：ビーカーのNaOH水溶液にこまごめピペットで塩酸を1滴ずつ。ガラス棒でかき混ぜる。"""
    b = Beaker(4.4, 3.4, 0.6, color=BLU, opacity=0.65).move_to([2.9, -0.5, 0])
    rod = Line([1.0, -1.9, 0], [2.0, 1.5, 0], stroke_color="#DCE6F5", stroke_width=7)
    pp = pipette(1.8).move_to([4.2, 2.0, 0])
    s.bk = b
    s.drop_start = np.array([4.2, 1.0, 0])
    t1 = T("ガラス棒", th.SIZE_NOTE, th.TEXT).move_to([1.2, 2.45, 0])
    t2 = T("うすい塩酸", th.SIZE_NOTE, th.TEXT).move_to([6.0, 2.45, 0])
    t3 = T("うすいNaOH水溶液", th.SIZE_NOTE, th.TEXT).move_to([3.4, -1.6, 0])
    return VGroup(b, rod, pp, t1, t2, t3)


def drip(s, f):
    d = droplet("#FFD0D0", r=0.12).move_to(s.drop_start)
    s.add(s.extra(d))
    return [AnimationGroup(Succession(d.animate.shift(DOWN * 1.2), FadeOut(d)), s.bk.liquid_anim(color=GRN), lag_ratio=0.3, run_time=1.8)]


class C6Q104A(ChemScene):
    """PDF 問104（1）〜（5）（1学期期末）。"""

    def construct(self):
        K = dict(kind="問104", page="PDF p.9")
        intro = ["うすいNaOH水溶液10cm³に", "BTB溶液を加えると青色。", "うすい塩酸を少しずつ加えた。"]
        self.sub(tag="(1)", q=intro + ["緑色に変わったとき、何性から", "何性に変わったといえるか。"], sq="問百四です。うすい水酸化ナトリウム水溶液に、BTB溶液を加えると青色になりました。図のように、うすい塩酸を、少しずつ加えて緑色に変わったとき、何性から何性に変わったといえるでしょう。",
                 fig=drip_fig, thk=7,
                 steps=[("青色 ＝ アルカリ性", "はじめの青色は、アルカリ性です。"), ("緑色 ＝ 中性", "塩酸を加えて緑色になりました。緑色は、中性です。", drip)], ans="アルカリ性から中性", sa="答えは、アルカリ性から、中性です。", **K)
        self.sub(tag="(2)", q=["酸とアルカリが、たがいの性質を", "打ち消し合うことを何というか。"], sq="二問目。酸とアルカリが、たがいの性質を打ち消し合うことを、何というでしょう。", thk=4,
                 steps=[("酸 ＋ アルカリ → 打ち消し合う", "酸とアルカリが、打ち消し合う反応です。")], ans="中和", sa="答えは、中和です。", **K)
        self.sub(tag="(3)", q=["(2)の反応を、イオン式を", "用いて書く。"], sq="三問目。中和の反応を、イオン式を使って、書きましょう。", fig=merge_fig, thk=7,
                 steps=[("m:H<sup>+</sup> ＋ OH<sup>−</sup> → H<sub>2</sub>O", "水素イオンと水酸化物イオンが、結びついて、水になります。", do_merge)],
                 ans="m:H<sup>+</sup> ＋ OH<sup>−</sup> → H<sub>2</sub>O", sa="答えは、H⁺ ＋ OH⁻ → H₂O です。", **K)
        self.sub(tag="(4)", q=["緑色の水溶液を少量とり、水を", "蒸発させて、顕微鏡で見る。", "①ア〜エから1つ選ぶ。", "②この物質の名前を書く。"], sq="四問目。緑色になった水溶液を少し取って、水を蒸発させ、顕微鏡で見ます。見える物質を、アからエから選び、その物質名も書きましょう。",
                 fig=crystals104, thk=8,
                 steps=[("m:HCl ＋ NaOH → NaCl ＋ H<sub>2</sub>O", "できた塩は、塩化ナトリウムです。"),
                        ("塩化ナトリウムの結晶 ＝ 立方体 → エ", "塩化ナトリウムの結晶は、立方体の形で、エです。", lambda s, f: [Create(s.extra(SurroundingRectangle(s.cr[3], color=th.OK, buff=0.15, stroke_width=5)))])],
                 ans="① エ　② 塩化ナトリウム", sa="答えは、エ、塩化ナトリウムです。", **K)
        self.sub(tag="(5)", q=["アルカリの陽イオンと酸の陰イオンが", "結びついてできた物質を、", "一般に何というか。"], sq="五問目。アルカリの陽イオンと、酸の陰イオンが結びついてできた物質を、一般に何というでしょう。", thk=4,
                 steps=[("m:Na<sup>+</sup> ＋ Cl<sup>−</sup> → NaCl", "ナトリウムイオンと、塩化物イオンが結びついて、塩化ナトリウムができました。")], ans="塩（えん）", sa="答えは、塩です。", **K)


class C6Q104B(ChemScene):
    """PDF 問104（6）〜（9）。"""

    def construct(self):
        K = dict(kind="問104", page="PDF p.9")
        self.sub(tag="(6)", q=["この実験で起こった化学変化を、", "化学反応式で書く。"], sq="六問目。この実験で起こった化学変化を、化学反応式で書きましょう。", thk=6,
                 steps=[("m:HCl ＋ NaOH → NaCl ＋ H<sub>2</sub>O", "塩酸と水酸化ナトリウムから、塩化ナトリウムと水ができます。")],
                 ans="m:HCl ＋ NaOH → NaCl ＋ H<sub>2</sub>O", sa="答えは、HCl ＋ NaOH → NaCl ＋ H₂O です。", wide=True, **K)
        self.sub(tag="(7)", q=["うすい硫酸と水酸化バリウム水溶液を", "混ぜてできる(5)の物質は何か。"], sq="七問目。うすい硫酸と、水酸化バリウム水溶液を混ぜてできる、塩は何でしょう。", fig=ppt_fig, thk=6,
                 steps=[("m:H<sub>2</sub>SO<sub>4</sub> ＋ Ba(OH)<sub>2</sub> → BaSO<sub>4</sub> ＋ 2H<sub>2</sub>O", "硫酸の陰イオンと、バリウムイオンが結びつきます。")],
                 ans="硫酸バリウム", sa="答えは、硫酸バリウムです。", **K)
        self.sub(tag="(8)", q=["(7)の物質は白い沈殿になる。", "沈殿するのは、この物質に", "どんな性質があるためか。"], sq="八問目。硫酸バリウムが、白い沈殿になるのは、この物質に、どんな性質があるためでしょう。", fig=ppt_fig, thk=6,
                 steps=[("水に溶けにくい → 固体として沈む", "水に溶けにくいので、固体になって、沈みます。")],
                 ans="水に溶けにくい性質", sa="答えは、水に溶けにくい性質があるため、です。", **K)

        def hl_hand(i):
            return lambda s, f: [Create(s.extra(SurroundingRectangle(s.hands[i], color=th.OK, buff=0.08, stroke_width=5)))]
        self.sub(tag="(9)", q=["図のXの実験器具の名前を書く。", "また、正しい持ち方を、", "ア〜エから1つ選ぶ。"], sq="九問目。図のXの実験器具の名前と、正しい持ち方を、アからエから選びましょう。", fig=hand_icons104, thk=9,
                 steps=[("X ＝ こまごめピペット", "Xは、こまごめピペットです。"), ("ゴム球をにぎり、先は下向き", "ゴム球を、親指と指でしっかりにぎり、先を下に向けて持ちます。", hl_hand(2)),
                        ("→ ウ", "選ぶのは、ウです。")],
                 ans="① こまごめピペット　② ウ", sa="答えは、こまごめピペットと、ウです。", **K)


def mini_g(letter, pts, w=2.4, h=1.3):
    o = np.array([0.0, 0.0, 0.0])
    ax = VGroup(Line(o, o + RIGHT * w, stroke_color=th.TEXT, stroke_width=3), Line(o, o + UP * h, stroke_color=th.TEXT, stroke_width=3))
    ln = VMobject(stroke_color=th.HINT, stroke_width=6, fill_opacity=0)
    ln.set_points_as_corners([o + np.array([w * x, h * y, 0]) for x, y in pts])
    lab = T(letter, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(o + np.array([0.1, h + 0.3, 0]))
    return VGroup(ax, ln, lab)


class C6Q105(ChemScene):
    """PDF 問105（2学期中間）：NaOH 15cm³ に塩酸を加える。"""

    def construct(self):
        K = dict(kind="問105", page="PDF p.10")
        assert C.q105_ions(10)["H+"] == 0 and C.q105_ions(10)["OH-"] == 0
        cols = {i: ("青" if v < 10 else "緑" if v == 10 else "黄") for i, v in enumerate([4, 6, 8, 10, 12])}
        assert [cols[i] for i in range(5)] == ["青", "青", "青", "緑", "黄"]

        def tab(s):
            rows = [["", "A", "B", "C", "D", "E"], ["NaOH(cm³)"] + ["15"] * 5, ["塩酸(cm³)", "4", "6", "8", "10", "12"], ["BTB", " ", " ", " ", " ", " "]]
            g = grid_table(rows, [2.3, 0.86, 0.86, 0.86, 0.86, 0.86], 0.95, px=40, first_col_color=th.TEXT).move_to([3.6, 0.4, 0])
            n = T("同じ濃さ。D液だけBTBで緑色", th.SIZE_NOTE, th.MUTED).move_to([3.6, 2.75, 0])
            s.tb = g
            return VGroup(g, n)

        def paint_cell(j, col):
            def f(s, fg):
                sq = RoundedRectangle(corner_radius=0.08, width=0.7, height=0.7, stroke_width=0, fill_color=col, fill_opacity=0.95)
                sq.move_to(s.tb.cells[2][j].get_center() + DOWN * 0.95)
                sq.qa_allow = True
                s.add(s.extra(sq))
                return [FadeIn(sq, scale=0.6)]
            return f
        self.sub(tag="(1)", q=["NaOH水溶液15cm³ずつに塩酸を", "加えた。D液だけが緑色。", "B液、E液にBTB溶液を加えたら", "何色になるか。"], sq="問百五です。水酸化ナトリウム水溶液十五立方センチメートルずつに、塩酸を加えました。BTB溶液を入れると、D液だけが緑色でした。B液とE液は、何色になるでしょう。",
                 fig=tab, thk=8, think_prompt="Dの塩酸の量が基準です。",
                 steps=[("D（塩酸10）で ちょうど中性", "Dの、塩酸十立方センチメートルで、ちょうど中性です。", paint_cell(4, GRN)),
                        ("B：塩酸6 ＜ 10 → NaOH が余る → 青", "Bは、塩酸が十より少なく、水酸化ナトリウムが余って、アルカリ性。青色です。", paint_cell(2, BLU)),
                        ("E：塩酸12 ＞ 10 → 塩酸が余る → 黄", "Eは、塩酸が十より多く、酸性。黄色です。", paint_cell(5, YEL))],
                 ans="B液：青色　E液：黄色", sa="答えは、Bが青色、Eが黄色です。", **K)
        assert C.q105(60) == 40
        self.sub(tag="(2)", q=["同じ濃さのNaOH水溶液60cm³を", "中性にするには、この塩酸を", "何cm³加えるとよいか。"], sq="二問目。同じ濃さの水酸化ナトリウム水溶液六十立方センチメートルを、中性にするには、この塩酸を何立方センチメートル加えればよいでしょう。", fig=tab, thk=8,
                 steps=[("NaOH 15cm³ ⇔ 塩酸 10cm³", "十五立方センチメートルを中和する塩酸は、十立方センチメートルです。"),
                        ("60 ÷ 15 ＝ 4 倍", "六十は、十五の四倍です。"),
                        ("10 × 4 ＝ 40 cm³", "塩酸も四倍の、四十立方センチメートルです。")],
                 ans="40 cm³", sa="答えは、四十立方センチメートルです。", **K)
        assert C.q105(15, F(1, 2)) == 5
        self.sub(tag="(3)", q=["濃度を半分にしたNaOH水溶液15cm³", "を中性にするには、この塩酸を", "何cm³加えるとよいか。"], sq="三問目。濃度を半分にした水酸化ナトリウム水溶液十五立方センチメートルを中性にするには、この塩酸を、何立方センチメートル加えればよいでしょう。", fig=tab, thk=8,
                 steps=[("濃度が 1/2 → OH⁻ の数も 1/2", "濃度が半分なら、OH⁻ の数も、半分です。"),
                        ("必要な H⁺ も 1/2", "打ち消すのに必要な H⁺ も、半分です。"),
                        ("10 × 1/2 ＝ 5 cm³", "塩酸は、十の二分の一で、五立方センチメートルです。")],
                 ans="5 cm³", sa="答えは、五立方センチメートルです。", **K)

        def graphs(s):
            opts = [("ア", [(0, 0), (1, 1)]), ("イ", [(0, .5), (1, .5)]), ("ウ", [(0, .8), (.6, 0), (1, 0)]), ("エ", [(0, 0), (.5, 0), (1, .8)])]
            g = VGroup()
            s.gc = []
            for i, (l, pts) in enumerate(opts):
                m = mini_g(l, pts)
                m.move_to([2.2 + 3.2 * (i % 2), 1.1 - 2.4 * (i // 2), 0])
                s.gc.append(m)
                g.add(m)
            cap = T("横軸：塩酸の体積　縦軸：イオンの数", th.SIZE_NOTE, th.MUTED).move_to([3.6, 2.65, 0])
            return VGroup(g, cap)
        self.sub(tag="(4)", q=["グラフを、ア〜エから選ぶ。", "① 塩酸の体積とH⁺の数", "② 塩酸の体積とCl⁻の数"], sq="四問目。加えた塩酸の体積と、ビーカーの中の水素イオンの数、塩化物イオンの数の関係を、それぞれ、アからエから選びましょう。", fig=graphs, thk=10, think_prompt="Dの前と後を考えましょう。",
                 steps=[("m:H<sup>+</sup>：中性まで 0、あとは増える", "塩酸の H⁺ は、水酸化物イオンと結びついて、中性になるまで、ゼロです。"),
                        ("グラフは → エ", "中和が終わってからは、加えた分だけ増えます。エです。", lambda s, f: [Create(s.extra(SurroundingRectangle(s.gc[3], color=th.OK, buff=0.1, stroke_width=5)))]),
                        ("m:Cl<sup>−</sup>：0 から増え続ける → ア", "Cl⁻ は、はじめゼロで、塩酸と一緒に増え続けます。アです。", lambda s, f: [Create(s.extra(SurroundingRectangle(s.gc[0], color=th.OK, buff=0.1, stroke_width=5)))])],
                 ans="① エ　② ア", sa="答えは、一がエ、二がアです。", **K)

from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib.chem_fixed import Slots
from lib import theme as th
from lib.text import T, M
from model import chem as C
from scenes.chem.c6_common import *


def merge_fig(s):
    b = Beaker(6.2, 4.4, 0.8, color=BLU, opacity=0.5).move_to([3.7, -0.2, 0])
    s.sl = Slots(b, 2, 1.8, scale=1.6, y_pad=1.0)
    g = s.sl.fill([("H+", 0, 0), ("OH-", 1, 0)])
    return VGroup(b, g)


def do_merge(s, f):
    ap, fu, w = s.sl.merge(0, 0, 1, 0, "H2O")
    s.extra(w)
    return [Succession(ap, fu)]


def crystals(s):
    g = VGroup()
    for lab, cr, x in [("ア", cube_crystal(1.6), 1.4), ("イ", plate_crystal(1.6), 3.7), ("ウ", octa_crystal(1.6), 6.0)]:
        cr.move_to([x + 0.2, 0.2, 0])
        g.add(VGroup(cr, T(lab, th.SIZE_BODY, th.TEXT, weight="BOLD").move_to([x - 0.6, 1.6, 0])))
    s.cr = g
    return g


def ppt_fig(s):
    b = Beaker(3.4, 3.4, 0.7, color="#E9EEF8", opacity=0.35).move_to([3.7, -0.3, 0])
    dots = VGroup(*[Dot([3.7 + dx, -1.6 + dy, 0], radius=0.11, color="#F2F4F8") for dx, dy in [(-0.9, 0), (-0.5, 0.05), (-0.1, 0), (0.3, 0.05), (0.7, 0), (-0.7, 0.28), (-0.2, 0.3), (0.4, 0.28)]])
    t = M("BaSO<sub>4</sub>（沈殿）", th.SIZE_NOTE, th.TEXT).move_to([3.7, 1.9, 0])
    return VGroup(b, dots, t)


SKIN, EDGE = "#E9B98C", "#B98A5E"


def _pad(w, h, x, y):
    return RoundedRectangle(corner_radius=min(w, h) * 0.4, width=w, height=h, stroke_color=EDGE, stroke_width=2,
                            fill_color=SKIN, fill_opacity=1).move_to([x, y, 0])


def _hand_set(specs, rot, s):
    """specs=[(記号, 種類)]。ピペットは縦（rot=True の記号だけ横にたおす）。種類：pinch / fist / side / neck。"""
    g = VGroup()
    for i, (lab, kind, horiz) in enumerate(specs):
        cx, cy = 1.9 + 3.3 * (i % 2), 1.05 - 2.45 * (i // 2)
        p = pipette(1.7)
        top = 0.75
        if kind == "pinch":
            hd = VGroup(_pad(0.5, 0.2, -0.35, top + 0.1), _pad(0.5, 0.2, 0.35, top + 0.1))
        elif kind == "fist":
            hd = hand_grip([0, 0.55], 0.8)
        elif kind == "side":
            hd = VGroup(_pad(0.9, 0.22, -0.45, top + 0.15), _pad(0.45, 1.0, 0.45, top - 0.1))
        else:
            hd = VGroup(_pad(0.9, 0.2, -0.45, top - 0.5), _pad(0.45, 1.0, 0.45, top - 0.5))
        u = VGroup(p, hd)
        if horiz:
            u.rotate(PI / 2 + 0.3)
        u.scale(1.02).move_to([cx + 0.3, cy, 0])
        t = T(lab, th.SIZE_BODY, th.TEXT, weight="BOLD").move_to([cx - 1.0, cy + 0.9, 0])
        g.add(VGroup(u, t))
    s.hands = g
    return g


def hand_icons(s):
    """問100 ⑭ の持ち方 ア〜エ（資料の図：ア・イは縦、ウ・エは横にして持つ）。"""
    return _hand_set([("ア", "pinch", False), ("イ", "fist", False), ("ウ", "pinch", True), ("エ", "fist", True)], True, s)


def hand_icons104(s):
    """問104 (9) の持ち方 ア〜エ（資料の図：4つとも縦。ア＝ネックをつまむ／イ＝横から指をそえる／ウ＝にぎって親指を上に／エ＝ネックを横から持つ）。"""
    return _hand_set([("ア", "pinch", False), ("イ", "side", False), ("ウ", "fist", False), ("エ", "neck", False)], False, s)


class C6Q100(ChemScene):
    """PDF 問100 要点整理（中和・塩／代表的な反応／実験操作）。"""

    def construct(self):
        K = dict(kind="問100", page="PDF p.5")
        self.sub(tag="①〜④", q=["酸の（①）イオンとアルカリの", "（②）イオンが結びつくと（③）が", "でき、性質を打ち消し合う", "（④）という反応が起きる。"], sq="問百です。酸の何イオンと、アルカリの何イオンが結びつくと、何ができるでしょう。たがいの性質を打ち消し合う反応の名前も答えます。",
                 fig=merge_fig, thk=8, think_prompt="考えてみましょう。",
                 steps=[("① 水素イオン　② 水酸化物イオン", "酸の水素イオンと、アルカリの水酸化物イオンが、結びつきます。", do_merge),
                        ("③ 水　④ 中和（反応）", "できるのは水で、この反応を、中和といいます。")],
                 ans="①水素 ②水酸化物 ③水 ④中和", sa="答えは、水素、水酸化物、水、中和です。", **K)
        self.sub(tag="⑤⑥", q=["(④)の反応の式は（⑤）。", "酸の陰イオンとアルカリの陽イオンが", "結びついてできた物質は（⑥）。"], sq="中和の反応の式と、酸の陰イオンとアルカリの陽イオンが結びついてできる物質を答えましょう。", thk=6,
                 steps=[("m:H<sup>+</sup> ＋ OH<sup>−</sup> → H<sub>2</sub>O", "式は、H⁺ ＋ OH⁻ → H₂O です。"), ("酸の陰イオン ＋ アルカリの陽イオン ＝ 塩", "酸の陰イオンと、アルカリの陽イオンが結びついてできる物質は、塩です。")],
                 ans="m:⑤ H<sup>+</sup>＋OH<sup>−</sup>→H<sub>2</sub>O　⑥ 塩", sa="答えは、H⁺ ＋ OH⁻ → H₂O と、塩です。", wide=True, **K)
        self.sub(tag="⑦〜⑨", q=["塩酸と水酸化ナトリウム水溶液の", "化学反応式は（⑦）。水を蒸発", "させると右図の（⑧）のような", "（⑨）の結晶ができる。"], sq="塩酸と水酸化ナトリウム水溶液の、化学反応式を答えましょう。水を蒸発させると、図のどの形の、何の結晶ができるでしょう。",
                 fig=crystals, thk=9,
                 steps=[("m:HCl ＋ NaOH → NaCl ＋ H<sub>2</sub>O", "塩酸と水酸化ナトリウムから、塩化ナトリウムと水ができます。"),
                        ("m:NaCl の結晶は 立方体 → ア", "塩化ナトリウムの結晶は、立方体の、アです。", lambda s, f: [Create(s.extra(SurroundingRectangle(s.cr[0], color=th.OK, buff=0.15, stroke_width=5)))])],
                 ans="⑧ ア　⑨ 塩化ナトリウム", sa="答えは、この式と、ア、塩化ナトリウムです。", wide=False, **K)
        self.sub(tag="⑩〜⑫", q=["硫酸と水酸化バリウム水溶液の", "化学反応式は（⑩）。", "（⑪）という（⑫）色の沈殿ができる。"], sq="硫酸と水酸化バリウム水溶液の、化学反応式と、できる沈殿の名前と色を答えましょう。", fig=ppt_fig, thk=8,
                 steps=[("m:H<sub>2</sub>SO<sub>4</sub> ＋ Ba(OH)<sub>2</sub> → BaSO<sub>4</sub> ＋ 2H<sub>2</sub>O", "硫酸バリウムと、水が二個できます。"), ("硫酸バリウム、白色の沈殿", "硫酸バリウムは、白色の沈殿です。")],
                 ans="⑪ 硫酸バリウム　⑫ 白", sa="答えは、硫酸バリウムで、白です。", **K)

        def hl_hand(i):
            return lambda s, f: [Create(s.extra(SurroundingRectangle(s.hands[i], color=th.OK, buff=0.08, stroke_width=5)))]
        self.sub(tag="⑬⑭", q=["右図の実験器具の名前（⑬）と、", "正しい持ち方（⑭ ア〜エ）。"], sq="図の実験器具の名前と、正しい持ち方を答えましょう。", fig=hand_icons, thk=8,
                 steps=[("こまごめピペット", "この器具は、こまごめピペットです。"),
                        ("親指と指でゴム球をにぎる、先は下", "ゴム球を、親指と、ほかの指でにぎり、先を下に向けます。", hl_hand(1))],
                 ans="⑬ こまごめピペット　⑭ イ", sa="答えは、こまごめピペットと、イです。", **K)


def curves(s):
    P = Plot((0.9, -1.7), 5.6, 3.9, (0, 4, 1), (0, 4, 1), xlabel="NaOH水溶液の体積", ylabel="イオンの数", xticks=[], yticks=[])
    cols = {"H+": "#FF6B6B", "Cl-": "#4FD18B", "Na+": "#FFA64D", "OH-": "#5B9BFF"}
    lns = {}
    for k, ltr, at in [("H+", "A", (0.5, 1.5)), ("OH-", "B", (3.5, 1.5)), ("Cl-", "C", (3.2, 2.0)), ("Na+", "D", (3.2, 3.4))]:
        pts = [(x, float(C.curve_hcl_naoh(2, x)[k])) for x in (0, 2, 4)]
        ln = P.polyline(pts, cols[k], 7, dashed=(k == "Cl-"))
        lt = T(ltr, th.SIZE_BODY, cols[k], weight="BOLD").move_to(P.pt(*at) + UP * 0.3)
        lns[ltr] = VGroup(ln, lt)
    s.cv = lns
    return VGroup(P, *lns.values())


def table101(s):
    rows = [["ビーカー", "A", "B", "C", "D"], ["NaOH(cm³)", "30", "30", "30", "30"], ["塩酸(cm³)", "10", "20", "30", "40"], ["BTBの色", "青", "緑", "黄", "黄"]]
    g = grid_table(rows, [2.3, 0.86, 0.86, 0.86, 0.86], 1.0, px=40, first_col_color=th.TEXT).move_to([3.6, 0.5, 0])
    for j, c in zip(range(1, 5), [BLU, GRN, YEL, YEL]):
        g.cells[3][j].set_color(c)
    s.tb = g
    return g


class C6Q101(ChemScene):
    """PDF 問101 要点整理（中和と試薬の変化／イオン数の変化／中和の計算）。"""

    def construct(self):
        K = dict(kind="問101", page="PDF p.6")
        self.sub(tag="①②③", q=["BTB溶液＋NaOH水溶液(X)に", "塩酸(Y)を加えていくとき、", "アルカリ性（①）→中性（②）", "→酸性（③）色。"], sq="問百一です。BTB溶液を入れた水酸化ナトリウム水溶液に、塩酸を加えていくと、色はどう変わるでしょう。",
                 fig=lambda s: chips([(BLU, "青", "アルカリ性"), (GRN, "緑", "中性"), (YEL, "黄", "酸性")]), thk=6,
                 steps=[("アルカリ性 → 青", "アルカリ性は青色。"), ("中性 → 緑", "中和して中性になると緑色。"), ("酸性 → 黄", "塩酸が余ると酸性になり、黄色です。")],
                 ans="① 青　② 緑　③ 黄", sa="答えは、青、緑、黄です。", **K)
        self.sub(tag="④⑤", q=["フェノールフタレイン＋NaOH(X)に", "塩酸(Y)を加えていくとき、", "アルカリ性（④）色→中性（⑤）色", "→酸性（⑤）色。"], sq="フェノールフタレイン溶液を入れた水酸化ナトリウム水溶液に、塩酸を加えると、色はどう変わるでしょう。",
                 fig=lambda s: chips([("#E8528F", "赤", "アルカリ性"), ("#EEF2F8", "無", "中性・酸性")], dy=1.2), thk=6,
                 steps=[("アルカリ性 → 赤", "アルカリ性では、赤色です。"), ("中性・酸性 → 無色", "中性や酸性では、無色にもどります。")],
                 ans="④ 赤　⑤ 無（無色）", sa="答えは、赤と、無色です。", **K)

        def bub(s, f):
            return [bubble_anim(s.bu, rise=1.4, run_time=2.4)]

        def mg(s):
            grp, b, m = mg_beaker([3.6, -0.3], color=YEL, opacity=0.5, w=3.4, h=3.2)
            s.bu = bubbles_at(3.6, -0.3, 6)
            return VGroup(grp, s.bu)
        self.sub(tag="⑥⑦⑧", q=["Mg＋塩酸(X)に水酸化ナトリウム", "水溶液を加えていくとき、", "酸性：（⑥）が発生⑦（する／しない）", "中性：発生⑧（する／しない）"], sq="マグネシウムを入れた塩酸に、水酸化ナトリウム水溶液を加えていくと、気体の発生はどうなるでしょう。",
                 fig=mg, thk=7,
                 steps=[("酸性：水素が発生する", "酸性の間は、水素が発生します。", bub), ("中性・アルカリ性：H⁺ がない → 発生しない", "中性になると、H⁺ がなくなるので、発生しません。アルカリ性でも、同じです。")],
                 ans="⑥ 水素　⑦ する　⑧ しない", sa="答えは、水素、する、しない、です。", **K)

        def show(letter):
            return lambda s, f: [Indicate(s.cv[letter], color=th.WARN, scale_factor=1.15)]
        self.sub(tag="⑨〜⑫", q=["塩酸にNaOH水溶液を加える。", "H⁺は図の（⑨）、Cl⁻は（⑩）、", "Na⁺は（⑪）、OH⁻は（⑫）。"], sq="塩酸に水酸化ナトリウム水溶液を加えていくときの、イオンの数の変化です。H⁺、Cl⁻、Na⁺、OH⁻は、図のどれでしょう。",
                 fig=curves, thk=10, think_prompt="一つずつ考えましょう。",
                 steps=[("m:H<sup>+</sup>：中和で減り、0になる → A", "H⁺ は、中和で減って、ゼロになります。Aです。", show("A")),
                        ("m:Cl<sup>−</sup>：反応しない → 一定 C", "Cl⁻ は反応しないので、数は変わりません。点線の、Cです。", show("C")),
                        ("m:Na<sup>+</sup>：加えた分だけ増える → D", "Na⁺ は、加えた分だけ増え続けます。Dです。", show("D")),
                        ("m:OH<sup>−</sup>：中和が終わってから増える → B", "OH⁻ は、中和が終わってから増えます。Bです。", show("B"))],
                 ans="⑨ A　⑩ C　⑪ D　⑫ B", sa="答えは、H⁺ が A、Cl⁻ が C、Na⁺ が D、OH⁻ が B です。", **K)
        n13, n15 = C.q101_neutral_naoh_for_hcl50(), C.q101_d_add_naoh()
        assert (n13, n15) == (75, 30)
        self.sub(tag="⑬", q=["うすい塩酸50cm³を中和するのに", "必要なNaOH水溶液は（⑬）cm³。"], sq="次は計算です。表を見て、うすい塩酸五十立方センチメートルを中和するのに必要な、水酸化ナトリウム水溶液を求めましょう。",
                 fig=table101, thk=8, think_prompt="緑色の液に注目しましょう。",
                 steps=[("B が緑（中性）：塩酸20 と NaOH 30", "Bが緑色で中性です。塩酸二十と、水酸化ナトリウム三十が、ちょうど中和します。", lambda s, f: [Create(s.extra(SurroundingRectangle(VGroup(*[s.tb.cells[i][2] for i in range(0, 4)]), color=th.OK, buff=0.08, stroke_width=5)))]),
                        ("塩酸 : NaOH ＝ 20 : 30 ＝ 2 : 3", "塩酸と水酸化ナトリウムの体積の比は、二対三です。"),
                        ("50 × 3/2 ＝ 75 cm³", "塩酸五十なら、五十かける二分の三で、七十五立方センチメートルです。")],
                 ans="75 cm³", sa="答えは、七十五立方センチメートルです。", **K)
        self.sub(tag="⑭⑮", q=["Dの混合液を中性にするには、", "（⑭）をさらに（⑮）cm³加える。"], sq="Dの混合液を中性にするには、何を、さらに何立方センチメートル加えればよいでしょう。", fig=table101, thk=9,
                 steps=[("D：塩酸 40 → 中和に NaOH 40 × 3/2 ＝ 60 cm³", "Dの塩酸四十を中和するには、四十かける二分の三で、水酸化ナトリウムが六十必要です。"),
                        ("いまは NaOH 30 cm³（足りない・黄色＝酸性）", "いまは三十しか入っておらず、酸性で、黄色です。"),
                        ("あと 60 − 30 ＝ 30 cm³ の NaOH 水溶液", "足りないのは水酸化ナトリウム水溶液で、六十ひく三十の、三十立方センチメートルです。")],
                 ans="⑭ 水酸化ナトリウム水溶液　⑮ 30", sa="答えは、水酸化ナトリウム水溶液を、三十立方センチメートルです。", **K)


class C6Q101a(C6Q101):
    """C6Q101 前半（長いので分割）。"""
    SUB_RANGE = (0, 3)


class C6Q101b(C6Q101):
    """C6Q101 後半。"""
    SUB_RANGE = (3, 99)

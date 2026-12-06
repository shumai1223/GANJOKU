from manim import *
from lib.chem_flow import ChemScene, mk
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M

YEL, GRN, BLU = "#F2D64B", "#6FBF73", "#4C7BEA"


def grip_fig(s):
    p = pipette(2.4).move_to([3.6, 0.2, 0])
    h = hand_grip([3.6 + 0.0, 0.75], 1.15)
    t = T("ウ", th.SIZE_BODY, th.OK, weight="BOLD").move_to([1.9, 1.3, 0])
    tx = T("親指と4本の指でゴム球をにぎる", th.SIZE_NOTE, th.TEXT).move_to([3.6, -1.65, 0])
    tx2 = T("先は下向き", th.SIZE_NOTE, th.TEXT).move_to([3.6, -2.15, 0])
    return VGroup(p, h, t, tx, tx2)


def crystals_fig(s):
    g = VGroup()
    items = [("ア", cube_crystal(0.9)), ("イ", plate_crystal(0.9)), ("ウ", octa_crystal(0.9)), ("エ", needle_crystal(1.0))]
    for i, (lab, cr) in enumerate(items):
        x, y = 2.0 + 3.0 * (i % 2), 1.0 - 2.2 * (i // 2)
        cr.move_to([x + 0.4, y, 0])
        t = T(lab, th.SIZE_BODY, th.TEXT, weight="BOLD").move_to([x - 0.6, y, 0])
        g.add(VGroup(cr, t))
    s.cr = g
    return g


def mg_fig(s):
    grp, b, mg = mg_beaker([3.6, -0.3], color=YEL, opacity=0.55)
    s.mgb = b
    lab = T("塩酸＋BTB溶液＋Mg", th.SIZE_NOTE, th.TEXT).move_to([3.6, -2.1, 0])
    return VGroup(grp, lab)


class C3P67A(ChemScene):
    """練習問題1 NaOH水溶液と塩酸（p.67）"""

    def construct(self):
        K = dict(kind="練習1", page="p.67")
        flow = ["① うすいNaOH水溶液に塩酸を", "　 1滴ずつ加え、pHを測る。", "　 中性で加えるのをやめる。", "② 混合液を蒸発皿で加熱し、", "　 放置すると白い結晶が出た。"]
        self.sub(tag="(1)", q=["こまごめピペットの正しい", "持ち方は、ア〜エのどれか。"], sq="練習一。水酸化ナトリウム水溶液に、塩酸を一滴ずつ加える実験です。一問目。こまごめピペットの正しい持ち方を、アからエから選びましょう。",
                 fig=grip_fig, thk=7, think_prompt="手の形を思い浮かべましょう。",
                 steps=[("ゴム球を、親指と指全体でにぎる", "ゴム球を、親指と、ほかの四本の指でにぎり、ピペットを安定させます。"), ("ピペットの先は、下向き", "先は下に向け、ゴム球は上にします。"), ("→ ウ", "この持ち方は、ウです。")],
                 ans="ウ", sa="答えは、ウです。", **K)
        self.sub(tag="(2)", q=["うすい塩酸を加えるほど、", "pHは大きくなるか、", "小さくなるか。"], sq="二問目。うすい塩酸を加えていくほど、pHは大きくなるでしょうか、小さくなるでしょうか。", thk=6,
                 steps=[("はじめは NaOH水溶液 → pH は 7 より大きい", "はじめは、アルカリ性なので、ピーエイチは七より大きい値です。"), ("塩酸を加える → 中和 → 7 に近づく", "塩酸を加えると、中和が進み、七に近づいていきます。")],
                 ans="小さくなる", sa="答えは、小さくなる、です。", **K)
        self.sub(tag="(3)", q=["NaOH水溶液のアルカリ性が、", "塩酸によって打ち消される", "反応を何というか。"], sq="三問目。水酸化ナトリウム水溶液のアルカリ性が、塩酸によって打ち消される反応を、何というでしょう。", thk=4,
                 steps=[("m:H<sup>+</sup> ＋ OH<sup>−</sup> → H<sub>2</sub>O", "水素イオンと水酸化物イオンが結びついて、水になる反応です。")], ans="中和", sa="答えは、中和です。", **K)
        self.sub(tag="(4)", q=["蒸発皿に現れた白い結晶", "（NaCl）の形は、", "ア〜エのどれか。"], sq="四問目。蒸発皿に現れた白い結晶の形は、ア から エ の、どれでしょう。", fig=crystals_fig, thk=6,
                 steps=[("m:NaCl（塩化ナトリウム）の結晶", "この結晶は、塩化ナトリウムです。"), ("形は 立方体（さいころの形）", "塩化ナトリウムの結晶は、立方体です。", lambda s, f: [Create(s.extra(SurroundingRectangle(f[0], color=th.OK, buff=0.15, stroke_width=5)))])],
                 ans="ア（立方体）", sa="答えは、アです。", **K)


class C3P67B(ChemScene):
    """練習問題2 中和と水素の発生（p.67）"""

    def construct(self):
        K = dict(kind="練習2", page="p.67")
        self.sub(tag="(1)", q=["BTB入りの塩酸にMgリボン", "を入れる前の液の色は？"], sq="練習二。BTB溶液を入れた塩酸に、マグネシウムリボンを入れる実験です。一問目。マグネシウムを入れる前の液の色は、何色でしょう。",
                 fig=mg_fig, thk=5,
                 steps=[("塩酸 → 酸性", "塩酸は、酸性です。"), ("BTB溶液は、酸性で黄色", "BTB溶液は、酸性で黄色になります。")], ans="黄色", sa="答えは、黄色です。", **K)

        def bub(s, f):
            bu = bubbles_at(3.6, -0.5, 6)
            s.add(s.extra(bu))
            return [bubble_anim(bu, rise=1.6, run_time=2.4)]
        self.sub(tag="(2)", q=["発生している気体は何か。"], sq="二問目。マグネシウムリボンから発生している気体は、何でしょう。", fig=mg_fig, thk=4,
                 steps=[("m:Mg ＋ 2HCl → MgCl<sub>2</sub> ＋ H<sub>2</sub>", "マグネシウムと塩酸が反応して、気体が出ます。", bub)], ans="水素", sa="答えは、水素です。", **K)

        def weaken(s, f):
            bu = bubbles_at(3.6, -0.5, 3)
            s.add(s.extra(bu))
            return [s.mgb.liquid_anim(color="#B7D46B", opacity=0.55), bubble_anim(bu, rise=1.6, run_time=2.4)]
        self.sub(tag="(3)", q=["NaOH水溶液を加えると", "気体の発生が止まった。", "それはなぜか。"], sq="三問目。水酸化ナトリウム水溶液を加えると、気体の発生が止まりました。それは、なぜでしょう。", fig=mg_fig, thk=7,
                 steps=[("気体の発生 ＝ Mg と H⁺ の反応", "水素が出るのは、マグネシウムと、水素イオンが反応するからです。"), ("NaOH水溶液で、H⁺ が中和され、減る", "水酸化ナトリウム水溶液を加えると、水素イオンが中和されて、減っていきます。", weaken),
                        ("H⁺ がなくなる → 反応しない", "水素イオンがなくなると、反応が起こらず、気体は止まります。")],
                 ans="塩酸の酸性が中和されて、H⁺がなくなったから", sa="答えは、中和されて、水素イオンがなくなったからです。", wide=True, **K)

        def green(s, f):
            return [s.mgb.liquid_anim(color=GRN, opacity=0.55)]
        self.sub(tag="(4)", q=["気体の発生がちょうど止まった", "とき、液の色は何色か。"], sq="四問目。気体の発生がちょうど止まったとき、液の色は、何色でしょう。", fig=mg_fig, thk=5,
                 steps=[("m:H<sup>+</sup> も OH<sup>−</sup> もない → 中性", "水素イオンも水酸化物イオンもない、中性の状態です。", green), ("BTB溶液は、中性で緑色", "BTB溶液は、中性で緑色です。")], ans="緑色", sa="答えは、緑色です。", **K)

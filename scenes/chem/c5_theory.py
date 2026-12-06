from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M
from model import chem as C

YEL, GRN, BLU = "#F2D64B", "#6FBF73", "#4C7BEA"


def pair_beaker(x, w, h, n_pair, level=0.8, cell=1.1, scale=1.2, kinds=("Na+", "OH-"), color=BLU, cy=-0.1):
    b = Beaker(w, h, level, color=color, opacity=0.45).move_to([x, cy, 0])
    ib = IonBeaker(b, cell=cell, scale=scale)
    g = ib.fill({kinds[0]: n_pair, kinds[1]: n_pair})
    return b, g


class C5Conc(ChemScene):
    """課題3 解説：濃さ・体積とイオンの数（p.63）。"""

    def construct(self):
        self.goal_screen("化学 第5章", "体積・濃さ・量の計算", "今日のゴール：体積と濃さからイオンの数を求める",
                         "第五章は、体積、濃さ、量の計算です。イオンの数を、粒で数えて、答えを出せるようになりましょう。")
        self.title("濃さとは")
        t = VGroup(T("濃さ ＝ 一定の体積あたりに", th.SIZE_BODY, th.TEXT), T("溶けている物質の量", th.SIZE_BODY, th.TEXT)).arrange(DOWN, buff=0.2).move_to([0, 1.3, 0])
        n = T("（質量パーセント濃度とは、ちがう考え方です）", th.SIZE_NOTE, th.MUTED).move_to([0, -0.2, 0])
        self.say("この章での濃さは、一定の体積あたりに溶けている、物質の量のことです。")
        self.play(FadeIn(t, shift=UP * 0.15), run_time=0.9)
        self.sync()
        self.play(FadeIn(n), run_time=0.5)
        self.sync(0.5)
        self.wipe()
        self.title("濃さが同じなら、体積に比例")
        xs = [-5.3, -2.3, 2.0]
        ws = [1.5, 3.0, 4.5]
        grp = []
        for k, (x, w) in enumerate(zip(xs, ws), 1):
            nn = C.scale_ions(1, volume_ratio=k)
            assert nn == k
            b, g = pair_beaker(x, w, 3.4, int(nn), level=0.8)
            lab = T(f"体積 {k}", th.SIZE_BODY, th.TEXT).move_to([x, 1.95, 0])
            cnt = M(f"イオン {2 * k}個", th.SIZE_BODY, th.WARN).move_to([x, -2.25, 0])
            grp.append((b, g, lab, cnt))
        self.say("体積が一のビーカーに、Na⁺ と OH⁻ が、一個ずつ入っています。")
        self.play(FadeIn(grp[0][0]), FadeIn(grp[0][1]), FadeIn(grp[0][2]), FadeIn(grp[0][3]), run_time=1.0)
        self.sync()
        self.say("濃さを変えずに、体積を二倍にすると、イオンも二倍の四個です。")
        self.play(FadeIn(grp[1][0]), FadeIn(grp[1][1]), FadeIn(grp[1][2]), FadeIn(grp[1][3]), run_time=1.0)
        self.sync()
        self.say("三倍にすると、六個です。")
        self.play(FadeIn(grp[2][0]), FadeIn(grp[2][1]), FadeIn(grp[2][2]), FadeIn(grp[2][3]), run_time=1.0)
        self.sync()
        self.rule_screen(["濃さが一定のとき、", "イオンの数は 体積に比例する"],
                         "濃さが一定のとき、イオンの数は、体積に比例します。", px=th.SIZE_BODY + 4)
        self.wipe()
        self.title("体積が同じなら、濃さに比例")
        xs = [-4.6, 0.0, 4.6]
        grp = []
        for k, x in zip((1, 2, 3), xs):
            b, g = pair_beaker(x, 3.0, 3.8, k, level=0.85)
            lab = T("濃さ 1" if k == 1 else f"濃さ {k}倍", th.SIZE_BODY, th.TEXT).move_to([x, 2.2, 0])
            cnt = M(f"イオン {2 * k}個", th.SIZE_BODY, th.WARN).move_to([x, -2.3, 0])
            grp.append((b, g, lab, cnt))
        self.say("今度は、体積はそのままで、濃さを変えます。")
        self.play(FadeIn(grp[0][0]), FadeIn(grp[0][1]), FadeIn(grp[0][2]), FadeIn(grp[0][3]), run_time=1.0)
        self.sync()
        self.say("濃さが二倍なら、同じ体積に、イオンが二倍の、四個入っています。")
        self.play(FadeIn(grp[1][0]), FadeIn(grp[1][1]), FadeIn(grp[1][2]), FadeIn(grp[1][3]), run_time=1.0)
        self.sync()
        self.say("三倍なら、六個です。")
        self.play(FadeIn(grp[2][0]), FadeIn(grp[2][1]), FadeIn(grp[2][2]), FadeIn(grp[2][3]), run_time=1.0)
        self.sync()
        self.rule_screen(["体積が一定のとき、", "イオンの数は 濃さに比例する"],
                         "体積が一定のとき、イオンの数は、濃さに比例します。", px=th.SIZE_BODY + 4)


class C5Mg(ChemScene):
    """課題4 解説：マグネシウムと塩酸（p.63）。"""

    def construct(self):
        self.title("マグネシウムが塩酸にとける")
        grp, b, mg = mg_beaker([3.0, -0.3], color=YEL, opacity=0.45, w=5.6, h=4.4)
        ib = IonBeaker(b, cell=1.2, scale=1.5)
        hs = ib.fill({"H+": 4})
        for m, x, y in zip(ib.items, [1.4, 2.0, 4.0, 4.6], [-1.6, -0.2, -1.6, -0.2]):
            m.move_to([x, y, 0])
        eq = VGroup(M("Mg → Mg<sup>2+</sup> ＋ 2e<sup>−</sup>", th.SIZE_BODY, th.TEXT), M("2H<sup>+</sup> ＋ 2e<sup>−</sup> → H<sub>2</sub>", th.SIZE_BODY, th.TEXT)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([-3.6, 0.9, 0])
        self.say("塩酸にマグネシウムを入れると、Mgは電子を二個放って、Mg²⁺ になり、溶けます。")
        self.play(FadeIn(grp), FadeIn(hs), run_time=1.0)
        self.play(FadeIn(eq[0], shift=LEFT * 0.2), run_time=0.8)
        self.sync()
        self.say("H⁺ は電子を受けとって、水素の原子になり、二個ずつ水素分子 H₂ になります。")
        bu = bubbles_at(3.0, 0.3, 2)
        self.play(FadeIn(eq[1], shift=LEFT * 0.2), *[m.animate.move_to([3.0 + (0.45 if i % 2 else -0.45), -0.4, 0]).set_opacity(0.0) for i, m in enumerate(ib.items)], run_time=1.6)
        self.add(bu)
        self.play(bubble_anim(bu, rise=1.8, run_time=2.0), run_time=2.0)
        self.sync()
        r = VGroup(T("発生する水素の体積は", th.SIZE_BODY, th.TEXT), T("反応する H⁺ の数に比例", th.SIZE_BODY, th.WARN, weight="BOLD")).arrange(DOWN, buff=0.2).move_to([-3.6, -1.4, 0])
        self.say("発生する水素の体積は、反応する H⁺ の数に、比例します。")
        self.play(FadeIn(r, shift=UP * 0.15), run_time=0.8)
        self.sync(0.5)
        self.wipe()
        self.title("水素の体積は、何で決まるか")
        L = VGroup(T("濃さが一定", th.SIZE_BODY, th.HINT, weight="BOLD"), T("体積が 2倍 → H⁺ が 2倍", th.SIZE_BODY), T("→ 水素も 2倍", th.SIZE_BODY, th.WARN)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([-3.4, 0.9, 0])
        R = VGroup(T("体積が一定", th.SIZE_BODY, th.HINT, weight="BOLD"), T("濃さが 2倍 → H⁺ が 2倍", th.SIZE_BODY), T("→ 水素も 2倍", th.SIZE_BODY, th.WARN)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.4, 0.9, 0])
        note = T("※ マグネシウムは十分にあるとする", th.SIZE_NOTE, th.MUTED).move_to([0, -1.9, 0])
        self.say("濃さが一定なら、塩酸の体積が二倍で、水素も二倍です。")
        self.play(FadeIn(L, shift=RIGHT * 0.2), run_time=0.9)
        self.sync()
        self.say("体積が一定なら、濃さが二倍で、水素も二倍です。")
        self.play(FadeIn(R, shift=LEFT * 0.2), run_time=0.9)
        self.sync()
        self.say("ただし、マグネシウムが十分にあるときの話です。")
        self.play(FadeIn(note), run_time=0.5)
        self.sync(0.6)


class C5K5(ChemScene):
    """課題5 解説：硫酸 ＋ 水酸化バリウム水溶液のイオンの数と沈殿（p.70）。"""

    def construct(self):
        self.title("硫酸にBa(OH)₂を加えるときのイオンの数")
        P = Plot((-6.4, -1.5), 9.0, 4.2, (0, 2, 1), (0, 2, 1), xlabel="加えたBa(OH)₂水溶液（組）", ylabel="イオンの数（目盛）")
        self.say("硫酸に、水酸化バリウム水溶液を加えていったときの、イオンの数をグラフにします。")
        self.play(FadeIn(P), run_time=1.0)
        self.sync()
        xs = [0, 1, 2]
        specs = [("H+", "#FF6B6B", "H<sup>+</sup>", "H⁺ は最初二目盛。一組で、ゼロになります。"),
                 ("SO4 2-", "#D0A8FF", "SO<sub>4</sub><sup>2−</sup>", "SO₄²⁻ は最初一目盛。H⁺ の半分の割合で減って、同じ所でゼロです。"),
                 ("OH-", "#5B9BFF", "OH<sup>−</sup>", "完全に中和したあとは、OH⁻ が増えます。"),
                 ("Ba2+", "#F0DC5A", "Ba<sup>2+</sup>", "Ba²⁺ も増えます。OH⁻ の半分の割合です。")]
        leg = VGroup()
        for k, col, mk_, sd in specs:
            pts = [(x, C.curve_h2so4_baoh2(1, x)[k]) for x in xs]
            ln = P.polyline([(float(x), float(y)) for x, y in pts], col, 7, dashed=(k in ("SO4 2-", "Ba2+")))
            lab = VGroup(Circle(radius=0.17, stroke_width=0, fill_color=col, fill_opacity=1), M(mk_, th.SIZE_NOTE, th.TEXT)).arrange(RIGHT, buff=0.15)
            leg.add(lab)
            leg.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([5.4, 0.8, 0])
            self.say(sd)
            self.play(Create(ln), FadeIn(lab), run_time=1.6)
            self.sync()
        self.wipe()
        self.title("沈殿の質量のグラフ")
        P2 = Plot((-6.4, -1.5), 9.0, 4.2, (0, 2, 1), (0, 1, 1), xlabel="加えたBa(OH)₂水溶液（組）", ylabel="BaSO₄の質量（相対）", yticks=[0, 1], ytick_fmt=lambda v: "最大" if v == 1 else "0")
        self.say("沈殿の質量は、加えた体積に比例して増えます。")
        self.play(FadeIn(P2), run_time=0.8)
        up = P2.polyline([(0, 0), (1, 1)], th.HINT, 7)
        self.play(Create(up), run_time=1.6)
        self.sync()
        self.say("完全に中和すると、SO₄²⁻ がなくなるので、あとは一定です。")
        fl = P2.polyline([(1, 1), (2, 1)], th.HINT, 7)
        self.play(Create(fl), FadeIn(P2.dot(1, 1)), run_time=1.6)
        self.sync()
        self.rule_screen(["m:BaSO<sub>4</sub> が 1個できるとき、H<sub>2</sub>O は 2個できる", "m:Ba(OH)<sub>2</sub> と H<sub>2</sub>SO<sub>4</sub> は 1：1 で中和する"],
                         "硫酸バリウムが一個できるとき、水は二個できます。水酸化バリウムと硫酸は、一対一で中和します。", px=th.SIZE_BODY)


class C5K6(ChemScene):
    """課題6 解説：中和する体積の比（p.71）。"""

    def construct(self):
        self.title("ちょうど中和する体積の比")
        specs = [("基準", 1.0, 1, 1, "塩酸 1組 は NaOH 1組 で中和します。"),
                 ("体積を2倍", 2.0, 2, 2, "塩酸の体積を二倍にすると、イオンは二組。中和する NaOH も、体積が二倍で、二組です。"),
                 ("濃さを2倍", 1.0, 2, 2, "濃さを二倍にしても、イオンは二組。中和する NaOH は、体積が二倍で、二組です。")]
        for i, (nm, vw, nh, nn, sd) in enumerate(specs):
            if i:
                self.wipe()
                self.title("ちょうど中和する体積の比")
            wh = wn = 4.4 if nm == "体積を2倍" else 2.2
            bh, gh = pair_beaker(-3.9, wh, 3.2, nh, color="#F2D64B", cell=0.95, scale=1.0, kinds=("H+", "Cl-"))
            bn, gn = pair_beaker(3.9, wn, 3.2, nn, color=BLU, cell=0.95, scale=1.0, kinds=("Na+", "OH-"))
            la = T("塩酸", th.SIZE_BODY, th.TEXT).move_to([-3.9, 1.5, 0])
            lb = T("NaOH水溶液", th.SIZE_BODY, th.TEXT).move_to([3.9, 1.5, 0])
            ar = T("⇄", 64, th.OK, weight="BOLD").move_to([0, -0.4, 0])
            tag = T(nm, th.SIZE_BODY, th.WARN, weight="BOLD").move_to([0, 1.5, 0])
            ok = T("ちょうど中和", th.SIZE_NOTE, th.OK).move_to([0, -1.2, 0])
            self.say(sd)
            self.play(FadeIn(bh), FadeIn(gh), FadeIn(bn), FadeIn(gn), FadeIn(la), FadeIn(lb), FadeIn(tag), run_time=1.2)
            self.play(FadeIn(ar), FadeIn(ok), run_time=0.6)
            self.sync()
        self.rule_screen(["一方の体積（または濃さ）を2倍にすると、", "中和する他方の体積（または濃さ）も2倍", "濃さが一定なら、中和する体積の比は一定"],
                         "一方を二倍にすると、中和する他方も二倍になります。濃さが一定なら、ちょうど中和する体積の比は、いつも同じです。", px=th.SIZE_BODY - 2)

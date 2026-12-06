from manim import *
from lib.chem_flow import ChemScene, mk
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M

YEL, GRN, BLU = "#F2D64B", "#6FBF73", "#4C7BEA"


def pip_steps(s):
    """(3) ピペットで吸う操作：ウ 押す → ア 入れる → イ ゆるめる。"""
    g = VGroup()
    for i, (lab, down, sq, fill) in enumerate([("ウ 押す", False, True, False), ("ア 入れる", True, True, False), ("イ ゆるめる", True, False, True)]):
        x = 1.6 + 2.0 * i
        b = Beaker(1.5, 1.2, 0.55, color=BLU, opacity=0.5).move_to([x, -1.1, 0])
        p = pipette(1.6).move_to([x, 0.7 - (1.0 if down else 0.0) + 0.3, 0])
        if sq:
            p[2].stretch_to_fit_height(0.5)
        t = T(lab, th.SIZE_NOTE, th.TEXT).move_to([x, 2.15, 0])
        g.add(VGroup(b, p, t))
    return g


def flow_fig(s):
    """②(1) の図：A〜D の空欄（丸）。A・B は式の中と、中和の行の2か所に出てくる。"""
    def ph(letter):
        c = Circle(radius=0.38, stroke_color=th.WARN, stroke_width=4, fill_opacity=0)
        return VGroup(c, T(letter, th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(c))
    a1, b1, a3, b3, c3, d4 = ph("A"), ph("B"), ph("A"), ph("B"), ph("C"), ph("D")
    s.ph = {"A": a1, "B": b1, "A3": a3, "B3": b3, "C": c3, "D": d4}
    P = lambda t: T(t, th.SIZE_BODY)
    r1 = VGroup(M("HCl", th.SIZE_BODY), P("→"), a1, P("＋"), ion("Cl-", 0.8)).arrange(RIGHT, buff=0.22)
    r2 = VGroup(M("NaOH", th.SIZE_BODY), P("→"), ion("Na+", 0.8), P("＋"), b1).arrange(RIGHT, buff=0.22)
    r3 = VGroup(a3, P("＋"), b3, P("→"), c3).arrange(RIGHT, buff=0.22)
    r4 = VGroup(ion("Na+", 0.8), P("＋"), ion("Cl-", 0.8), P("→"), d4).arrange(RIGHT, buff=0.22)
    col = VGroup(r1, r2, r3, r4).arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to([2.8, 0.2, 0])
    t3 = T("（中和）", th.SIZE_NOTE, th.MUTED).next_to(r3, RIGHT, buff=0.3)
    t4 = T("（水を蒸発）", th.SIZE_NOTE, th.MUTED).next_to(r4, RIGHT, buff=0.3)
    return VGroup(col, t3, t4)


def fill(letter, kind, extra_keys=()):
    def fn(s, f):
        outs = []
        for k in (letter, *extra_keys):
            old = s.ph[k]
            new = ion(kind, 0.8).move_to(old)
            outs.append(ReplacementTransform(old, new))
        return outs
    return fn


class C3P66A(ChemScene):
    """基本演習① 酸性とアルカリ性の混ぜ合わせ（p.66）"""

    def construct(self):
        K = dict(kind="基本演習①", page="p.66")
        self.sub(tag="(1)", q=["酸性とアルカリ性の水溶液を", "混ぜたとき、たがいの性質を", "打ち消し合う反応は？"], sq="基本演習一、酸性とアルカリ性の混ぜ合わせです。一問目。酸性とアルカリ性の水溶液を混ぜると、たがいの性質を打ち消し合います。この反応を何というでしょう。", thk=4,
                 steps=[("酸性 ＋ アルカリ性 → 打ち消し合う", "酸性とアルカリ性が、たがいに打ち消し合う反応です。")], ans="中和", sa="答えは、中和です。", **K)
        self.sub(tag="(2)", q=["中和のとき、水とともに", "新たに生じる、NaClの", "ような物質を何というか。"], sq="二問目。中和のとき、水とともに生じる、塩化ナトリウムのような物質を、何というでしょう。", thk=4,
                 steps=[("m:酸の陰イオン ＋ アルカリの陽イオン", "酸の陰イオンと、アルカリの陽イオンが結びついてできる物質です。")], ans="塩（えん）", sa="答えは、塩です。", **K)
        self.sub(tag="(3)", q=["こまごめピペットで液体を", "吸う操作を、順に並べる。", "ア 先を液体に入れる", "イ ゴム球をゆるめる", "ウ ゴム球を押す"], sq="三問目。こまごめピペットで液体を吸う操作を、順に並べましょう。", fig=pip_steps, thk=7,
                 steps=[("① ウ ゴム球を押す", "最初に、ゴム球を押して、中の空気を出します。"), ("② ア 先を液体に入れる", "次に、先を液体に入れます。"), ("③ イ ゴム球をゆるめる", "最後に、ゴム球をゆるめて、液体を吸います。")],
                 ans="ウ → ア → イ", sa="答えは、ウ、ア、イの順です。", **K)
        self.sub(tag="(4)", q=["塩の取り出し方。（　）に入る語は？", "溶けやすい塩は（①）性の水溶液", "から水を（②）させて再結晶。", "溶けにくい塩は（③）ができる", "のでろ過する。"], sq="四問目。塩の取り出し方です。かっこに入る言葉を考えましょう。", thk=7, wide=False,
                 steps=[("① 中　性", "水に溶けやすい塩は、中性になった水溶液から、水を蒸発させて、再結晶させます。"), ("② 蒸　発", None), ("③ 沈　殿", "水に溶けにくい塩は、沈殿ができるので、ろ過で取り出します。")],
                 ans="① 中（性）　② 蒸発　③ 沈殿", sa="答えは、中性、蒸発、沈殿です。", **K)
        self.sub(tag="(5)", q=["うすい硫酸と水酸化バリウム", "水溶液の中和でできる塩の", "名前と色は？"], sq="五問目。うすい硫酸と、水酸化バリウム水溶液の中和でできる塩の、名前と色は何でしょう。", thk=6,
                 steps=[("m:H<sub>2</sub>SO<sub>4</sub> ＋ Ba(OH)<sub>2</sub> → BaSO<sub>4</sub> ＋ 2H<sub>2</sub>O", "硫酸と水酸化バリウムから、硫酸バリウムができます。"), ("水に溶けにくい白色の沈殿", "水に溶けにくい、白色の沈殿です。")],
                 ans="硫酸バリウム　色：白", sa="答えは、硫酸バリウム、色は白です。", wide=True, **K)
        self.sub(tag="(6)", q=["酸性の水溶液にアルカリ性の", "水溶液を1滴だけ加えたとき、", "中和は起こるか。"], sq="六問目。酸性の水溶液に、アルカリ性の水溶液を一滴だけ加えたとき、中和は起こるでしょうか。", thk=5,
                 steps=[("一滴でも H⁺ と OH⁻ は結びつく", "一滴でも、水素イオンと水酸化物イオンは結びついて、水になります。"), ("中性になるまで中和は続く", "中和は、中性になるまで続きます。")],
                 ans="起こる", sa="答えは、起こる、です。", **K)


class C3P66B(ChemScene):
    """基本演習② 中和とイオン（p.66）"""

    def construct(self):
        K = dict(kind="基本演習②", page="p.66")
        self.sub(tag="(1)", q=["図の A〜D にあてはまる", "イオン・物質の化学式を", "答える。"], sq="基本演習二、中和とイオンです。一問目。図のAからDにあてはまる、イオンや物質の化学式を答えましょう。", fig=flow_fig, thk=8, think_prompt="Aから順に考えましょう。",
                 steps=[("m:A　HCl → <b>H<sup>+</sup></b> ＋ Cl<sup>−</sup>", "Aは、塩化水素が電離してできる、水素イオンです。", fill("A", "H+", ("A3",))),
                        ("m:B　NaOH → Na<sup>+</sup> ＋ <b>OH<sup>−</sup></b>", "Bは、水酸化ナトリウムが電離してできる、水酸化物イオンです。", fill("B", "OH-", ("B3",))),
                        ("m:C　H<sup>+</sup> ＋ OH<sup>−</sup> → <b>H<sub>2</sub>O</b>", "AとBが結びついて、Cは、水です。", lambda s, f: [ReplacementTransform(s.ph["C"], ion("H2O", 0.8).move_to(s.ph["C"]))]),
                        ("m:D　Na<sup>+</sup> ＋ Cl<sup>−</sup> → <b>NaCl</b>", "水を蒸発させると、ナトリウムイオンと塩化物イオンが結びついて、Dは、塩化ナトリウムです。",
                         lambda s, f: [ReplacementTransform(s.ph["D"], M("NaCl", th.SIZE_BODY, th.OK).move_to(s.ph["D"]))])],
                 ans="m:A H<sup>+</sup>　B OH<sup>−</sup>　C H<sub>2</sub>O　D NaCl", sa="答えは、Aが H⁺、Bが OH⁻、Cが H₂O、Dが NaCl です。", **K)
        self.sub(tag="(2)", q=["中和とは、酸性を示す（①）", "イオンと、アルカリ性を示す", "（②）イオンが結びついて", "（③）ができる反応。"], sq="二問目。中和とは、どんな反応か、かっこに入る言葉を答えましょう。", thk=6,
                 steps=[("① 水素イオン　H⁺", "酸性を示すのは、水素イオンです。"), ("② 水酸化物イオン　OH⁻", "アルカリ性を示すのは、水酸化物イオンです。"), ("③ 水　H₂O", "二つが結びついて、水ができる反応です。")],
                 ans="① 水素　② 水酸化物　③ 水", sa="答えは、水素、水酸化物、水です。", **K)
        self.sub(tag="(3)", q=["酸の陰イオンと、アルカリの", "陽イオンが結びついて", "できる物質は？"], sq="三問目。酸の陰イオンと、アルカリの陽イオンが結びついてできる物質は、何でしょう。", thk=4,
                 steps=[("m:Cl<sup>−</sup>（酸の陰イオン）＋ Na<sup>+</sup>（アルカリの陽イオン）→ NaCl", "たとえば、塩化物イオンとナトリウムイオンで、塩化ナトリウムです。")],
                 ans="塩", sa="答えは、塩です。", wide=True, **K)
        self.sub(tag="(4)", q=["次のとき、水溶液は何性か。", "① H⁺ と OH⁻ の数が等しい", "② OH⁻ の方が多い"], sq="四問目。次のとき、水溶液は何性になるでしょう。一つ目、水素イオンと水酸化物イオンの数が等しいとき。二つ目、水酸化物イオンの方が多いとき。", thk=7,
                 steps=[("① 数が等しい → 全部が水になる → 中性", "数が等しいと、すべて水になって、中性です。"), ("② OH⁻ が余る → アルカリ性", "水酸化物イオンが余ると、アルカリ性です。")],
                 ans="① 中性　② アルカリ性", sa="答えは、一つ目が中性、二つ目がアルカリ性です。", **K)
        self.sub(tag="(5)", q=["HClとNaOHの中和でできる", "塩（NaCl）は、電解質か、", "非電解質か。"], sq="五問目。塩酸と水酸化ナトリウムでできる塩化ナトリウムは、電解質でしょうか、非電解質でしょうか。", thk=5,
                 steps=[("m:NaCl → Na<sup>+</sup> ＋ Cl<sup>−</sup>（水の中で電離）", "塩化ナトリウムは、水の中で、ナトリウムイオンと塩化物イオンに電離します。"), ("電離する物質 ＝ 電解質", "電離する物質ですから、電解質です。")],
                 ans="電解質", sa="答えは、電解質です。", wide=True, **K)
        self.sub(tag="(6)", q=["うすい硫酸と水酸化バリウム", "でできる塩は、水に溶けやすい", "か、溶けにくいか。"], sq="六問目。うすい硫酸と水酸化バリウム水溶液でできる塩は、水に溶けやすいでしょうか、溶けにくいでしょうか。", thk=5,
                 steps=[("m:BaSO<sub>4</sub> は白い沈殿になる", "硫酸バリウムは、白い沈殿になって、水の底にたまります。"), ("沈殿 ＝ 水に溶けにくい", "沈殿になるのは、水に溶けにくいからです。")],
                 ans="溶けにくい", sa="答えは、溶けにくい、です。", wide=True, **K)


class C3P66Ba(C3P66B):
    """C3P66B 前半（長いので分割）。"""
    SUB_RANGE = (0, 3)


class C3P66Bb(C3P66B):
    """C3P66B 後半。"""
    SUB_RANGE = (3, 99)

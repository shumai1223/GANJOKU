from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib.chem_fixed import Slots
from lib import theme as th
from lib.text import T, M
from model import chem as C

YEL, GRN, BLU = "#F2D64B", "#6FBF73", "#4C7BEA"
COL = {"黄": YEL, "緑": GRN, "青": BLU}


def legend(kinds, y=-2.2, x0=1.0, step=1.45):
    g = VGroup()
    for k in kinds:
        d = ion(k, 1.0, dot=True).scale(0.8)
        tx = ion(k, 1.0)[1].copy() if k != "H2O" else M("H<sub>2</sub>O", th.SIZE_NOTE, th.TEXT)
        t = M({"H+": "H<sup>+</sup>", "OH-": "OH<sup>−</sup>", "Na+": "Na<sup>+</sup>", "Cl-": "Cl<sup>−</sup>", "H2O": "H<sub>2</sub>O",
               "SO4 2-": "SO<sub>4</sub><sup>2−</sup>", "Ba2+": "Ba<sup>2+</sup>", "BaSO4": "BaSO<sub>4</sub>"}[k], th.SIZE_NOTE, th.TEXT)
        g.add(VGroup(d, t).arrange(RIGHT, buff=0.12))
    g.arrange(RIGHT, buff=0.3).move_to([3.6, y, 0])
    return g


def tubes_fig(s, states, names, xs=None, dotkinds=("H+", "Cl-", "Na+", "OH-", "H2O"), w=1.55, h=3.9, cy=0.2, cols=3):
    """A〜D（または A〜E）の小さなビーカー。ion は dot（文字なしの丸）。states は model の個数の辞書のリスト。"""
    n = len(states)
    xs = xs or [0.9 + (6.0 / (n - 0.0)) * i + (6.0 / n) / 2 - 0.3 for i in range(n)]
    g = VGroup()
    s.tubes = []
    for st, nm, x in zip(states, names, xs):
        col = COL[C.btb_color(st.get("H+", 0), st.get("OH-", 0))]
        b = Beaker(w, h, 0.8, color=col, opacity=0.5).move_to([x, cy, 0])
        ib = IonBeaker(b, cell=0.64, scale=0.7)
        items = ib.fill({k: st.get(k, 0) for k in dotkinds if st.get(k, 0)})
        lab = T(nm, th.SIZE_BODY, th.TEXT, weight="BOLD").move_to([x, cy + h / 2 + 0.4, 0])
        g.add(VGroup(b, items, lab))
        s.tubes.append((b, ib, items))
    return g


class C4P68A(ChemScene):
    """練習問題3 中和とイオンの数の変化（p.68）"""

    def construct(self):
        K = dict(kind="練習3", page="p.68")
        vols = [0, 2, 4, 6]
        sets = [C.F(v, 2) for v in vols]                 # NaOH 2 cm³ ＝ 1組
        states = [C.mix_hcl_naoh(2, k) for k in sets]
        colors = [C.btb_color(st["H+"], st["OH-"]) for st in states]
        assert colors == ["黄", "黄", "緑", "青"]
        names = ["A", "B", "C", "D"]
        q0 = ["試験管A〜Dに、BTB入り", "塩酸5cm³ずつ。NaOH水溶液を", "0,2,4,6cm³加えた。", "A黄　B黄　C緑　D青"]

        def fig(s):
            g = tubes_fig(s, states, names, xs=[1.15, 2.8, 4.45, 6.1])
            leg = legend(["H+", "Cl-", "Na+", "OH-", "H2O"], y=-2.05, step=1.4)
            leg.scale(0.85).move_to([3.6, -2.2, 0])
            s.leg = leg
            return VGroup(g, leg)
        self.sub(tag="(1)", q=q0 + ["中和は何イオンと何イオン", "から水ができる反応か。"], sq="練習三。試験管AからDに、BTB溶液を入れた塩酸を五立方センチメートルずつ入れ、水酸化ナトリウム水溶液を、ゼロ、二、四、六立方センチメートル加えました。一問目。中和は、何イオンと何イオンから、水ができる反応でしょう。",
                 fig=fig, thk=5,
                 steps=[("m:H<sup>+</sup> ＋ OH<sup>−</sup> → H<sub>2</sub>O", "酸性のもとの水素イオンと、アルカリ性のもとの水酸化物イオンが、結びつきます。")],
                 ans="水素イオンと水酸化物イオン", sa="答えは、水素イオンと、水酸化物イオンです。", **K)

        def big2(s):
            b = Beaker(6.4, 4.4, 0.7, color=GRN, opacity=0.5).move_to([3.6, -0.2, 0])
            s.sl = Slots(b, 3, 1.6, scale=1.45, y_pad=0.9)
            s.bb = b
            return b

        def add_na_oh(s, f):
            ms, an = [], []
            for kind, c, r in [("Na+", 0, 0), ("Na+", 1, 0), ("OH-", 0, 1), ("OH-", 1, 1)]:
                m, a = s.sl.drop(kind, c, r)
                s.add(s.extra(m))
                an.append(a)
            return an
        self.sub(tag="(2)", q=["NaOH水溶液4cm³に含まれる", "イオンを、図2にモデルで", "かき入れる。"], sq="二問目。水酸化ナトリウム水溶液四立方センチメートルに含まれるイオンを、モデルでかき入れましょう。",
                 fig=big2, thk=8, think_prompt="何個ずつ入るでしょう。",
                 steps=[("C：NaOH 4cm³ で ちょうど中性", "試験管Cは、水酸化ナトリウム四立方センチメートルで、ちょうど中性です。"),
                        ("m:塩酸5cm³ に H<sup>+</sup> 2個 → OH<sup>−</sup> も 2個", "塩酸のH⁺が二個ですから、同じ二個の OH⁻ で、ちょうど中和したことになります。"),
                        ("m:NaOH → Na<sup>+</sup> ＋ OH<sup>−</sup> だから", "水酸化ナトリウムは、Na⁺ と OH⁻ が、同じ数ずつ。", add_na_oh)],
                 ans="m:Na<sup>+</sup> 2個、OH<sup>−</sup> 2個", sa="答えは、Na⁺ が二個、OH⁻ が二個です。", **K)

        def hl_col(i, kind):
            def fn(s, f):
                b, ib, items = s.tubes[i]
                return [Indicate(m, color=th.WARN, scale_factor=1.6) for m in items if m.kind == kind]
            return fn

        def hl_all(kind):
            def fn(s, f):
                return [Indicate(m, color=th.WARN, scale_factor=1.6) for b, ib, items in s.tubes for m in items if m.kind == kind]
            return fn
        self.sub(tag="(3)", q=["A〜Dのすべてで、数が同じ", "イオンの化学式は？"], sq="三問目。AからDのすべてで、数が同じイオンは、何でしょう。化学式で答えます。",
                 fig=fig, thk=7,
                 steps=[("m:H<sup>+</sup> は 2,1,0,0 個 → 変わる", "水素イオンは、反応して減るので、変わります。"),
                        ("m:OH<sup>−</sup> も 反応する → 変わる", "水酸化物イオンも、反応して消えるので、変わります。"),
                        ("m:Cl<sup>−</sup> は 反応せず 2個のまま", "塩化物イオンは、どの試験管も反応せず、二個のままです。", hl_all("Cl-"))],
                 ans="m:Cl<sup>−</sup>", sa="答えは、Cl⁻ です。", **K)
        self.sub(tag="(4)", q=["A〜Dのうち、OH⁻を含む", "ものはどれか。（すべて）"], sq="四問目。AからDのうち、水酸化物イオンを含むものは、どれでしょう。", fig=fig, thk=6,
                 steps=[("A, B：H⁺ が余る → OH⁻ なし", "AとBは、水素イオンが余るので、水酸化物イオンはありません。"),
                        ("C：ちょうど中和 → OH⁻ なし", "Cは、ちょうど中和したので、ありません。"),
                        ("D：OH⁻ が余る（アルカリ性・青）", "Dは、水酸化物イオンが余って、アルカリ性です。", hl_all("OH-"))],
                 ans="D", sa="答えは、Dだけです。", **K)

        def tubeB(s):
            b = Beaker(6.4, 4.4, 0.7, color=YEL, opacity=0.5).move_to([3.6, -0.2, 0])
            s.sl = Slots(b, 3, 1.6, scale=1.45, y_pad=0.9)
            s.sl.put("H2O", 0, 0)
            g = VGroup(b, s.sl.items[(0, 0)])
            frame = DashedVMobject(Rectangle(width=4.6, height=3.3, stroke_color=th.WARN, stroke_width=4).move_to([4.5, -0.35, 0]), num_dashes=40)
            s.dframe = frame
            return VGroup(g, frame, T("試験管B", th.SIZE_NOTE, th.TEXT).move_to([3.6, 2.4, 0]))

        def addB(s, f):
            an = []
            for kind, c, r in [("H+", 1, 0), ("Cl-", 2, 0), ("Cl-", 1, 1), ("Na+", 2, 1)]:
                m, a = s.sl.drop(kind, c, r)
                s.add(s.extra(m))
                an.append(a)
            return an
        exp = C.mix_hcl_naoh(2, 1)
        assert exp == {"H+": 1, "Cl-": 2, "Na+": 1, "OH-": 0, "H2O": 1}
        self.sub(tag="(5)", q=["試験管Bの点線の枠内に", "あてはまるイオンを、図1", "にならってかき入れる。", "（底に H₂O が1個）"], sq="五問目。試験管Bの点線の枠の中に、あてはまるイオンを、モデルでかき入れましょう。底には、水が一個かいてあります。",
                 fig=tubeB, thk=8,
                 steps=[("B：NaOH 2cm³ → 1組（Na⁺1, OH⁻1）", "Bは、水酸化ナトリウム二立方センチメートル。一組の Na⁺ と OH⁻ が入ります。"),
                        ("m:OH<sup>−</sup> 1個 ＋ H<sup>+</sup> 1個 → H<sub>2</sub>O 1個", "OH⁻ は H⁺ と結びついて、水が一個できます。これが底の水です。"),
                        ("m:残り：H<sup>+</sup> 1, Cl<sup>−</sup> 2, Na<sup>+</sup> 1", "残るのは、H⁺ が一個、Cl⁻ が二個、Na⁺ が一個です。", addB)],
                 ans="m:H<sup>+</sup> 1個、Cl<sup>−</sup> 2個、Na<sup>+</sup> 1個", sa="答えは、H⁺ が一個、Cl⁻ が二個、Na⁺ が一個です。", **K)


class C4P68B(ChemScene):
    """練習問題4 沈殿ができる中和（p.68）"""

    def construct(self):
        K = dict(kind="練習4", page="p.68")
        a_sets = 2                       # 硫酸10 cm³ ＝ 2組（Ba(OH)₂ 4 cm³ で中性になる）
        ba = [0, 1, 2, 3, 4]             # 2 cm³ ずつ加えた回数 ＝ 組数
        states = [C.mix_h2so4_baoh2(a_sets, b) for b in ba]
        assert [C.btb_color(s_["H+"], s_["OH-"]) for s_ in states] == ["黄", "黄", "緑", "青", "青"]
        names = list("ABCDE")
        precip = [s_["BaSO4"] for s_ in states]
        q0 = ["うすい硫酸10cm³＋BTB（液A）", "水酸化バリウム水溶液2cm³を", "4回加えた（液B〜E）。", "色：黄・黄・緑・青・青"]

        def fig(s):
            g = VGroup()
            s.tubes = []
            xs = [0.95 + 1.3 * i for i in range(5)]
            for st, nm, x in zip(states, names, xs):
                col = COL[C.btb_color(st["H+"], st["OH-"])]
                b = Beaker(1.15, 2.7, 0.8, color=col, opacity=0.5).move_to([x, 0.5, 0])
                items = VGroup()
                kinds = [k for k in ("H+", "OH-", "SO4 2-", "Ba2+") for _ in range(int(st[k]))]
                ib = IonBeaker(b, cell=0.42, dot=True)
                items = ib.fill({k: st[k] for k in ("H+", "SO4 2-", "Ba2+", "OH-") if st[k]})
                # 沈殿は底にたまる白い四角
                sed = VGroup(*[Rectangle(width=0.3, height=0.2, stroke_width=0, fill_color="#F2F4F8", fill_opacity=1).move_to([x - 0.3 + 0.3 * j, b.get_bottom()[1] + 0.2, 0]) for j in range(int(precip[names.index(nm)]))])
                lab = T(nm, th.SIZE_BODY, th.TEXT, weight="BOLD").move_to([x, 2.25, 0])
                g.add(VGroup(b, items, sed, lab))
                s.tubes.append((b, ib, items, sed))
            leg = VGroup(*[VGroup(ion(k, 1.0, dot=True).scale(0.8), M({"H+": "H<sup>+</sup>", "OH-": "OH<sup>−</sup>", "SO4 2-": "SO<sub>4</sub><sup>2−</sup>", "Ba2+": "Ba<sup>2+</sup>"}[k], th.SIZE_NOTE)).arrange(RIGHT, buff=0.1)
                           for k in ("H+", "SO4 2-", "Ba2+", "OH-")]).arrange(RIGHT, buff=0.3)
            leg.add(VGroup(Rectangle(width=0.3, height=0.2, stroke_width=0, fill_color="#F2F4F8", fill_opacity=1), M("BaSO<sub>4</sub>", th.SIZE_NOTE)).arrange(RIGHT, buff=0.1))
            leg.arrange(RIGHT, buff=0.22).scale(0.85).move_to([3.7, -1.55, 0])
            return VGroup(g, leg)

        def hl(idx, which=3):
            return lambda s, f: [Create(s.extra(SurroundingRectangle(VGroup(*[s.tubes[i][0] for i in idx]), color=th.OK, buff=0.1, stroke_width=5)))]
        self.sub(tag="(1)", q=q0 + ["沈んだ白い固体の物質名は？"], sq="練習四。うすい硫酸に、水酸化バリウム水溶液を二立方センチメートルずつ加える実験です。一問目。沈んだ白い固体は、何でしょう。",
                 fig=fig, thk=6,
                 steps=[("m:H<sub>2</sub>SO<sub>4</sub> ＋ Ba(OH)<sub>2</sub> → BaSO<sub>4</sub> ＋ 2H<sub>2</sub>O", "硫酸と水酸化バリウムが中和すると、塩の硫酸バリウムができます。"), ("水に溶けにくい → 白い沈殿", "水に溶けにくいので、白い沈殿になります。")],
                 ans="硫酸バリウム", sa="答えは、硫酸バリウムです。", wide=False, **K)
        self.sub(tag="(2)", q=["4回の操作で、中和が起こった", "のは何回目か。（すべて）"], sq="二問目。四回の操作のうち、中和が起こったのは、何回目でしょう。すべて答えます。", fig=fig, thk=7,
                 steps=[("1回目：H⁺ が残っている → 中和が起こる", "一回目は、水素イオンが残っています。中和が起こります。", hl([0, 1])),
                        ("2回目：ちょうど中性 → 中和が起こる", "二回目で、ちょうど中性になります。ここまで中和です。", hl([1, 2])),
                        ("3・4回目：H⁺ がもうない → 起こらない", "三回目と四回目は、水素イオンがもうないので、中和は起こりません。")],
                 ans="1回目と2回目", sa="答えは、一回目と二回目です。", **K)
        self.sub(tag="(3)", q=["新たに白色固体ができな", "かったのは何回目か。（すべて）"], sq="三問目。新たに白い固体ができなかったのは、何回目でしょう。すべて答えます。", fig=fig, thk=6,
                 steps=[("白い固体 ＝ 中和でできる BaSO₄", "白い固体は、中和でできる硫酸バリウムです。"),
                        ("中和が止まった 3・4回目", "中和が止まった、三回目と四回目は、新しくできません。", lambda s, f: [Create(s.extra(SurroundingRectangle(VGroup(*[s.tubes[i][0] for i in (3, 4)]), color=th.OK, buff=0.1, stroke_width=5)))])],
                 ans="3回目と4回目", sa="答えは、三回目と四回目です。", **K)

        def cur(s, f):
            an = []
            for i in (0, 1, 3, 4):
                an.append(Create(s.extra(SurroundingRectangle(s.tubes[i][0], color=th.OK, buff=0.08, stroke_width=5))))
            return an
        self.sub(tag="(4)", q=["液A〜Eに電極を入れて", "電圧を加えたとき、電流が", "流れるものはどれか。", "（すべて）"], sq="四問目。液AからEに電極を入れて、電圧を加えたとき、電流が流れるのは、どれでしょう。すべて答えます。", fig=fig, thk=8, think_prompt="イオンがあるかを見ましょう。",
                 steps=[("電流 ＝ 水溶液中のイオンが運ぶ", "電流が流れるのは、水溶液の中に、イオンがあるときです。"),
                        ("C：イオンが0個 → 流れない", "Cには、ちょうど中和したので、水溶液中にイオンがほとんどありません。水と沈殿だけです。"),
                        ("A, B, D, E：イオンがある → 流れる", "A、B、D、Eには、イオンが残っていて、電流が流れます。", cur)],
                 ans="A, B, D, E", sa="答えは、A、B、D、Eです。Cは流れません。", **K)


class C4P68Aa(C4P68A):
    """C4P68A 前半（長いので分割）。"""
    SUB_RANGE = (0, 3)


class C4P68Ab(C4P68A):
    """C4P68A 後半。"""
    SUB_RANGE = (3, 99)

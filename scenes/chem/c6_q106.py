from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib.chem_fixed import Slots
from lib import theme as th
from lib.text import T, M
from model import chem as C
from scenes.chem.c6_common import *

STAGE_COL = [YEL, YEL, GRN, BLU, BLU]
NAMES = "ABCDE"


def _letters(s, cur):
    s.lt = []
    g = VGroup()
    for i, n in enumerate(NAMES):
        t = T(n, th.SIZE_BODY, th.WARN if i == cur else th.MUTED, weight="BOLD").move_to([1.5 + 1.15 * i, 2.55, 0])
        s.lt.append(t)
        g.add(t)
    return g


def stage_fig(s, start=0):
    """大きなビーカー1つで A→E を順に見せる（右カラム）。"""
    b = Beaker(6.4, 4.4, 0.92, color=STAGE_COL[start], opacity=0.5).move_to([3.7, -0.1, 0])
    sl = Slots(b, 4, 1.3, scale=1.3, y_pad=0.8)
    if start == 0:
        spec = [("Cl-", 0, 0), ("Cl-", 1, 0), ("H+", 0, 1), ("H+", 1, 1)]
    else:
        spec = [("Cl-", 0, 0), ("Cl-", 1, 0), ("H2O", 0, 1), ("H2O", 1, 1), ("Na+", 3, 1), ("Na+", 1, 2)]
    ions = sl.fill(spec)
    s.sl, s.bb, s.stage = sl, b, start
    exp = {k: v for k, v in C.q106_beaker(start).items() if v}
    assert sl.counts() == exp, (sl.counts(), exp)
    return VGroup(b, ions, _letters(s, start))


def go(s, i):
    """段 i-1 → i（NaOH を 1 組加える）。落下と寄り合いは自分で再生し、最後に同時に見せるアニメを返す。
    個数は model と突き合わせる。"""
    sl, b = s.sl, s.bb
    assert i == s.stage + 1
    drops = {1: [("OH-", 2, 1), ("Na+", 3, 1)], 2: [("OH-", 0, 2), ("Na+", 1, 2)],
             3: [("OH-", 2, 2), ("Na+", 3, 2)], 4: [("OH-", 2, 0), ("Na+", 3, 0)]}[i]
    merge = {1: ((1, 1), (2, 1)), 2: ((0, 1), (0, 2))}.get(i)
    dr = []
    for kind, c, r in drops:
        m, a = sl.drop(kind, c, r)
        s.add(s.extra(m))
        dr.append(a)
    grp = AnimationGroup(*dr, run_time=1.3)
    if merge:
        s.play(grp)
        ap, fu, w = sl.merge(*merge[0], *merge[1], "H2O")
        s.extra(w)
        s.play(ap)
        post = [fu]
    else:
        post = [grp]
    if STAGE_COL[i] != STAGE_COL[i - 1]:
        post.append(b.liquid_anim(color=STAGE_COL[i]))
    post.append(s.lt[i - 1].animate.set_color(th.MUTED))
    post.append(s.lt[i].animate.set_color(th.WARN))
    s.stage = i
    exp = {k: v for k, v in C.q106_beaker(i).items() if v}
    assert sl.counts() == exp, (i, sl.counts(), exp)
    return post


def go_to(s, j):
    """現在の段から j 段まで進める。最後の1段ぶんのアニメだけ返す。"""
    while True:
        post = go(s, s.stage + 1)
        if s.stage == j:
            return post
        s.play(*post, run_time=0.8)


def hl(s, kind):
    return [Indicate(m, color=th.WARN, scale_factor=1.4) for m in s.sl.items.values() if m.kind == kind]


def two_fig(s):
    g = VGroup()
    s.two = []
    for n, (cx, i) in enumerate([(2.1, 0), (5.3, 1)]):
        b = Beaker(3.0, 4.2, 0.92, color=YEL, opacity=0.5).move_to([cx, -0.15, 0])
        sl = Slots(b, 2, 1.3, scale=1.2, y_pad=0.75)
        spec = [("Cl-", 0, 0), ("Cl-", 1, 0), ("H+", 0, 1), ("H+", 1, 1)] if i == 0 else [("Cl-", 0, 0), ("Cl-", 1, 0), ("H+", 0, 1), ("Na+", 1, 1), ("H2O", 0, 2)]
        ions = sl.fill(spec)
        exp = {k: v for k, v in C.q106_beaker(i).items() if v}
        assert sl.counts() == exp, (sl.counts(), exp)
        cap = M(f"{NAMES[i]}：H<sup>+</sup> {exp.get('H+', 0)}個", th.SIZE_NOTE, th.WARN).move_to([cx, 2.55, 0])
        s.two.append(sl)
        g.add(VGroup(b, ions, cap))
    return g


class C6Q106(ChemScene):
    """PDF 問106（前期中間）：塩酸に NaOH 水溶液を加えていくときのイオンのモデル A〜E。"""

    def construct(self):
        K = dict(kind="問106", page="PDF p.11")
        ctx = ["塩酸にNaOH水溶液を", "1組ずつ加えたモデル（A〜E）。"]
        self.sub(tag="(1)", q=ctx + ["(1) 緑色のBTB溶液で黄色に", "なるのは？（すべて）"], sq="問百六です。塩酸に、水酸化ナトリウム水溶液を、少しずつ加えたときの、イオンのモデルです。一問目。緑色のBTB溶液を加えたとき、黄色になるのはどれでしょう。すべて選びましょう。",
                 fig=lambda s: stage_fig(s, 0), thk=6, think_prompt="酸性になっているのはどれ？",
                 steps=[("m:A：H<sup>+</sup> が 2個 → 酸性 → 黄", "Aは、水素イオンが二個あります。酸性なので、黄色です。", lambda s, f: hl(s, "H+")),
                        ("m:B：H<sup>+</sup> が 1個 残る → 黄", "NaOHを一組加えると、水素イオンが一個、水になります。でも、まだ一個残っているので、黄色です。", lambda s, f: go_to(s, 1)),
                        ("m:C：H<sup>+</sup>・OH<sup>−</sup> が 0 → 緑", "Cは、どちらも残らず、ちょうど中和です。緑色です。", lambda s, f: go_to(s, 2)),
                        ("m:D・E：OH<sup>−</sup> が余る → 青", "DとEは、水酸化物イオンが余って、アルカリ性。青色です。", lambda s, f: go_to(s, 4))],
                 ans="A, B", sa="答えは、AとBです。", **K)
        self.sub(tag="(2)", q=["A、Bの水溶液をMgと", "反応させると、Aの方が", "気体が多く出た。", "理由を「イオン」を使って", "説明せよ。"], sq="二問目。AとBの水溶液を、マグネシウムと反応させたところ、Aの方が、気体が多く出ました。その理由を、イオンという言葉を使って説明しましょう。",
                 fig=two_fig, thk=9, think_prompt="何の数がちがう？",
                 steps=[("m:A：H<sup>+</sup> 2個　B：H<sup>+</sup> 1個", "水素イオンの数を比べます。Aは二個、Bは一個です。", lambda s, f: [Indicate(m, color=th.WARN, scale_factor=1.4) for sl in s.two for m in sl.items.values() if m.kind == "H+"]),
                        ("m:Mg ＋ 2H<sup>+</sup> → Mg<sup>2+</sup> ＋ H<sub>2</sub>", "マグネシウムは、水素イオンと反応して、水素になります。"),
                        ("H⁺ が多い A の方が H₂ が多い", "水素イオンが多いAの方が、水素がたくさん出ます。")],
                 ans="水素イオンの数が、Aの方が多いから。", sa="答えは、水素イオンの数が、Aの方が多いから、です。", **K)
        self.sub(tag="(3)", q=["イオンの数が変化していない", "のは、何イオンか。"], sq="三問目。AからEで、イオンの数が変化していないのは、何イオンでしょう。", fig=lambda s: stage_fig(s, 0), thk=6,
                 steps=[("m:H<sup>+</sup> は減る　Na<sup>+</sup> は増える", "水素イオンは、だんだん減ります。ナトリウムイオンは、増えます。水酸化物イオンは、あとから現れます。", lambda s, f: go_to(s, 4)),
                        ("m:Cl<sup>−</sup> は ずっと 2個", "塩化物イオンは、反応に加わらないので、ずっと二個のままです。", lambda s, f: hl(s, "Cl-"))],
                 ans="m:塩化物イオン Cl<sup>−</sup>", sa="答えは、塩化物イオンです。", **K)
        self.sub(tag="(4)", q=["Dの水溶液中のイオンの", "種類と数をモデルで示せ。"], sq="四問目。Dの水溶液の中の、イオンの種類と数を、モデルで示しましょう。Cの次の段階です。", fig=lambda s: stage_fig(s, 2), thk=8, think_prompt="Cからもう一組加えます。",
                 steps=[("m:C：Na<sup>+</sup>2・Cl<sup>−</sup>2・H<sub>2</sub>O 2", "Cは、ナトリウムイオン二個、塩化物イオン二個、水二個です。"),
                        ("m:D ＝ C ＋ NaOH 1組（Na<sup>+</sup>・OH<sup>−</sup>）", "Dは、Cに、水酸化ナトリウムを、もう一組加えたものです。", lambda s, f: go_to(s, 3)),
                        ("m:H<sup>+</sup> がないので OH<sup>−</sup> が 1個 余る", "もう水素イオンがないので、水酸化物イオンは、水にならず、余ります。", lambda s, f: hl(s, "OH-"))],
                 ans="m:Na<sup>+</sup> 3　Cl<sup>−</sup> 2　OH<sup>−</sup> 1　H<sub>2</sub>O 2", sa="答えは、ナトリウムイオン三個、塩化物イオン二個、水酸化物イオン一個、水二個です。", **K)

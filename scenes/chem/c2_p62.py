from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib.chem_apparatus import *
from lib.chem_figs import *
from lib import theme as th
from lib.text import T, M


def hl_strip(name, color=th.OK):
    return lambda s, f: [Create(s.extra(SurroundingRectangle(s.rig.strips[name], color=color, buff=0.08, stroke_width=5)))]


class C2P62A(ChemScene):
    """練習問題3 イオンの移動の実験（p.62）"""

    def fig(self, exp):
        def f(s):
            s.rig = litmus_rig(band="塩酸" if exp == 1 else "NaOH水溶液")
            s.ions, s.anims = litmus_run(s.rig, exp)
            return s.rig.group
        return f

    def run(self, s, f):
        for g in s.ions:
            s.add(s.extra(g))
        return s.anims

    def construct(self):
        K = dict(kind="練習3", page="p.62")
        q1 = ["硝酸カリウム水溶液のろ紙に", "リトマス紙をのせ、中央に", "塩酸をしみこませて電圧を", "加える。（実験1）"]
        self.sub(tag="(1)", q=q1 + ["陰極・陽極に引かれる", "イオンは？"], sq="練習三。ろ紙に赤と青のリトマス紙をのせ、中央に塩酸をしみこませて、電圧を加えます。陰極と陽極に引かれるイオンは、それぞれ何でしょう。",
                 fig=self.fig(1), thk=7, think_prompt="考えてみましょう。",
                 steps=[("m:HCl → H<sup>+</sup> ＋ Cl<sup>−</sup>", "塩酸は、水素イオンと塩化物イオンに電離しています。"),
                        ("m:H<sup>+</sup>（＋）→ 陰極（−）", "プラスの水素イオンは、陰極へ。マイナスの塩化物イオンは、陽極へ進みます。", self.run)],
                 ans="m:陰極：H<sup>+</sup>　陽極：Cl<sup>−</sup>", sa="答えは、陰極が水素イオン、陽極が塩化物イオンです。", wide=False, **K)
        self.sub(tag="(2)", q=["実験1で、色が変わった", "リトマス紙は？", "A〜Dから選ぶ。"], sq="二問目。実験一で、色が変わったリトマス紙は、どれでしょう。",
                 fig=self.fig(1), thk=6,
                 steps=[("酸性の正体は H⁺", "色を変えるのは、酸性のもとの水素イオンです。"),
                        ("H⁺ は陰極側（左）へ進む", "水素イオンは、陰極の左側へ進みます。", self.run),
                        ("左の青リトマス紙 → 赤", "左側で、青リトマス紙のCが、赤くなります。", hl_strip("C"))],
                 ans="C", sa="答えは、Cです。", **K)
        q2 = ["中央に水酸化ナトリウム水溶液", "をしみこませて、同じように", "電圧を加える。（実験2）"]
        self.sub(tag="(3)", q=q2 + ["陰極・陽極に引かれる", "イオンは？"], sq="三問目。中央を、水酸化ナトリウム水溶液にかえた実験二です。陰極と陽極に引かれるイオンは、何でしょう。",
                 fig=self.fig(2), thk=6,
                 steps=[("m:NaOH → Na<sup>+</sup> ＋ OH<sup>−</sup>", "水酸化ナトリウムは、ナトリウムイオンと水酸化物イオンに電離しています。"),
                        ("m:Na<sup>+</sup>（＋）→ 陰極（−）", "プラスのナトリウムイオンは陰極へ、マイナスの水酸化物イオンは陽極へ進みます。", self.run)],
                 ans="m:陰極：Na<sup>+</sup>　陽極：OH<sup>−</sup>", sa="答えは、陰極がナトリウムイオン、陽極が水酸化物イオンです。", **K)
        self.sub(tag="(4)", q=["実験2で、色が変わった", "リトマス紙は？", "A〜Dから選ぶ。"], sq="四問目。実験二で、色が変わったリトマス紙は、どれでしょう。",
                 fig=self.fig(2), thk=6,
                 steps=[("アルカリ性の正体は OH⁻", "色を変えるのは、アルカリ性のもとの水酸化物イオンです。"),
                        ("OH⁻ は陽極側（右）へ進む", "水酸化物イオンは、陽極の右側へ進みます。", self.run),
                        ("右の赤リトマス紙 → 青", "右側で、赤リトマス紙のBが、青くなります。", hl_strip("B"))],
                 ans="B", sa="答えは、Bです。", **K)
        self.sub(tag="(5)", q=["酸性の水溶液、アルカリ性の", "水溶液に共通して含まれる", "イオンは、それぞれ何か。"], sq="五問目。酸性の水溶液と、アルカリ性の水溶液に、それぞれ共通して含まれるイオンは、何でしょう。", thk=5,
                 steps=[("m:酸性　　 ← <b>H<sup>+</sup></b>", "実験一で、酸性の変化を起こしたのは、水素イオンでした。"),
                        ("m:アルカリ性 ← <b>OH<sup>−</sup></b>", "実験二で、アルカリ性の変化を起こしたのは、水酸化物イオンでした。")],
                 ans="m:酸性：H<sup>+</sup>　アルカリ性：OH<sup>−</sup>", sa="答えは、酸性が水素イオン、アルカリ性が水酸化物イオンです。", wide=True, **K)


class C2P62B(ChemScene):
    """練習問題4 BTB入りろ紙のイオンの移動（p.62）"""

    def fig(self, s):
        s.rig = btb_rig()
        s.ions, s.anims = btb_run(s.rig)
        return s.rig.group

    def run(self, s, f):
        for g in s.ions:
            s.add(s.extra(g))
        return s.anims

    def construct(self):
        K = dict(kind="練習4", page="p.62")
        q = ["食塩水と緑色のBTBを", "しみこませたろ紙の中央に", "A点（NaOH）、B点（HCl）。", "電圧を加える。"]
        self.sub(tag="(1)", q=q + ["A点・B点の色は？"], sq="練習四。食塩水と緑色のBTBをしみこませたろ紙の中央に、A点は水酸化ナトリウム、B点は塩酸をつけました。A点とB点は、何色になるでしょう。",
                 fig=self.fig, thk=7, think_prompt="考えてみましょう。",
                 steps=[("A：NaOH → アルカリ性 → 青", "水酸化ナトリウムはアルカリ性なので、A点は青です。"),
                        ("B：HCl → 酸性 → 黄", "塩酸は酸性なので、B点は黄色です。")],
                 ans="A：青色　B：黄色", sa="答えは、Aが青色、Bが黄色です。", **K)
        self.sub(tag="(2)", q=["A点の色の広がり方、", "B点の色の広がり方は、", "陰極側・陽極側のどちら？"], sq="二問目。A点の青色と、B点の黄色は、それぞれ陰極側と陽極側のどちらへ広がるでしょう。",
                 fig=self.fig, thk=7,
                 steps=[("A：OH⁻ が陽極へ → 青が右へ", "A点では、青のもとの水酸化物イオンが、陽極の右へ進みます。", self.run),
                        ("B：H⁺ が陰極へ → 黄が左へ", "B点では、黄色のもとの水素イオンが、陰極の左へ進みます。")],
                 ans="A：陽極側　B：陰極側", sa="答えは、Aが陽極側、Bが陰極側です。", **K)
        self.sub(tag="(3)", q=["A点の青色が広がる理由を", "答える。"], sq="三問目。A点で、青色が広がった理由を、答えましょう。", thk=7,
                 steps=[("青色のもと ＝ 水酸化物イオン", "青色のもとは、水酸化物イオンです。"),
                        ("−の電気をもつ → ＋の陽極へ引かれる", "マイナスの電気を持つので、プラスの陽極へ引かれて、移動します。")],
                 ans="OH⁻が陽極に引かれて移動するから", sa="答えは、水酸化物イオンが、陽極に引かれて移動するからです。", wide=True, **K)

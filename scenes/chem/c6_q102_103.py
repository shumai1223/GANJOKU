from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib.chem_apparatus import *
from lib.chem_figs import *
from lib import theme as th
from lib.text import T, M
from scenes.chem.c6_common import *

S102 = [("A", "塩酸"), ("B", "NaOH水溶液"), ("C", "砂糖水"), ("D", "食塩水"), ("E", "硫酸"), ("F", "アンモニア水"), ("G", "Ba(OH)<sub>2</sub>水溶液"), ("H", "レモン汁"), ("I", "石けん水")]
P102 = [("ア", "緑のBTBを青色に変える"), ("イ", "緑のBTBを黄色に変える"), ("ウ", "青リトマス紙を赤色に変える"), ("エ", "赤リトマス紙を青色に変える"),
        ("オ", "pHが7より大きい"), ("カ", "無色のフェノールフタレインを赤に"), ("キ", "Mgリボンから水素が発生"), ("ク", "電流を通す")]


class C6Q102(ChemScene):
    """PDF 問102 酸性・アルカリ性の水溶液（2学期中間）。"""

    def construct(self):
        K = dict(kind="問102", page="PDF p.7")

        def lst(s):
            s.pl = pick_list(S102, cols=2, x=3.6, ytop=1.9, colw=3.3, rowh=0.8)
            return s.pl

        def props(s):
            s.pp = pick_list(P102, cols=1, x=3.7, ytop=2.1, colw=6.4, rowh=0.62)
            return s.pp
        self.sub(tag="(1)", q=["A〜Iの水溶液から、", "酸性のものをすべて選ぶ。"], sq="問百二です。AからIの水溶液から、酸性のものを、すべて選びましょう。", fig=lst, thk=7,
                 steps=[("A 塩酸・E 硫酸 → 酸", "塩酸と硫酸は、酸です。", lambda s, f: recolor(s.pl, "AE", ACID_C)),
                        ("H レモン汁 → 酸（クエン酸）", "レモン汁も、酸性です。", lambda s, f: recolor(s.pl, "H", ACID_C)),
                        ("C 砂糖水・D 食塩水 → 中性", "砂糖水と食塩水は、中性です。")],
                 ans="A, E, H", sa="答えは、A、E、Hです。", **K)
        self.sub(tag="(2)", q=["ア〜クから、酸性の水溶液に", "共通する性質をすべて選ぶ。"], sq="二問目。ア からク から、酸性の水溶液に共通する性質を、すべて選びましょう。", fig=props, thk=10, think_prompt="酸性の性質を思い出しましょう。",
                 steps=[("イ BTBを黄に　ウ 青リトマスを赤に", "酸性は、BTB溶液が黄色、青いリトマス紙が赤になります。", lambda s, f: recolor(s.pp, "イウ", ACID_C)),
                        ("キ Mgで水素が発生", "マグネシウムを入れると、水素が発生します。", lambda s, f: recolor(s.pp, "キ", ACID_C)),
                        ("ク 電流を通す（電解質）", "水溶液の中でイオンに電離しているので、電流を通します。", lambda s, f: recolor(s.pp, "ク", ACID_C)),
                        ("ア エ オ カ は アルカリ性の性質", "アとエ、オ、カは、アルカリ性の性質です。")],
                 ans="イ, ウ, キ, ク", sa="答えは、イ、ウ、キ、クです。", **K)
        self.sub(tag="(3)", q=["A〜Iの水溶液から、", "アルカリ性のものをすべて選ぶ。"], sq="三問目。アルカリ性のものを、すべて選びましょう。", fig=lst, thk=7,
                 steps=[("B NaOH・G Ba(OH)₂ → アルカリ", "水酸化ナトリウムと、水酸化バリウムは、アルカリです。", lambda s, f: recolor(s.pl, "BG", ALK_C)),
                        ("F アンモニア水・I 石けん水 → アルカリ性", "アンモニア水と、石けん水も、アルカリ性です。", lambda s, f: recolor(s.pl, "FI", ALK_C))],
                 ans="B, F, G, I", sa="答えは、B、F、G、Iです。", **K)
        self.sub(tag="(4)", q=["(2)のア〜クから、アルカリ性の", "水溶液に共通する性質をすべて選ぶ。"], sq="四問目。ア からク から、アルカリ性の水溶液に共通する性質を、すべて選びましょう。", fig=props, thk=9,
                 steps=[("ア BTBを青に　エ 赤リトマスを青に", "アルカリ性は、BTB溶液が青色、赤いリトマス紙が青になります。", lambda s, f: recolor(s.pp, "アエ", ALK_C)),
                        ("オ pHが7より大きい　カ PPが赤", "ピーエイチは七より大きく、フェノールフタレイン溶液は赤になります。", lambda s, f: recolor(s.pp, "オカ", ALK_C)),
                        ("ク 電流を通す", "アルカリも電解質なので、電流を通します。", lambda s, f: recolor(s.pp, "ク", ALK_C))],
                 ans="ア, エ, オ, カ, ク", sa="答えは、ア、エ、オ、カ、クです。", **K)


class C6Q103(ChemScene):
    """PDF 問103 イオン・電離式・寒天の実験（後期中間）。"""

    def construct(self):
        K = dict(kind="問103", page="PDF p.8")
        self.sub(tag="(1)(2)", q=["酸性の水溶液に共通するイオン、", "アルカリ性の水溶液に共通する", "イオンの名前とイオン式は？"], sq="問百三です。酸性の水溶液と、アルカリ性の水溶液に、それぞれ共通するイオンの、名前とイオン式を答えましょう。", thk=7,
                 steps=[("m:酸性 ← 水素イオン H<sup>+</sup>", "酸性に共通するのは、水素イオンです。"), ("m:アルカリ性 ← 水酸化物イオン OH<sup>−</sup>", "アルカリ性に共通するのは、水酸化物イオンです。")],
                 ans="m:(1)水素イオン H<sup>+</sup>　(2)水酸化物イオン OH<sup>−</sup>", sa="答えは、水素イオン、H⁺。水酸化物イオン、OH⁻ です。", wide=True, **K)
        self.sub(tag="(3)", q=["次の物質が電離するようすを、", "化学式とイオン式で書く。", "① 塩酸 ② 硫酸 ③ 水酸化ナトリウム"], sq="三問目。塩酸、硫酸、水酸化ナトリウムが、電離するようすを、化学式とイオン式で書きましょう。", thk=8,
                 steps=[("m:① HCl → H<sup>+</sup> ＋ Cl<sup>−</sup>", "塩酸は、水素イオンと、塩化物イオンです。"),
                        ("m:② H<sub>2</sub>SO<sub>4</sub> → 2H<sup>+</sup> ＋ SO<sub>4</sub><sup>2−</sup>", "硫酸は、水素イオン二個と、硫酸イオンです。"),
                        ("m:③ NaOH → Na<sup>+</sup> ＋ OH<sup>−</sup>", "水酸化ナトリウムは、ナトリウムイオンと、水酸化物イオンです。")],
                 ans=None, wide=True, **K)

        def tube_f(shown):
            def tube(s):
                s.rig, s.ions, s.anims = tube_rig(center=(3.5, 0.5), width=5.9, height=2.4, strip_len=2.2, inset=0.9, x="HCl", pre=0.12)
                if shown:
                    s.rig.set_spread("L", 0.12)
                return VGroup(s.rig.group, T("X：うすい塩酸のろ紙", th.SIZE_NOTE, th.TEXT).move_to([3.5, -1.1, 0]))
            return tube

        def run(s, f):
            for g in s.ions:
                s.add(s.extra(g))
            return s.anims
        q4 = ["緑色のBTB入り寒天の中央に、", "うすい塩酸のろ紙をはさむ。", "ろ紙にふれた部分の色が変化した。"]
        self.sub(tag="(4)①", q=q4 + ["何色に変化したか。"], sq="四問目です。緑色のBTB溶液入りの寒天の中央に、うすい塩酸をしみこませたろ紙をはさみました。ろ紙にふれた部分は、何色に変化したでしょう。", fig=tube_f(False), thk=6,
                 steps=[("塩酸 → 酸性 → BTBは黄色", "塩酸は酸性なので、黄色になります。", lambda s, f: [s.rig.pre_anim])], ans="黄色", sa="答えは、黄色です。", **K)
        self.sub(tag="(4)②", q=["電圧を加えると、①の色に変化した", "部分が広がった。それは陽極方向", "か、陰極方向か。"], sq="電圧を加えると、黄色の部分が広がりました。陽極方向か、陰極方向か、答えましょう。", fig=tube_f(True), thk=6,
                 steps=[("m:H<sup>+</sup> は＋の電気を帯びたイオン", "黄色のもとは、プラスの電気を帯びた、水素イオンです。"), ("＋ → 陰極に引かれる → 黄色が陰極方向へ", "プラスなので陰極に引かれ、黄色は陰極方向へ広がります。", run)],
                 ans="陰極", sa="答えは、陰極です。", **K)
        self.sub(tag="(4)③", q=["②のように変化した理由を", "「〜の電気を帯びた〜イオンが", "〜極に引かれて移動したから。」", "の形で答える。"], sq="最後に、そのように変化した理由を、指定の形で答えましょう。", thk=8,
                 steps=[("＋の電気を帯びた", "まず、電気の種類は、プラスです。"), ("水素イオンが", "次に、イオンは、水素イオンです。"), ("陰極に引かれて移動したから。", "最後に、引かれる極は、陰極です。")],
                 ans="＋の電気を帯びた水素イオンが陰極に引かれて移動したから。", sa="答えは、プラスの電気を帯びた水素イオンが、陰極に引かれて移動したから、です。", wide=True, **K)

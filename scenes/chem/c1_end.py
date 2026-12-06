from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import grid_table
from lib import theme as th
from lib.text import T, M

H = "<span foreground='#FF8A8A'>H<sup>+</sup></span>"
OH = "<span foreground='#8FB5FF'>OH<sup>−</sup></span>"
TABLES = [
    [["", "電離式", "価数・強弱"],
     ["①", "H<sub>2</sub>SO<sub>4</sub> → 2H<sup>+</sup> ＋ SO<sub>4</sub><sup>2−</sup>", "2価の強酸"],
     ["②", "Al(OH)<sub>3</sub> → Al<sup>3+</sup> ＋ 3OH<sup>−</sup>", "3価の弱アルカリ"],
     ["③", "Ca(OH)<sub>2</sub> → Ca<sup>2+</sup> ＋ 2OH<sup>−</sup>", "2価の強アルカリ"],
     ["④", "KOH → K<sup>+</sup> ＋ OH<sup>−</sup>", "1価の強アルカリ"],
     ["⑤", "HCl → H<sup>+</sup> ＋ Cl<sup>−</sup>", "1価の強酸"]],
    [["", "電離式", "価数・強弱"],
     ["⑥", "HNO<sub>3</sub> → H<sup>+</sup> ＋ NO<sub>3</sub><sup>−</sup>", "1価の強酸"],
     ["⑦", "CH<sub>3</sub>COOH → CH<sub>3</sub>COO<sup>−</sup> ＋ H<sup>+</sup>", "1価の弱酸"],
     ["⑧", "H<sub>3</sub>PO<sub>4</sub> → PO<sub>4</sub><sup>3−</sup> ＋ 3H<sup>+</sup>", "3価の弱酸"],
     ["⑨", "HCN → CN<sup>−</sup> ＋ H<sup>+</sup>", "1価の弱酸"],
     ["⑩", "NH<sub>3</sub> ＋ H<sub>2</sub>O → NH<sub>4</sub><sup>+</sup> ＋ OH<sup>−</sup>", "1価の弱アルカリ"]],
    [["", "電離式", "価数・強弱"],
     ["⑪", "NaOH → Na<sup>+</sup> ＋ OH<sup>−</sup>", "1価の強アルカリ"],
     ["⑫", "Ba(OH)<sub>2</sub> → Ba<sup>2+</sup> ＋ 2OH<sup>−</sup>", "2価の強アルカリ"],
     ["⑬", "H<sub>2</sub>S → S<sup>2−</sup> ＋ 2H<sup>+</sup>", "2価の弱酸"],
     ["⑭", "Fe(OH)<sub>3</sub> → Fe<sup>3+</sup> ＋ 3OH<sup>−</sup>", "3価の弱アルカリ"],
     ["⑮", "H<sub>2</sub>C<sub>2</sub>O<sub>4</sub> → C<sub>2</sub>O<sub>4</sub><sup>2−</sup> ＋ 2H<sup>+</sup>", "2価の弱酸"]],
]
SAYS = [
    ["硫酸は、H⁺ を2個出す、2価の強酸です。", "水酸化アルミニウムは、OH⁻ を3個出す、3価の弱アルカリです。", "水酸化カルシウムは、2価の強アルカリです。",
     "水酸化カリウムは、1価の強アルカリです。", "塩酸は、1価の強酸です。"],
    ["硝酸は、1価の強酸です。", "酢酸は、1価の弱酸です。", "リン酸は、H⁺ を3個出す、3価の弱酸です。", "シアン化水素は、1価の弱酸です。",
     "アンモニアは、水と反応して OH⁻ を出す、1価の弱アルカリです。"],
    ["水酸化ナトリウムは、1価の強アルカリです。", "水酸化バリウムは、2価の強アルカリです。", "硫化水素は、2価の弱酸です。",
     "水酸化鉄は、3価の弱アルカリです。", "シュウ酸は、2価の弱酸です。"],
]


class C1Suppl(ChemScene):
    """補足：酸・アルカリの定義、価数、強弱（PDF 2ページ「酸・アルカリ演習」）"""
    def construct(self):
        self.title("補足：酸とアルカリの定義")
        tb = grid_table([["", "酸", "アルカリ"],
                         ["アレニウスの定義", "水に溶けて電離し、" + H + "を出す", "水に溶けて電離し、" + OH + "を出す"],
                         ["ブレンステッド・ローリー", "H<sup>+</sup> を相手に与える", "H<sup>+</sup> を相手から受けとる"]],
                        [3.9, 4.6, 4.6], 1.1, px=th.SIZE_NOTE + 2).move_to([0, 0.5, 0])
        self.say("ここから補足です。酸とアルカリの定義を、二通り確認します。")
        self.play(FadeIn(tb.lines), *[FadeIn(tb.cells[0][j]) for j in range(3)], run_time=0.8)
        self.sync()
        self.say("アレニウスの定義では、酸は H⁺ を、アルカリは OH⁻ を出すものです。")
        self.play(*[FadeIn(tb.cells[1][j]) for j in range(3)], run_time=0.8)
        self.sync()
        self.say("ブレンステッド・ローリーの定義では、酸は H⁺ を与え、アルカリは受けとります。")
        self.play(*[FadeIn(tb.cells[2][j]) for j in range(3)], run_time=0.8)
        self.sync()
        self.rule_screen(["価数＝１個の物質が出せる H⁺ または OH⁻ の数", "強酸・強アルカリ＝ほとんど全部が電離する"],
                         "価数は、一個の物質が出せる H⁺ か OH⁻ の数です。強いものは、ほとんど全部が電離します。", kicker="言葉", px=th.SIZE_BODY - 2)
        for k in range(3):
            if self.mobjects:
                self.wipe()
            self.title(f"電離式・価数・強弱（{k * 5 + 1}〜{k * 5 + 5}）")
            tb = grid_table(TABLES[k], [0.9, 7.6, 3.8], 0.85, px=th.SIZE_NOTE + 2).move_to([0, 0.15, 0])
            self.play(FadeIn(tb.lines), *[FadeIn(tb.cells[0][j]) for j in range(3)], run_time=0.5)
            for i in range(1, 6):
                self.say(SAYS[k][i - 1])
                self.play(*[FadeIn(tb.cells[i][j]) for j in range(3)], run_time=0.7)
                self.sync()
        self.say("多くの弱い酸やアルカリは、電離のしかたが一部だけです。")
        self.sync()


class C1End(ChemScene):
    def construct(self):
        self.xo([("青リトマス紙は アルカリ性で赤", "青リトマス紙は 酸性で 青 → 赤"),
                 ("BTB溶液は 酸性で青、アルカリ性で黄", "BTB溶液は 酸性＝黄、アルカリ性＝青")],
                "よくある間違いです。リトマス紙とBTB溶液の色を、取り違えないようにしましょう。")
        self.xo([("フェノールフタレインは 酸性で赤", "アルカリ性のときだけ 赤（ほかは無色）"),
                 ("中性のpHは 0", "中性のpHは 7（小さい＝酸性、大きい＝アルカリ性）")],
                "フェノールフタレイン溶液は、アルカリ性のときだけ赤です。中性のpHは七です。")
        self.summary_screen(["酸性 ＝ H⁺ が出る　アルカリ性 ＝ OH⁻ が出る", "BTB：酸性＝黄、中性＝緑、アルカリ性＝青", "リトマス：酸性で青→赤、アルカリ性で赤→青", "pH：7が中性、小さい＝酸性、大きい＝アルカリ性"],
                            "第一章のまとめです。酸性は H⁺、アルカリ性は OH⁻。指示薬の色を、しっかり覚えましょう。")

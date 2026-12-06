from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M


class C6End(ChemScene):
    """第6章のまとめ：問98〜106 で出る型。"""

    def construct(self):
        self.xo([("m:Na<sup>+</sup>・Cl<sup>−</sup> が BTB の色を変える", "m:色を変えるのは H<sup>+</sup> と OH<sup>−</sup> だけ"),
                 ("沈殿のあとも電流は流れる", "m:ちょうど中和した液は イオンがほぼ 0 で電流が流れない"),
                 ("濃さが半分でも 必要な量は同じ", "濃さが半分なら 必要な量は 2 倍（逆なら 1/2）")],
                "間違いやすい点です。色を変えるのは、H⁺ と OH⁻ だけ。ちょうど中和した液は、電流が流れません。濃さが半分なら、必要な量は二倍です。")
        self.summary_screen(["酸 → 黄・青リトマスが赤・Mgで水素", "アルカリ → 青・赤リトマスが青・PPが赤",
                             "m:H<sup>+</sup> ＋ OH<sup>−</sup> → H<sub>2</sub>O（中和）", "塩は結晶の形で見分ける（NaClは立方体）",
                             "量は 体積 × 濃さ の比で計算"],
                            "まとめです。酸性とアルカリ性の性質、中和のしくみ、塩の結晶、そして体積と濃さの比。この四つで、問九十八から百六まで、全部解けます。")

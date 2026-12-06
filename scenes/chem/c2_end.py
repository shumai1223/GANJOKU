from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M


class C2End(ChemScene):
    def construct(self):
        self.xo([("m:H<sup>+</sup>（陽イオン）は陽極へ引かれる", "m:H<sup>+</sup> は陰極（−）へ引かれる"),
                 ("m:OH<sup>−</sup>（陰イオン）は陰極へ引かれる", "m:OH<sup>−</sup> は陽極（＋）へ引かれる"),
                 ("m:Na<sup>+</sup> や Cl<sup>−</sup> が試験紙の色を変える", "m:色を変えるのは H<sup>+</sup> と OH<sup>−</sup> だけ")],
                "間違いやすいのは、極の向きです。陽イオンは陰極へ、陰イオンは陽極へ。色を変えるのは、H⁺ と OH⁻ だけです。")
        self.summary_screen(["m:電離：水に溶けて陽イオンと陰イオンに分かれる", "m:酸 → <b>H<sup>+</sup></b>　アルカリ → <b>OH<sup>−</sup></b>",
                             "陽イオンは陰極（−）、陰イオンは陽極（＋）へ", "色は、イオンが動いた向きに広がる"],
                            "まとめです。酸は H⁺、アルカリは OH⁻ を生じます。陽イオンは陰極へ、陰イオンは陽極へ動き、色は、その向きに広がります。")

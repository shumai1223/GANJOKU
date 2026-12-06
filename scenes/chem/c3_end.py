from manim import *
from lib.chem_flow import ChemScene
from lib import theme as th


class C3End(ChemScene):
    def construct(self):
        self.xo([("m:中和すると、必ず水溶液は中性になる", "m:混ぜた H<sup>+</sup> と OH<sup>−</sup> の数で決まる"),
                 ("m:中和でできる塩は、全部沈殿になる", "m:溶けやすい塩は水に溶けたまま"),
                 ("m:中和は、熱を吸収する反応", "m:中和は、熱が出る（発熱）反応")],
                "間違いやすい点です。中和しても、イオンの数しだいで、酸性やアルカリ性が残ります。塩は、溶けやすいものも多く、中和は発熱反応です。")
        self.summary_screen(["m:中和：<b>H<sup>+</sup></b> ＋ <b>OH<sup>−</sup></b> → <b>H<sub>2</sub>O</b>", "塩：酸の陰イオン＋アルカリの陽イオン",
                             "溶けやすい塩は蒸発、溶けにくい塩はろ過", "中和は発熱。ちょうど中和した点が中和点"],
                            "まとめです。中和は、H⁺ と OH⁻ が結びついて水になる反応です。塩は、酸の陰イオンとアルカリの陽イオンでできます。中和は発熱反応です。")

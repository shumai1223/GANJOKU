from manim import *
from lib.chem_flow import ChemScene, mk
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M

YEL, GRN, BLU = "#F2D64B", "#6FBF73", "#4C7BEA"


def three_beakers(s):
    """p.61 練習1 の図1：A 黄色、B 青色、C 緑色（BTB）。"""
    g = VGroup()
    s.bk = []
    for x, nm, col, cn in [(1.6, "A", YEL, "黄色"), (3.6, "B", BLU, "青色"), (5.6, "C", GRN, "緑色")]:
        b = Beaker(1.5, 1.8, 0.6, color=col, opacity=0.55).move_to([x, 0.5, 0])
        lab = T(f"{nm}", th.SIZE_BODY, th.TEXT, weight="BOLD").move_to([x, 1.9, 0])
        cl = T(cn, th.SIZE_NOTE, th.TEXT).move_to([x, -0.7, 0])
        s.bk.append(b)
        g.add(VGroup(b, lab, cl))
    return g


def hl(i):
    return lambda s, f: [Create(s.extra(SurroundingRectangle(f[i], color=th.OK, buff=0.12, stroke_width=5)))]


class C1P61A(ChemScene):
    """練習問題1 水溶液の性質（p.61）"""
    def construct(self):
        K = dict(kind="練習1", page="p.61")
        q = ["水溶液A〜Cに緑色の", "BTB溶液を加えたら、", "図の色になった。"]
        self.sub(tag="(1)①", q=q + ["無色のフェノールフタレイン溶液を", "赤色に変えるのは？"][:0] + ["①フェノールフタレインを赤に"], sq="練習一。A から C に緑色のBTB溶液を加えると、図の色になりました。まず、フェノールフタレイン溶液を赤色に変えるのは、どれでしょう。",
                 fig=three_beakers, thk=6, think_prompt="考えてみましょう。",
                 steps=[("フェノールフタレイン → アルカリ性", "フェノールフタレイン溶液が赤くなるのは、アルカリ性です。"), ("BTBが青色 → アルカリ性 → B", "BTBが青色なのは、B です。", hl(1))],
                 ans="B", sa="答えは、Bです。", **K)
        self.sub(tag="(1)②", q=q + ["②マグネシウムリボンを入れる", "と気体が発生するのは？"], sq="次に、マグネシウムリボンを入れると、気体が発生するのは、どれでしょう。",
                 fig=three_beakers, thk=5,
                 steps=[("気体（水素）が出る → 酸性", "水素が発生するのは、酸性です。"), ("BTBが黄色 → 酸性 → A", "BTBが黄色なのは、A です。", hl(0))],
                 ans="A", sa="答えは、Aです。", **K)
        self.sub(tag="(2)", q=["A〜Cと同じ性質の水溶液を", "ア〜カからすべて選ぶ。", "ア石灰水　イ食酢", "ウ水酸化ナトリウム水溶液", "エ炭酸水　オ塩酸", "カ塩化ナトリウム水溶液"], sq="二問目。A から C と同じ性質の水溶液を、ア から カ から、すべて選びましょう。",
                 fig=three_beakers, thk=9,
                 steps=[("m:A 酸性　　 → イ 食酢・エ 炭酸水・オ 塩酸", "Aは酸性です。食酢、炭酸水、塩酸が、酸性です。", hl(0)),
                        ("m:B アルカリ性 → ア 石灰水・ウ NaOH水溶液", "Bはアルカリ性です。石灰水と、水酸化ナトリウム水溶液です。", hl(1)),
                        ("m:C 中性　　 → カ 塩化ナトリウム水溶液", "Cは中性です。塩化ナトリウム水溶液が、あてはまります。", hl(2))],
                 ans="A イ・エ・オ　B ア・ウ　C カ", sa="答えは、Aがイ、エ、オ。Bがア、ウ。Cがカです。", **K)

        def rod(s):
            g = VGroup(Line([2.4, 2.0, 0], [3.6, -0.3, 0], stroke_color=WALL, stroke_width=8),
                       Polygon([2.4, -0.55, 0], [5.4, -0.55, 0], [5.8, -0.9, 0], [2.8, -0.9, 0], stroke_color="#DDE3F0", fill_color="#E0605F", fill_opacity=0.9))
            g.add(T("ガラス棒", th.SIZE_NOTE).move_to([2.5, 2.3, 0]), T("リトマス紙", th.SIZE_NOTE).move_to([4.9, -1.35, 0]))
            return g
        self.sub(tag="(3)", q=["ガラス棒を1回ごとに洗う", "必要があるのはなぜか？"], sq="三問目。リトマス紙で調べるとき、ガラス棒を一回ごとに洗う理由は、何でしょう。", fig=rod, thk=6,
                 steps=[("前の水溶液が棒に残る", "洗わないと、前の水溶液がガラス棒に残ります。"), ("次の水溶液にまざる", "それが次の水溶液にまざってしまいます。"), ("→ 正しく調べられない", "すると、正しい性質を調べられなくなります。")],
                 ans="前の水溶液がまざるから", sa="答えは、前の水溶液がまざって、正しく調べられなくなるからです。", **K)


class C1P61B(ChemScene):
    """練習問題2 酸・アルカリとその電離（p.61）"""
    EQ = [("m:① HCl → （　　） ＋ Cl<sup>−</sup>", "m:① HCl → <span foreground='#FF8A8A'><b>H<sup>+</sup></b></span> ＋ Cl<sup>−</sup>"),
          ("m:② H<sub>2</sub>SO<sub>4</sub> → 2（　　） ＋ SO<sub>4</sub><sup>2−</sup>", "m:② H<sub>2</sub>SO<sub>4</sub> → 2<span foreground='#FF8A8A'><b>H<sup>+</sup></b></span> ＋ SO<sub>4</sub><sup>2−</sup>"),
          ("m:③ HNO<sub>3</sub> → （　　） ＋ NO<sub>3</sub><sup>−</sup>", "m:③ HNO<sub>3</sub> → <span foreground='#FF8A8A'><b>H<sup>+</sup></b></span> ＋ NO<sub>3</sub><sup>−</sup>"),
          ("m:④ NaOH → Na<sup>+</sup> ＋ （　　）", "m:④ NaOH → Na<sup>+</sup> ＋ <span foreground='#8FB5FF'><b>OH<sup>−</sup></b></span>"),
          ("m:⑤ KOH → K<sup>+</sup> ＋ （　　）", "m:⑤ KOH → K<sup>+</sup> ＋ <span foreground='#8FB5FF'><b>OH<sup>−</sup></b></span>"),
          ("m:⑥ Ba(OH)<sub>2</sub> → Ba<sup>2+</sup> ＋ 2（　　）", "m:⑥ Ba(OH)<sub>2</sub> → Ba<sup>2+</sup> ＋ 2<span foreground='#8FB5FF'><b>OH<sup>−</sup></b></span>")]

    def fill(self, i):
        def fn(s, f):
            old = s._col.items[i]
            new = mk(self.EQ[i][1]).align_to(old, LEFT).match_y(old)
            return [Transform(old, new)]
        return fn

    def construct(self):
        K = dict(kind="練習2", page="p.61")
        names = ["塩酸", "硫酸", "硝酸", "水酸化ナトリウム", "水酸化カリウム", "水酸化バリウム"]
        steps = []
        for i in range(6):
            if i < 3:
                sd = f"{['一','二','三'][i]}つ目は{names[i]}。水素イオン、H⁺ が生じます。"
            else:
                sd = f"{['四','五','六'][i-3]}つ目は{names[i]}。水酸化物イオン、OH⁻ が生じます。"
            steps.append(("", sd, self.fill(i)))
        self.sub(tag="電離式", q=[e[0] for e in self.EQ], sq="練習二。酸とアルカリが電離するようすを、式で表します。かっこに入るイオンを考えましょう。", thk=10,
                 steps=steps, ans=None, wide=True, think_prompt="六つの式を、考えてみましょう。", **K)
        self.sub(tag="(1)", q=["①〜③の（　）に共通する", "イオンは？化学式で。"], sq="一問目。一から三のかっこに共通するイオンは、何でしょう。", thk=4,
                 steps=[("m:① ② ③ はどれも <b>H<sup>+</sup></b>", "どれも、水素イオンが生じています。")], ans="m:H<sup>+</sup>", sa="答えは、H⁺ です。", **K)
        self.sub(tag="(2)", q=["(1)のイオンを生じる", "物質を何というか？"], sq="二問目。水素イオンを生じる物質を、何というでしょう。", thk=4,
                 steps=[("水に溶けて電離し、", "水に溶けて電離し、水素イオンを生じる物質です。"), ("m:<b>H<sup>+</sup></b> を生じる物質", None)], ans="酸", sa="答えは、酸です。", **K)
        self.sub(tag="(3)", q=["④〜⑥の（　）に共通する", "イオンは？化学式で。"], sq="三問目。四から六のかっこに共通するイオンは、何でしょう。", thk=4,
                 steps=[("m:④ ⑤ ⑥ はどれも <b>OH<sup>−</sup></b>", "どれも、水酸化物イオンが生じています。")], ans="m:OH<sup>−</sup>", sa="答えは、OH⁻ です。", **K)
        self.sub(tag="(4)", q=["(3)のイオンを生じる", "物質を何というか？"], sq="四問目。水酸化物イオンを生じる物質を、何というでしょう。", thk=4,
                 steps=[("m:<b>OH<sup>−</sup></b> を生じる物質", "水酸化物イオンを生じる物質です。")], ans="アルカリ", sa="答えは、アルカリです。", **K)
        self.sub(tag="(5)", q=["(2)の酸、(4)のアルカリに", "あてはまるものを選ぶ。", "ア水酸化カルシウム　イ食塩", "ウ酢酸　　エ砂糖"], sq="五問目。酸とアルカリに、ほかにあてはまる物質を、ア から エ から選びましょう。", thk=7,
                 steps=[("酢酸 → 水素イオンを出す → 酸", "酢酸は、水素イオンを出す酸です。"), ("m:水酸化カルシウム Ca(OH)<sub>2</sub> → アルカリ", "水酸化カルシウムは、水酸化物イオンを出すアルカリです。"),
                        ("食塩・砂糖 → どちらでもない", "食塩は塩、砂糖は電離しない物質で、どちらでもありません。")],
                 ans="酸：ウ　アルカリ：ア", sa="答えは、酸がウ、アルカリがアです。", **K)

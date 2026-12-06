from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import Beaker, IonBeaker, pipette, droplet
from lib import theme as th
from lib.text import T, M
from model import chem as C

# ビーカー3つ：A 塩酸（酸性）、B 食塩水（中性）、C 水酸化ナトリウム水溶液（アルカリ性）
BEAKERS = [("A", "塩酸", {"H+": 2, "Cl-": 2}), ("B", "食塩水", {"Na+": 2, "Cl-": 2}), ("C", "水酸化ナトリウム水溶液", {"Na+": 2, "OH-": 2})]


class C1Intro(ChemScene):
    def construct(self):
        self.goal_screen("化学 第1章", "酸とアルカリ", "今日のゴール：色の変化で性質を見分ける",
                         "第一章は、酸とアルカリです。色の変化で、見分けましょう。")
        t = self.title("水溶液には、3つの性質がある")
        xs = [-4.5, 0.0, 4.5]
        bks, ibs, names = [], [], []
        for x, (nm, liq, cnt) in zip(xs, BEAKERS):
            b = Beaker(3.9, 3.2, 0.82).move_to([x, -0.15, 0])
            ib = IonBeaker(b, cell=1.35, scale=1.25)
            g = ib.fill(cnt)
            lab = T(f"{nm}  {liq}" if len(liq) < 6 else f"{nm}  NaOH水溶液", th.SIZE_NOTE, th.TEXT).move_to([x, -2.05, 0])
            bks.append(b); ibs.append((ib, g)); names.append(lab)
        self.say("三つのビーカーに、塩酸、食塩水、水酸化ナトリウム水溶液が入っています。")
        self.play(*[FadeIn(b) for b in bks], *[FadeIn(n) for n in names], run_time=1.0)
        self.sync()
        self.say("緑色のBTB溶液を入れると、色が変わります。")
        pip = pipette(1.8).move_to([-4.5, 2.3, 0])
        dr = droplet("#6FBF73").move_to([-4.4 + 0.0, 1.2, 0])
        self.play(FadeIn(pip), run_time=0.4)
        self.play(*[b.liquid_anim(color=c, opacity=0.55) for b, c in zip(bks, ["#F2D64B", "#6FBF73", "#4C7BEA"])], run_time=1.5)
        self.play(FadeOut(pip))
        cols = [T("黄色", th.SIZE_BODY, "#F2D64B"), T("緑色", th.SIZE_BODY, "#6FBF73"), T("青色", th.SIZE_BODY, "#7FA2FF")]
        for c, x in zip(cols, xs):
            c.move_to([x, 1.8, 0])
        kinds = [T("酸性", th.SIZE_BODY, th.NG), T("中性", th.SIZE_BODY, th.OK), T("アルカリ性", th.SIZE_BODY, th.HINT)]
        for k, x in zip(kinds, xs):
            k.move_to([x, 2.55, 0])
        self.play(*[FadeIn(c) for c in cols], *[FadeIn(k) for k in kinds], run_time=0.8)
        self.sync()
        self.say("色の違いは、中にあるイオンの違いから生まれます。")
        for ib, g in ibs:
            self.add(g)
        self.play(*[FadeIn(g) for _, g in ibs], run_time=1.0)
        self.sync()
        self.say("酸性には H⁺、アルカリ性には OH⁻ があります。")
        self.play(*[Indicate(m, color=th.WARN, scale_factor=1.15) for m in ibs[0][1] if m.kind == "H+"],
                  *[Indicate(m, color=th.WARN, scale_factor=1.15) for m in ibs[2][1] if m.kind == "OH-"], run_time=1.6)
        self.sync()
        self.rule_screen(["m:酸性の正体は <b>H<sup>+</sup></b>（水素イオン）", "m:アルカリ性の正体は <b>OH<sup>−</sup></b>（水酸化物イオン）"],
                         "酸性の正体は H⁺、アルカリ性の正体は OH⁻。まずこれを覚えましょう。")

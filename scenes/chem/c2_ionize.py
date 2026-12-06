from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M


class C2Ionize(ChemScene):
    def construct(self):
        self.goal_screen("化学 第2章", "電離とイオン", "今日のゴール：電離式とイオンの動きを説明する",
                         "第二章は、電離とイオンです。イオンの動きを、説明できるようになりましょう。")
        self.title("電離（でんり）とは")
        b = Beaker(4.0, 2.8, 0.62).move_to([-3.2, -0.4, 0])
        m1 = VGroup(atom("H", "#FF6B6B", 0.3), atom("Cl", "#4FD18B", 0.4)).arrange(RIGHT, buff=-0.05).move_to([-4.2, 2.0, 0])
        m2 = VGroup(atom("H", "#FF6B6B", 0.3), atom("Cl", "#4FD18B", 0.4)).arrange(RIGHT, buff=-0.05).move_to([-2.2, 2.0, 0])
        cap = M("塩化水素 HCl の分子", th.SIZE_NOTE, th.TEXT).move_to([-3.2, -2.1, 0])
        self.say("塩化水素 HCl の分子を、水に入れてみます。")
        self.play(FadeIn(b), FadeIn(m1), FadeIn(m2), FadeIn(cap), run_time=0.8)
        self.sync()
        self.play(m1.animate.move_to([-4.0, -0.9, 0]), m2.animate.move_to([-2.4, -0.9, 0]), run_time=1.2)
        self.say("水に溶けると、H⁺ と Cl⁻ に分かれます。")
        anims = []
        for m, x in [(m1, -4.0), (m2, -2.4)]:
            h, c = m[0], m[1]
            hp = ion("H+").move_to([x - 0.55, -0.7, 0])
            cm = ion("Cl-").move_to([x + 0.55, -1.0, 0])
            anims += [ReplacementTransform(h, hp), ReplacementTransform(c, cm)]
        self.play(*anims, run_time=1.4)
        self.sync()
        t1 = VGroup(M("物質が水に溶けて、", th.SIZE_BODY), M("陽イオンと陰イオンに", th.SIZE_BODY), M("分かれること", th.SIZE_BODY)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        t1.move_to([3.3, 1.1, 0])
        kw = T("＝ 電離", th.SIZE_TITLE - 4, th.OK, weight="BOLD").next_to(t1, DOWN, buff=0.4).align_to(t1, LEFT)
        self.say("物質が水に溶けて、陽イオンと陰イオンに分かれることを、電離といいます。")
        self.play(FadeIn(t1, shift=LEFT * 0.2), run_time=0.8)
        self.play(FadeIn(kw, scale=1.1), run_time=0.6)
        self.sync()
        self.wipe()
        self.title("電解質と非電解質")
        b1 = Beaker(3.4, 2.5, 0.62).move_to([-3.6, -0.3, 0])
        b2 = Beaker(3.4, 2.5, 0.62).move_to([3.6, -0.3, 0])
        ib = IonBeaker(b1, cell=0.95)
        g1 = ib.fill({"Na+": 2, "Cl-": 2})
        sugar = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.5, height=0.5, stroke_color="#FFFFFF", stroke_width=2, fill_color="#F2F4F8", fill_opacity=0.95).move_to([3.6 + dx, -0.9 + dy, 0])
                         for dx, dy in [(-0.8, 0), (0.0, 0.1), (0.8, 0), (-0.4, 0.7), (0.4, 0.8)]])
        l1 = T("食塩水（電解質）", th.SIZE_BODY, th.OK).move_to([-3.6, 1.6, 0])
        l2 = T("砂糖水（非電解質）", th.SIZE_BODY, th.WARN).move_to([3.6, 1.6, 0])
        n1 = T("電流が流れる", th.SIZE_NOTE, th.OK).move_to([-3.6, -2.1, 0])
        n2 = T("電流が流れない", th.SIZE_NOTE, th.WARN).move_to([3.6, -2.1, 0])
        self.say("水に溶けて電離する物質を、電解質といいます。")
        self.play(FadeIn(b1), FadeIn(g1), FadeIn(l1), run_time=0.9)
        self.sync()
        self.say("砂糖のように電離しない物質は、非電解質です。")
        self.play(FadeIn(b2), FadeIn(sugar), FadeIn(l2), run_time=0.9)
        self.sync()
        self.say("電解質の水溶液には、電流が流れます。")
        self.play(FadeIn(n1), run_time=0.5)
        self.sync(0.2)
        self.say("非電解質の水溶液には、流れません。")
        self.play(FadeIn(n2), run_time=0.5)
        self.sync()
        self.rule_screen(["m:電離式の書き方：HCl → H<sup>+</sup> ＋ Cl<sup>−</sup>", "＋の電気の合計 ＝ −の電気の合計"],
                         "電離は、式で表します。分かれたあとも、プラスとマイナスの電気の量は、等しくなります。", px=th.SIZE_BODY - 2)


class C2Formulas(ChemScene):
    def construct(self):
        acid = [("HCl", [(1, "H+"), (1, "Cl-")], "塩酸", "塩化水素 HCl は、H⁺ と Cl⁻ に電離します。"),
                ("H<sub>2</sub>SO<sub>4</sub>", [(2, "H+"), (1, "SO4 2-")], "硫酸", "硫酸は、H⁺ を二個と、硫酸イオンに電離します。"),
                ("HNO<sub>3</sub>", [(1, "H+"), (1, "NO3-")], "硝酸", "硝酸は、H⁺ と、硝酸イオンに電離します。")]
        alk = [("NaOH", [(1, "Na+"), (1, "OH-")], "水酸化ナトリウム", "水酸化ナトリウムは、Na⁺ と OH⁻ に電離します。"),
               ("KOH", [(1, "K+"), (1, "OH-")], "水酸化カリウム", "水酸化カリウムは、K⁺ と OH⁻ に電離します。"),
               ("Ba(OH)<sub>2</sub>", [(1, "Ba2+"), (2, "OH-")], "水酸化バリウム", "水酸化バリウムは、Ba²⁺ と、OH⁻ を二個に電離します。")]
        for title, rows, col in [("酸の電離式（H⁺ が生じる）", acid, th.NG), ("アルカリの電離式（OH⁻ が生じる）", alk, th.HINT)]:
            if self.mobjects:
                self.wipe()
            self.title(title)
            ys = [1.7, 0.2, -1.3]
            for (lhs, prods, nm, sd), y in zip(rows, ys):
                name = T(nm, th.SIZE_NOTE, th.MUTED).move_to([-5.6, y + 0.0, 0])
                g = eq_row(lhs, prods).move_to([0.5, y, 0])
                self.say(sd)
                self.play(FadeIn(name), FadeIn(g[0]), FadeIn(g[1]), run_time=0.6)
                self.play(*[FadeIn(m, shift=RIGHT * 0.2) for m in g[2:]], run_time=0.9)
                self.sync()
        self.rule_screen(["m:酸 → <b>H<sup>+</sup></b> を生じる", "m:アルカリ → <b>OH<sup>−</sup></b> を生じる"],
                         "酸は水素イオンを、アルカリは水酸化物イオンを生じます。電離式で確かめましょう。")

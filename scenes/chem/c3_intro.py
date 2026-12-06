from manim import *
from lib.chem_flow import ChemScene, mk
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M

YEL, GRN, BLU = "#F2D64B", "#6FBF73", "#4C7BEA"


def drop_into(scene, beaker, color, x, top=2.4, rt=1.0):
    """ピペットの先から液が1滴落ちて、ビーカーに入る（見た目だけ）。"""
    pip = pipette(1.6).move_to([x, top, 0])
    d = droplet(color, 0.1).move_to([x, top - 0.9, 0])
    scene.play(FadeIn(pip), run_time=0.3)
    scene.add(d)
    scene.play(d.animate.move_to([x, beaker.get_top()[1] - 0.6, 0]), run_time=rt)
    scene.remove(d)
    return pip


class C3Intro(ChemScene):
    def construct(self):
        self.goal_screen("化学 第3章", "中和と塩", "今日のゴール：中和で何が起こるかを説明する",
                         "第三章は、中和と塩です。酸とアルカリを混ぜると何が起こるのか、説明できるようになりましょう。")
        self.title("酸とアルカリを混ぜると")
        b = Beaker(2.8, 2.7, 0.62, color=YEL, opacity=0.55).move_to([-3.4, -0.9, 0])
        cap = T("塩酸＋BTB溶液", th.SIZE_NOTE, th.TEXT).move_to([-3.4, -2.45 + 0.0, 0]) if False else None
        rows = []
        specs = [(YEL, "黄色", "酸性", th.NG), (GRN, "緑色", "中性", th.OK), (BLU, "青色", "アルカリ性", th.HINT), (GRN, "緑色", "中性", th.OK)]
        for i, (c, cn, nt, tc) in enumerate(specs):
            chipc = RoundedRectangle(corner_radius=0.1, width=1.3, height=0.6, stroke_color="#DDE3F0", stroke_width=2,
                                     fill_color=c, fill_opacity=0.95)
            lab = T(f"{cn}：{nt}", th.SIZE_BODY, tc)
            r = VGroup(chipc, lab).arrange(RIGHT, buff=0.3)
            rows.append(r)
        col = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([3.0, -0.2, 0])
        self.say("BTB溶液を入れた塩酸は、酸性なので黄色です。")
        self.play(FadeIn(b), FadeIn(rows[0], shift=LEFT * 0.2), run_time=0.9)
        self.sync()
        self.say("ここに水酸化ナトリウム水溶液を、少しずつ加えます。")
        p = drop_into(self, b, BLU, -3.4)
        self.sync(0.1)
        self.say("酸性が打ち消されて、緑色の中性になりました。")
        self.play(b.liquid_anim(color=GRN, opacity=0.55), FadeIn(rows[1], shift=LEFT * 0.2), run_time=1.4)
        self.sync()
        self.say("さらに加えると、今度はアルカリ性になり、青色です。")
        self.play(b.liquid_anim(color=BLU, opacity=0.55), FadeIn(rows[2], shift=LEFT * 0.2), run_time=1.4)
        self.play(FadeOut(p), run_time=0.3)
        self.sync()
        self.say("ここへ塩酸を加えると、アルカリ性が打ち消されて、また緑色です。")
        p = drop_into(self, b, YEL, -3.4)
        self.play(b.liquid_anim(color=GRN, opacity=0.55), FadeIn(rows[3], shift=LEFT * 0.2), run_time=1.4)
        self.play(FadeOut(p), run_time=0.3)
        self.sync()
        self.rule_screen(["中和：酸性とアルカリ性の水溶液を混ぜると、", "たがいの性質を打ち消し合う反応"],
                         "酸性とアルカリ性の水溶液を混ぜて、たがいの性質を打ち消し合う反応を、中和といいます。", px=th.SIZE_BODY)


class C3Mechanism(ChemScene):
    def construct(self):
        from lib.chem_fixed import Slots
        self.title("中和のしくみ（イオンで見る）")
        b = Beaker(8.0, 4.4, 0.8).move_to([2.6, -0.2, 0])
        sl = Slots(b, 4, 1.6, scale=1.8, y_pad=1.5)
        g = sl.fill([("Na+", 0, 0), ("Cl-", 1, 0), ("H+", 2, 0), ("OH-", 3, 0)])    # H⁺ と OH⁻ を隣り合わせに置く
        lab = T("塩酸＋水酸化ナトリウム水溶液", th.SIZE_NOTE, th.TEXT).move_to([2.6, 2.3, 0])
        self.say("塩酸と水酸化ナトリウム水溶液を混ぜます。ビーカーの中は、四つのイオンです。")
        self.play(FadeIn(b), FadeIn(g), FadeIn(lab), run_time=1.0)
        self.sync()
        self.say("プラスの H⁺ とマイナスの OH⁻ が、結びつきます。")
        ap, fu, w = sl.merge(2, 0, 3, 0, "H2O")
        self.play(ap)
        self.play(fu)
        self.sync()
        eq = M("H<sup>+</sup> ＋ OH<sup>−</sup>", th.SIZE_BODY, th.OK)
        eq2 = M("→ H<sub>2</sub>O", th.SIZE_BODY, th.OK)
        eqg = VGroup(eq, eq2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([-4.3, 0.4, 0])
        self.say("できるのは、水です。H⁺ ＋ OH⁻ → H₂O。これが中和の正体です。")
        self.play(FadeIn(eqg, shift=LEFT * 0.2), run_time=0.8)
        self.sync()
        self.say("酸性の H⁺ と、アルカリ性の OH⁻ が消えるので、たがいの性質が打ち消されるのです。")
        self.play(Indicate(w, color=th.WARN, scale_factor=1.25), run_time=1.4)
        self.sync()
        self.say("残った Na⁺ と Cl⁻ は、水の中でイオンのままです。")
        self.play(*[Indicate(m, color=th.WARN, scale_factor=1.2) for m in sl.items.values() if m.kind in ("Na+", "Cl-")], run_time=1.4)
        self.sync()
        self.wipe()
        self.title("水を蒸発させると")
        b2 = Beaker(8.0, 4.4, 0.8).move_to([2.6, -0.2, 0])
        sl2 = Slots(b2, 4, 1.6, scale=1.8, y_pad=1.5)
        g2 = sl2.fill([("Na+", 0, 0), ("Cl-", 1, 0), ("H2O", 2, 0)])
        self.say("この水溶液から水を蒸発させると、何が残るでしょう。")
        self.play(FadeIn(b2), FadeIn(g2), run_time=0.8)
        self.sync()
        cube = cube_crystal(1.6).move_to([2.6, -1.3, 0])
        nacl = M("NaCl（塩化ナトリウム）", th.SIZE_BODY, th.OK).move_to([-3.6, 0.4, 0])
        self.say("Na⁺ と Cl⁻ が結びついて、塩化ナトリウムの結晶ができます。")
        self.play(b2.liquid_anim(level=0.02, opacity=0.0), FadeOut(sl2.items[(2, 0)]), run_time=2.0)
        self.play(*[m.animate.move_to([2.6, -1.3, 0]).set_opacity(0.0) for k, m in sl2.items.items() if m.kind != "H2O"], FadeIn(cube, scale=0.6), run_time=1.4)
        self.play(FadeIn(nacl), run_time=0.6)
        self.sync()
        self.rule_screen(["m:酸の <b>H<sup>+</sup></b> ＋ アルカリの <b>OH<sup>−</sup></b> → <b>H<sub>2</sub>O</b>"],
                         "中和は、水素イオンと水酸化物イオンが結びついて、水ができる反応です。", px=th.SIZE_BODY + 2)


class C3Salt(ChemScene):
    def construct(self):
        self.title("塩（えん）とは")
        d = VGroup(T("酸の陰イオン ＋ アルカリの陽イオン", th.SIZE_BODY, th.TEXT), T("が結びついてできる物質", th.SIZE_BODY, th.TEXT)).arrange(DOWN, buff=0.2).move_to([0, 1.7, 0])
        self.say("酸の陰イオンと、アルカリの陽イオンが結びついてできる物質を、塩といいます。")
        self.play(FadeIn(d, shift=UP * 0.15), run_time=0.9)
        self.sync()
        data = [("m:HCl ＋ NaOH", "m:NaCl", "塩化ナトリウム", cube_crystal(0.8)),
                ("m:HNO<sub>3</sub> ＋ KOH", "m:KNO<sub>3</sub>", "硝酸カリウム", needle_crystal(0.9)),
                ("m:H<sub>2</sub>SO<sub>4</sub> ＋ Ba(OH)<sub>2</sub>", "m:BaSO<sub>4</sub>", "硫酸バリウム", None)]
        xs = [-4.6, 0.0, 4.6]
        sayings = ["塩酸と水酸化ナトリウムからは、塩化ナトリウムができます。立方体の結晶です。",
                   "硝酸と水酸化カリウムからは、硝酸カリウムができます。針のような結晶です。",
                   "硫酸と水酸化バリウムからは、硫酸バリウムができます。水に溶けにくい白い沈殿です。"]
        for (r, s_, nm, cr), x, sy in zip(data, xs, sayings):
            rr = mk(r, th.SIZE_NOTE, th.TEXT).move_to([x, 0.2, 0])
            ar = T("↓", th.SIZE_BODY, th.MUTED).move_to([x, -0.3, 0])
            ss = mk(s_, th.SIZE_BODY, th.OK).move_to([x, -0.85, 0])
            nn = T(nm, th.SIZE_NOTE, th.TEXT).move_to([x, -1.4, 0])
            if cr is None:
                cr = VGroup(Rectangle(width=0.9, height=0.45, stroke_color=WALL, stroke_width=3, fill_opacity=0).move_to([x, -2.05, 0]))
                cr = VGroup(*[Dot([x + dx, -2.2 + dy, 0], radius=0.09, color="#F2F4F8") for dx in (-0.3, -0.1, 0.1, 0.3) for dy in (0, 0.12)])
            else:
                cr.move_to([x, -2.0, 0]).scale(0.8)
            self.say(sy)
            self.play(FadeIn(rr), FadeIn(ar), FadeIn(ss), run_time=0.8)
            self.play(FadeIn(nn), FadeIn(cr, scale=0.7), run_time=0.8)
            self.sync()
        self.wipe()
        self.title("塩の取り出し方")
        a = VGroup(T("水に溶けやすい塩", th.SIZE_BODY, th.WARN, weight="BOLD"), T("→ 水を蒸発させて再結晶", th.SIZE_BODY, th.TEXT), M("例：NaCl, KNO<sub>3</sub>", th.SIZE_NOTE, th.MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        bb = VGroup(T("水に溶けにくい塩", th.SIZE_BODY, th.WARN, weight="BOLD"), T("→ 沈殿になるのでろ過", th.SIZE_BODY, th.TEXT), M("例：BaSO<sub>4</sub>", th.SIZE_NOTE, th.MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        a.move_to([-3.4, 0.8, 0]).align_to([-6.6, 0, 0], LEFT)
        bb.move_to([-3.4, -1.0, 0]).align_to([-6.6, 0, 0], LEFT)
        self.say("水に溶けやすい塩は、水を蒸発させて、再結晶で取り出します。")
        self.play(FadeIn(a, shift=RIGHT * 0.2), run_time=0.8)
        self.sync()
        self.say("水に溶けにくい塩は、沈殿になるので、ろ過で取り出します。")
        self.play(FadeIn(bb, shift=RIGHT * 0.2), run_time=0.8)
        self.sync()
        # ろ過の図
        fx = 3.6
        funnel = Polygon([fx - 1.1, 1.8, 0], [fx + 1.1, 1.8, 0], [fx + 0.12, 0.5, 0], [fx - 0.12, 0.5, 0], stroke_color=WALL, stroke_width=4, fill_opacity=0)
        paper = Polygon([fx - 0.8, 1.8, 0], [fx + 0.8, 1.8, 0], [fx, 0.7, 0], stroke_color="#EDEFF5", stroke_width=3, fill_color="#EDEFF5", fill_opacity=0.25)
        bk = Beaker(1.8, 1.5, 0.35, opacity=0.4).move_to([fx, -1.2, 0])
        white = VGroup(*[Dot([fx + dx, 1.35 + dy, 0], radius=0.09, color="#F2F4F8") for dx, dy in [(-0.3, 0), (0, 0.08), (0.3, 0), (-0.1, 0.25), (0.15, 0.3)]])
        fig = VGroup(funnel, paper, bk, white)
        cap = T("ろ紙に白い沈殿が残る", th.SIZE_NOTE, th.TEXT).move_to([fx, -2.35, 0])
        self.play(FadeIn(fig), FadeIn(cap), run_time=1.0)
        self.sync(0.5)
        self.rule_screen(["酸性の水溶液にアルカリ性の水溶液を", "1滴でも加えれば、中和は起こる", "中性になったら、中和は止まる"],
                         "酸性の水溶液にアルカリ性の水溶液を、一滴でも加えれば、中和は起こります。中性になると、中和は止まります。", px=th.SIZE_BODY)

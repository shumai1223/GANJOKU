from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib import theme as th
from lib.text import T, M

YEL, GRN, BLU = "#F2D64B", "#6FBF73", "#4C7BEA"


class C3Pipette(ChemScene):
    """こまごめピペットの使い方（p.64 ▼1）。"""

    def construct(self):
        self.title("こまごめピペットの使い方")
        b = Beaker(4.0, 3.0, 0.6, color=BLU, opacity=0.5).move_to([3.6, -0.9, 0])
        pip = pipette(2.6).move_to([3.6, 1.65, 0])
        liq = Rectangle(width=0.1, height=0.01, stroke_width=0, fill_color=BLU, fill_opacity=0.9).move_to(pip[0].get_bottom() + UP * 0.01)
        liq.qa_allow = True
        bulb = pip[2]
        steps = [T("❶ ゴム球を押して、", th.SIZE_BODY), T("　 先を液体に入れる", th.SIZE_BODY), T("❷ 親指をゆるめて吸う", th.SIZE_BODY),
                 T("❸ ゴム球を押して出す", th.SIZE_BODY)]
        col = VGroup(*steps).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([-3.4, 0.5, 0]).align_to([-6.6, 0, 0], LEFT)
        col[1].shift(DOWN * 0.0)
        self.play(FadeIn(b), FadeIn(pip), FadeIn(liq), run_time=0.8)
        tip_y = lambda: pip[0].get_bottom()[1]
        self.say("まず、ゴム球を押して、ピペットの先を液体に入れます。")
        self.play(FadeIn(col[0]), FadeIn(col[1]), bulb.animate.stretch_to_fit_height(0.5), pip.animate.shift(DOWN * 1.6), run_time=1.6)
        self.sync()
        self.say("次に、親指をゆるめると、液体が吸い上げられます。")
        fill_h = 1.2
        base = pip[0].get_bottom()[1]

        def up(m, a):
            m.stretch_to_fit_height(max(fill_h * a, 0.01))
            m.move_to([pip[0].get_center()[0], base + 0.02 + max(fill_h * a, 0.01) / 2, 0])
        self.play(FadeIn(col[2]), bulb.animate.stretch_to_fit_height(0.8), UpdateFromAlphaFunc(liq, up, run_time=1.6, rate_func=linear), run_time=1.6)
        self.sync()
        self.say("ビーカーの上へ出して、ゴム球を押すと、液体が出ます。")
        self.play(FadeIn(col[3]), pip.animate.shift(UP * 1.6), liq.animate.shift(UP * 1.6), run_time=1.0)
        d = droplet(BLU, 0.1).move_to([3.6, base + 1.6 - 0.15, 0])
        self.add(d)
        self.play(bulb.animate.stretch_to_fit_height(0.5), d.animate.shift(DOWN * 1.0), FadeOut(liq), run_time=1.2)
        self.remove(d)
        self.sync()
        self.wipe()
        self.title("やってはいけないこと")
        pip2 = pipette(3.2).move_to([-2.4, 0.2, 0])
        lq = Rectangle(width=0.1, height=0.9, stroke_width=0, fill_color=BLU, fill_opacity=0.9).move_to(pip2[0].get_center() + DOWN * 0.5)
        self.say("液体が入っているときは、先を上に向けてはいけません。")
        self.play(FadeIn(pip2), FadeIn(lq), run_time=0.8)
        self.play(Rotate(VGroup(pip2, lq), angle=PI, about_point=pip2.get_center()), run_time=1.4)
        x = T("×", 96, th.NG, weight="BOLD").move_to([-2.4, 2.1, 0])
        self.play(FadeIn(x, scale=1.3), run_time=0.5)
        self.sync()
        m = VGroup(T("液がゴム球に流れこみ、", th.SIZE_BODY), T("ゴム球がいたむ", th.SIZE_BODY)).arrange(DOWN, buff=0.2).move_to([3.0, 0.3, 0])
        self.say("液体がゴム球に流れこみ、ゴム球がいたんでしまうからです。")
        self.play(FadeIn(m, shift=LEFT * 0.2), run_time=0.8)
        self.sync(0.6)
        n = T("また、先は割れやすいので、ぶつけないようにします。", th.SIZE_NOTE, th.MUTED).move_to([0, -2.0, 0])
        self.say("ピペットの先は割れやすいので、ぶつけないよう注意しましょう。")
        self.play(FadeIn(n), run_time=0.6)
        self.sync(0.6)


class C3Mg(ChemScene):
    """中和と水素の発生（p.64 ▼3）。"""

    def construct(self):
        self.title("中和が進むと、水素の発生が弱まる")
        grp, b, mg = mg_beaker([-3.2, -0.5], color=YEL, opacity=0.55)
        pip = pipette(1.6).move_to([-3.2, 2.0, 0])
        lab = T("塩酸＋Mgリボン", th.SIZE_NOTE, th.TEXT).move_to([-3.2, -2.2, 0])
        self.say("塩酸にマグネシウムリボンを入れると、水素の泡が出ます。")
        self.play(FadeIn(grp), FadeIn(lab), run_time=0.8)
        for n in (6,):
            bu = bubbles_at(-3.2, -0.6, n)
            self.add(bu)
            self.play(bubble_anim(bu, rise=1.6, run_time=2.5), run_time=2.5)
            self.remove(bu)
        self.sync()
        rows = [T("酸性が強い → 泡が多い", th.SIZE_BODY, th.NG), T("酸性が弱まる → 泡が減る", th.SIZE_BODY, th.WARN), T("中性 → 泡が止まる", th.SIZE_BODY, th.OK)]
        col = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([3.0, 0.3, 0])
        self.say("水酸化ナトリウム水溶液を、少しずつ加えます。酸性が弱まるにつれて、泡が減っていきます。")
        self.play(FadeIn(pip), FadeIn(rows[0], shift=LEFT * 0.2), run_time=0.6)
        self.play(b.liquid_anim(color="#B7D46B", opacity=0.55), FadeIn(rows[1], shift=LEFT * 0.2), run_time=1.0)
        bu = bubbles_at(-3.2, -0.6, 3)
        self.add(bu)
        self.play(bubble_anim(bu, rise=1.6, run_time=2.5), run_time=2.5)
        self.remove(bu)
        self.sync()
        self.say("中性になると、水素の泡は止まります。H⁺ がなくなったからです。")
        self.play(b.liquid_anim(color=GRN, opacity=0.55), FadeIn(rows[2], shift=LEFT * 0.2), FadeOut(pip), run_time=1.4)
        self.sync()
        self.rule_screen(["m:H<sup>+</sup> が中和で減る → 水素の発生が弱まる", "m:H<sup>+</sup> がなくなる → 水素が止まる"],
                         "水素イオンが中和で減るので、水素の発生が弱まります。なくなると、止まります。", px=th.SIZE_BODY)


class C3Heat(ChemScene):
    """中和と発熱（p.64）。"""

    def construct(self):
        self.title("中和と発熱")
        P = Plot((-6.0, -1.7), 7.4, 3.5, (0, 40, 10), (0, 12, 4), xlabel="加えたNaOH水溶液の体積(cm³)", ylabel="温度(℃)",
                 yticks=[0, 4, 8, 12], ytick_fmt=lambda v: f"{v + 20:g}", xtick_fmt=lambda v: f"{v:g}")
        self.say("塩酸に水酸化ナトリウム水溶液を加えて、温度を測ります。")
        self.play(FadeIn(P), run_time=1.0)
        self.sync()
        pts_up = [(0, 3), (21, 10)]
        pts_dn = [(21, 10), (40, 6.5)]
        up = P.polyline(pts_up, th.WARN)
        dn = P.polyline(pts_dn, th.WARN)
        self.say("中和が起こると熱が発生して、温度が上がります。")
        self.play(Create(up), run_time=2.0)
        self.sync()
        dot = P.dot(21, 10)
        lab = T("中和点（約30℃）", th.SIZE_NOTE, th.OK).move_to(P.pt(21, 10) + UP * 0.5 + RIGHT * 0.2)
        self.say("ちょうど中和した点で、温度は最高になります。ここが、中和点です。")
        self.play(FadeIn(dot, scale=1.5), FadeIn(lab), run_time=0.8)
        self.sync()
        self.say("その後は、加えた液で冷やされて、温度が下がります。")
        self.play(Create(dn), run_time=1.8)
        self.sync()
        r = VGroup(T("中和は、", th.SIZE_BODY, th.TEXT), T("熱が出る反応", th.SIZE_BODY, th.WARN, weight="BOLD"), T("（発熱反応）", th.SIZE_NOTE, th.MUTED)).arrange(DOWN, buff=0.25).move_to([4.6, 0.3, 0])
        self.say("中和は、熱が出る発熱反応です。")
        self.play(FadeIn(r, shift=LEFT * 0.2), run_time=0.8)
        self.sync(0.5)
        self.wipe()
        self.title("身近な中和：酸性の川")
        boxes = []
        for t_, c in [("火山のまわりの川（強い酸性）", th.NG), ("石灰（水酸化カルシウム）を混ぜる", th.WARN), ("中和して農業用水に使える", th.OK)]:
            tx = T(t_, th.SIZE_BODY, c)
            bx = RoundedRectangle(corner_radius=0.15, width=tx.width + 0.6, height=0.85, stroke_color=c, stroke_width=3, fill_opacity=0).move_to(tx)
            boxes.append(VGroup(bx, tx))
        col = VGroup(boxes[0], boxes[1], boxes[2]).arrange(DOWN, buff=0.7).move_to([0, 0.1, 0])
        ars = [T("↓", th.SIZE_BODY, th.MUTED).move_to((boxes[i].get_bottom() + boxes[i + 1].get_top()) / 2) for i in range(2)]
        self.say("火山の近くの川は、強い酸性です。")
        self.play(FadeIn(boxes[0]), run_time=0.7)
        self.sync()
        self.say("石灰を混ぜて中和すると、農業用水に使えるようになります。")
        self.play(FadeIn(ars[0]), FadeIn(boxes[1]), run_time=0.7)
        self.play(FadeIn(ars[1]), FadeIn(boxes[2]), run_time=0.7)
        self.sync(0.6)

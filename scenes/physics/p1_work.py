"""第1章 仕事（1/4）今日のゴール・なぜそうなるか・ルール・例題（基本演習①(3)）"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_mech import floor
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph

SC = 0.32          # 力の矢印の縮尺 [単位/N]
M_PER = 1.45       # 1 m の長さ [単位]


class P1Work(PhysScene):
    def construct(self):
        ex = ph.b142_work3()           # 2 N, 3 m → 6 J
        F, s, W = float(ex["F"]), float(ex["s"]), float(ex["W"])
        self.chapter_card("物理 第1章", "仕事", "今日のゴール：仕事を式で求められる",
                          narration="第1章は、仕事です。仕事を、式で求められるようになりましょう。")
        title = Title("仕事とは")
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)

        # ---- 左: 箱を押す／右: 力と距離のグラフ
        x0 = -5.6
        fl = floor(x0 - 0.4, x0 + 3 * M_PER + 2.4, y=-0.6)
        box = Rectangle(width=1.1, height=0.9, stroke_color=th.TEXT, stroke_width=4, fill_color="#3A4560", fill_opacity=1)
        box.move_to([x0 + 0.55, -0.6 + 0.45, 0])
        arrow_y = -0.6 + 0.45
        farrow = force_arrow([x0 - 0.9, arrow_y, 0], RIGHT, F, SC, th.FORCE)
        flab = T(f"力 {num(ex['F'])} N", th.SIZE_NOTE, th.FORCE).next_to(farrow, UP, buff=0.15)
        key = scale_key(SC, ref_N=5).move_to([-3.3, -1.55, 0])
        s_tr = ValueTracker(0.0)
        self.track("s", s_tr, "inc")
        # 動かした距離の物差し
        ruler = Line([x0, -1.05, 0], [x0 + 3 * M_PER, -1.05, 0], stroke_width=4, color=th.HINT)
        ticks = VGroup(*[Line([x0 + i * M_PER, -0.95, 0], [x0 + i * M_PER, -1.15, 0], stroke_width=4, color=th.HINT) for i in range(4)])
        tick_labs = VGroup(*[T(str(i), th.SIZE_NOTE, th.HINT).move_to([x0 + i * M_PER, -1.45, 0]) for i in range(4)])
        key.move_to([-3.4, -2.05, 0]).align_to([x0 - 0.3, 0, 0], LEFT)
        dist_lab = T("動かした距離 [m]", th.SIZE_NOTE, th.HINT).move_to([x0 + 1.5 * M_PER + 0.9, -1.95, 0])
        key.shift(UP * 0.0)
        key.move_to([x0 + 2.0, -2.38 + 0.0, 0])
        dist_lab.move_to([x0 + 1.5 * M_PER + 0.7, -2.0, 0])

        g = Graph((0, 3), (0, 3), [0, 1, 2, 3], [0, 1, 2, 3], "動かした距離 [m]", "力 [N]", w=4.4, h=3.3)
        g.move_to_(np.array([3.9, 0.15, 0]))
        flat = g.polyline([(0, F), (3, F)], th.FORCE, 6)
        area = always_redraw(lambda: Polygon(g.p(0, 0), g.p(s_tr.get_value(), 0), g.p(s_tr.get_value(), F), g.p(0, F),
                                             stroke_width=0, fill_color=th.OK, fill_opacity=0.55) if s_tr.get_value() > 1e-3 else VGroup())
        area.qa_skip = True
        self.n("まず、仕事とは何かを見てみましょう。",
               FadeIn(fl), FadeIn(box), FadeIn(farrow), FadeIn(flab), FadeIn(ruler), FadeIn(ticks), FadeIn(tick_labs),
               FadeIn(dist_lab), FadeIn(key), FadeIn(g), Create(flat), run_time=1.2)
        moving = VGroup(box, farrow, flab)

        def move_upd(m):
            m.shift(RIGHT * 0)  # 位置は下の updater で決める
        base = {id(box): box.get_center().copy(), id(farrow): farrow.get_center().copy(), id(flab): flab.get_center().copy()}
        for mob in (box, farrow, flab):
            c0 = base[id(mob)]
            mob.add_updater(lambda m, c0=c0: m.move_to(c0 + RIGHT * M_PER * s_tr.get_value()))
        self.add(area)
        self.n("物体に力を加えて、その力の向きに物体を動かしたとき、力は物体に仕事をした、といいます。",
               s_tr.animate.set_value(s), run_time=7.0, rate_func=linear)
        for mob in (box, farrow, flab):
            mob.clear_updaters()
        # 面積 = 仕事
        a_lab = T(f"面積 ＝ {num(ex['F'])} × {num(ex['s'])} ＝ {num(ex['W'])}", th.SIZE_NOTE, th.OK)
        a_lab.move_to(g.p(1.5, F / 2))
        a_lab.qa_allow = True
        self.n(f"ここでは、{num(ex['F'])}Nの力で、{num(ex['s'])}m動かしました。右のグラフで、縦が力、横が動かした距離です。"
               "色をつけた長方形の面積が、仕事の大きさを表しています。", FadeIn(a_lab), run_time=1.0)
        self.n(f"縦{num(ex['F'])}、横{num(ex['s'])}の長方形の面積は、{num(ex['F'])}かける{num(ex['s'])}で、{num(ex['W'])}です。これが仕事で、{num(ex['W'])}ジュールになります。")

        # ---- ルールを1行
        self.play(FadeOut(VGroup(fl, box, farrow, flab, ruler, ticks, tick_labs, dist_lab, key, a_lab)), run_time=0.5)
        self.remove(area)
        r1 = T("仕事 [J] ＝ 力の大きさ [N] × 力の向きに動かした距離 [m]", th.SIZE_BODY, th.TEXT)
        wrap_lines = ["仕事 [J]", "＝ 力の大きさ [N]", "　× 力の向きに動かした距離 [m]"]
        rule = self.rule_box(wrap_lines, color=th.HINT)
        rule.move_to([-3.6, 0.2, 0])
        tag = T("ルール", th.SIZE_NOTE, th.HINT).next_to(rule, UP, buff=0.2).align_to(rule, LEFT)
        self.n("ルールは1行です。仕事は、力の大きさかける、力の向きに動かした距離。単位は、ジュールで、Jと書きます。",
               FadeIn(rule, shift=UP * 0.2), FadeIn(tag), run_time=1.0)
        note = T("1 N の力で 1 m 動かす仕事が 1 J", th.SIZE_NOTE, th.MUTED).next_to(rule, DOWN, buff=0.35).align_to(rule, LEFT)
        self.n("1ニュートンの力で、1メートル動かしたときの仕事が、1ジュールです。", FadeIn(note))

        # ---- 練習（すぐ解く）
        ex2 = dict(F=5, s=4)
        W2 = ph.work(ex2["F"], ex2["s"])
        self.play(FadeOut(VGroup(rule, tag, note, g, flat, title)), run_time=0.5)
        self.ask("確認問題", "", f"{ex2['F']}Nの力を加え、力の向きに{ex2['s']}m動かしたとき、仕事は何Jか。",
                 narr=f"では、確認です。{ex2['F']}ニュートンの力を加えて、力の向きに{ex2['s']}メートル動かしたとき、仕事は何ジュールでしょう。")
        self.think(6, prompt="少し考えてみましょう。")
        self.line(Tex(r"W = F \times s", th.SIZE_BODY), "仕事は、力かける距離です。")
        self.line(Tex(rf"= {nu(ex2['F'],'N')} \times {nu(ex2['s'],'m')}", th.SIZE_BODY), f"{ex2['F']}かける{ex2['s']}です。")
        self.line(Tex(rf"= {nu(W2,'J')}", th.SIZE_BODY, th.OK), f"{num(W2)}ジュールです。")
        self.ans(f"答え　{num(W2)} J", f"答えは、{num(W2)}ジュールです。")
        self.sync(0.5)

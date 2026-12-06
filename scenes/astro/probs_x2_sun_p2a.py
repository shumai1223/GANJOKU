"""章5「太陽と太陽系」(5/6)：練習問題2 太陽表面の観察 (1)直接見てはいけない理由 (2)像がずれた理由（p.209）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

GREY = "#8A93A8"
CHO = P.SUN_P2_CHOICES


def telescope_fig():
    """天体望遠鏡＋太陽投影板（模式図）。戻り値 dict(group, eyepiece, sun, board, paper)。"""
    sun_c = v3(6.1, 2.55)
    ctr = v3(4.3, 1.15)
    a = math.atan2(sun_c[1] - ctr[1], sun_c[0] - ctr[0])
    d = v3(math.cos(a), math.sin(a))
    n = v3(-math.sin(a), math.cos(a))
    tube = Rectangle(width=2.9, height=0.55, stroke_width=0, fill_color=GREY, fill_opacity=1).rotate(a).move_to(ctr)
    finder = Rectangle(width=1.0, height=0.2, stroke_width=0, fill_color=GREY, fill_opacity=1).rotate(a).move_to(ctr + d * 0.7 + n * 0.55)
    eye_pos = ctr - d * 1.5
    eye = Rectangle(width=0.4, height=0.3, stroke_width=0, fill_color=th.WARN, fill_opacity=1).rotate(a).move_to(eye_pos)
    board = Rectangle(width=2.0, height=2.0, stroke_color=th.LINE, stroke_width=3, fill_color="#2C3550", fill_opacity=1).move_to(v3(2.6, -1.2))
    paper = Circle(radius=0.78, stroke_color=th.TEXT, stroke_width=3, fill_color="#F2F4FA", fill_opacity=1).move_to(v3(2.6, -1.2))
    sun = sun_symbol(sun_c, 0.3)
    ray = DashedLine(sun_c - d * 0.5, ctr + d * 1.5, color=th.SUN, stroke_width=3)
    proj = DashedLine(eye_pos - d * 0.1, v3(2.9, -0.55), color=th.SUN, stroke_width=3)
    labs = VGroup(T("接眼レンズ", th.SIZE_NOTE, th.WARN).move_to(eye_pos + v3(-0.2, 0.75)),
                  T("ファインダー", th.SIZE_NOTE, th.MUTED).move_to(ctr + d * 0.9 + n * 1.1 + v3(-1.0, 0.1)),
                  T("太陽投影板", th.SIZE_NOTE, th.TEXT).move_to(v3(5.2, -1.2)),
                  T("記録用紙", th.SIZE_NOTE, th.MUTED).move_to(v3(5.2, -1.75)))
    g = VGroup(ray, tube, finder, eye, proj, board, paper, sun, labs)
    return dict(group=g, eyepiece=eye, sun=sun, board=board, paper=paper, labs=labs, ctr=ctr)


class ProbsX2SunP2a(SciScene, QuizMixin):
    def construct(self):
        a = P.sun_p2()
        self.set_chip("練習問題2 (1)　p.209")
        col = self.new_col()
        f = telescope_fig()
        self.say("練習問題2は、太陽の表面の観察です。望遠鏡に、太陽投影板を取り付けました。")
        self.play(FadeIn(f["group"]), run_time=1.0)
        self.sync(0.1)
        self.say("観察1では、太陽の像を、記録用紙の円に合わせて、黒点をスケッチしました。")
        self.sync(0.2)
        # ---------- (1)
        self.say("まず(1)です。接眼レンズやファインダーで、直接太陽を見てはいけません。その理由を答えます。")
        self.play(*self.ask_lines(col, "(1) 接眼レンズやファインダーで直接太陽を見てはいけない。その理由を簡単に答えなさい。", 18), run_time=0.8)
        self.sync()
        self.q_think(5, pos=(-3.6, -1.6))
        self.play(col.clear(), run_time=0.3)
        cross = VGroup(Line(UL * 0.35, DR * 0.35), Line(UR * 0.35, DL * 0.35)).set_color(th.NG).set_stroke(width=8).move_to(f["eyepiece"].get_center() + v3(-0.1, 0.15))
        self.say("太陽の光は、とても強いのです。望遠鏡で集めた光が、目に入ると、目をいためます。")
        self.play(Indicate(f["eyepiece"], color=th.WARN, scale_factor=1.6), Create(cross), run_time=1.0)
        self.play(col.push(T("太陽の光は非常に強い", th.SIZE_BODY)), col.push(T("→ 目をいためるから", th.SIZE_BODY, th.HINT)), run_time=0.7)
        self.sync(0.2)
        self.ans_box(col, "答え\n目をいためるから", px=48, markup=True)
        self.say("失明のおそれもあります。太陽は、投影板に映して見ましょう。")
        self.sync(0.6)
        self.play(*[FadeOut(x) for x in (col.items, f["group"], cross)], run_time=0.5)
        # ---------- (2)
        self.set_chip("練習問題2 (2)　p.209")
        col = self.new_col()
        R = 1.45
        cx, cy = 3.7, 0.3
        paper = Circle(radius=R, stroke_color=th.TEXT, stroke_width=3).move_to(v3(cx, cy))
        dashed = DashedVMobject(paper, num_dashes=40)
        board = Rectangle(width=2 * R + 1.6, height=2 * R + 1.2, stroke_color=th.LINE, stroke_width=3, fill_color="#2C3550", fill_opacity=0.6).move_to(v3(cx, cy))
        spots = [(-18, 8), (10, 28), (22, 16)]
        prog = ValueTracker(0.0)
        self.track("drift", prog, "inc")
        img = always_redraw(lambda: sun_disc((cx - prog.get_value() * 0.9 * R, cy), R, spots=spots, spot_size=0.22, fill="#FFC93A"))
        lab_w = T("西", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(v3(cx - R - 1.3, cy))
        lab_e = T("東", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(v3(cx + R + 1.3, cy))
        cap = T("記録用紙の円", th.SIZE_NOTE, th.MUTED).move_to(v3(cx, cy - R - 0.95))
        self.play(FadeIn(board), FadeIn(dashed), FadeIn(img), FadeIn(cap), run_time=0.8)
        self.say("観察1です。しばらくすると、太陽の像が、記録用紙の円から、ずれていきました。")
        self.play(prog.animate.set_value(0.55), run_time=4.0, rate_func=linear)
        self.play(FadeIn(lab_w), FadeIn(lab_e), run_time=0.4)
        self.sync(0.1)
        ch = VGroup(*[T(f"{k}　{v}", th.SIZE_BODY, th.TEXT) for k, v in CHO.items()]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        self.say("(2)です。像がずれていったのは、なぜでしょうか。ア〜エから選びましょう。")
        self.play(*self.ask_lines(col, "(2) 観察1で、太陽の像がずれていったのはなぜか。ア〜エから選べ。", 18), run_time=0.7)
        ch.move_to(v3(-3.6, -1.3))
        ch.shift(RIGHT * (-6.7 - ch.get_left()[0]))
        self.play(FadeIn(ch), run_time=0.5)
        self.sync()
        self.q_think(7, pos=(-0.5, -1.7))
        self.play(col.clear(), run_time=0.3)
        self.say("実際には、太陽は、ほとんど動いていません。動いているのは、地球のほうです。")
        self.sync(0.2)
        self.say("地球が、西から東へ、自転しているので、太陽が、東から西へ、動いて見えるのです。")
        arr = Arrow(v3(cx + 0.9, cy + R + 0.55), v3(cx - 1.1, cy + R + 0.55), color=th.HINT, stroke_width=5, buff=0)
        self.play(Create(arr), run_time=0.8)
        self.play(col.push(T("太陽が動いて見える向き：東→西", th.SIZE_NOTE)), col.push(T("地球の自転（西→東）のため", th.SIZE_NOTE, th.HINT)), run_time=0.7)
        self.sync(0.2)
        bx = SurroundingRectangle(ch[1], color=th.OK, buff=0.08, stroke_width=4)
        self.play(Create(bx), run_time=0.5)
        self.ans_box(col, f"答え  {a['c2']}", px=64)
        self.sync(0.6)
        img.clear_updaters()
        self.play(*[FadeOut(x) for x in (col.items, board, dashed, img, cap, lab_w, lab_e, ch, bx, arr)], run_time=0.5)

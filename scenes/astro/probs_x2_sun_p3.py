"""章5「太陽と太陽系」(7/7)：練習問題3 太陽の像が円の外に出るまで2分 (1)恒星 (2)西 (3)①イ ②0.5°（p.210）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

C, R = (4.0, 0.45), 1.5
SPOTS = [(-18, -10), (10, 20), (22, 8), (6, 34)]


def board_fig():
    board = Rectangle(width=2 * R + 0.8, height=2 * R + 0.8, stroke_color=th.LINE, stroke_width=3, fill_color="#2C3550", fill_opacity=1).move_to(v3(*C))
    paper = Circle(radius=R, stroke_color=th.TEXT, stroke_width=4).move_to(v3(*C))
    return board, paper


class ProbsX2SunP3(SciScene, QuizMixin):
    def construct(self):
        a = P.sun_p3()
        board, paper = board_fig()
        self.set_chip("練習問題3 (1)　p.210")
        col = self.new_col()
        self.say("練習問題3です。正午ごろ、望遠鏡で太陽の像を、記録用紙の円に合わせて、黒点をスケッチしました。")
        img0 = sun_disc(C, R, spots=SPOTS, spot_size=0.22, fill="#FFC93A")
        self.play(FadeIn(board), FadeIn(img0), FadeIn(paper), run_time=0.9)
        self.sync(0.1)
        qr = self.qa_round
        qr(col, "(1)です。太陽のように、自ら光を出して輝いている天体を、何というでしょうか。", "(1) 太陽のように、自ら光を出して輝いている天体を何というか。", 3,
           "自分で光る天体は、恒星です。", f"答え  {a['a1']}", hi=img0)
        # ---------- (2)
        self.set_chip("練習問題3 (2)　p.210")
        self.say("しばらくすると、太陽の像は、記録用紙の円から、ずれていきました。")
        t1 = ValueTracker(0.0)
        self.track("shift1", t1, "inc")
        img = always_redraw(lambda: sun_disc((C[0] - t1.get_value() * R, C[1]), R, spots=SPOTS, spot_size=0.22, fill="#FFC93A").set_opacity(0.85))
        self.remove(img0)
        self.add(img)
        arr = Arrow(v3(C[0] + 0.9, C[1] + R + 0.55), v3(C[0] - 1.1, C[1] + R + 0.55), color=th.HINT, stroke_width=5, buff=0)
        blank = T("□", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(v3(C[0] - R - 1.0, C[1] + R + 0.55))
        self.play(t1.animate.set_value(1.0), run_time=3.0, rate_func=linear)
        self.play(Create(arr), FadeIn(blank), run_time=0.7)
        self.sync(0.1)
        self.say("(2)です。この方向を、□の方位としました。東、西、南、北の、どれでしょうか。")
        self.play(*self.ask_lines(col, "(2) 像がずれていった方向を□の方位とした。□にあてはまる方位は、東、西、南、北のどれか。", 18), run_time=0.8)
        self.sync()
        self.q_think(5, pos=(-3.6, -1.6))
        self.play(col.clear(), run_time=0.3)
        self.say("太陽の像は、東から西へ動きます。像が動いた方向が、西です。")
        west = T("西", th.SIZE_BODY, th.OK, weight="BOLD").move_to(v3(C[0] - R - 1.0, C[1] + R + 0.55))
        self.play(Transform(blank, west), run_time=0.6)
        self.play(col.push(T("像の動く向き ＝ 東→西", th.SIZE_BODY)), run_time=0.5)
        self.ans_box(col, f"答え  {a['a2']}", px=64)
        self.sync(0.6)
        self.play(col.clear(), run_time=0.3)
        # ---------- (3)①
        self.set_chip("練習問題3 (3)　p.210")
        ch = VGroup(T("ア　東から西へ", th.SIZE_BODY, th.TEXT), T("イ　西から東へ", th.SIZE_BODY, th.TEXT)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        ch.move_to(v3(-3.6, -1.1))
        ch.shift(RIGHT * (-6.7 - ch.get_left()[0]))
        self.say("(3)の①です。太陽の像がずれたのは、地球が、どちらへ自転しているためでしょうか。")
        self.play(*self.ask_lines(col, "(3) ① 像がずれたのは、地球が（ア 東から西、イ 西から東）へ自転しているためである。", 18), FadeIn(ch), run_time=0.9)
        self.sync()
        self.q_think(5, pos=(-0.8, -1.7))
        self.play(col.clear(), run_time=0.3)
        self.say("地球は、西から東へ、自転しています。だから、太陽は、東から西へ、動いて見えるのです。")
        self.play(col.push(T("地球の自転：西→東", th.SIZE_BODY)), col.push(T("太陽の見かけの動き：東→西", th.SIZE_BODY, th.HINT)), run_time=0.7)
        bx = SurroundingRectangle(ch[1], color=th.OK, buff=0.08, stroke_width=4)
        self.play(Create(bx), run_time=0.5)
        self.ans_box(col, f"①の答え  {a['a3_1']}", px=60)
        self.sync(0.6)
        img.clear_updaters()
        self.play(*[FadeOut(x) for x in (col.items, ch, bx, img, arr, blank)], run_time=0.5)
        # ---------- (3)②
        col = self.new_col()
        t2 = ValueTracker(0.0)
        self.track("minutes", t2, "inc")
        img2 = always_redraw(lambda: sun_disc((C[0] - t2.get_value() / 2.0 * 2 * R, C[1]), R, spots=SPOTS, spot_size=0.22, fill="#FFC93A").set_opacity(0.85))
        clock = always_redraw(lambda: M(f"経過 <b>{t2.get_value():.1f}</b> 分　地球の自転 <b>{P.earth_rotation_deg(t2.get_value()):.2f}°</b>", th.SIZE_NOTE, th.HINT).move_to(v3(C[0], C[1] - R - 0.8)))
        self.say("②です。像が、円の外に、完全に出るまでの時間は、ちょうど2分でした。")
        self.play(FadeIn(img2), FadeIn(clock), run_time=0.5)
        self.play(*self.ask_lines(col, "② 像が円の外に完全に出るまでの時間は2分。地球は何度自転したと考えられるか。", 18), run_time=0.8)
        self.sync()
        self.q_think(6, pos=(-3.6, -0.7))
        self.play(col.clear(), run_time=0.3)
        self.say("地球は、24時間で、360度、自転します。1時間では、15度です。")
        self.play(col.push(M("360° ÷ 24時間 ＝ <b>15°／時間</b>", th.SIZE_NOTE)), run_time=0.7)
        self.sync(0.2)
        self.say("2分は、30分の1時間です。2分間、動かして、見てみましょう。")
        self.play(t2.animate.set_value(2.0), run_time=6.0, rate_func=linear)
        self.sync(0.1)
        self.say("15度の、30分の1で、0.5度です。")
        self.play(col.push(M(f"2分 ＝ 1/30 時間", th.SIZE_NOTE)), col.push(M(f"15° × 1/30 ＝ <b>{a['a3_2_float']}°</b>", th.SIZE_BODY, th.HINT)), run_time=0.8)
        self.sync(0.2)
        self.say("太陽の見かけの大きさが、約0.5度だと考えても、つじつまが合います。")
        self.play(col.push(M("（太陽の見かけの直径 ≒ 0.5°）", th.SIZE_NOTE, th.MUTED)), run_time=0.5)
        self.sync(0.2)
        self.ans_box(col, f"②の答え  {a['a3_2_float']}度", px=60)
        self.sync(0.6)
        img2.clear_updaters(); clock.clear_updaters()
        self.play(*[FadeOut(x) for x in (col.items, img2, clock, board, paper)], run_time=0.5)

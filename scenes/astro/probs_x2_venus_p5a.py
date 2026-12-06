"""章3「金星の問題」(5/5)：練習問題5 金星の公転と見え方 (1)A の金星 (2)明けの明星 (3)A・D の形（p.203）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

PHI_E = P.PHI_EARTH_BOTTOM
VC, VS = (4.0, 0.3), 2.1
SHAPES = [("ア", "crescent", "R"), ("イ", "crescent", "L"), ("ウ", "gibbous", "R"), ("エ", "gibbous", "L")]


def make_view():
    v = VenusOrbitView(center=VC, scale=VS, letters_venus=P.P5_VENUS_PHI, planet_r=0.1, sun_r=0.17)
    em = v.earth_mark(PHI_E)
    el = T("地球", th.SIZE_NOTE, th.EARTH).move_to(v.epos(PHI_E) + v3(-0.8, -0.05))
    sl = T("太陽", th.SIZE_NOTE, th.SUN).move_to(v.c + v3(0.0, -0.5))
    return v, VGroup(v.group, em, el, sl)


class ProbsX2VenusP5a(SciScene, QuizMixin):
    def construct(self):
        a5 = P.p5_answers()
        info = a5["info"]
        v, fig = make_view()
        # ---------- (1)
        self.set_chip("練習問題5 (1)　p.203")
        col = self.new_col()
        self.play(FadeIn(fig), run_time=0.8)
        self.say("練習問題5。図は、太陽のまわりを公転する、金星と地球です。")
        self.sync(0.1)
        self.say("一問目。金星がAの位置にあるとき、いつごろ、どの方角の空に見えるでしょうか。")
        self.play(*self.ask_lines(col, "(1) 金星がAにあるとき、いつごろ、どの方角の空に見えるか。", 18),
                  col.push(T("ア 明け方、東の空　イ 夕方、東の空", th.SIZE_NOTE)), col.push(T("ウ 明け方、西の空　エ 夕方、西の空", th.SIZE_NOTE)), run_time=0.9)
        self.sync()
        self.q_think(6)
        ring = Circle(radius=0.17, stroke_color=th.OK, stroke_width=5).move_to(v.vpos(P.P5_VENUS_PHI["A"]))
        self.say("地球から太陽を見ると、Aは、太陽の左側、つまり東側にあります。")
        self.play(Create(ring), run_time=0.7)
        self.play(col.clear(), col.push(T("A は太陽の東側（左）", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("東側にある金星は、日没後の、夕方の、西の空に見えます。")
        self.play(col.push(T("　→ 夕方、西の空に見える", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.ans_box(col, "答え  " + a5["choice1"], px=64)
        self.sync(0.5)
        self.play(FadeOut(col.items), FadeOut(ring), run_time=0.4)
        # ---------- (2)
        self.set_chip("練習問題5 (2)　p.203")
        col = self.new_col()
        self.say("二問目。明けの明星は、金星が図のどの位置にあるときに、観察できるでしょうか。")
        self.play(*self.ask_lines(col, "(2) 明けの明星は、金星が図のどの位置にあるときに観察できるか。A〜Gからすべて選べ。", 18), run_time=0.8)
        self.sync()
        self.q_think(6)
        self.say("明けの明星は、太陽の西側にある金星です。図では、地球から見て右側です。")
        shade = Rectangle(width=VS * 1.4, height=VS * 2.0, stroke_width=0, fill_color=th.VENUS, fill_opacity=0.12).move_to([VC[0] + VS * 0.7, VC[1] - 0.05, 0])
        self.play(FadeIn(shade), run_time=0.6)
        self.play(col.clear(), col.push(T("明けの明星 ＝ 太陽の西側（右）", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("右側にあるのは、D、E、Fです。Cは、太陽と同じ向きで、見えません。")
        rings = [Circle(radius=0.17, stroke_color=th.OK, stroke_width=5).move_to(v.vpos(P.P5_VENUS_PHI[k])) for k in a5["morning"]]
        self.play(*[Create(r) for r in rings], run_time=0.9)
        self.play(col.push(T("D・E・F（Cは太陽と重なる）", th.SIZE_NOTE, th.MUTED)), run_time=0.4)
        self.ans_box(col, "答え  " + "、".join(a5["morning"]), px=64)
        self.sync(0.5)
        self.play(FadeOut(col.items), FadeOut(shade), *[FadeOut(r) for r in rings], run_time=0.4)
        # ---------- (3)
        self.set_chip("練習問題5 (3)　p.203")
        col = self.new_col()
        row = choice_row(SHAPES, -1.65, -3.6, r=0.45, gap=1.55, label_px=34)
        self.say("三問目。AとDの位置にある金星を、地球から見たときの、見かけの形を選びます。")
        self.play(FadeIn(row), *self.ask_lines(col, "(3) A、Dの位置にある金星の、地球から見た形はどれか。ア〜エから選べ。", 18), run_time=0.9)
        self.sync()
        self.q_think(7, pos=(-3.6, -0.15))
        for key, pos in (("A", 0), ("D", 1)):
            i = info[key]
            rr = Circle(radius=0.17, stroke_color=th.OK, stroke_width=5).move_to(v.vpos(P.P5_VENUS_PHI[key]))
            if key == "A":
                self.say("Aは、地球から遠く、光っている面を、ほぼ正面から見ます。ほとんど丸く、右が光ります。")
                steps = [f"A：光って見える割合 約{i['frac'] * 100:.0f}％", "　→ ほぼ丸い。光る側は太陽側（右）"]
            else:
                self.say("Dは、地球に近く、光っている面を、ほとんど裏から見ます。細い三日月で、左が光ります。")
                steps = [f"D：光って見える割合 約{i['frac'] * 100:.0f}％", "　→ 細い三日月。光る側は太陽側（左）"]
            self.play(col.clear(), Create(rr), *[col.push(T(s, th.SIZE_BODY if k == 0 else th.SIZE_NOTE)) for k, s in enumerate(steps)], run_time=0.9)
            self.sync(0.3)
            sym = a5["shape_A"] if key == "A" else a5["shape_D"]
            idx = [s[0] for s in SHAPES].index(sym)
            box = SurroundingRectangle(row[idx], color=th.OK, buff=0.1, stroke_width=4)
            self.play(Create(box), run_time=0.5)
            self.ans_box(col, f"答え  {key}：{sym}", px=64)
            self.sync(0.5)
            self.play(FadeOut(col.items), FadeOut(rr), FadeOut(box), run_time=0.4)
        self.play(FadeOut(row), FadeOut(fig), run_time=0.4)

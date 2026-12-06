"""章3「金星の問題」(2/5)：基本演習 4 その他の惑星の見え方 (1)〜(3)・文章記述(2)（p.200）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

OUTER = th.OK


def planet_orbits(center, kmax=2.1):
    """太陽系の軌道（水星・金星・地球・火星・木星。半径は軌道半径の平方根で縮めた）。戻り値 dict(group, inner, outer, earth_r)。"""
    pl = [p for p in P.PLANETS if p[0] in ("水星", "金星", "地球", "火星", "木星")]
    k = kmax / max(p[1] for p in pl) ** 0.7
    g, inner, outer = VGroup(), VGroup(), VGroup()
    for name, a, _, _, _ in pl:
        r = k * a ** 0.7
        col = th.EARTH if name == "地球" else (th.VENUS if a < 1 else OUTER)
        o = Circle(radius=r, stroke_color=col, stroke_width=3).move_to(v3(*center))
        g.add(o)
        (inner if a < 1 else outer if a > 1 else VGroup()).add(o)
    g.add(sun_symbol(v3(*center), 0.16))
    er = k
    return dict(group=g, inner=inner, outer=outer, earth_r=er, k=k, planets=pl)


class ProbsX2VenusBasic2(SciScene, QuizMixin):
    def construct(self):
        B = P.VENUS_BASIC
        L = "基本演習 4"
        c = (2.6, 0.4)
        po = planet_orbits(c)
        legend = VGroup(T("外惑星", th.SIZE_NOTE, OUTER), T("火星・木星", th.SIZE_NOTE, OUTER),
                        T("内惑星", th.SIZE_NOTE, th.VENUS), T("水星・金星", th.SIZE_NOTE, th.VENUS)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        legend.move_to([5.85, 0.6, 0])
        earth = Circle(radius=0.12, stroke_width=0, fill_color=th.EARTH, fill_opacity=1).move_to(v3(c[0], c[1] - po["earth_r"]))
        el = T("地球", th.SIZE_NOTE, th.EARTH).move_to(v3(c[0], c[1] - po["earth_r"] - 0.38))
        # (1)
        self.set_chip(f"{L}(1)　p.200")
        col = self.new_col()
        self.play(FadeIn(po["group"]), FadeIn(earth), FadeIn(el), run_time=0.7)
        self.say("一問目。地球より太陽に近い、内側の軌道を公転する惑星を、何というでしょうか。")
        self.play(*self.ask_lines(col, "(1) 地球より太陽に近い内側の軌道を公転する惑星を何というか。", 18), run_time=0.7)
        self.sync()
        self.q_think(5)
        self.say("地球の軌道より内側にあるのは、水星と金星。内惑星といいます。")
        self.play(Indicate(po["inner"], color=th.VENUS, scale_factor=1.05), FadeIn(legend[2:]), run_time=1.0)
        self.ans_box(col, "答え  " + B["4-1"], px=64)
        self.sync(0.5)
        self.play(FadeOut(col.items), run_time=0.4)
        # (2)
        self.set_chip(f"{L}(2)　p.200")
        col = self.new_col()
        self.say("二問目。地球より太陽から遠い、外側の軌道を公転する惑星を、何というでしょうか。")
        self.play(*self.ask_lines(col, "(2) 地球より太陽から遠い外側の軌道を公転する惑星を何というか。", 18), run_time=0.7)
        self.sync()
        self.q_think(5)
        self.say("地球の軌道より外側にあるのは、火星や木星など。外惑星といいます。")
        self.play(Indicate(po["outer"], color=OUTER, scale_factor=1.04), FadeIn(legend[:2]), run_time=1.0)
        self.ans_box(col, "答え  " + B["4-2"], px=64)
        self.sync(0.5)
        self.play(FadeOut(col.items), FadeOut(po["group"]), FadeOut(earth), FadeOut(el), FadeOut(legend), run_time=0.4)
        # (3) と 文章記述(2) の図：太陽が上、地球が下。真夜中は太陽の反対向き（下）
        S = np.array([3.6, 1.45, 0.0])
        r_in, r_e, r_out = 1.0, 1.95, 2.7
        def lower_arc(r, col_):
            a = Arc(radius=r, start_angle=PI, angle=PI, stroke_color=col_, stroke_width=3, arc_center=S)
            return a
        f_in = Circle(radius=r_in, stroke_color=th.VENUS, stroke_width=3).move_to(S)
        f_e, f_o = lower_arc(r_e, th.EARTH), lower_arc(r_out, OUTER)
        sun = sun_symbol(S, 0.2)
        e_pos = S + DOWN * r_e
        earth_ = Circle(radius=0.13, stroke_width=0, fill_color=th.EARTH, fill_opacity=1).move_to(e_pos)
        v_pos = S + v3(-r_in * math.cos(d2r(40)), r_in * math.sin(d2r(40)))
        vm = Circle(radius=0.12, stroke_width=0, fill_color=th.VENUS, fill_opacity=1).move_to(v_pos)
        o_pos = S + DOWN * r_out
        om = Circle(radius=0.13, stroke_width=0, fill_color=OUTER, fill_opacity=1).move_to(o_pos)
        labs = VGroup(T("太陽", th.SIZE_NOTE, th.SUN).move_to(S + v3(0.0, -0.66)), T("金星の軌道", th.SIZE_NOTE, th.VENUS).move_to(S + v3(2.0, 0.55)),
                      T("地球", th.SIZE_NOTE, th.EARTH).move_to(e_pos + v3(-0.8, -0.3)), T("外惑星", th.SIZE_NOTE, OUTER).move_to(o_pos + v3(1.0, -0.2)))
        fig = VGroup(f_in, f_e, f_o, sun, earth_, vm, om, labs)
        self.set_chip(f"{L}(3)　p.200")
        col = self.new_col()
        self.play(FadeIn(fig), run_time=0.7)
        self.say("三問目。真夜中に見ることができるのは、内惑星と外惑星の、どちらでしょうか。")
        self.play(*self.ask_lines(col, "(3) 真夜中に見ることができるのは、内惑星と外惑星のどちらか。", 18), run_time=0.7)
        self.sync()
        self.q_think(5)
        ar = Arrow(e_pos + DOWN * 0.2, e_pos + DOWN * 1.15, color=th.HINT, stroke_width=6, buff=0)
        al = T("真夜中に見える向き", th.SIZE_NOTE, th.HINT).move_to(e_pos + v3(-1.9, -1.0))
        self.say("真夜中の地球は、太陽と反対の向きを向いています。")
        self.play(GrowArrow(ar), FadeIn(al), run_time=0.9)
        self.sync(0.2)
        self.say("その向きにあるのは、地球より外側を回る、外惑星だけです。")
        self.play(Indicate(om, color=OUTER, scale_factor=2.0), run_time=0.9)
        self.ans_box(col, "答え  " + B["4-3"], px=64)
        self.sync(0.5)
        self.play(FadeOut(col.items), FadeOut(ar), FadeOut(al), run_time=0.4)
        # 文章記述(2)
        self.set_chip("文章記述(2)　p.200")
        col = self.new_col()
        self.say("文章で答える問題です。金星を、真夜中に見ることができないのは、なぜでしょうか。")
        self.play(*self.ask_lines(col, "(2) 金星を真夜中に見ることができないのは、金星がどのような位置を公転しているからか。", 18), run_time=0.8)
        self.sync()
        self.q_think(7)
        ring = Circle(radius=r_in, stroke_color=th.HINT, stroke_width=6).move_to(S)
        self.say("金星の軌道は、地球より内側にあります。")
        self.play(Create(ring), run_time=1.0)
        self.play(col.push(T("金星の軌道は地球より内側", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("だから、地球から見て、太陽と反対の向きには、来られません。")
        self.play(col.push(T("太陽と反対の向きに来ない", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.ans_box(col, "答え\n" + "地球より内側を公転していて、\n太陽と反対側にならないから", px=44, markup=True)
        self.sync(0.6)
        self.play(FadeOut(col.items), FadeOut(fig), FadeOut(ring), run_time=0.4)

"""章3「金星の問題」(1/5)：章カード・ルール（金星の公転と見え方）・基本演習 3 金星の見え方 (1)〜(3)（p.200）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

PHI_E = P.PHI_EARTH_BOTTOM


def size_r(info, k=0.26):
    return min(k * info["size"], 1.0)


class ProbsX2VenusBasic(SciScene, QuizMixin):
    def construct(self):
        B = P.VENUS_BASIC
        self.chapter_card("天体　問題解説 3", "金星の問題", "ゴール：金星の位置・形・大きさを図から読む",
                          narration="次は、金星の問題です。金星が、どこにあるときに、どう見えるかを考えます。")
        # ---------- ルール
        self.set_chip("ルール")
        col = self.new_col()
        view = VenusOrbitView(center=(2.3, 0.35), scale=1.95, planet_r=0.14)
        earth = view.earth_mark(PHI_E)
        el = T("地球", th.SIZE_NOTE, th.EARTH).move_to(view.epos(PHI_E) + DOWN * 0.42)
        phiV = ValueTracker(P.venus_tangent_phi(PHI_E, east=True))
        self.track("phi_venus", phiV, "inc")
        vm = always_redraw(lambda: view.venus_mark(phiV.get_value() % 360))

        def info():
            return P.venus_info(PHI_E, phiV.get_value() % 360)
        disc = always_redraw(lambda: venus_disc(info(), size_r(info()), [5.5, 0.95, 0]))
        lab = always_redraw(lambda: T(({"よいの明星": "よいの明星（夕方・西）", "明けの明星": "明けの明星（明け方・東）"}[info()["star"]]) if info()["visible"] else "見えない", th.SIZE_NOTE,
                                      th.WARN if info()["visible"] else th.MUTED).move_to([5.5, -0.6, 0]))
        cap = T("地球から見た金星", th.SIZE_NOTE, th.MUTED).move_to([5.5, 2.3, 0])
        self.say("まず、ルールです。金星は、地球より内側の軌道を、回っています。")
        self.play(FadeIn(view.group), FadeIn(earth), FadeIn(el), FadeIn(vm), FadeIn(disc), FadeIn(lab), FadeIn(cap), run_time=0.8)
        self.play(*self.ask_lines(col, "① 金星は地球より内側を公転する（内惑星）", 18), run_time=0.6)
        self.sync(0.2)
        self.say("そのため、金星は、いつも太陽の近くにしか見えません。")
        self.play(*self.ask_lines(col, "② 太陽の近くにしか見えない", 18), run_time=0.6)
        self.sync(0.2)
        self.say("金星が公転すると、地球から見た、形と大きさが、変わっていきます。")
        self.play(phiV.animate.set_value(P.venus_tangent_phi(PHI_E, east=True) + 360.0), run_time=14.0, rate_func=linear)
        self.sync(0.1)
        self.say("太陽の東側ならよいの明星、西側なら明けの明星です。")
        self.play(*self.ask_lines(col, "③ 東側 ＝ よいの明星", 18), *self.ask_lines(col, "④ 西側 ＝ 明けの明星", 18), run_time=0.8)
        self.sync(0.5)
        for m in (vm, disc, lab):
            m.clear_updaters()
        self.play(*[FadeOut(m) for m in (col.items, view.group, earth, el, vm, disc, lab, cap)], run_time=0.5)
        # ---------- 基本演習 3
        L = "基本演習 3"
        for i, (q, key, sq, why, wsay, side, deg) in enumerate([
            ("(1) 明け方、東の空に見える金星を何というか。", "3-1", "一問目。明け方、東の空に見える金星を、何というでしょうか。",
             "太陽の西側にいて、明け方に見える。", "太陽の西側にあり、明け方の東の空に見えます。", "L", -35.0),
            ("(2) 夕方、西の空に見える金星を何というか。", "3-2", "二問目。夕方、西の空に見える金星を、何というでしょうか。",
             "太陽の東側にいて、夕方に見える。", "太陽の東側にあり、夕方の西の空に見えます。", "R", 35.0)]):
            info_ = P.venus_info(PHI_E, P.venus_tangent_phi(PHI_E, east=(side == "R")))
            sk = SkyStrip(3.6, -2.0, w=6.4, h=1.7, alt_max=60, title="明け方の空（南向き）" if side == "L" else "夕方の空（南向き）")
            az = 110.0 if side == "L" else 250.0
            vg = venus_disc(info_, 0.3, sk.at(az, 25.0))
            self.play(FadeIn(sk.group), FadeIn(vg), run_time=0.4)
            self.vocab(f"{L}({i+1})　p.200", q, B[key], why, say_q=sq, why_say=wsay, fig=None)
            self.play(FadeOut(sk.group), FadeOut(vg), run_time=0.3)
        # (3) 近いほど欠け方
        far, near = P.venus_info(PHI_E, 140.0), P.venus_info(PHI_E, 283.0)
        fg = VGroup(venus_disc(far, size_r(far), [1.9, -0.9, 0]), venus_disc(near, size_r(near), [5.0, -0.9, 0]),
                    T("遠い", th.SIZE_NOTE, th.MUTED).move_to([1.9, -2.0, 0]), T("近い", th.SIZE_NOTE, th.MUTED).move_to([5.0, -2.0, 0]))
        self.vocab(f"{L}(3)　p.200", "(3) 金星は、地球に近づくほど、欠け方はどうなるか。", B["3-3"],
                   "地球に近いほど、細い三日月になり、大きく見える。", say_q="三問目。金星は、地球に近づくほど、欠け方はどうなるでしょうか。",
                   why_say="近いほど細く欠け、大きく見えるのです。", fig=fg, fig_pos=2.45, why_n=13, ans_px=44, keep_fig=False)

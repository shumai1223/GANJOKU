"""章5「太陽と太陽系」(2/6)：基本演習2 太陽系 (1)〜(7)（p.208）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

X0, X1, Y = 0.9, 6.3, 0.9


class ProbsX2SolarBasic1(SciScene, QuizMixin):
    def construct(self):
        B = P.SOLAR_BASIC
        names = [p[0] for p in P.PLANETS]
        row = solar_row(X0, X1, Y, label_px=34, planet_scale=0.1, sun_r=0.5, pmax=0.36)
        sun = row[0]
        dots = {nm: row[1 + 2 * i] for i, nm in enumerate(names)}
        labs = {nm: row[2 + 2 * i] for i, nm in enumerate(names)}
        sc = (X1 - X0 - 0.9) / math.sqrt(max(p[1] for p in P.PLANETS))
        xa = lambda a: X0 + 0.9 + math.sqrt(a) * sc
        note = T("（距離は縮めて表示）", th.SIZE_NOTE, th.MUTED).move_to(v3(5.2, 3.3))
        # 小惑星帯（火星と木星の軌道の間）：2.2〜3.2 AU（補った知識）の点々
        rng = np.random.default_rng(3)
        belt = VGroup(*[Dot(v3(xa(rng.uniform(2.2, 3.3)), Y + rng.uniform(-0.28, 0.28)), radius=0.035, color="#B8A58C") for _ in range(46)])
        belt_t = T("小惑星", th.SIZE_NOTE, th.MUTED).move_to(v3(xa(2.75), Y + 1.75))
        # すい星：頭と尾（尾は太陽と反対向き）
        hx, hy = xa(1.2), Y + 1.55
        comet = VGroup(Polygon(v3(hx, hy + 0.1), v3(hx, hy - 0.1), v3(hx + 1.7, hy), stroke_width=0, fill_color="#9FD8FF", fill_opacity=0.45),
                       Circle(radius=0.12, stroke_width=0, fill_color="#E6F4FF", fill_opacity=1).move_to(v3(hx, hy)))
        # 衛星：地球のまわりの月
        ex, ey = 2.2, -1.45
        earth_in = VGroup(Circle(radius=0.8, stroke_color=th.LINE, stroke_width=2).move_to(v3(ex, ey)),
                          Circle(radius=0.26, stroke_width=0, fill_color=th.EARTH, fill_opacity=1).move_to(v3(ex, ey)),
                          Circle(radius=0.09, stroke_width=0, fill_color=th.MOON, fill_opacity=1).move_to(v3(ex + 0.57, ey + 0.57)),
                          T("地球", th.SIZE_NOTE, th.EARTH).move_to(v3(ex - 1.35, ey)), T("月", th.SIZE_NOTE, th.MOON).move_to(v3(ex + 1.15, ey + 0.65)))
        # 太陽系外縁天体：海王星の外側の点
        far = VGroup(*[Dot(v3(X1 + 0.18 + 0.22 * k, Y + (0.12 if k % 2 else -0.1)), radius=0.045, color="#9AA6C2") for k in range(2)])
        self.set_chip("基本演習2 太陽系　p.208")
        col = self.new_col()
        self.play(FadeIn(row), FadeIn(note), run_time=0.9)
        qr = self.qa_round
        qr(col, "一問目。太陽を中心とした、天体の集まりを、何というでしょうか。", "(1) 太陽を中心とした天体の集まりを何というか。", 3,
           "太陽と、そのまわりを回る天体の集まりを、太陽系といいます。", f"答え  {B['2-1']}", hi=row)
        qr(col, "二問目。恒星のまわりを公転し、恒星の光を反射して輝く天体は、何でしょうか。", "(2) 恒星のまわりを公転し、恒星の光を反射して輝く天体を何というか。", 3,
           "太陽のまわりを公転し、光を反射して輝く天体は、惑星です。", f"答え  {B['2-2']}", hi=list(dots.values()))
        qr(col, "三問目。太陽系の惑星の中で、もっとも太陽に近いものは、何でしょうか。", "(3) 太陽系の惑星の中で、もっとも太陽に近いものは何か。", 3,
           "太陽にいちばん近い惑星は、水星です。", f"答え  {B['2-3']}", hi=[dots["水星"], labs["水星"]])
        self.play(FadeIn(belt), FadeIn(belt_t), run_time=0.5)
        qr(col, "四問目。おもに、火星と木星の軌道の間にある、小さな天体を、何というでしょうか。", "(4) おもに火星と木星の軌道の間にある小さな天体を何というか。", 3,
           "火星と木星の軌道の間には、小さな天体が、たくさんあります。小惑星です。", f"答え  {B['2-4']}", hi=belt)
        self.play(FadeOut(belt), FadeOut(belt_t), FadeIn(comet), run_time=0.5)
        qr(col, "五問目。氷やちりが集まってできていて、太陽に近づくと、長い尾を見せる天体は、何でしょうか。",
           "(5) 氷やちりが集まってできていて、太陽に近づくとガスやちりの長い尾を見せることがある天体を何というか。", 4,
           "氷とちりのかたまりです。太陽に近づくと、ガスやちりが出て、長い尾が見えます。すい星です。", f"答え  {B['2-5']}", hi=comet)
        self.play(FadeOut(comet), FadeIn(earth_in), run_time=0.5)
        qr(col, "六問目。月のように、惑星のまわりを公転する天体は、何でしょうか。", "(6) 月のように、惑星のまわりを公転する天体を何というか。", 3,
           "惑星のまわりを回る天体は、衛星です。月は、地球の衛星です。", f"答え  {B['2-6']}", hi=earth_in[2])
        self.play(FadeOut(earth_in), FadeIn(far), run_time=0.5)
        qr(col, "七問目。冥王星のように、海王星より外側の軌道を公転する天体は、何でしょうか。",
           "(7) 冥王星のように、海王星より外側の軌道を公転する天体を何というか。", 4,
           "海王星より外側を回る天体は、太陽系外縁天体です。冥王星も、この仲間です。", f"答え\n{B['2-7']}", hi=far)
        self.play(FadeOut(row), FadeOut(note), FadeOut(far), run_time=0.5)

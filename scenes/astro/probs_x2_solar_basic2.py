"""章5「太陽と太陽系」(3/6)：基本演習2 太陽系 (8)〜(12)（p.208）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

XS = [1.0, 3.1, 4.9, 6.2]
Y0, DY = 2.45, 0.5


class ProbsX2SolarBasic2(SciScene, QuizMixin):
    def construct(self):
        B = P.SOLAR_BASIC
        hdr = [T(s, th.SIZE_NOTE, th.MUTED).move_to(v3(XS[j], Y0)) for j, s in enumerate(["惑星", "距離[AU]", "周期[年]", "型"])]
        rows, cells = [], []
        for i, (nm, a, per, rad, kind) in enumerate(P.PLANETS):
            y = Y0 - DY * (i + 1)
            col_ = th.HINT if kind == "木星型" else th.TEXT
            r = [T(nm, th.SIZE_NOTE, col_), T(f"{a:g}", th.SIZE_NOTE, col_), T(f"{per:g}", th.SIZE_NOTE, col_), T(kind, th.SIZE_NOTE, col_)]
            for j, m in enumerate(r):
                m.move_to(v3(XS[j], y))
            rows.append(VGroup(*r))
        ln = Line(v3(0.35, Y0 - DY / 2), v3(6.95, Y0 - DY / 2), color=th.LINE, stroke_width=2)
        tab = VGroup(*hdr, ln, *rows)
        note = T("（補った資料：軌道半径・公転周期の目安）", th.SIZE_NOTE, th.MUTED).move_to(v3(3.65, Y0 - DY * 9.2))
        grp_rocky = SurroundingRectangle(VGroup(*rows[:4]), color=th.EARTH, buff=0.07, stroke_width=3)
        grp_gas = SurroundingRectangle(VGroup(*rows[4:]), color=th.HINT, buff=0.07, stroke_width=3)
        grp_rocky.qa_allow = grp_gas.qa_allow = False
        self.set_chip("基本演習2 太陽系　p.208")
        col = self.new_col()
        self.play(FadeIn(tab), FadeIn(note), run_time=0.9)
        qr = self.qa_round
        # (8) 太陽から遠いほど公転周期は長い
        arrow = Arrow(v3(0.2, Y0 - DY * 1.0), v3(0.2, Y0 - DY * 8.0), color=th.WARN, stroke_width=5, buff=0, tip_length=0.2)
        self.play(FadeIn(arrow), run_time=0.4)
        qr(col, "八問目。太陽から遠い惑星ほど、公転周期の長さは、どうなるでしょうか。", "(8) 太陽から遠い惑星ほど、公転周期の長さはどうなるか。", 4,
           "表を見ましょう。遠くなるほど、公転周期も、長くなっています。", f"答え\n{B['2-8']}", hi=[rows[0][2], rows[3][2], rows[7][2]])
        self.play(FadeOut(arrow), run_time=0.3)
        self.play(Create(grp_rocky), run_time=0.5)
        qr(col, "九問目。金星や火星など、小型で、密度が大きい惑星のグループを、何というでしょうか。", "(9) 金星や火星など、小型で密度が大きい惑星のグループを何というか。", 3,
           "水星、金星、地球、火星は、小型で、岩石でできています。密度が大きく、地球型惑星です。", f"答え\n{B['2-9']}", hi=grp_rocky,
           a_read=None)
        self.play(FadeOut(grp_rocky), Create(grp_gas), run_time=0.5)
        qr(col, "十問目。木星や土星など、大型で、密度が小さい惑星のグループを、何というでしょうか。", "(10) 木星や土星など、大型で密度が小さい惑星のグループを何というか。", 3,
           "木星、土星、天王星、海王星は、大型で、密度が小さい惑星です。木星型惑星です。", f"答え\n{B['2-10']}", hi=grp_gas)
        qr(col, "十一問目。おもに、気体でできているのは、地球型惑星と、木星型惑星の、どちらでしょうか。", "(11) おもに気体でできているのは、地球型惑星、木星型惑星のどちらか。", 3,
           "木星型惑星は、水素やヘリウムなどの、気体が中心です。地球型惑星は、岩石や金属が中心です。", f"答え\n{B['2-11']}", hi=grp_gas)
        self.play(FadeOut(grp_gas), FadeOut(tab), FadeOut(note), run_time=0.4)
        # (12) 地球に生命が存在できるのは液体の何があるから
        d_e = T("地球", th.SIZE_BODY, th.EARTH, weight="BOLD").move_to(v3(3.6, 0.9))
        earth = Circle(radius=1.1, stroke_width=0, fill_color=th.EARTH, fill_opacity=1).move_to(v3(3.6, 0.9))
        water = T("液体の水", th.SIZE_BODY, th.BG, weight="BOLD").move_to(v3(3.6, 0.9))
        why = T("水が液体でいられる距離にある", th.SIZE_NOTE, th.MUTED).move_to(v3(3.6, -0.75))
        self.play(FadeIn(earth), run_time=0.6)
        qr(col, "最後の十二問目。地球に、生命が存在できるのは、液体の何があるからでしょうか。", "(12) 地球に生命が存在できるのは、液体の何があるからか。", 3,
           "地球には、液体の水があります。太陽からの距離がちょうどよく、水が、液体で存在できるのです。", f"答え  {B['2-12']}", hi=earth,
           extra=None)
        self.say("液体の水があるから、生命が存在できるのです。")
        self.play(FadeIn(water), FadeIn(why), run_time=0.5)
        self.sync(0.5)
        self.play(FadeOut(water), FadeOut(why), FadeOut(earth), run_time=0.5)

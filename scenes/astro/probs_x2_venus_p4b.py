"""章3「金星の問題」(4/5)：練習問題4 (4) 太陽・地球・金星の位置関係（p.203）＋よくある間違い。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

CELLS = {"ア": (2.0, 1.25), "イ": (5.3, 1.25), "ウ": (2.0, -1.2), "エ": (5.3, -1.2)}
SC = 1.0


class ProbsX2VenusP4b(SciScene, QuizMixin):
    def construct(self):
        a4 = P.p4_answers()
        cells, views = {}, {}
        for k, c in CELLS.items():
            v = VenusOrbitView(center=c, scale=SC, planet_r=0.09, sun_r=0.12)
            em = v.earth_mark(P.PHI_EARTH_BOTTOM)
            vm = v.venus_mark(P.P4_OPTIONS[k])
            lab = T(k, th.SIZE_BODY, th.WARN, weight="BOLD").move_to([c[0] - 1.3, c[1] + 0.75, 0])
            cells[k] = VGroup(v.group, em, vm, lab)
            views[k] = v
        dim = {k: Rectangle(width=2.5, height=2.45, stroke_width=0, fill_color=th.BG, fill_opacity=0.78).move_to([c[0], c[1] - 0.05, 0]) for k, c in CELLS.items()}
        # ---------- (4)
        self.set_chip("練習問題4 (4)　p.203")
        col = self.new_col()
        self.say("四問目。この日の、太陽、地球、金星の位置関係は、どれでしょうか。")
        self.play(FadeIn(VGroup(*cells.values())), *self.ask_lines(col, "(4) この日の太陽、地球、金星の位置関係を模式的に表すとどうなるか。ア〜エから選べ。", 18), run_time=1.0)
        self.sync()
        self.q_think(8)
        self.say("まず、夕方、西の空に見える金星は、太陽の東側にあります。")
        self.play(*[FadeIn(dim[k]) for k in ("イ", "エ")], run_time=0.8)
        self.play(col.clear(), col.push(T("① 夕方・西の空", th.SIZE_BODY)), col.push(T("　→ 太陽の東側にある", th.SIZE_BODY)), run_time=0.6)
        self.sync(0.2)
        self.say("図では、地球から見て、太陽の左側です。アとウが、残ります。")
        rects = []
        for k in ("ア", "ウ"):
            rects.append(SurroundingRectangle(cells[k], color=th.HINT, buff=0.08, stroke_width=3))
            self.play(Create(rects[-1]), run_time=0.4)
        self.play(col.push(T("　→ 図では 左側（ア・ウ）", th.SIZE_BODY, th.HINT)), run_time=0.5)
        self.sync(0.2)
        # 半月 → 直角
        vu = views["ウ"]
        E_, V_, S_ = vu.epos(P.PHI_EARTH_BOTTOM), vu.vpos(P.P4_OPTIONS["ウ"]), vu.c
        l1, l2 = DashedLine(E_, V_, color=th.HINT, stroke_width=4), DashedLine(V_, S_, color=th.SUN, stroke_width=4)
        u1, u2 = (E_ - V_) / np.linalg.norm(E_ - V_), (S_ - V_) / np.linalg.norm(S_ - V_)
        q = 0.16
        sq = Polygon(V_, V_ + u1 * q, V_ + (u1 + u2) * q, V_ + u2 * q, stroke_color=th.OK, stroke_width=3, fill_opacity=0)
        self.say("次に、拡大図は半月です。金星が半分だけ光るのは、地球、金星、太陽が、直角になるときです。")
        self.play(Create(l1), Create(l2), run_time=1.0)
        self.play(Create(sq), run_time=0.5)
        self.play(col.push(T("② 半月 ＝ 地球・金星・太陽が直角", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("直角になっているのは、ウです。アは、金星が太陽の向こう側で、ほぼ丸く見えます。")
        self.play(FadeIn(dim["ア"]), run_time=0.4)
        self.ans_box(col, "答え  " + a4["choice4"], px=64)
        self.sync(0.6)
        self.play(*[FadeOut(m) for m in (col.items, l1, l2, sq)], run_time=0.4)
        # ---------- よくある間違い
        self.set_chip("よくある間違い")
        col = self.new_col()
        self.play(*[FadeOut(dim[k]) for k in ("ア", "イ", "エ")], *[FadeOut(r) for r in rects], run_time=0.3)
        rows = [("夕方に見える金星 ＝ 明けの明星", "夕方の西の空 ＝ よいの明星"), ("金星は真夜中でも見える", "金星は夕方か明け方だけ見える")]
        say_ = ["夕方に見えるのに、明けの明星としてしまう間違い。夕方の西の空は、よいの明星です。",
                "もう一つ。真夜中にも見えると思う間違い。見えるのは、夕方か明け方だけです。"]
        for (w, r), s in zip(rows, say_):
            self.say(s)
            self.play(col.push(M(f"<span color='{th.NG}'>×</span>  {w}", th.SIZE_BODY)), run_time=0.6)
            self.sync(0.2)
            self.play(col.push(M(f"<span color='{th.OK}'>○</span>  {r}", th.SIZE_BODY)), run_time=0.6)
            self.sync(0.3)
        self.play(FadeOut(col.items), FadeOut(VGroup(*cells.values())), run_time=0.5)

from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import Beaker, grid_table
from lib.chem_apparatus import RED_LITMUS, BLUE_LITMUS, BTB_YELLOW, BTB_GREEN, BTB_BLUE
from lib import theme as th
from lib.text import T, M

ROWS = [
    ["指示薬", "酸性", "中性", "アルカリ性"],
    ["青色リトマス紙", "赤色に変化", "×（青のまま）", "×（青のまま）"],
    ["赤色リトマス紙", "×（赤のまま）", "×（赤のまま）", "青色に変化"],
    ["BTB溶液", "黄色", "緑色", "青色"],
    ["フェノールフタレイン", "×（無色）", "×（無色）", "赤色"],
]
CELL_COL = {"赤": "#FF7B7B", "青": "#7FA2FF", "黄": "#F2D64B", "緑": "#5EE29A", "×": th.MUTED}


class C1Indicators(ChemScene):
    def construct(self):
        self.title("指示薬の色の変化")
        tb = grid_table(ROWS, [4.2, 2.9, 2.9, 3.0], 0.88, px=38, first_col_color=th.TEXT).move_to([0, 0.3, 0])
        for i in range(1, 5):
            for j in range(1, 4):
                c = tb.cells[i][j]
                c.set_color(CELL_COL[ROWS[i][j][0]])
        self.say("指示薬は、水溶液の性質で色が変わる薬です。表にまとめましょう。")
        self.play(FadeIn(tb.lines), *[FadeIn(tb.cells[0][j]) for j in range(4)], run_time=1.0)
        self.sync()
        notes = [
            "青色リトマス紙は、酸性のときだけ赤くなります。",
            "赤色リトマス紙は、アルカリ性のときだけ青くなります。",
            "BTB溶液は、酸性が黄色、中性が緑色、アルカリ性が青色です。",
            "フェノールフタレイン溶液は、アルカリ性のときだけ赤くなります。",
        ]
        for i in range(1, 5):
            self.say(notes[i - 1])
            self.play(FadeIn(tb.cells[i][0]), *[FadeIn(tb.cells[i][j]) for j in range(1, 4)], run_time=0.8)
            if i == 3:
                self.play(*[Indicate(tb.cells[3][j], scale_factor=1.12) for j in (1, 2, 3)], run_time=1.0)
            self.sync()
        self.say("×は、色が変わらないという意味です。")
        self.play(*[Indicate(tb.cells[i][j], color=th.WARN, scale_factor=1.1) for i, j in [(1, 2), (2, 1), (4, 1)]], run_time=1.2)
        self.sync()
        self.rule_screen(["リトマス紙は 変わる色だけ覚える", "m:酸性: 青<span foreground='#FF7B7B'>→赤</span>　アルカリ性: 赤<span foreground='#7FA2FF'>→青</span>"],
                         "リトマス紙は、変わる色だけを覚えます。酸性で青から赤、アルカリ性で赤から青です。")
        self.rule_screen(["BTB溶液は 信号の順に黄・緑・青", "酸性 ＝ 黄　中性 ＝ 緑　アルカリ性 ＝ 青"],
                         "BTB溶液は、酸性、中性、アルカリ性の順に、黄、緑、青です。", kicker="覚え方")


class C1PhMg(ChemScene):
    def construct(self):
        self.title("pH と マグネシウム")
        # pH のものさし（0〜14）。色は性質の色（赤系→緑→青）
        cols = ["#FF6B6B", "#FF8A5C", "#FFB04D", "#F2D64B", "#C9DE5A", "#8FD36E", "#5EE29A", "#5EE29A", "#4FD1C5", "#4FA8E8",
                "#4C7BEA", "#6A63E0", "#7E55D6", "#8E4DCB", "#9A44C0"]
        bar = VGroup(*[Rectangle(width=0.8, height=0.55, stroke_width=0, fill_color=c, fill_opacity=0.95) for c in cols[:14]])
        bar.arrange(RIGHT, buff=0).move_to([0, 0.6, 0])
        t0 = T("0", th.SIZE_NOTE).next_to(bar, DOWN, buff=0.15).align_to(bar, LEFT)
        t14 = T("14", th.SIZE_NOTE).next_to(bar, DOWN, buff=0.15).align_to(bar, RIGHT)
        t7 = T("7", th.SIZE_BODY, th.OK, weight="BOLD").next_to(bar, DOWN, buff=0.15).set_x(bar.get_center()[0])
        acid = T("酸性（7より小さい）", th.SIZE_NOTE, th.NG).move_to([-3.4, 1.55, 0])
        alk = T("アルカリ性（7より大きい）", th.SIZE_NOTE, th.HINT).move_to([3.4, 1.55, 0])
        neu = T("中性", th.SIZE_NOTE, th.OK).move_to([0, 1.55, 0])
        self.say("pHは、酸性やアルカリ性の強さを表す数です。")
        self.play(FadeIn(bar), FadeIn(t0), FadeIn(t14), run_time=1.0)
        self.sync()
        self.say("中性のpHは7です。")
        self.play(FadeIn(t7), FadeIn(neu), run_time=0.8)
        self.sync()
        self.say("7より小さいと酸性、大きいとアルカリ性です。")
        self.play(FadeIn(acid, shift=RIGHT * 0.2), FadeIn(alk, shift=LEFT * 0.2), run_time=1.0)
        self.sync()
        ph = T("pH試験紙は、酸性で赤っぽく、アルカリ性で青っぽくなります。", th.SIZE_NOTE, th.TEXT).move_to([0, -1.3, 0])
        self.say("pH試験紙は、酸性で赤っぽく、アルカリ性で青っぽくなります。")
        self.play(FadeIn(ph, shift=UP * 0.2), run_time=0.8)
        self.sync()
        self.wipe()
        self.title("マグネシウムと酸性の水溶液")
        b1 = Beaker(2.9, 2.7, 0.62, color="#F2D64B", opacity=0.4).move_to([-3.6, -0.5, 0])
        b2 = Beaker(2.9, 2.7, 0.62, color="#4C7BEA", opacity=0.4).move_to([3.6, -0.5, 0])
        l1 = T("酸性（塩酸）", th.SIZE_BODY, th.NG).move_to([-3.6, 1.55, 0])
        l2 = T("アルカリ性（NaOH水溶液）", th.SIZE_NOTE, th.HINT).move_to([3.6, 1.55, 0])
        mgs = [Rectangle(width=0.22, height=1.4, stroke_color="#C9D3E6", stroke_width=2, fill_color="#B9C0CC", fill_opacity=1).move_to([x, -0.9, 0]).rotate(0.12) for x in (-3.6, 3.6)]
        self.say("マグネシウムリボンを、酸性とアルカリ性の水溶液に入れます。")
        self.play(FadeIn(b1), FadeIn(b2), FadeIn(l1), FadeIn(l2), FadeIn(mgs[0]), FadeIn(mgs[1]), run_time=1.0)
        self.sync()
        self.say("酸性の水溶液だけ、水素 H₂ の泡が出ます。")
        bubbles = VGroup(*[Circle(radius=0.09, stroke_color="#EAF4FF", stroke_width=3, fill_opacity=0).move_to([-3.6 + dx, -0.9 + dy, 0])
                           for dx, dy in [(-0.2, 0), (0.15, 0.2), (0.0, 0.5), (0.25, 0.7), (-0.15, 0.9)]])
        self.add(bubbles)
        self.play(AnimationGroup(*[bb.animate.shift(UP * 1.5).set_opacity(0.0) for bb in bubbles], lag_ratio=0.2, run_time=3.0))
        h2 = M("発生する気体は 水素（H<sub>2</sub>）", th.SIZE_BODY, th.OK).move_to([-3.6, -2.2, 0])
        self.play(FadeIn(h2), run_time=0.6)
        self.sync()
        self.say("アルカリ性では、泡は出ません。")
        nb = T("反応しない", th.SIZE_BODY, th.MUTED).move_to([3.6, -2.2, 0])
        self.play(FadeIn(nb), run_time=0.6)
        self.sync()
        self.rule_screen(["酸性の水溶液 ＋ マグネシウム → 水素が発生"], "酸性の水溶液にマグネシウムを入れると、水素が発生します。")

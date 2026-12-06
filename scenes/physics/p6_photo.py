"""第6章 写真の2問（1〜5/5）南山大・斜面で仕事／なめらかな曲面と粗い面（記号→数値）"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_mech import Incline
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph

LBL = 40
S60 = float(np.sqrt(3))


def slope60(arrows=None, sc=0.04, labels=True):
    """60°の斜面（底辺1:高さ√3:斜辺2 の三角定規）。arrows=(F, mg, N) [N] を渡すと縮尺つき矢印も描く"""
    k = 2.3
    inc = Incline(1.0 * k, S60 * k, origin=(1.9, -2.0))
    f0 = 0.45
    blk = inc.block(f0, w=0.9, h=0.6)
    pos = inc.block_pos(f0, h=0.6)
    A, B = inc.pt(0.2), inc.pt(0.82)
    dA = Dot(A, radius=0.1, color=th.WARN)
    dB = Dot(B, radius=0.1, color=th.WARN)
    la = T("A", LBL, th.WARN, weight="BOLD").move_to(A + inc.n * 0.0 + np.array([-0.5, 0.2, 0]))
    lb = T("B", LBL, th.WARN, weight="BOLD").move_to(B + np.array([-0.5, 0.15, 0]))
    ang = Arc(radius=0.5, start_angle=0, angle=float(np.arctan2(S60 * k, 1.0 * k)), arc_center=inc.A, color=th.HINT, stroke_width=4)
    al = T("60°", LBL, th.HINT).move_to(inc.A + np.array([0.95, 0.35, 0]))
    dlab = T("d", LBL, th.HINT).move_to(inc.pt(0.5) - inc.n * 0.0 + np.array([0.55, -0.2, 0]))
    g = VGroup(inc, blk, dA, dB, la, lb, ang, al)
    parts = dict(inc=inc, blk=blk, pos=pos)
    if arrows:
        F, mg, N = arrows
        aF = force_arrow(pos, inc.u, F, sc, th.FORCE)
        aG = force_arrow(pos, DOWN, mg, sc, th.WEIGHT)
        aN = force_arrow(pos, inc.n, N, sc, th.NORMAL_F)
        g.add(aF, aG, aN)
        lF = T(f"F {F:g} N", LBL, th.FORCE).move_to(pos + inc.u * F * sc + np.array([0.35 + 0.6, 0.15, 0]))
        lG = T(f"重力 {mg:g} N", LBL, th.WEIGHT).move_to(pos + np.array([0.15 + 0.9, -mg * sc - 0.15, 0]))
        lN = T(f"垂直抗力 {N:g} N", LBL, th.NORMAL_F).move_to(pos + inc.n * N * sc + np.array([-1.4, 0.35, 0]))
        g.add(lF, lG, lN)
    else:
        aF = force_arrow(pos, inc.u, 20, sc, th.FORCE)
        aG = force_arrow(pos, DOWN, 20, sc, th.WEIGHT)
        aN = force_arrow(pos, inc.n, 12, sc, th.NORMAL_F)
        g.add(aF, aG, aN)
        g.add(T("F", LBL, th.FORCE).move_to(pos + inc.u * 20 * sc + np.array([0.3, 0.1, 0])),
              T("mg", LBL, th.WEIGHT).move_to(pos + np.array([0.45, -20 * sc - 0.1, 0])),
              T("N", LBL, th.NORMAL_F).move_to(pos + inc.n * 12 * sc + np.array([-0.35, 0.1, 0])))
    return g, parts


STM1 = ["傾き60°のあらい斜面上で、質量mの物体を", "斜面にそった一定の大きさFの力で、", "点Aから点Bまで距離d引き上げた。", "重力加速度の大きさをgとする。"]


class P6Photo1S(PhysScene):
    def construct(self):
        self.chapter_card("物理 第6章", "写真の2問", "今日のゴール：入試の仕事の問題を記号で解ける",
                          narration="第6章は、入試の問題を、2問、解きます。最初は、記号で、解きましょう。そのあとで、数字を入れて、確かめます。")
        fig, _ = slope60()
        self.say("1問目は、60度の斜面で、物体を引き上げる問題です。")
        self.sync(0.2)
        self.solve("写真の問題1 (1)", "南山大", STM1 + ["Fが物体にした仕事を求めよ。"],
                   "1問目です。傾き60度の斜面の上で、質量mの物体を、斜面にそった、一定の大きさFの力で、点Aから点Bまで、距離d、引き上げました。重力加速度は、gです。まず、Fが物体にした仕事を、求めましょう。",
                   [("力 F は斜面に沿って上向き", "力Fは、斜面にそって、上向きです。"), ("動いた向きも 斜面に沿って上向き", "物体も、斜面にそって、上向きに動きます。"), ("力と動く向きが同じ", "力の向きと、動く向きが、同じです。"),
                    ("W ＝ F × d", "仕事は、力かける距離で、Fかけるdです。", "ok")],
                   "答え　W ＝ F d", "答えは、Fd、です。", think=(6, "力の向きと、動いた向きに注目します。"), fig=fig)
        self.solve("写真の問題1 (2)", "南山大", ["重力が物体にした仕事を求めよ。"],
                   "2番です。AからBまでの間に、重力が、物体にした仕事を、求めましょう。",
                   [("重力は下向き、物体は上がる", "重力は下向きです。でも物体は、上がっています。"), ("仕事 ＝ －(重力) × (上がった高さ)", "だから、仕事は、マイナスで、重力かける、上がった高さです。"),
                    ("60°：斜辺 2 : 高さ √3", "60度の三角定規は、斜辺が2のとき、高さが、ルート3です。"), ("高さ ＝ d × √3/2", "斜面にそって、d動くと、高さは、dかける、2分の、ルート3、上がります。"),
                    ("W ＝ －m g × (√3/2) d", "重力の仕事は、マイナス、mかけるgかける、2分のルート3、かけるdです。", "ok")],
                   "答え　W ＝ −(√3/2) m g d", "答えは、マイナス、2分のルート3、mgd、です。", think=(10, "上がった高さは、三角定規の比で出せます。"), fig=fig)
        self.solve("写真の問題1 (3)", "南山大", ["垂直抗力が物体にした仕事を求めよ。"],
                   "3番です。AからBまでの間に、垂直抗力が、物体にした仕事を、求めましょう。",
                   [("垂直抗力は 斜面に垂直", "垂直抗力は、斜面に、垂直な向きです。"), ("動く向きは 斜面に沿う", "物体の動く向きは、斜面にそっています。"), ("力と動く向きが 直角", "力の向きと、動く向きが、直角です。"),
                    ("動く向きの成分は 0 → 仕事 0", "直角のときは、力が、動く向きには、はたらかないので、仕事は0です。", "ok")],
                   "答え　W ＝ 0", "答えは、0です。", think=(6, "力の向きと、動く向きの関係は？"), fig=fig)
        self.sync(0.4)


class P6Photo1N(PhysScene):
    def construct(self):
        n = ph.photo1_numeric()
        m, g, d, F = float(n["m"]), float(n["g"]), float(n["d"]), float(n["F"])
        mg = m * g
        fig, _ = slope60(arrows=(F, mg, mg / 2), sc=0.04)
        key = scale_key(0.04, ref_N=10).move_to([3.2, -2.35, 0])
        fig = VGroup(fig, key)
        self.say("1問目に、数字を入れて、確かめましょう。")
        self.sync(0.2)
        st = ["質量m＝2kg、重力加速度g＝10m/s²、", "距離d＝2m、力F＝25Nとする。", "60°の斜面（斜辺2:高さ√3:底辺1）。"]
        self.solve("写真の問題1　数値版 (1)", "m=2, g=10", st + ["Fがした仕事は何Jか。"],
                   "数字を入れます。質量は2キログラム、重力加速度は10、距離は2メートル、力は25ニュートンです。まず、Fがした仕事は、何ジュールでしょう。",
                   [("W ＝ F d ＝ 25 × 2", "仕事は、Fかけるdで、25かける2です。"), (f"＝ {num(n['W_F'])} J", f"{num(n['W_F'])}ジュールです。", "ok")],
                   f"答え　{num(n['W_F'])} J", f"答えは、{num(n['W_F'])}ジュールです。", think=(5, "力かける距離です。"), fig=fig)
        self.solve("写真の問題1　数値版 (2)", "m=2, g=10", ["重力がした仕事は何Jか。", "(√3 ≒ 1.73 とする)"],
                   "2番です。重力がした仕事は、何ジュールでしょう。ルート3は、1.73として、計算します。",
                   [(f"重力 ＝ 10 × 2 ＝ {num(mg)} N", f"重力は、2かける10で、{num(mg)}ニュートンです。"), (f"上がる高さ ＝ 2 × √3/2 ＝ √3 ≒ 1.73 m", "上がる高さは、2かける、2分のルート3で、ルート3、およそ1.73メートルです。"),
                    ("W ＝ −20 × √3 ＝ −20√3", "仕事は、マイナス20かけるルート3です。"), (f"≒ {n['W_g_num']:.1f} J", f"およそ、マイナス{abs(n['W_g_num']):.1f}ジュールです。", "ok")],
                   f"答え　−20√3 ≒ {n['W_g_num']:.1f} J", f"答えは、マイナス20ルート3、およそ、マイナス{abs(n['W_g_num']):.1f}ジュールです。", think=(9, "高さは、三角定規の比です。"), fig=fig)
        self.solve("写真の問題1　数値版 (3)", "m=2, g=10", ["垂直抗力がした仕事は何Jか。"],
                   "3番です。垂直抗力がした仕事は、何ジュールでしょう。",
                   [("垂直抗力は動く向きと直角", "垂直抗力は、動く向きと、直角です。"), ("W ＝ 0 J", "仕事は、0ジュールです。", "ok"),
                    (f"合計 ＝ 50 − 34.6 ＝ {50 + n['W_g_num']:.1f} J", f"3つの仕事を合わせると、50ひく34.6で、{50 + n['W_g_num']:.1f}ジュール。これが、物体の運動エネルギーの増えた分です。")],
                   "答え　0 J", "答えは、0ジュールです。", think=(5, "向きが直角です。"), fig=fig)
        self.sync(0.4)


def track_fig(h_draw=3.8, show_B=True, l_label=False):
    """曲面（A→C の 1/4 円）と水平面 C→D（粗い）。A の高さ h、B は h/2、C は 0"""
    R = h_draw
    cx, cy = 4.8, 3.15
    arcp = [(cx - R * np.cos(p), cy - R * np.sin(p)) for p in np.linspace(0, np.pi / 2, 80)]
    C = np.array([cx, cy - R, 0])
    D = np.array([6.65, cy - R, 0])
    curve = polyline_mob(arcp, th.TEXT, 6)
    flat = Line(C, D, stroke_width=8, color=th.WARN)
    A_ = np.array([cx - R, cy, 0])
    B_ = np.array([cx - R * np.cos(np.pi / 6), cy - R * 0.5, 0])
    dots = VGroup(*[Dot(p, radius=0.12, color=th.HINT) for p in (A_, B_, C, D)])
    labs = VGroup(T("A", LBL, th.HINT, weight="BOLD").move_to(A_ + [0.0, 0.45, 0]), T("B", LBL, th.HINT, weight="BOLD").move_to(B_ + [-0.5, 0.2, 0]),
                  T("C", LBL, th.HINT, weight="BOLD").move_to(C + [-0.35, -0.5, 0]), T("D", LBL, th.HINT, weight="BOLD").move_to(D + [0.05, 0.5, 0]))
    hline = DashedLine([A_[0] - 0.4, cy, 0], [A_[0] - 0.4, cy - R, 0], stroke_width=3, color=th.MUTED)
    hl = T("h", LBL, th.MUTED).move_to([A_[0] - 0.75, cy - R / 2, 0])
    ll = T("粗い面", LBL, th.WARN).move_to([(C[0] + D[0]) / 2 - 0.35, C[1] + 0.5, 0])
    return VGroup(curve, flat, dots, labs, hline, hl, ll)


from lib.phys_energy import polyline_mob
STM2 = ["図のように、質量mの小物体を、なめらかな", "曲面上の高さhの点Aから静かにはなす。", "点Cは水平面（高さ0）で、そこから先は", "あらい面で、動摩擦係数はμ。点Dで止まる。"]


class P6Photo2S(PhysScene):
    def construct(self):
        fig = track_fig()
        self.say("2問目は、なめらかな曲面と、あらい水平面の問題です。")
        self.sync(0.2)
        self.solve("写真の問題2 (1)", "記号", STM2 + ["Aでの位置エネルギーは？（Cを基準）"],
                   "2問目です。質量mの小物体を、なめらかな曲面の、高さhの点Aから、静かに放します。点Cは水平面で、高さは0です。そこから先は、あらい面で、動摩擦係数は、μです。点Dで止まります。まず、Aでの、位置エネルギーは、いくらでしょう。",
                   [("位置E ＝ m g h", "位置エネルギーは、mかけるgかける高さで、mghです。", "ok")],
                   "答え　m g h", "答えは、mghです。", think=(5, "基準は水平面Cです。"), fig=fig)
        self.solve("写真の問題2 (2)", "記号", ["Bは高さh/2の点。Bでの速さは？"],
                   "2番です。Bの高さは、2分のhです。Bでの速さは、いくらでしょう。",
                   [("曲面はなめらか → 保存", "曲面はなめらかなので、力学的エネルギーは、保存されます。"), ("m g h ＝ m g (h/2) ＋ (1/2) m v²", "mgh イコール、mg 2分のh、たす、2分の1 m v の2乗です。"),
                    ("(1/2) m v² ＝ m g h/2", "運動エネルギーは、mgh の、2分の1です。"), ("v² ＝ g h", "整理すると、v の2乗は、ghです。"), ("v ＝ √(g h)", "速さは、ルート、ghです。", "ok")],
                   "答え　v ＝ √(g h)", "答えは、ルート、ghです。", think=(10, "位置Eが半分になったぶんが、運動Eです。"), fig=fig)
        self.solve("写真の問題2 (3)", "記号", ["Cでの速さは？"],
                   "3番です。点Cでの速さは、いくらでしょう。",
                   [("C の高さ 0 → 位置E 0", "Cは、高さ0なので、位置エネルギーは、0です。"), ("m g h ＝ (1/2) m v²", "mghが、全部、運動エネルギーになります。"), ("v² ＝ 2 g h", "vの2乗は、2ghです。"), ("v ＝ √(2 g h)", "速さは、ルート、2ghです。", "ok")],
                   "答え　v ＝ √(2 g h)", "答えは、ルート、2ghです。", think=(8, "全部が運動エネルギーになります。"), fig=fig)
        self.solve("写真の問題2 (4)", "記号", ["あらい面を距離l進んで止まった。", "lをh、μで表せ。"],
                   "4番です。あらい面を、距離l進んで、止まりました。lを、hとμで、表しましょう。",
                   [("摩擦力 ＝ μ m g", "摩擦力は、ミューmgです。"), ("摩擦のした仕事 ＝ μ m g l", "摩擦力がした仕事は、ミューmgかけるlです。"), ("運動E が全部 仕事で 0 に", "Cでの運動エネルギーが、全部、摩擦の仕事で、なくなります。"),
                    ("m g h ＝ μ m g l", "mghイコール、ミューmgl です。"), ("l ＝ h / μ", "lは、hわるμです。", "ok")],
                   "答え　l ＝ h / μ", "答えは、l イコール、hわるμ、です。", think=(10, "運動Eは、摩擦の仕事に使われます。"), fig=fig)
        self.sync(0.4)


class P6Photo2N(PhysScene):
    def construct(self):
        n = ph.photo2_numeric()
        fig = track_fig()
        self.say("2問目に、数字を入れて、確かめましょう。")
        self.sync(0.2)
        st = ["m＝2kg、g＝10m/s²、h＝1.8m、", "μ＝0.5とする。"]
        self.solve("写真の問題2　数値版 (1)(2)", "m=2, h=1.8", st + ["① Aでの位置E　② Bでの速さ"],
                   "数字を入れます。質量は2キログラム、重力加速度は10、高さは1.8メートル、μは0.5です。Aでの、位置エネルギーと、Bでの速さを、求めましょう。",
                   [(f"① 2 × 10 × 1.8 ＝ {num(n['U_A'])} J", f"1つ目。2かける10かける1.8で、{num(n['U_A'])}ジュールです。", "ok"),
                    (f"B：位置E ＝ {num(n['U_B'])} J、運動E ＝ {num(n['K_B'])} J", f"Bは、高さが半分なので、位置エネルギーは{num(n['U_B'])}ジュール。残りの{num(n['K_B'])}ジュールが、運動エネルギーです。"),
                    ("(1/2) × 2 × v² ＝ 18", "2分の1かける2かけるvの2乗が、18です。"), ("v ＝ √18 ＝ 3√2 ≒ 4.2 m/s", "vは、ルート18で、3ルート2、およそ4.2メートル毎秒です。", "ok")],
                   "答え　① 36 J　② 3√2 ≒ 4.2 m/s", "答えは、1が36ジュール、2が、3ルート2、およそ4.2メートル毎秒です。", think=(10, "Bの運動Eは、36の半分です。"), fig=fig)
        self.solve("写真の問題2　数値版 (3)", "m=2, h=1.8", ["Cでの速さは何m/sか。"],
                   "3番です。点Cでの速さは、何メートル毎秒でしょう。",
                   [("C：位置E 0、運動E ＝ 36 J", "Cでは、位置エネルギーが0で、運動エネルギーが、36ジュールです。"), ("(1/2) × 2 × v² ＝ 36", "2分の1かける2かけるvの2乗が、36です。"), ("v² ＝ 36 → v ＝ 6 m/s", "vの2乗が36なので、vは、6メートル毎秒です。", "ok")],
                   f"答え　{num(n['vC'])} m/s", f"答えは、{num(n['vC'])}メートル毎秒です。", think=(7, "36 ジュールが全部、運動Eです。"), fig=fig)
        self.solve("写真の問題2　数値版 (4)", "m=2, h=1.8", ["あらい面を何m進んで止まるか。"],
                   "4番です。あらい面を、何メートル進んで、止まるでしょう。",
                   [(f"摩擦力 ＝ 0.5 × 2 × 10 ＝ {num(n['friction'])} N", f"摩擦力は、0.5かける2かける10で、{num(n['friction'])}ニュートンです。"), (f"{num(n['friction'])} × l ＝ {num(n['U_A'])}", f"摩擦の仕事、{num(n['friction'])}かけるlが、36ジュールになります。"),
                    (f"l ＝ {num(n['U_A'])} ÷ {num(n['friction'])} ＝ {num(n['l'])} m", f"lは、36わる10で、{num(n['l'])}メートルです。", "ok"), ("検算：l ＝ h ÷ μ ＝ 1.8 ÷ 0.5 ＝ 3.6 m", "記号の答え、hわるμでも、3.6メートルで、一致します。", "hint")],
                   f"答え　{num(n['l'])} m", f"答えは、{num(n['l'])}メートルです。", think=(9, "運動Eが、摩擦の仕事でゼロになります。"), fig=fig)
        self.sync(0.4)


class P6End(PhysScene, MistakeMixin):
    def construct(self):
        self.say("最後に、よくある間違いと、全体のまとめです。")
        self.sync(0.2)
        self.mistake("間違い① 垂直抗力も仕事をする？", "斜面を引き上げるとき、垂直抗力のした仕事は？", ["N × d ＝ 仕事"], ["力と動く向きが直角 → 仕事 0"], ("動く向きに力の成分がなければ仕事 0", ""),
                     "1つ目。斜面を引き上げるとき、垂直抗力がした仕事です。", "垂直抗力かける距離として、仕事をした、とするのは、間違いです。", "垂直抗力は、動く向きと直角なので、仕事は、0です。")
        self.mistake("間違い② 重力の仕事の符号", "物体が上がるとき、重力の仕事は？", ["＋ m g h"], ["− m g h（動く向きと逆向き）"], ("力と動く向きが逆 → マイナス", ""),
                     "2つ目。物体が上がるときの、重力のした仕事です。", "プラスにするのは、間違いです。", "重力は下向きで、動く向きと逆なので、仕事は、マイナスです。")
        self.mistake("間違い③ 摩擦で止まるまでの式", "あらい面で止まるまでの距離は？", ["m g h ＝ m g l（μ を忘れる）"], ["m g h ＝ μ m g l → l ＝ h/μ"], ("摩擦力 ＝ μ × 垂直抗力 ＝ μ m g", ""),
                     "3つ目。あらい面で、止まるまでの距離です。", "摩擦係数のμを、忘れてしまうのは、間違いです。", "摩擦力は、ミューmgです。mghイコール、ミューmgl から、lは、hわるμです。")
        self.next_q()
        title = Title("物理 総まとめ")
        self.play(FadeIn(title), run_time=0.5)
        box = self.rule_box(["仕事 ＝ 力 × 力の向きに動いた距離", "仕事の原理：道具を使っても仕事は同じ", "仕事率 ＝ 仕事 ÷ 時間", "力学的E ＝ 位置E ＋ 運動E ＝ 一定", "摩擦があれば 運動E → 熱（仕事で減る）"], color=th.OK, px=40)
        box.move_to([0, 0.2, 0])
        self.n("物理の、総まとめです。仕事は、力かける、力の向きに動いた距離。道具を使っても、仕事は変わりません。仕事率は、仕事わる時間。力学的エネルギーは、摩擦がなければ、一定です。摩擦があれば、摩擦の仕事のぶん、運動エネルギーが、減ります。",
               FadeIn(box, shift=UP * 0.2), run_time=1.0)
        self.sync(0.8)

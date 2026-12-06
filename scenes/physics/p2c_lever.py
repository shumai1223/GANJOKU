"""第2章 仕事の原理（3〜5/9）てこ：ルール・基本演習②(1)・練習問題3（p.142, p.144）"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_mech import Lever
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph


def lever_parts(lv, lab_A="A", lab_O="O", lab_B="B"):
    fixed_labs = VGroup(T(lab_B, th.SIZE_BODY, th.HINT, weight="BOLD"), T(lab_O, th.SIZE_BODY, th.HINT, weight="BOLD"),
                        T(lab_A, th.SIZE_BODY, th.HINT, weight="BOLD"))
    fixed_labs[0].move_to(lv.o + np.array([-lv.OB * lv.u - 0.5, -0.5, 0]))
    fixed_labs[1].move_to(lv.o + np.array([0, -0.75, 0]))
    fixed_labs[2].move_to(lv.o + np.array([lv.OA * lv.u, 0.4, 0]))
    return fixed_labs


def lever_arrows(lv, W, F, sc):
    aw = force_arrow(lv.o + np.array([-lv.OB * lv.u, -0.12, 0]), DOWN, W, sc, th.WEIGHT)
    af = force_arrow(lv.o + np.array([lv.OA * lv.u, -0.12, 0]), DOWN, F, sc, th.FORCE)
    return aw, af


class P2Lever(PhysScene):
    def construct(self):
        t = ph.b142_tools()
        fr_, di_ = t["lever"]
        title = Title("てこ")
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        lv = Lever(0.8, 0.2, u=5.2, origin=(2.2, 0.7), load_label="物体", bw=1.2)
        self.track("tilt", lv.tilt, "inc")
        W, F, SC = 40, 10, 0.05
        grp = VGroup(lv.fulcrum, lv.bar, lv.load_grp)
        labs = lever_parts(lv)
        aw, af = lever_arrows(lv, W, F, SC)
        key = scale_key(SC, ref_N=20).move_to([3.4, -2.2, 0])
        self.new_col()
        self.n("つぎは、てこです。棒を支えている点を支点、力を加える点を力点、物体に力がはたらく点を作用点といいます。",
               FadeIn(grp), FadeIn(labs), run_time=1.2)
        self.line(T("O：支点　A：力点　B：作用点", th.SIZE_BODY, th.HINT), "図では、Oが支点、Aが力点、Bが作用点です。")
        self.line(T("支点〜作用点 20 cm　支点〜力点 80 cm", th.SIZE_BODY, th.MUTED), "支点から作用点までは20センチ、支点から力点までは80センチとします。力点のほうが、4倍遠いですね。")
        self.line(T(f"例：物体の重さ {W} N", th.SIZE_BODY), f"物体の重さを、例として、{W}ニュートンとします。")
        self.n("支点から遠い、力点で押すと、小さな力で、持ち上げられます。矢印の長さで比べてみましょう。",
               FadeIn(aw), FadeIn(af), FadeIn(key), run_time=1.0)
        self.line(T(f"力 ＝ {W} × 20 ÷ 80 ＝ {F} N", th.SIZE_BODY, th.OK), f"力は、{W}かける、20わる80で、{F}ニュートン。物体の重さの、4分の1です。")
        self.play(FadeOut(VGroup(aw, af, key, labs)), run_time=0.4)
        th_ = lv.theta_for_lift(0.1)
        self.n("では、物体を、0.1メートル持ち上げてみます。力点は、どれだけ動くでしょう。",
               lv.tilt.animate.set_value(th_), run_time=4.5, rate_func=smooth)
        self.line(T("作用点 ↑ 0.1 m　力点 ↓ 0.4 m", th.SIZE_BODY, th.HINT), "作用点が0.1メートル上がるとき、力点は、0.4メートル、下がります。4倍動きます。")
        W1, W2 = ph.work(W, 0.1), ph.work(F, 0.4)
        self.line(XT(rf"{nu(W,'N')} \times {nu(0.1,'m')} = {nu(F,'N')} \times {nu(0.4,'m')} = {nu(W1,'J')}", th.SIZE_BODY, th.OK),
                  f"仕事は、物体に{num(W1)}ジュール。手がした仕事も、{F}かける0.4で、{num(W2)}ジュールです。同じですね。")
        self.clear_col()
        self.play(FadeOut(grp), run_time=0.4)
        rule = self.rule_box(["てこのルール", "力は 1/4 倍 → 距離は 4 倍", "力 ＝ 重さ × (支点〜作用点)", "　　　÷ (支点〜力点)"], color=th.HINT)
        rule.move_to([3.1, 0.2, 0])
        self.n("てこでも、仕事の原理が成り立ちます。支点から力点までが、作用点までの4倍なら、力は4分の1倍、動かす距離は、4倍です。",
               FadeIn(rule, shift=UP * 0.2), run_time=1.0)
        # 基本演習②(1)
        self.ask("基本演習②(1)", "p.142", ["てこの作用点〜支点が20cm、", "力点〜支点が80cmのとき、", "力は何倍、動かす距離は何倍か。"],
                 narr="確認です。作用点から支点までが20センチ、力点から支点までが80センチのてこです。力は何倍、力点を動かす距離は何倍になるでしょう。")
        self.think(6, prompt="長さの比を使いましょう。")
        self.line(T("力 ＝ 20 ÷ 80 ＝ 1/4 倍", th.SIZE_BODY), "力は、20わる80で、4分の1倍です。")
        self.line(T("距離 ＝ 80 ÷ 20 ＝ 4 倍", th.SIZE_BODY), "距離は、80わる20で、4倍です。")
        self.ans("答え　力 1/4 倍　距離 4 倍", "答えは、力が4分の1倍、距離が、4倍です。")
        self.sync(0.4)


STMT3 = ["棒の点Oを支点として、図のように", "12kgの物体を0.2m持ち上げる。", "OA＝2m、OB＝0.5m。棒の質量は考えず、", "100gの物体にはたらく重力を1Nとする。"]


def q3_fig(W, F, SC, show_arrows=True):
    lv = Lever(2.0, 0.5, u=2.4, origin=(2.0, 0.8), load_label="12 kg", bw=1.4)
    grp = VGroup(lv.fulcrum, lv.bar, lv.load_grp, lever_parts(lv))
    parts = [grp]
    if show_arrows:
        aw, af = lever_arrows(lv, W, F, SC)
        parts += [aw, af]
    return lv, VGroup(*parts)


class P2Q3a(PhysScene):
    def construct(self):
        d = ph.r144_3()
        W, F, SC = float(d["Wt"]), float(d["F"]), 0.022
        lv, g = q3_fig(W, F, SC, show_arrows=False)
        self.track("tilt", lv.tilt, "inc")
        self.say("練習問題3は、てこを使って、物体を持ち上げる問題です。")
        self.sync(0.2)
        self.ask("練習問題3 (1)", "p.144", STMT3[:3] + ["Aは力点、Bは作用点。Oは何か。"],
                 narr="練習問題3です。棒の点Oを支点にして、12キログラムの物体を、0.2メートル持ち上げます。OAは2メートル、OBは0.5メートルです。棒の質量は考えません。まず、点Oは、何と呼ばれるでしょう。",
                 fig=g, place=False)
        self.think(4, prompt="てこの、真ん中の点です。")
        self.line(T("O ＝ 支点", th.SIZE_BODY, th.OK), "棒を支えている点Oは、支点です。")
        self.ans("答え　支点", "答えは、支点です。")
        # (2)
        lv, g = q3_fig(W, F, SC)
        key = scale_key(SC, ref_N=40).move_to([3.4, -2.2, 0])
        self.ask("練習問題3 (2)", "p.144", ["12kgの物体を持ち上げるために、", "点Aに加える力は何Nか。"],
                 narr="2番です。12キログラムの物体を持ち上げるために、点Aに加える力は、何ニュートンでしょう。",
                 fig=VGroup(g, key), place=False)
        self.think(8, prompt="まず、重さを求めましょう。")
        self.line(T(f"重さ ＝ 10 × {num(d['m'])} ＝ {num(d['Wt'])} N", th.SIZE_BODY), f"物体の重さは、10かける{num(d['m'])}で、{num(d['Wt'])}ニュートンです。")
        self.line(T(f"力 ＝ {num(d['Wt'])} × {num(d['OB'])} ÷ {num(d['OA'])}", th.SIZE_BODY), f"力は、重さかける、OBわるOA、つまり、{num(d['Wt'])}かける{num(d['OB'])}わる{num(d['OA'])}です。")
        self.line(T(f"＝ {num(d['F'])} N", th.SIZE_BODY, th.OK), f"{num(d['F'])}ニュートンです。矢印も、4分の1の長さですね。")
        self.ans(f"答え　{num(d['F'])} N", f"答えは、{num(d['F'])}ニュートンです。")
        # (3)
        lv, g = q3_fig(W, F, SC, show_arrows=False)
        self.track("tilt", lv.tilt, "inc")
        self.ask("練習問題3 (3)", "p.144", ["物体を0.2m持ち上げるとき、", "点Aは何m押し下げるか。"],
                 narr="3番です。物体を0.2メートル持ち上げるとき、点Aは、何メートル押し下げることになるでしょう。",
                 fig=g, place=False)
        self.think(7, prompt="力が小さい分、距離は大きくなります。")
        self.n("実際に、動かしてみます。", lv.tilt.animate.set_value(lv.theta_for_lift(float(d["up"]))), run_time=4.0, rate_func=smooth)
        self.line(T(f"{num(d['up'])} × {num(d['OA'])} ÷ {num(d['OB'])}", th.SIZE_BODY), f"距離は、{num(d['up'])}かける、OAわるOBで、{num(d['up'])}かける、{num(d['OA'])}わる{num(d['OB'])}です。")
        self.line(T(f"＝ {num(d['d'])} m", th.SIZE_BODY, th.OK), f"{num(d['d'])}メートルです。物体の4倍、動かします。")
        self.ans(f"答え　{num(d['d'])} m", f"答えは、{num(d['d'])}メートルです。")
        # (4)
        self.ask("練習問題3 (4)", "p.144", ["(2)(3)から、点Aに加えた力が", "した仕事は何Jか。"],
                 narr="4番です。2番と3番の結果から、点Aに加えた力がした仕事は、何ジュールでしょう。")
        self.think(5, prompt="力かける距離です。")
        self.line(XT(rf"W = {nu(d['F'],'N')} \times {nu(d['d'],'m')}", th.SIZE_BODY), f"仕事は、{num(d['F'])}かける{num(d['d'])}です。")
        self.line(XT(rf"= {nu(d['W_A'],'J')}", th.SIZE_BODY, th.OK), f"{num(d['W_A'])}ジュールです。")
        self.ans(f"答え　{num(d['W_A'])} J", f"答えは、{num(d['W_A'])}ジュールです。")
        self.sync(0.4)


class P2Q3b(PhysScene):
    def construct(self):
        d = ph.r144_3()
        W = float(d["Wt"])
        # (5)
        self.say("つづいて、練習問題3の、5番からです。")
        self.sync(0.2)
        self.ask("練習問題3 (5)", "p.144", ["てこを使わずに、12kgの物体を", "0.2m持ち上げる仕事は何Jか。"],
                 narr="5番です。てこを使わずに、12キログラムの物体を、直接、0.2メートル持ち上げるとき、仕事は何ジュールでしょう。")
        self.think(6, prompt="重さと高さです。")
        self.line(XT(rf"W = {nu(d['Wt'],'N')} \times {nu(d['up'],'m')} = {nu(d['W_B'],'J')}", th.SIZE_BODY, th.OK), f"重さ{num(d['Wt'])}ニュートンを、{num(d['up'])}メートル持ち上げるので、{num(d['Wt'])}かける{num(d['up'])}で、{num(d['W_B'])}ジュールです。")
        self.line(T("(4) と同じ ＝ 仕事の原理", th.SIZE_BODY, th.HINT), "4番の答えと、同じですね。仕事の原理が、成り立っています。")
        self.ans(f"答え　{num(d['W_B'])} J", f"答えは、{num(d['W_B'])}ジュールです。")
        # (6) 支点をずらす
        lv, g = q3_fig(W, float(d["F"]), 0.022, show_arrows=False)
        self.ask("練習問題3 (6)", "p.144", ["点Aに加える力をもっと小さくするには、", "支点Oの位置をどうすればよいか。"],
                 narr="6番です。点Aに加える力を、もっと小さくするには、支点Oの位置を、どうすればよいでしょう。",
                 fig=g, place=False)
        self.think(8, prompt="力の式を見てみましょう。")
        self.line(T("力 ＝ 重さ × OB ÷ OA", th.SIZE_BODY), "力は、重さかける、OBわるOAでした。")
        self.line(T("OB を短く、OA を長く", th.SIZE_BODY, th.HINT), "力を小さくするには、OBを短く、OAを長くすればいいですね。")
        self.line(T("支点を B（作用点）に近づける", th.SIZE_BODY, th.OK), "つまり、支点を、作用点のBに、近づければ、いいんです。")
        self.ans("答え　支点をB側に近づける", "答えは、支点を、B側に近づける、です。")
        # (7)
        self.ask("練習問題3 (7)", "p.144", ["(6)のようにしたとき、点Aを押し下げる", "距離はどうなるか。"],
                 narr="7番です。6番のようにしたとき、点Aを押し下げる距離は、どうなるでしょう。")
        self.think(6, prompt="仕事の原理を思い出しましょう。")
        self.line(T("力が小さくなる", th.SIZE_BODY), "力が小さくなると、仕事の原理から、動かす距離は、大きくなります。")
        self.line(T("距離 ＝ OA ÷ OB × 0.2 m", th.SIZE_BODY), "距離は、OAわるOBかける0.2メートルで、OAが長く、OBが短いほど、大きくなります。")
        self.ans("答え　大きくなる", "答えは、大きくなる、です。")
        # (8)
        self.ask("練習問題3 (8)", "p.144", ["点Aに加える力が24Nのとき、", "点Aを押し下げる距離は何mか。"],
                 narr="最後の問題です。点Aに加える力が、24ニュートンになったとします。点Aを押し下げる距離は、何メートルでしょう。")
        self.think(8, prompt="仕事は変わりませんね。")
        self.line(T(f"仕事 ＝ {num(d['W_B'])} J（変わらない）", th.SIZE_BODY), f"てこを使っても、仕事は、{num(d['W_B'])}ジュールのままです。")
        self.line(T(f"{num(d['F8'])} × 距離 ＝ {num(d['W_B'])}", th.SIZE_BODY), f"{num(d['F8'])}ニュートンかける距離が、{num(d['W_B'])}ジュールになります。")
        self.line(T(f"距離 ＝ {num(d['W_B'])} ÷ {num(d['F8'])} ＝ {num(d['d8'])} m", th.SIZE_BODY, th.OK), f"距離は、{num(d['W_B'])}わる{num(d['F8'])}で、{num(d['d8'])}メートルです。")
        self.ans(f"答え　{num(d['d8'])} m", f"答えは、{num(d['d8'])}メートルです。")
        self.sync(0.4)

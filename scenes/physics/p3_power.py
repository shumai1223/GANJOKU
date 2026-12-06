"""第3章 仕事率（1〜6/6）p.142 基本演習③、p.145 練習5・6、p.147 課題20"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph

LBL = 40


def prog_bar(label, T_s, y, tr, color, x0=1.0, w=5.4):
    fr_ = Rectangle(width=w, height=0.55, stroke_color=th.LINE, stroke_width=4).move_to([x0 + w / 2, y, 0])
    fill = always_redraw(lambda: Rectangle(width=max(w * min(tr.get_value() / T_s, 1.0), 1e-3), height=0.55, stroke_width=0,
                                           fill_color=color, fill_opacity=0.85).move_to([x0 + max(w * min(tr.get_value() / T_s, 1.0), 1e-3) / 2, y, 0]))
    fill.qa_skip = True
    lab = T(label, LBL, color).move_to([x0 + w / 2, y + 0.62, 0])
    return VGroup(fr_, fill, lab)


class P3Power(PhysScene):
    def construct(self):
        d = ph.b142_power()
        self.chapter_card("物理 第3章", "仕事率", "今日のゴール：仕事率を求められる",
                          narration="第3章は、仕事率です。同じ仕事でも、かかった時間で、能率がちがいます。仕事率を、求められるようになりましょう。")
        title = Title("仕事率とは")
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        tr = ValueTracker(0.0)
        self.track("t", tr, "inc")
        Wk = float(d["Wk"])
        b1 = prog_bar("定滑車　50秒", 50, 1.9, tr, th.HINT)
        b2 = prog_bar("動滑車　20秒", 20, 0.2, tr, th.OK)
        clock = always_redraw(lambda: T(f"経過 {tr.get_value():.0f} 秒", LBL, th.TEXT).move_to([3.7, -1.3, 0]))
        clock.qa_skip = True
        self.new_col()
        self.n("100ニュートンの物体を、2メートル持ち上げます。定滑車と動滑車で、時間をくらべます。仕事は、どちらも、同じです。",
               FadeIn(b1), FadeIn(b2), FadeIn(clock), run_time=1.0)
        self.line(XT(rf"{nu(100,'N')} \times {nu(2,'m')} = {nu(Wk,'J')}", th.SIZE_BODY), f"仕事は、100かける2で、{num(Wk)}ジュール。どちらも同じです。")
        self.n("定滑車は50秒、動滑車は20秒かかりました。動かしてみましょう。", tr.animate.set_value(50), run_time=10.0, rate_func=linear)
        self.line(T("速く終わる ＝ 能率がよい", th.SIZE_BODY, th.HINT), "同じ仕事を、短い時間で終えた、動滑車のほうが、能率がよいですね。")
        self.line(T("1 秒あたりの仕事で比べる", th.SIZE_BODY), "この能率を、1秒あたりの仕事で、表したものが、仕事率です。")
        self.play(FadeOut(VGroup(b1, b2, clock)), run_time=0.4)
        self.clear_col()
        rule = self.rule_box(["仕事率 [W] ＝ 仕事 [J] ÷ 時間 [s]", "単位は W（ワット）", "1 W ＝ 1 秒に 1 J の仕事"], color=th.HINT)
        rule.move_to([0, 0.6, 0])
        self.n("ルールは1行です。仕事率は、仕事わる時間。単位は、ワットで、Wと書きます。1ワットは、1秒間に、1ジュールの仕事をする能率です。",
               FadeIn(rule, shift=UP * 0.2), run_time=1.0)
        self.play(FadeOut(rule), run_time=0.4)
        self.new_col()
        self.line(T(f"定滑車：{num(Wk)} ÷ 50 ＝ {num(d['P_fixed'])} W", th.SIZE_BODY), f"さっきの例で、定滑車の仕事率は、{num(Wk)}わる50で、{num(d['P_fixed'])}ワットです。")
        self.line(T(f"動滑車：{num(Wk)} ÷ 20 ＝ {num(d['P_movable'])} W", th.SIZE_BODY, th.OK), f"動滑車は、{num(Wk)}わる20で、{num(d['P_movable'])}ワット。動滑車のほうが、仕事率が大きいです。")
        self.line(T("力は半分でも、仕事は変わらない", th.SIZE_BODY, th.WARN), "動滑車は、力が半分で済みますが、仕事そのものは、変わりません。時間が短いから、仕事率が大きいのです。")
        self.solve("基本演習③(2)", "p.142", ["100Jの仕事を5秒間でした。", "このときの仕事率は何Wか。"],
                   "では、確認です。100ジュールの仕事を、5秒間でしたとき、仕事率は、何ワットでしょう。",
                   [(f"100 ÷ 5", "仕事わる時間で、100わる5です。"), (f"＝ {num(d['P2'])} W", f"{num(d['P2'])}ワットです。", "ok")],
                   f"答え　{num(d['P2'])} W", f"答えは、{num(d['P2'])}ワットです。", think=(5, "仕事 ÷ 時間 です。"))
        self.sync(0.4)


class P3Q5a(PhysScene):
    def construct(self):
        d = ph.r145_5()
        Wt, h = float(d["Wt"]), float(d["h"])
        self.say("練習問題5は、2つの方法で、物体を持ち上げる実験です。")
        self.sync(0.2)
        st = ["20kgの物体を3mの高さに持ち上げる。", "実験1：真上に20秒で持ち上げた。", "実験2：斜面にそって6m引き上げた。"]
        self.solve("練習問題5 (1)", "p.145", st + ["実験1(A)と実験2(B)でした仕事は何Jか。"],
                   "練習問題5です。20キログラムの物体を、3メートルの高さまで持ち上げます。実験1は、真上に、20秒で持ち上げました。実験2は、斜面にそって、6メートル引き上げました。AとBでした仕事は、何ジュールでしょう。",
                   [(f"重さ ＝ 10 × 20 ＝ {num(Wt)} N", f"重さは、10かける20で、{num(Wt)}ニュートンです。"),
                    (f"A：{num(Wt)} × {num(h)} ＝ {num(d['W_A'])} J", f"Aは、{num(Wt)}かける{num(h)}で、{num(d['W_A'])}ジュールです。", "ok"),
                    (f"B：斜面でも仕事は同じ ＝ {num(d['W_B'])} J", f"Bは、斜面を使っても、仕事の原理で、同じ{num(d['W_B'])}ジュールです。", "ok")],
                   f"答え　A {num(d['W_A'])} J　B {num(d['W_B'])} J", f"答えは、Aも、Bも、{num(d['W_A'])}ジュールです。", think=(8, "仕事の原理を思い出しましょう。"))
        self.solve("練習問題5 (2)", "p.145", ["実験1の仕事率は何Wか。"], "2番です。実験1の仕事率は、何ワットでしょう。",
                   [(f"{num(d['W_A'])} ÷ 20", f"仕事{num(d['W_A'])}ジュールを、時間の20秒で割ります。"), (f"＝ {num(d['P_A'])} W", f"{num(d['P_A'])}ワットです。", "ok")],
                   f"答え　{num(d['P_A'])} W", f"答えは、{num(d['P_A'])}ワットです。", think=(5, "仕事 ÷ 時間 です。"))
        self.solve("練習問題5 (3)", "p.145", ["仕事率40Wのモーターで、同じ仕事を", "するには何秒かかるか。"],
                   "3番です。仕事率が40ワットのモーターで、同じ仕事をするには、何秒かかるでしょう。",
                   [(f"時間 ＝ 仕事 ÷ 仕事率", "時間は、仕事わる仕事率です。"), (f"{num(d['W_A'])} ÷ 40 ＝ {num(d['t_C'])} 秒", f"{num(d['W_A'])}わる40で、{num(d['t_C'])}秒です。", "ok")],
                   f"答え　{num(d['t_C'])} 秒", f"答えは、{num(d['t_C'])}秒です。", think=(7, "式を変形してみましょう。"))
        self.sync(0.4)


class P3Q5b(PhysScene):
    def construct(self):
        d = ph.r145_5()
        self.say("練習問題5の、つづきです。")
        self.sync(0.2)
        self.solve("練習問題5 (4)", "p.145", ["実験2で、斜面にそって引く力は何Nか。"], "4番です。実験2で、斜面にそって引く力は、何ニュートンでしょう。",
                   [(f"{num(d['W_B'])} ＝ F × 6", f"仕事は{num(d['W_B'])}ジュールで、これが、力かける6メートルです。"), (f"F ＝ {num(d['W_B'])} ÷ 6 ＝ {num(d['F_B'])} N", f"力は、{num(d['W_B'])}わる6で、{num(d['F_B'])}ニュートンです。", "ok")],
                   f"答え　{num(d['F_B'])} N", f"答えは、{num(d['F_B'])}ニュートンです。", think=(7, "仕事 ＝ 力 × 距離 です。"))
        self.solve("練習問題5 (5)", "p.145", ["実験2で、秒速0.5mで引いた。", "① かかった時間は何秒か。", "② 仕事率は何Wか。"],
                   "5番です。実験2で、秒速0.5メートルで、斜面にそって引きました。かかった時間は何秒か、仕事率は何ワットかを答えましょう。",
                   [(f"① 6 ÷ 0.5 ＝ {num(d['t_B'])} 秒", f"1つ目。時間は、距離わる速さ、6わる0.5で、{num(d['t_B'])}秒です。", "ok"),
                    (f"② {num(d['W_B'])} ÷ {num(d['t_B'])} ＝ {num(d['P_B'])} W", f"2つ目。仕事率は、{num(d['W_B'])}わる{num(d['t_B'])}で、{num(d['P_B'])}ワットです。", "ok")],
                   f"答え　① {num(d['t_B'])} 秒　② {num(d['P_B'])} W", f"答えは、1が{num(d['t_B'])}秒、2が{num(d['P_B'])}ワットです。", think=(9, "時間 ＝ 距離 ÷ 速さ です。"))
        self.solve("練習問題5 (6)", "p.145", ["実験1と実験2では、どちらが", "能率がよいか。"], "6番です。実験1と、実験2では、どちらが、能率がよいでしょう。",
                   [(f"実験1：{num(d['P_A'])} W", f"実験1の仕事率は、{num(d['P_A'])}ワットでした。"), (f"実験2：{num(d['P_B'])} W", f"実験2の仕事率は、{num(d['P_B'])}ワットです。"),
                    ("仕事率が大きい ＝ 能率がよい", "仕事率が大きいほうが、能率がよいので、実験2です。", "hint")],
                   "答え　実験2", "答えは、実験2です。", think=(6, "仕事率を比べましょう。"))
        self.sync(0.4)


class P3Q6(PhysScene):
    def construct(self):
        d = ph.r145_6()
        rows = d["rows"]
        self.say("練習問題6は、階段をのぼる人の、仕事と仕事率です。")
        self.sync(0.2)
        tbl = VGroup(*[T(f"{k}　体重 {num(rows[k]['m'])} kg　{num(rows[k]['t'])} 秒", LBL, th.TEXT) for k in "ABC"]).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        tbl.move_to([3.6, 0.8, 0])
        st = ["高さ9mの階段を、A〜Cの3人が", "それぞれ上った（表）。", "(1) 仕事が最も大きいのは誰で、何Jか。"]
        self.solve("練習問題6 (1)", "p.145", st,
                   "練習問題6です。高さ9メートルの階段を、AからCの3人が、それぞれ上りました。体重と、かかった時間は、右の表のとおりです。まず、仕事が最も大きいのは誰で、何ジュールでしょう。",
                   [("体重 kg → N（10 倍）", "体重のキログラムを、10倍して、ニュートンにします。"),
                    (f"A {num(rows['A']['Wt'])}×9＝{num(rows['A']['W'])} J", f"Aは、{num(rows['A']['Wt'])}かける9で、{num(rows['A']['W'])}ジュール。"),
                    (f"B {num(rows['B']['Wt'])}×9＝{num(rows['B']['W'])} J", f"Bは、{num(rows['B']['Wt'])}かける9で、{num(rows['B']['W'])}ジュール。"),
                    (f"C {num(rows['C']['Wt'])}×9＝{num(rows['C']['W'])} J", f"Cは、{num(rows['C']['Wt'])}かける9で、{num(rows['C']['W'])}ジュールです。")],
                   f"答え　B　{num(rows['B']['W'])} J", f"最も大きいのは、Bで、{num(rows['B']['W'])}ジュールです。", think=(9, "体重は、ニュートンに直します。"), fig=tbl)
        self.solve("練習問題6 (2)", "p.145", ["仕事率が最も大きいのは誰で、何Wか。"], "2番です。仕事率が、最も大きいのは、誰で、何ワットでしょう。",
                   [(f"A {num(rows['A']['W'])}÷15＝{num(rows['A']['P'])} W", f"Aは、{num(rows['A']['W'])}わる15で、{num(rows['A']['P'])}ワット。"),
                    (f"B {num(rows['B']['W'])}÷18＝{num(rows['B']['P'])} W", f"Bは、{num(rows['B']['W'])}わる18で、{num(rows['B']['P'])}ワット。"),
                    (f"C {num(rows['C']['W'])}÷18＝{num(rows['C']['P'])} W", f"Cは、{num(rows['C']['W'])}わる18で、{num(rows['C']['P'])}ワットです。")],
                   f"答え　B　{num(rows['B']['P'])} W", f"最も大きいのは、Bで、{num(rows['B']['P'])}ワットです。", think=(8, "仕事 ÷ 時間 を3人分、計算します。"), fig=tbl)
        self.solve("練習問題6 (3)", "p.145", ["Aが(2)の人と同じ仕事率で上るには、", "何秒かかればよいか。"], "3番です。Aが、2番の人と、同じ仕事率で上るには、何秒で上ればよいでしょう。",
                   [(f"目標の仕事率 ＝ {num(rows[d['best_P']]['P'])} W", f"目標は、Bの仕事率、{num(rows[d['best_P']]['P'])}ワットです。"),
                    (f"時間 ＝ {num(rows['A']['W'])} ÷ {num(rows[d['best_P']]['P'])} ＝ {num(d['t_A'])} 秒", f"Aの仕事は{num(rows['A']['W'])}ジュールなので、{num(rows['A']['W'])}わる{num(rows[d['best_P']]['P'])}で、{num(d['t_A'])}秒です。", "ok")],
                   f"答え　{num(d['t_A'])} 秒", f"答えは、{num(d['t_A'])}秒です。", think=(8, "時間 ＝ 仕事 ÷ 仕事率"), fig=tbl)
        self.sync(0.4)


class P3Q20(PhysScene):
    def construct(self):
        d = ph.k20_4()
        self.say("課題20は、力と速さから、仕事率を求める問題です。")
        self.sync(0.2)
        c1, c2 = d["cases"][ph.Fr(3, 10)], d["cases"][ph.Fr(15, 10)]
        self.solve("課題20 問4 (1)", "p.147", ["20Nの力で、物体を一定の速さ0.3m/sで", "引く。このときの仕事率は何Wか。"],
                   "課題20です。20ニュートンの力で、物体を、一定の速さ、秒速0.3メートルで引きます。このときの仕事率は、何ワットでしょう。",
                   [("1 秒間に 0.3 m 動く", "1秒間に、0.3メートル動きます。"), (f"仕事 ＝ 20 × 0.3 ＝ {num(c1['W'])} J（1 秒）", f"1秒間の仕事は、20かける0.3で、{num(c1['W'])}ジュールです。"),
                    (f"仕事率 ＝ {num(c1['W'])} ÷ 1 ＝ {num(d['P'])} W", f"1秒あたりなので、仕事率は、{num(d['P'])}ワットです。", "ok"),
                    ("P ＝ F × v ＝ 20 × 0.3", "まとめると、仕事率は、力かける速さです。", "hint")],
                   f"答え　{num(d['P'])} W", f"答えは、{num(d['P'])}ワットです。", think=(8, "1秒間の仕事を考えましょう。"))
        self.solve("課題20 問4 (2)", "p.147", ["30cm引く場合と、1.5m引く場合で、", "仕事率はどうなるか。"],
                   "2番です。30センチ引く場合と、1.5メートル引く場合で、仕事率は、どうなるでしょう。",
                   [(f"30 cm：W ＝ 20 × 0.3 ＝ {num(c1['W'])} J", f"30センチなら、仕事は{num(c1['W'])}ジュール。"), (f"時間 ＝ {num(c1['t'])} 秒 → {num(c1['P'])} W", f"かかる時間は1秒なので、{num(c1['P'])}ワット。"),
                    ("", "", "clear"),
                    (f"1.5 m：W ＝ 20 × 1.5 ＝ {num(c2['W'])} J", f"1.5メートルなら、仕事は{num(c2['W'])}ジュール。"), (f"時間 ＝ {num(c2['t'])} 秒 → {num(c2['P'])} W", f"時間は5秒なので、やはり{num(c2['P'])}ワットです。", "ok")],
                   "答え　どちらも 6 W（変わらない）", "答えは、どちらも6ワットで、変わりません。", think=(8, "時間も長くなりますね。"))
        self.sync(0.4)


class P3Mist(PhysScene, MistakeMixin):
    def construct(self):
        self.say("第3章の、よくある間違いです。")
        self.sync(0.2)
        self.mistake("間違い① 仕事と仕事率を混同", "100Jの仕事を5秒でした。仕事率は？", ["100 × 5 ＝ 500 W"], ["100 ÷ 5 ＝ 20 W"], ("仕事率 ＝ 仕事 ÷ 時間", ""),
                     "1つ目。100ジュールの仕事を、5秒でしたときの、仕事率です。", "かけ算をして、500ワットとするのは、間違いです。", "仕事率は、仕事わる時間です。100わる5で、20ワットです。")
        self.mistake("間違い② 時間を分のまま計算", "600Jの仕事を2分でした。仕事率は？", ["600 ÷ 2 ＝ 300 W"], ["2分 ＝ 120秒", "600 ÷ 120 ＝ 5 W"], ("時間は秒に直す", ""),
                     "2つ目。600ジュールの仕事を、2分でしたときの、仕事率です。", "2分のまま、600わる2として、300ワットとするのは、間違いです。", "時間は、秒に直します。2分は120秒です。600わる120で、5ワットです。")
        self.mistake("間違い③ 斜面の仕事率が小さい？", "同じ物体を、真上と斜面で持ち上げた。斜面は力が小さいから仕事も小さい？",
                     ["斜面のほうが仕事は小さい"], ["仕事は同じ（仕事の原理）", "仕事率は、かかった時間で決まる"], ("力が小さくても、距離が長い", ""),
                     "3つ目。同じ物体を、真上に持ち上げる場合と、斜面で引き上げる場合です。", "斜面は、力が小さいから、仕事も小さい、とするのは、間違いです。",
                     "距離が長くなるので、仕事は同じです。仕事率は、かかった時間で、決まります。")
        self.next_q()
        title = Title("第3章のまとめ")
        self.play(FadeIn(title), run_time=0.5)
        box = self.rule_box(["① 仕事率 [W] ＝ 仕事 [J] ÷ 時間 [s]", "② 時間は秒、重さは N に直す", "③ 仕事率が大きい ＝ 能率がよい", "④ 仕事率 ＝ 力 × 速さ（一定の速さ）"], color=th.OK)
        box.move_to([0, 0.2, 0])
        self.n("第3章のまとめです。仕事率は、仕事わる時間。時間は秒に、重さはニュートンに直します。仕事率が大きいほど、能率がよく、一定の速さなら、力かける速さでも求められます。",
               FadeIn(box, shift=UP * 0.2), run_time=1.0)
        self.sync(0.8)

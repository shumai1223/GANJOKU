"""第2章 仕事の原理（6〜8/9）斜面：ルール・課題17・練習問題4（p.144, p.146）"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_mech import Incline
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph

LBL = 40          # 図の中のラベル(px)

K = 3.0     # 1 m = 2.4 単位


def slope_fig(L_m, H_m, Wt, F, SC, f0=0.28, origin=(0.5, -2.0), block_label=None, show_F=True, k=K):
    """斜面（長さ L_m, 高さ H_m）と台車。戻り値: (group, f_tracker, parts dict)"""
    base = float(np.sqrt(L_m ** 2 - H_m ** 2))
    inc = Incline(base * k, H_m * k, origin=origin)
    f = ValueTracker(f0)
    blk = inc.block(f0, w=0.8, h=0.5)
    blk.add_updater(lambda m: m.move_to(inc.block_pos(f.get_value(), h=0.5)))
    aw = always_redraw(lambda: force_arrow(inc.block_pos(f.get_value(), h=0.5), DOWN, Wt, SC, th.WEIGHT))
    aw.qa_skip = True
    parts = dict(inc=inc, blk=blk, aw=aw, f=f)
    grp = VGroup(inc, blk, aw)
    if show_F:
        af = always_redraw(lambda: force_arrow(inc.block_pos(f.get_value(), h=0.5) + inc.u * 0.4, inc.u, F, SC, th.FORCE))
        af.qa_skip = True
        parts["af"] = af
        grp.add(af)
    return grp, parts


def force_labels(p, Wt, F, SC, with_F=True):
    """静止した図用の力のラベル（f の初期値の位置）"""
    inc = p["inc"]
    pos = inc.block_pos(p["f"].get_value(), h=0.5)
    wl = T(f"重力 {Wt:g} N", LBL, th.WEIGHT)
    wl.move_to(pos + np.array([0.15 + wl.width / 2, -Wt * SC - 0.3, 0]))
    out = [wl]
    if with_F:
        tip = pos + inc.u * 0.4 + inc.u * F * SC
        fl = T(f"引く力 {F:g} N", LBL, th.FORCE)
        fl.move_to(tip + np.array([-0.1 - fl.width / 2, 0.4, 0]))
        out.append(fl)
    return VGroup(*out)


def slope_labels(inc, L_txt, H_txt):
    mid = inc.A + np.array([inc.base * 0.62, 0.7, 0])
    lab_L = T(L_txt, LBL, th.HINT).move_to(mid)
    lab_H = T(H_txt, LBL, th.HINT).move_to(inc.C + np.array([0.15 + 0.6, -0.45, 0]))
    hline = Line(inc.B + [0.3, 0, 0], inc.C + [0.3, 0, 0], stroke_width=4, color=th.HINT)
    return VGroup(lab_L, lab_H, hline)


class P2Slope(PhysScene):
    def construct(self):
        d = ph.k17_1()["a"]          # F=6, dist=2.0, work=12
        Wt, L, H = 10.0, 2.0, 1.2
        F = float(d["F"])
        SC = 0.15
        title = Title("斜面")
        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=0.5)
        grp, p = slope_fig(L, H, Wt, F, SC, show_F=False)
        labs = slope_labels(p["inc"], f"斜面の長さ {num(L)} m", f"高さ {num(H)} m")
        key = scale_key(SC, ref_N=10).move_to([3.0, -2.35, 0])
        self.track("f", p["f"], "inc")
        self.new_col()
        self.n("つぎは、斜面です。重さ10ニュートンの台車を、高さ1.2メートルまで、持ち上げます。",
               FadeIn(grp), FadeIn(labs), FadeIn(key), run_time=1.2)
        W0 = ph.work(Wt, H)
        self.line(XT(rf"{nu(Wt,'N')} \times {nu(H,'m')} = {nu(W0,'J')}", th.SIZE_BODY), f"まっすぐ持ち上げると、10ニュートンかける1.2メートルで、{num(W0)}ジュールの仕事です。")
        self.line(T("斜面でも仕事は同じ " + f"{num(W0)} J", th.SIZE_BODY, th.HINT), "斜面を使っても、仕事の原理で、仕事は、同じ、12ジュールです。")
        af = p["af"] if "af" in p else always_redraw(lambda: force_arrow(p["inc"].block_pos(p["f"].get_value(), h=0.5) + p["inc"].u * 0.4, p["inc"].u, F, SC, th.FORCE))
        af.qa_skip = True
        self.n("台車を、斜面にそって引き上げる力を、黄色い矢印で表します。",
               FadeIn(af), run_time=0.8)
        self.line(T(f"引く距離 ＝ 斜面の長さ {num(L)} m", th.SIZE_BODY), "このとき、引く距離は、斜面の長さの、2メートルです。")
        self.n("では、斜面にそって、引き上げてみましょう。", p["f"].animate.set_value(0.82), run_time=6.0, rate_func=smooth)
        self.line(XT(rf"{nu(W0,'J')} = F \times {nu(L,'m')}", th.SIZE_BODY), f"手がする仕事も、12ジュールなので、力かける2メートルが、12ジュールになります。")
        self.line(XT(rf"F = {nu(W0,'J')} \div {nu(L,'m')} = {nu(F,'N')}", th.SIZE_BODY, th.OK), f"力は、12わる2で、{num(F)}ニュートンです。矢印も、重力より短くなりました。")
        self.play(FadeOut(VGroup(grp, af, labs, key)), run_time=0.4)
        self.clear_col()
        rule = self.rule_box(["斜面のルール", "力 ＝ 重さ × 高さ ÷ 斜面の長さ", "引く距離 ＝ 斜面の長さ", "斜面がなだらか → 力は小さい"], color=th.HINT)
        rule.move_to([3.1, 0.2, 0])
        self.n("斜面の、ルールです。力は、重さかける、高さわる斜面の長さ。引く距離は、斜面の長さです。なだらかな斜面ほど、力は小さく、距離は長くなります。",
               FadeIn(rule, shift=UP * 0.2), run_time=1.0)
        self.line(T(f"{num(Wt)} × {num(H)} ÷ {num(L)} ＝ {num(F)} N", th.SIZE_BODY, th.OK), f"さっきの例だと、10かける1.2わる2で、{num(F)}ニュートンです。")
        t = ph.b142_tools()
        self.solve("基本演習②(1)①③", "p.142", ["次の道具を使うと、力と距離は何倍か。", "① 動滑車　③ 斜面で力を1/3倍にする"],
                   "確認です。動滑車を使うと、力と距離は、何倍でしょう。また、斜面で、力を3分の1倍にするとき、距離は、何倍でしょう。",
                   [("① 動滑車：力 1/2 倍、距離 2 倍", "動滑車は、力が2分の1倍、距離が2倍です。"), ("③ 力 1/3 倍 → 距離 3 倍", "斜面で、力を3分の1倍にすると、仕事の原理から、距離は3倍です。", "ok")],
                   "答え　① 1/2 倍・2 倍　③ 3 倍", "答えは、1が、2分の1倍と2倍、3が、3倍です。", think=(7, "力が1/n倍なら、距離は n 倍です。"))
        self.sync(0.4)


class P2Q17(PhysScene):
    def construct(self):
        d = ph.k17_1()
        a, r = d["a"], d["ratio30"]
        Wt, L, H = 10.0, 2.0, 1.2
        F = float(a["F"])
        SC = 0.15
        self.say("課題17は、斜面の問題です。")
        self.sync(0.2)
        grp, p = slope_fig(L, H, Wt, F, SC, show_F=False)
        labs = slope_labels(p["inc"], f"斜面の長さ {num(L)} m", f"高さ {num(H)} m")
        key = scale_key(SC, ref_N=10).move_to([3.0, -2.35, 0])
        key.add(force_labels(p, Wt, F, SC, with_F=False))
        self.ask("課題17 問1 (1)", "p.146", ["重さ10Nの台車を、長さ2.0m、", "高さ1.2mの斜面にそって引き上げる。", "斜面にそって引く力は何Nか。"],
                 narr="課題17です。重さ10ニュートンの台車を、長さ2メートル、高さ1.2メートルの斜面にそって、引き上げます。斜面にそって引く力は、何ニュートンでしょう。",
                 fig=VGroup(grp, labs, key), place=False)
        self.think(8, prompt="仕事の原理を使いましょう。")
        self.line(XT(rf"{nu(Wt,'N')} \times {nu(H,'m')} = {nu(a['work'],'J')}", th.SIZE_BODY), f"まっすぐ持ち上げる仕事は、{num(Wt)}かける{num(H)}で、{num(a['work'])}ジュールです。")
        self.line(XT(rf"F \times {nu(L,'m')} = {nu(a['work'],'J')}", th.SIZE_BODY), "斜面でも同じ仕事なので、力かける、2メートルが、12ジュールです。")
        self.line(T(f"F ＝ {num(a['work'])} ÷ {num(L)} ＝ {num(F)} N", th.SIZE_BODY, th.OK), f"力は、12わる2で、{num(F)}ニュートンです。")
        self.ans(f"答え　{num(F)} N", f"答えは、{num(F)}ニュートンです。")
        # (2) 30度の斜面
        s30 = ph.incline_ratios(30)
        tri = Polygon([0, 0, 0], [1.8, 0, 0], [1.8, 1.0, 0], stroke_color=th.TEXT, stroke_width=5, fill_color=th.PANEL, fill_opacity=1)
        tri.move_to([2.6, 0.3, 0])
        # 辺の比 1 : 2 : √3（30°の三角定規）。座標は 底辺=√3 : 高さ=1 : 斜辺=2
        bw, bh = float(np.sqrt(3)) * 1.5, 1.5
        tri = Polygon([0, 0, 0], [bw, 0, 0], [bw, bh, 0], stroke_color=th.TEXT, stroke_width=5, fill_color=th.PANEL, fill_opacity=1).move_to([3.0, 0.5, 0])
        pts = tri.get_vertices()
        ang = Arc(radius=0.55, start_angle=0, angle=np.arctan2(bh, bw), arc_center=pts[0], color=th.HINT, stroke_width=4)
        ang_lab = T("30°", LBL, th.HINT).move_to(pts[0] + [0.9, 0.18, 0])
        l_h = T("1（高さ）", LBL, th.HINT).next_to(tri, RIGHT, buff=0.15)
        l_L = T("2（斜面）", LBL, th.HINT).move_to((pts[0] + pts[2]) / 2 + np.array([-0.55, 0.35, 0]))
        l_B = T("√3（底辺）", LBL, th.MUTED).next_to(tri, DOWN, buff=0.15)
        fig = VGroup(tri, ang, ang_lab, l_h, l_L, l_B)
        self.ask("課題17 問1 (2)", "p.146", ["重さ10Nの台車を、傾き30°の斜面にそって", "引き上げ、20cm持ち上げる。", "斜面にそって引く力は何N、引く距離は何cmか。"],
                 narr="2番です。重さ10ニュートンの台車を、傾き30度の斜面にそって引き上げ、20センチ持ち上げます。斜面にそって引く力は何ニュートン、引く距離は何センチでしょう。",
                 fig=fig, place=False)
        self.think(8, prompt="三角定規の辺の比を思い出しましょう。")
        self.line(T("30° の三角形 ＝ 辺の比 1 : 2 : √3", th.SIZE_BODY), "30度の三角定規は、辺の比が、1対2対ルート3です。")
        self.line(T("高さ 1 : 斜面の長さ 2", th.SIZE_BODY, th.HINT), "高さが1のとき、斜面の長さは、2です。つまり、斜面の長さは、高さの2倍です。")
        self.line(T(f"距離 ＝ 20 × 2 ＝ {num(d['dist2_cm'])} cm", th.SIZE_BODY, th.OK), f"引く距離は、20かける2で、{num(d['dist2_cm'])}センチです。")
        self.line(T(f"力 ＝ 10 × 1/2 ＝ {num(d['F2'])} N", th.SIZE_BODY, th.OK), f"力は、斜面が2倍長いので、2分の1の、10かける2分の1で、{num(d['F2'])}ニュートンです。")
        self.ans(f"答え　{num(d['F2'])} N、{num(d['dist2_cm'])} cm", f"答えは、{num(d['F2'])}ニュートン、{num(d['dist2_cm'])}センチです。")
        # 45度
        bw, bh = 2.0, 2.0
        tri = Polygon([0, 0, 0], [bw, 0, 0], [bw, bh, 0], stroke_color=th.TEXT, stroke_width=5, fill_color=th.PANEL, fill_opacity=1).move_to([3.0, 0.5, 0])
        pts = tri.get_vertices()
        l_h = T("1（高さ）", LBL, th.HINT).next_to(tri, RIGHT, buff=0.15)
        l_L = T("√2（斜面）", LBL, th.HINT).move_to((pts[0] + pts[2]) / 2 + np.array([-0.7, 0.35, 0]))
        l_B = T("1（底辺）", LBL, th.MUTED).next_to(tri, DOWN, buff=0.15)
        ang_lab = T("45°", LBL, th.HINT).move_to(pts[0] + [0.8, 0.2, 0])
        r45 = ph.incline_ratios(45)
        fig = VGroup(tri, l_h, l_L, l_B, ang_lab)
        self.ask("おまけ 45°の斜面", "", ["45°の三角定規の斜面では、", "力と距離はどうなるか。"],
                 narr="もう1つ、45度の三角定規の斜面も、見ておきましょう。辺の比は、1対1対、ルート2です。",
                 fig=fig, place=False)
        self.line(T("45° ＝ 辺の比 1 : 1 : √2", th.SIZE_BODY), "45度では、高さが1のとき、斜面の長さが、ルート2です。")
        self.line(T("力 ＝ 重さ × 1 ÷ √2", th.SIZE_BODY), "力は、重さかける、1わるルート2になります。")
        self.line(T("距離 ＝ 高さ × √2（約 1.4 倍）", th.SIZE_BODY, th.OK), "距離は、高さの、ルート2倍、およそ1.4倍です。")
        self.sync(0.4)


class P2Q4a(PhysScene):
    def construct(self):
        d = ph.r144_4()
        Wt, L, H, F = float(d["Wt"]), float(d["s"]), float(d["h"]), float(d["F"])
        SC = 0.09
        self.say("練習問題4は、斜面を使って物体を引き上げる問題です。")
        self.sync(0.2)
        grp, p = slope_fig(L, H, Wt, F, SC, show_F=False, k=9.0, f0=0.3)
        labs = slope_labels(p["inc"], "60 cm", "30 cm")
        key = scale_key(SC, ref_N=10).move_to([3.0, -2.35, 0])
        self.track("f", p["f"], "inc")
        wl_only = force_labels(p, Wt, F, SC, with_F=False)
        key.add(wl_only)
        self.ask("練習問題4 (1)", "p.144", ["1.6kgの物体を、なめらかな斜面にそって", "60cm引き上げると、30cmの高さに", "なった。物体がされた仕事は何Jか。"],
                 narr="練習問題4です。1.6キログラムの物体を、なめらかな斜面にそって、60センチ引き上げると、30センチの高さになりました。まず、物体がされた仕事は、何ジュールでしょう。",
                 fig=VGroup(grp, labs, key), place=False)
        self.think(8, prompt="重さと、持ち上がった高さです。")
        self.line(T(f"重さ ＝ 10 × {num(d['m'])} ＝ {num(d['Wt'])} N", th.SIZE_BODY), f"重さは、10かける{num(d['m'])}で、{num(d['Wt'])}ニュートンです。")
        self.line(XT(rf"W = {nu(d['Wt'],'N')} \times {nu(d['h'],'m')} = {nu(d['W'],'J')}", th.SIZE_BODY, th.OK), f"仕事は、{num(d['Wt'])}かける、高さの{num(d['h'])}メートルで、{num(d['W'])}ジュールです。")
        self.ans(f"答え　{num(d['W'])} J", f"答えは、{num(d['W'])}ジュールです。")
        # (2)
        af = always_redraw(lambda: force_arrow(p["inc"].block_pos(p["f"].get_value(), h=0.5) + p["inc"].u * 0.4, p["inc"].u, F, SC, th.FORCE))
        af.qa_skip = True
        key.remove(wl_only)
        key.add(force_labels(p, Wt, F, SC, with_F=True))
        self.ask("練習問題4 (2)", "p.144", ["物体を斜面にそって一定の速さで", "引き上げているとき、引く力と", "つり合っている力は何か。"],
                 narr="2番です。物体を、斜面にそって、一定の速さで引き上げているとき、引く力と、つり合っている力は、何でしょう。",
                 fig=VGroup(grp, labs, key, af), place=False)
        self.think(8, prompt="重力を、斜面に沿った向きに分けて考えます。")
        self.line(T("一定の速さ ＝ 力がつり合っている", th.SIZE_BODY), "一定の速さで動くときは、力が、つり合っています。")
        self.line(T("重力のうち、斜面に沿って", th.SIZE_BODY), "物体にはたらく重力のうち、斜面にそって、下向きに引く成分が、引く力と、つり合います。")
        self.line(T("下向きの分力（斜面に沿った重力の分力）", th.SIZE_BODY, th.MUTED), "これを、斜面にそった、重力の分力と、いいます。")
        self.ans("答え　斜面に沿った重力の分力", "答えは、斜面にそった、重力の分力です。")
        # (3)
        self.ask("練習問題4 (3)", "p.144", ["物体を引く力は何Nか。"],
                 narr="3番です。物体を引く力は、何ニュートンでしょう。",
                 fig=VGroup(grp, labs, key, af), place=False)
        self.think(8, prompt="仕事の原理を使いましょう。")
        self.line(XT(rf"{nu(d['W'],'J')} = F \times {nu(d['s'],'m')}", th.SIZE_BODY), f"斜面を使っても、仕事は同じ{num(d['W'])}ジュールです。力かける、引いた距離の、{num(d['s'])}メートルが、{num(d['W'])}ジュールです。")
        self.line(XT(rf"F = {nu(d['W'],'J')} \div {nu(d['s'],'m')} = {nu(d['F'],'N')}", th.SIZE_BODY, th.OK), f"力は、{num(d['W'])}わる{num(d['s'])}で、{num(d['F'])}ニュートンです。")
        self.line(T("検算：16 × 30 ÷ 60 ＝ 8 N", th.SIZE_BODY, th.MUTED), "重さかける、高さわる斜面の長さ、16かける30わる60でも、8ニュートンです。")
        self.ans(f"答え　{num(d['F'])} N", f"答えは、{num(d['F'])}ニュートンです。")
        self.sync(0.4)


class P2Q4b(PhysScene):
    def construct(self):
        d = ph.r144_4()
        self.say("練習問題4の、最後の問題です。")
        self.sync(0.2)
        self.ask("練習問題4 (4)", "p.144", ["別のなめらかな斜面で、ある物体を12Nの", "力で斜面にそって50cm引き上げると、", "高さ25cmになった。", "① 引く力がした仕事は何Jか。", "② 物体の質量は何kgか。"],
                 narr="別のなめらかな斜面で、ある物体を、12ニュートンの力で、斜面にそって50センチ引き上げると、高さは25センチになりました。引く力がした仕事は何ジュール、物体の質量は何キログラムでしょう。")
        self.think(10, prompt="仕事は、どちらの側で数えても同じです。")
        self.line(XT(rf"\textcircled{{1}}\ {nu(12,'N')} \times {nu(0.5,'m')} = {nu(d['X_W'],'J')}", th.SIZE_BODY, th.OK), f"1つ目。仕事は、12かける0.5で、{num(d['X_W'])}ジュールです。")
        self.line(T(f"② {num(d['X_W'])} ＝ 重さ × 0.25", th.SIZE_BODY), f"2つ目。物体がされた仕事も、{num(d['X_W'])}ジュールで、重さかける、高さの0.25メートルです。")
        self.clear_col()
        self.line(T(f"重さ ＝ {num(d['X_W'])} ÷ 0.25 ＝ {num(d['X_wt'])} N", th.SIZE_BODY), f"重さは、{num(d['X_W'])}わる0.25で、{num(d['X_wt'])}ニュートンです。")
        self.line(T(f"質量 ＝ {num(d['X_wt'])} ÷ 10 ＝ {num(d['X_m'])} kg", th.SIZE_BODY, th.OK), f"10で割って、質量は、{num(d['X_m'])}キログラムです。")
        self.ans(f"答え　① {num(d['X_W'])} J　② {num(d['X_m'])} kg", f"答えは、1が{num(d['X_W'])}ジュール、2が{num(d['X_m'])}キログラムです。")
        self.sync(0.4)

"""第2章 仕事の原理（2/9）練習問題2 滑車を使ったときの仕事（p.143）"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_mech import lift_fig
from lib.phys_pulley import Rig, force_arrows
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph

LBL = 40          # 図の中のラベル(px)

SC = 0.03
DRAW = 0.4
STATEMENT = ["図のA〜Cのように、ひもをつけた3kgの", "物体を2mの高さまで一定の速さで持ち", "上げた。滑車とひもの質量や摩擦は考え", "ないものとし、100gの物体にはたらく", "重力の大きさを1Nとする。"]


def two_rigs(d):
    rb = Rig("fixed", origin=(1.8, 3.0), scale=1.0, load_label="3 kg")
    rc = Rig("movable", origin=(5.3, 3.0), scale=1.0, load_label="3 kg")
    lb = T("B", th.SIZE_BODY, th.HINT, weight="BOLD").move_to([1.8, 3.45, 0])
    lc = T("C", th.SIZE_BODY, th.HINT, weight="BOLD").move_to([5.3, 3.45, 0])
    return rb, rc, VGroup(rb.dyn, rb.load, rc.dyn, rc.load, lb, lc)


class P2Q2a(PhysScene):
    def construct(self):
        d = ph.r143_2()
        W = float(d["Wt"])
        self.say("練習問題2は、滑車を使ったときの仕事です。")
        self.sync(0.2)
        fa = lift_fig(W, float(d["h"]), SC)
        fa_lab = T("A（直接持ち上げる）", LBL, th.HINT).next_to(fa, UP, buff=0.2)
        self.ask("練習問題2 (1)", "p.143", STATEMENT[:-1] + ["重力の大きさを1Nとする。", "Aで、人が物体にした仕事は何Jか。"],
                 narr="図のAからCのように、ひもをつけた3キログラムの物体を、2メートルの高さまで、一定の速さで持ち上げます。滑車とひもの質量や摩擦は、考えません。まず、Aで、人が物体にした仕事は、何ジュールでしょう。",
                 fig=VGroup(fa, fa_lab).arrange(DOWN, buff=0.15))
        self.think(7, prompt="力は何ニュートンか、考えてみましょう。")
        self.line(T(f"力 ＝ 重力 ＝ 10 × {num(d['m'])} ＝ {num(W)} N", th.SIZE_BODY), f"一定の速さで持ち上げるので、手の力は重力と同じ、{num(W)}ニュートンです。")
        self.line(XT(rf"W = {nu(W,'N')} \times {nu(d['h'],'m')} = {nu(d['A_work'],'J')}", th.SIZE_BODY, th.OK), f"仕事は、{num(W)}かける{num(d['h'])}で、{num(d['A_work'])}ジュールです。")
        self.ans(f"答え　{num(d['A_work'])} J", f"答えは、{num(d['A_work'])}ジュールです。")
        # (2)
        rb, rc, g = two_rigs(d)
        self.ask("練習問題2 (2)", "p.143", ["B、Cで使われている定滑車は、", "どのような役割をしているか。", "簡単に答えなさい。"],
                 narr="次の問題です。BとCで使われている、天井に固定された定滑車は、どのような役割をしているでしょう。簡単に答えましょう。",
                 fig=g, place=False)
        self.think(6, prompt="定滑車は、何を変えていたでしょうか。")
        self.line(T("力の向きを変える", th.SIZE_BODY, th.OK), "定滑車は、力の向きを変えるはたらきをします。力の大きさは、変えません。")
        self.ans("答え　力の向きを変える", "答えは、力の向きを変える、です。")
        # (3)
        rb, rc, g = two_rigs(d)
        ab = force_arrows(rb, W, float(d["B"]["F"]), SC, labels=False)
        ac = force_arrows(rc, W, float(d["C"]["F"]), SC, labels=False)
        self.ask("練習問題2 (3)", "p.143", ["B、Cで、人が物体を持ち上げるのに", "必要な力はそれぞれ何Nか。"],
                 narr="3番です。BとCで、人が物体を持ち上げるのに必要な力は、それぞれ何ニュートンでしょう。",
                 fig=VGroup(g, *ab[:2], *ac[:2]), place=False)
        self.think(7, prompt="ひもの本数に注目しましょう。")
        self.line(T(f"B：定滑車 → {num(d['B']['F'])} N", th.SIZE_BODY), f"Bは、定滑車だけなので、重力と同じ、{num(d['B']['F'])}ニュートンです。")
        self.line(T(f"C：支えるひも {d['C']['n']} 本", th.SIZE_BODY), f"Cは、動滑車を使っていて、物体を支えるひもが、{d['C']['n']}本です。")
        self.line(T(f"{num(W)} ÷ {d['C']['n']} ＝ {num(d['C']['F'])} N", th.SIZE_BODY, th.OK), f"{num(W)}を{d['C']['n']}で割って、{num(d['C']['F'])}ニュートンです。")
        self.ans(f"答え　B {num(d['B']['F'])} N　C {num(d['C']['F'])} N", f"答えは、Bが{num(d['B']['F'])}ニュートン、Cが{num(d['C']['F'])}ニュートンです。")
        self.sync(0.4)


class P2Q2b(PhysScene):
    def construct(self):
        d = ph.r143_2()
        W = float(d["Wt"])
        # (4) 動かして距離を比べる
        rb, rc, g = two_rigs(d)
        self.track("liftB", rb.s, "inc")
        self.track("liftC", rc.s, "inc")
        self.ask("練習問題2 (4)", "p.143", ["B、Cで、物体を2mの高さまで持ち", "上げるのに、人はひもをそれぞれ", "何m引かなければならないか。"],
                 narr="4番です。BとCで、物体を2メートルの高さまで持ち上げるのに、人は、ひもを、それぞれ何メートル引かなければならないでしょう。",
                 fig=g, place=False)
        self.think(6, prompt="動滑車では、ひもの動きがどうなるでしょう。")
        self.n("物体を2メートル持ち上げてみます。ひもの端の、黄色い点に注目してください。",
               rb.s.animate.set_value(DRAW), rc.s.animate.set_value(DRAW), run_time=5.0, rate_func=smooth)
        self.line(T(f"B：{num(d['B']['dist'])} m（物体と同じ）", th.SIZE_BODY), f"Bは、物体が上がった分と同じ、{num(d['B']['dist'])}メートルです。")
        self.line(T(f"C：{num(d['h'])} × {d['C']['n']} ＝ {num(d['C']['dist'])} m", th.SIZE_BODY, th.OK), f"Cは、支えるひもが{d['C']['n']}本なので、{num(d['h'])}かける{d['C']['n']}で、{num(d['C']['dist'])}メートルです。")
        self.ans(f"答え　B {num(d['B']['dist'])} m　C {num(d['C']['dist'])} m", f"答えは、Bが{num(d['B']['dist'])}メートル、Cが{num(d['C']['dist'])}メートルです。")
        # (5)
        self.ask("練習問題2 (5)", "p.143", ["B、Cで、人がした仕事は", "それぞれ何Jか。"],
                 narr="5番です。BとCで、人がした仕事は、それぞれ何ジュールでしょう。")
        self.think(6, prompt="力かける距離です。")
        self.line(XT(rf"B:\ {nu(d['B']['F'],'N')} \times {nu(d['B']['dist'],'m')} = {nu(d['B_work'],'J')}", th.SIZE_BODY), f"Bは、{num(d['B']['F'])}かける{num(d['B']['dist'])}で、{num(d['B_work'])}ジュールです。")
        self.line(XT(rf"C:\ {nu(d['C']['F'],'N')} \times {nu(d['C']['dist'],'m')} = {nu(d['C_work'],'J')}", th.SIZE_BODY), f"Cは、{num(d['C']['F'])}かける{num(d['C']['dist'])}で、{num(d['C_work'])}ジュールです。")
        self.line(T(f"Aの {num(d['A_work'])} J と同じ！", th.SIZE_BODY, th.HINT), "どれも、直接持ち上げたときの、60ジュールと同じですね。")
        self.ans(f"答え　B {num(d['B_work'])} J　C {num(d['C_work'])} J", f"答えは、Bが{num(d['B_work'])}ジュール、Cも{num(d['C_work'])}ジュールです。")
        # (6)
        self.ask("練習問題2 (6)", "p.143", ["仕事の原理について述べた次の文の", "①②にあてはまることばは何か。", "道具の質量や（①）を考えなければ、", "道具を使って仕事をしても、手で直接", "する場合と仕事の大きさは（②）。"],
                 narr="6番です。仕事の原理について述べた、次の文の、1と2にあてはまることばを答えましょう。道具の質量や、1を考えなければ、道具を使って仕事をしても、手で直接する場合と、仕事の大きさは、2。")
        self.think(6, prompt="さっきの結果を思い出しましょう。")
        self.line(T("① 摩擦　　② 変わらない", th.SIZE_BODY, th.OK), "道具の質量や摩擦を考えなければ、道具を使っても、仕事の大きさは、変わりません。")
        self.ans("答え　① 摩擦　② 変わらない", "答えは、1が摩擦、2が、変わらない、です。")
        # (7)
        h7 = ph.r143_2_heavy_pulley()
        rc = Rig("movable", origin=(3.4, 3.0), scale=1.25, load_label="3 kg")
        self.ask("練習問題2 (7)", "p.143", ["Cで、動滑車の質量が無視できない", "場合、物体を2mの高さまで持ち上げ", "るのに人がする仕事は、(5)のときと", "比べてどうなるか。"],
                 narr="最後の問題です。Cで、動滑車の質量が無視できない場合、物体を2メートルの高さまで持ち上げるのに、人がする仕事は、5番のときと比べて、どうなるでしょう。",
                 fig=VGroup(rc.dyn, rc.load), place=False)
        self.think(7, prompt="動滑車も持ち上げることになりますね。")
        self.line(T("動滑車ごと持ち上げる", th.SIZE_BODY), "動滑車の重さがあると、物体と、動滑車の両方を、持ち上げることになります。")
        self.line(T("必要な力が大きくなる", th.SIZE_BODY), "必要な力が大きくなるので、同じ4メートル引くと、仕事も大きくなります。")
        self.ans("答え　大きくなる", "答えは、大きくなる、です。")
        self.line(T(f"例：動滑車 {num(h7['pulley'])}N → ({num(d['Wt'])}+{num(h7['pulley'])})÷2×{num(h7['dist'])} ＝ {num(h7['W'])} J", th.SIZE_BODY, th.MUTED), f"たとえば、動滑車の重さが{num(h7['pulley'])}ニュートンなら、手の力は{num(h7['F'])}ニュートン。仕事は{num(h7['W'])}ジュールで、{num(h7['W0'])}ジュールより大きくなります。")
        self.sync(0.4)

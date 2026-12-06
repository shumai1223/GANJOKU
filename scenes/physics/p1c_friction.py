"""第1章 仕事（3/4）練習1 摩擦力にさからってする仕事（p.143）"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_mech import friction_fig
from lib import theme as th
from lib.text import T, M, Tex
import model.physics as ph

LBL = 40          # 図の中のラベル(px)

SC = 0.4
INTRO = "水平な床の上に置いた500gの木片を、ばねばかりで水平に引いた。"


class P1Friction1(PhysScene):
    def construct(self):
        d = ph.r143_1()
        self.say("練習問題1は、摩擦力にさからってする仕事です。")
        self.sync(0.2)
        # (1)
        f = friction_fig(float(d["F1"]), float(d["F1"]), SC, fric_label="摩擦力")
        self.ask("練習問題1 (1)", "p.143",
                 [INTRO[:15], INTRO[15:], f"ばねばかりが{num(d['F1'])}Nを示すように", "して引いているとき、木片は動かな", "かった。木片がされた仕事は何Jか。"],
                 narr=f"{INTRO}ばねばかりが{num(d['F1'])}ニュートンを示すようにして引いているとき、木片は動きませんでした。このとき、木片がされた仕事は何ジュールでしょう。",
                 fig=f)
        self.think(6, prompt="動いたかどうかに注目して、考えてみましょう。")
        self.line(T("木片は動かなかった ＝ 動いた距離 0 m", th.SIZE_BODY + 6), "木片は動かなかったので、動いた距離は、0メートルです。")
        self.line(XT(rf"W = {nu(d['F1'],'N')} \times 0\,\mathrm{{m}} = {nu(d['W1'],'J')}", th.SIZE_BODY, th.OK), "仕事は、1かける0で、0ジュールです。")
        self.ans(f"答え　{num(d['W1'])} J", "答えは、0ジュールです。力を加えていても、動かなければ、仕事は0なんですね。")
        # (2)①
        f2 = friction_fig(float(d["F2"]), float(d["friction"]), SC)
        self.ask("練習問題1 (2)①", "p.143",
                 ["木片が一定の速さで動いているとき、", f"ばねばかりは常に{num(d['F2'])}Nを示していた。", "木片と床の間にはたらいている", "摩擦力の大きさは何Nか。"],
                 narr=f"次は、木片が一定の速さで動いているときです。ばねばかりは、常に{num(d['F2'])}ニュートンを示していました。木片と床の間にはたらいている摩擦力の大きさは、何ニュートンでしょう。",
                 fig=f2)
        self.think(7, prompt="一定の速さで動くとき、力はどうなっているでしょう。")
        self.line(T("一定の速さ ＝ 力がつり合っている", th.SIZE_BODY), "一定の速さで動いているとき、物体にはたらく力は、つり合っています。")
        self.line(T("摩擦力 ＝ 引く力", th.SIZE_BODY), "つまり、引く力と、床からの摩擦力は、同じ大きさで、向きが逆です。")
        self.line(T(f"摩擦力 ＝ {num(d['friction'])} N", th.SIZE_BODY, th.OK), f"ばねばかりが{num(d['F2'])}ニュートンなので、摩擦力も{num(d['friction'])}ニュートンです。")
        self.ans(f"答え　{num(d['friction'])} N", f"答えは、{num(d['friction'])}ニュートンです。矢印の長さが同じなのも、確かめてくださいね。")
        self.sync(0.5)


class P1Friction2(PhysScene):
    def construct(self):
        d = ph.r143_1()
        w = ph.r143_1_wheel_example()
        # (2)②
        f2 = friction_fig(float(d["F2"]), float(d["friction"]), SC, moved_m=float(d["s2"]), m_per=1.4)
        self.ask("練習問題1 (2)②", "p.143", ["木片が80cm動いたとき、木片が", "された仕事は何Jか。"],
                 narr="続けて、2番の2つ目です。木片が、80センチメートル動いたとき、木片がされた仕事は何ジュールでしょう。", fig=f2)
        self.think(7, prompt="単位に気をつけて、考えてみましょう。")
        self.line(T(f"{num(d['s2_cm'])} cm ＝ {num(d['s2'])} m", th.SIZE_BODY, th.WARN), "仕事の距離は、メートルで計算します。80センチメートルは、0.8メートルです。")
        self.line(XT(r"W = F \times s", th.SIZE_BODY), "仕事は、力かける距離です。")
        self.line(XT(rf"= {nu(d['F2'],'N')} \times {nu(d['s2'],'m')}", th.SIZE_BODY), f"物体を動かしている力は、引く力の{num(d['F2'])}ニュートンです。{num(d['F2'])}かける{num(d['s2'])}ですね。")
        self.line(XT(rf"= {nu(d['W2'],'J')}", th.SIZE_BODY, th.OK), f"{num(d['W2'])}ジュールです。")
        self.ans(f"答え　{num(d['W2'])} J", f"答えは、{num(d['W2'])}ジュールです。")
        # (3)
        fa = friction_fig(float(d["F2"]), float(d["friction"]), 0.28, label_box="車輪なし", spring_label=False)
        fb = friction_fig(float(w["F"]), float(w["F"]), 0.28, label_box="車輪あり", spring_label=False,
                          fric_label="摩擦力(例)", pull_label="引く力(例)")
        ta = T("車輪なし", LBL, th.MUTED)
        figs = VGroup(fa, fb).arrange(DOWN, buff=0.9)
        figs.scale(4.1 / figs.height)
        self.ask("練習問題1 (3)", "p.143",
                 ["木片に質量の無視できる車輪をつけ、", "同じ床の上で同様に引いた。同じ距離を", "引いたとき、車輪をつけた木片がされた", "仕事は、つける前と比べてどうか。"],
                 narr="最後の問題です。木片に、質量の無視できる車輪をつけて、同じ床の上に置き、同じように引きました。同じ距離を引いたとき、車輪をつけた木片がされた仕事は、つける前と比べて、どうなっているでしょう。",
                 fig=figs)
        self.think(7, prompt="車輪をつけると、何が変わるでしょう。")
        self.line(T("車輪をつける → 摩擦力が小さくなる", th.SIZE_BODY), "車輪をつけると、床との摩擦力が、小さくなります。")
        self.line(T("引く力も小さくなる（つり合い）", th.SIZE_BODY), "一定の速さで引くとき、引く力は摩擦力と同じです。だから、引く力も小さくなります。")
        self.line(T("距離は同じ → 力×距離 は小さい", th.SIZE_BODY), "距離は同じなので、力かける距離の、仕事も小さくなります。")
        self.ans("答え　小さくなる", "答えは、小さくなる、です。")
        ex = T(f"例：{num(w['F'])}N × {num(d['s2'])}m ＝ {num(w['W'])} J ＜ {num(d['W2'])} J", LBL, th.MUTED).move_to([3.1, -2.28, 0])
        self.misc.add(ex)
        self.n(f"たとえば、摩擦力が{num(w['F'])}ニュートンになったなら、仕事は{num(w['W'])}ジュールで、{num(d['W2'])}ジュールより小さくなります。", FadeIn(ex))
        self.sync(0.5)

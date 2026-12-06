"""第1章 仕事（2/4）基本演習①(1)〜(5)（p.142）"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_mech import push_fig, lift_fig
from lib import theme as th
from lib.text import T, M, Tex
import model.physics as ph

LBL = 40          # 図の中のラベル(px)


class P1BasicQ1(PhysScene):
    def construct(self):
        self.say("基本演習の、仕事の問題を、1問ずつ解いていきましょう。")
        self.sync(0.2)
        # ---------------- (1)
        f1 = push_fig(2, 0.5, dist_m=2, m_per=1.0)
        self.ask("基本演習 ①(1)", "p.142", "物体に力を加えて、その力の向きに物体を動かしたとき、力は物体に何をしたというか。",
                 narr="仕事の1番です。物体に力を加えて、その力の向きに物体を動かしたとき、力は物体に何をした、というでしょう。",
                 fig=f1)
        self.think(5, prompt="考えてみましょう。")
        self.line(T("力は物体に　仕事　をした", th.SIZE_BODY), "力の向きに物体が動いたので、力は物体に、仕事をしたといいます。")
        self.ans("答え　仕事", "答えは、仕事です。")
        # ---------------- (2)
        self.ask("基本演習 ①(2)", "p.142",
                 ["次の公式の〔ア〕と（イ）（ウ）に", "あてはまる単位とことばは何か。", "仕事〔ア〕＝（イ）の大きさ〔N〕", "　×力の向きに動かした（ウ）〔m〕"],
                 narr="2番です。次の公式の、アと、イ、ウにあてはまる、単位とことばを答えましょう。")
        self.think(6, prompt="仕事の公式を思い出してみましょう。")
        self.line(T("仕事〔 J 〕＝（ 力 ）の大きさ〔N〕", th.SIZE_BODY, th.OK), "仕事の単位は、ジュールで、Jです。")
        self.line(T("　×力の向きに動かした（ 距離 ）〔m〕", th.SIZE_BODY, th.OK), "かけるのは、力と、力の向きに動かした、距離です。")
        self.ans("答え　ア J　イ 力　ウ 距離", "答えは、アがJ、イが力、ウが距離です。")
        # ---------------- (3)
        d = ph.b142_work3()
        f3 = push_fig(float(d["F"]), 1.0, dist_m=float(d["s"]), m_per=1.2, box_w=1.0, box_h=0.9)
        self.ask("基本演習 ①(3)", "p.142", f"物体に{num(d['F'])}Nの力を加え、力の向きに{num(d['s'])}m動かしたとき、仕事は何Jか。",
                 narr=f"3番です。物体に{num(d['F'])}ニュートンの力を加え、力の向きに{num(d['s'])}メートル動かしたとき、仕事は何ジュールでしょう。", fig=f3)
        self.think(6, prompt="式を立てて、計算してみましょう。")
        self.line(XT(r"W = F \times s", th.SIZE_BODY), "仕事は、力かける距離です。")
        self.line(XT(rf"= {nu(d['F'],'N')} \times {nu(d['s'],'m')}", th.SIZE_BODY), f"{num(d['F'])}かける{num(d['s'])}ですね。")
        self.line(XT(rf"= {nu(d['W'],'J')}", th.SIZE_BODY, th.OK), f"{num(d['W'])}ジュールです。")
        self.ans(f"答え　{num(d['W'])} J", f"答えは、{num(d['W'])}ジュールです。")
        self.sync(0.5)


class P1BasicQ2(PhysScene):
    def construct(self):
        # ---------------- (4)
        f4 = push_fig(5, 0.5, dist_m=None, labelF="力", box_w=1.2, box_h=1.0)
        wall_note = T("動かない（動いた距離 0 m）", LBL, th.HINT)
        wall_note.next_to(f4, DOWN, buff=0.4)
        self.ask("基本演習 ①(4)", "p.142", "図のように、力を加えても物体が動かないとき、仕事をしたことになるか、ならないか。",
                 narr="4番です。図のように、力を加えても物体が動かないとき、仕事をしたことになるでしょうか、ならないでしょうか。",
                 fig=VGroup(f4, wall_note).arrange(DOWN, buff=0.4))
        self.think(5, prompt="考えてみましょう。")
        self.line(XT(r"W = F \times 0\,\mathrm{m} = 0\,\mathrm{J}", th.SIZE_BODY, th.OK), "動かなければ、動いた距離は0です。力かける0で、仕事は0ジュールです。")
        self.ans("答え　仕事をしたことにならない", "答えは、ならない、です。力を加えても、動かなければ、仕事は0です。")
        # ---------------- (5)①
        a = ph.b142_work5a()
        f5 = lift_fig(float(a["F"]), float(a["s"]), 0.16)
        self.ask("基本演習 ①(5)①", "p.142", [f"重さ{num(a['F'])}Nの物体を、床から{num(a['s'])}mの", "高さに持ち上げた。力[N]、距離[m]、", "仕事[J]はいくらか。"],
                 narr=f"5番の1つ目です。重さ{num(a['F'])}ニュートンの物体を、床から{num(a['s'])}メートルの高さに持ち上げました。物体に加えた力、動かした距離、仕事を求めましょう。",
                 fig=f5)
        self.think(7, prompt="持ち上げる力は、何ニュートンでしょう。")
        self.line(T(f"力 ＝ 重さ ＝ {num(a['F'])} N", th.SIZE_BODY), f"ゆっくり持ち上げるとき、持ち上げる力は重さとつり合います。だから、力は重さと同じ{num(a['F'])}ニュートンです。")
        self.line(T(f"距離 ＝ {num(a['s'])} m", th.SIZE_BODY), f"力の向きは上向きで、上に動いた距離が{num(a['s'])}メートルです。")
        self.line(XT(rf"W = {nu(a['F'],'N')} \times {nu(a['s'],'m')} = {nu(a['W'],'J')}", th.SIZE_BODY, th.OK), f"仕事は、{num(a['F'])}かける{num(a['s'])}で、{num(a['W'])}ジュールです。")
        self.ans(f"力 {num(a['F'])}N　距離 {num(a['s'])}m　仕事 {num(a['W'])}J", f"答えは、力が{num(a['F'])}ニュートン、距離が{num(a['s'])}メートル、仕事が{num(a['W'])}ジュールです。")
        # ---------------- (5)②
        b = ph.b142_work5b()
        f6 = push_fig(float(b["F"]), 0.045, dist_m=float(b["s"]), m_per=1.0, labelF="力")
        self.ask("基本演習 ①(5)②", "p.142", [f"摩擦のある水平面上で、物体に水平に", f"{num(b['F'])}Nの力を加えて、力の向きに{num(b['s'])}m", "すべらせた。力・距離・仕事は。"],
                 narr=f"次は、摩擦のある水平面です。物体に水平に{num(b['F'])}ニュートンの力を加えて、力の向きに{num(b['s'])}メートルすべらせました。力、距離、仕事を求めましょう。",
                 fig=f6)
        self.think(6, prompt="考えてみましょう。")
        self.line(T(f"力 ＝ 加えた力 ＝ {num(b['F'])} N", th.SIZE_BODY), f"仕事を考える力は、物体に加えた力の、{num(b['F'])}ニュートンです。摩擦力ではありませんよ。")
        self.line(T(f"距離 ＝ {num(b['s'])} m", th.SIZE_BODY), f"力の向きに動いた距離は、{num(b['s'])}メートルです。")
        self.line(XT(rf"W = {nu(b['F'],'N')} \times {nu(b['s'],'m')} = {nu(b['W'],'J')}", th.SIZE_BODY, th.OK), f"仕事は、{num(b['F'])}かける{num(b['s'])}で、{num(b['W'])}ジュールです。")
        self.ans(f"力 {num(b['F'])}N　距離 {num(b['s'])}m　仕事 {num(b['W'])}J", f"答えは、力が{num(b['F'])}ニュートン、距離が{num(b['s'])}メートル、仕事が{num(b['W'])}ジュールです。")
        self.sync(0.5)

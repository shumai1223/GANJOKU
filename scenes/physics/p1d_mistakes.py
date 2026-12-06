"""第1章 仕事（4/4）よくある間違い・まとめ"""
from manim import *
from lib.phys_common import *
from lib.phys_fig import *
from lib.phys_mech import lift_fig
from lib import theme as th
from lib.text import T, M, Tex, Title
import model.physics as ph


class P1Mistakes(PhysScene, MistakeMixin):
    def construct(self):
        self.say("ここで、よくある間違いを、確認しておきましょう。")
        self.sync(0.2)
        # 1 kg を N に直さない（練習6と同じタイプ）
        m = 40
        Wt = ph.weight(m)
        h = 9
        self.mistake("間違い① kg のまま計算", f"体重{m}kgの人が、{h}m の階段をのぼった。仕事は？",
                     [f"{m} × {h} ＝ {num(ph.work(m, h))} J"], [f"{m}kg ＝ {num(Wt)}N", f"{num(Wt)} × {h} ＝ {num(ph.work(Wt, h))} J"],
                     ("100 g が 1 N。kg は 10 倍して N", ""),
                     f"1つ目。体重{m}キログラムの人が、{h}メートルの階段をのぼったときの、仕事を考えます。",
                     f"キログラムのまま、{m}かける{h}と計算してしまうのは、間違いです。",
                     f"力はニュートンで表します。{m}キログラムは、{num(Wt)}ニュートンです。{num(Wt)}かける{h}で、{num(ph.work(Wt, h))}ジュールになります。",)
        # 2 水平に運んだ距離をかける
        c = ph.lift_with_carry()
        fig = lift_fig(float(c["F"]), float(c["h"]), 0.16)
        self.mistake("間違い② 運んだ距離をかける", [f"重さ{num(c['F'])}Nの物体を、{num(c['h'])}m持ち上げ、", f"さらに水平に{num(c['carry'])}m運んだ。", "持ち上げる力がした仕事は？"],
                     [f"{num(c['F'])} × ({num(c['h'])}＋{num(c['carry'])}) ＝ {num(c['wrong'])} J"], [f"{num(c['F'])} × {num(c['h'])} ＝ {num(c['W'])} J"],
                     ("横に運ぶ距離は、上向きの力の向きではない", ""),
                     f"2つ目。重さ{num(c['F'])}ニュートンの物体を、{num(c['h'])}メートル持ち上げて、さらに水平に{num(c['carry'])}メートル運びました。",
                     "水平に運んだ距離も足してしまうのは、間違いです。",
                     f"持ち上げる力は上向きです。上向きに動いた距離は{num(c['h'])}メートルだけなので、仕事は{num(c['W'])}ジュールです。", fig=fig)
        # 3 cm のまま
        d = ph.r143_1()
        self.mistake("間違い③ cm のまま計算", f"{num(d['F2'])}N の力で {num(d['s2_cm'])}cm 動かした。仕事は？",
                     [f"{num(d['F2'])} × {num(d['s2_cm'])} ＝ {num(ph.work(d['F2'], d['s2_cm']))} J"], [f"{num(d['s2_cm'])}cm ＝ {num(d['s2'])}m", f"{num(d['F2'])} × {num(d['s2'])} ＝ {num(d['W2'])} J"],
                     ("距離は m に直してから", ""),
                     f"3つ目。{num(d['F2'])}ニュートンの力で、{num(d['s2_cm'])}センチメートル動かしたときの仕事です。",
                     f"センチメートルのまま、{num(d['F2'])}かける{num(d['s2_cm'])}としてはいけません。",
                     f"{num(d['s2_cm'])}センチメートルは{num(d['s2'])}メートルです。{num(d['F2'])}かける{num(d['s2'])}で、{num(d['W2'])}ジュールです。")
        # 4 動かない
        self.mistake("間違い④ 力を加えたから仕事", "壁を、50N の力で 1 分間おした。壁は動かない。",
                     ["仕事 ＝ 50 × 60 ＝ 3000 J"], ["動いた距離 0 m ＝ 仕事 0 J"], ("力があっても、動かなければ仕事は 0", ""),
                     "4つ目。壁を50ニュートンの力で、1分間押し続けました。壁は動きません。",
                     "力を加えたから、仕事をした、と考えるのは間違いです。",
                     "壁は動いていないので、動いた距離は0です。だから仕事は、0ジュールです。")
        # まとめ
        self.next_q()
        title = Title("第1章のまとめ")
        self.play(FadeIn(title), run_time=0.5)
        box = self.rule_box(["① 仕事 [J] ＝ 力 [N]", "　　× 力の向きに動いた距離 [m]", "② 動かなければ 仕事は 0 J",
                             "③ kg は 10 倍して N に", "　　cm は m に直す"], color=th.OK)
        box.move_to([0, 0.2, 0])
        self.n("第1章のまとめです。仕事は、力かける、力の向きに動かした距離です。動かなければ、仕事は0です。キログラムはニュートンに、センチメートルはメートルに直してから、計算しましょう。",
               FadeIn(box, shift=UP * 0.2), run_time=1.0)
        self.sync(0.8)

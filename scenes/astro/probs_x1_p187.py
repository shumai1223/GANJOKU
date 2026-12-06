"""章2(4/4)：練習問題6 地球の公転による太陽と星座の動き（p.187）。(1)〜(6)＋章のまとめ。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

E = P.EARTH_187          # P=240, Q=0
A7 = P.ARR_187
ANS = P.p187_6()


class ProbsX1P187(AstroScene):
    def construct(self):
        ring = zodiac_ring(A7, E, sun_label=False, orbit_arrow=True, arrow_theta=100.0)
        xy = VGroup(Arrow(pt(3.55, 1.95), pt(2.85, 1.95), buff=0, color=th.WARN, stroke_width=4, max_tip_length_to_length_ratio=0.35),
                    Arrow(pt(3.55, 1.95), pt(4.25, 1.95), buff=0, color=th.WARN, stroke_width=4, max_tip_length_to_length_ratio=0.35),
                    T("X", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(2.85, 1.65)), T("Y", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(4.25, 1.65)))
        fig = VGroup(ring.group, xy)
        K, pg = "練習問題6", "p.187"
        self.ask(K, pg, ["Kさん（地球）が円周上を移動して、", "太陽と星座の見かけの動きを調べる。", "図1の P点・Q点。向きは X、Y。", "(1) Kさんの円周上の運動は、", "　実際の地球の運動では何か。"],
                 fig=fig, narr=["練習問題6。太陽を中心にした、地球と星座の位置関係を、実習で確かめます。",
                                "1。実習1で、観察者Kさんの円周上の運動は、実際の地球の運動では、何というでしょうか。"], think=4)
        self.push(T("Kさん ＝ 地球、ボール ＝ 太陽", th.SIZE_BODY, th.TEXT), "Kさんは地球、ボールは太陽にあたります。")
        self.push(T("太陽のまわりを回る ＝ 公転", th.SIZE_BODY, th.OK), "太陽のまわりを回る運動は、公転です。")
        self.finish("答え  公転", "答えは、公転です。")
        # (2)
        self.sub(["(2) ① 天球上の太陽の通り道を", "　　何というか。", "② 太陽が星座の間を動いて見える", "　向きは？ ア Xで東→西 イ Xで西→東", "　　ウ Yで東→西 エ Yで西→東"], narr="2。天球上の太陽の通り道を、何というでしょうか。また、太陽が星座の間を動いて見える向きは、アからエのどれでしょうか。",
                 think=6, prompt="考えてみましょう。", recap=["(2) ① 太陽の通り道は？", "　② 星座の間を動く向きは？", "　ア Xで東→西 イ Xで西→東", "　ウ Yで東→西 エ Yで西→東"])
        self.push(T("① 太陽の通り道 ＝ 黄道", th.SIZE_BODY, th.SUN, weight="BOLD"), "一つ目は、太陽の通り道ですから、黄道です。")
        tr, objs = self.sweep(ring, E["P"], 90.0, run_time=3.0, label=False, wedge=False, sun_ray=True, say="地球が公転すると、太陽の向きは、星座の間を、反時計回りに進みます。")
        self.freeze(objs)
        self.push(T("公転の向き ＝ 反時計回り ＝ X", th.SIZE_BODY, th.TEXT), "公転の向きは、反時計回り。図のXの向きです。")
        self.push(T("② Xの向きで 西から東 → イ", th.SIZE_BODY, th.OK, weight="BOLD"), "反時計回りは、西から東の向きです。二つ目は、イです。")
        self.finish(f"答え  ① 黄道  ② {ANS['2_2']}", f"答えは、1が黄道、2が{ANS['2_2']}です。")
        # (3)
        self.drop(*objs)
        self.sub(["(3) KさんがQ点にきたとき、", "太陽の方向にある星座は？"], narr="3。KさんがQ点にきたとき、太陽の方向にある星座は、どれでしょうか。", think=4, prompt="考えてみましょう。")
        q = DashedLine(ring.at(E["Q"]), ring.at(E["Q"] + 180.0, "star"), color=th.SUN, stroke_width=5)
        self.add_q(q)
        self.push(T("Q から 太陽を通った先", th.SIZE_BODY, th.TEXT), None)
        self.say("Q点から、太陽を通って、延長線の先は、うお座です。")
        self.play(Create(q), ring.hl(ANS["3"], th.SUN), run_time=1.6)
        self.sync(0.2)
        self.finish(f"答え  {ANS['3']}", f"答えは、{ANS['3']}です。")
        # (4)
        self.drop(q)
        self.play(ring.hl(ANS["3"], th.MUTED), run_time=0.3)
        self.sub(["(4) おひつじ座の方向に太陽が", "ある日、真夜中に南中する", "星座は？"], narr="4。おひつじ座の方向に太陽がある日に、真夜中に南中する星座は、どれでしょうか。", think=5, prompt="考えてみましょう。")
        self.push(T("真夜中の南中 ＝ 太陽の反対側", th.SIZE_BODY, th.OK), "真夜中に南中するのは、太陽の反対側の星座です。")
        r4 = DashedLine(ring.at(A7["おひつじ座"], "star"), ring.at(A7["おひつじ座"] + 180.0, "star"), color=th.SUN, stroke_width=5)
        self.add_q(r4)
        self.say("おひつじ座から、太陽を通って、反対側は、てんびん座です。")
        self.play(Create(r4), ring.hl("おひつじ座", th.SUN), ring.hl(ANS["4"], th.OK), run_time=1.6)
        self.sync(0.2)
        self.finish(f"答え  {ANS['4']}", f"答えは、{ANS['4']}です。")
        # (5)
        self.drop(r4)
        self.play(ring.hl("おひつじ座", th.MUTED), ring.hl(ANS["4"], th.MUTED), run_time=0.3)
        self.sub(["(5) さそり座の方向に太陽がきた", "ときから、かに座の方向に", "太陽がくるまで、約何か月か。"], narr="5。さそり座の方向に太陽がきたときから、かに座の方向に太陽がくるまで、約何か月でしょうか。", think=6, prompt="考えてみましょう。")
        self.push(T("太陽は 1か月で 30° 進む", th.SIZE_BODY, th.TEXT), "太陽の向きも、地球と同じで、1か月で30°進みます。")
        self.push(T("さそり座 → かに座 ＝ 240°", th.SIZE_BODY, th.TEXT), None)
        tr, objs = self.sweep(ring, E["P"], 240.0, run_time=5.0, sun_ray=True, say="さそり座から、反時計回りに、かに座まで、240°です。")
        self.freeze(objs)
        self.push(T("240° ÷ 30°/月 ＝ 8 か月", th.SIZE_BODY, th.OK, weight="BOLD"), "240°を、1か月30°でわって、8か月です。")
        self.finish(f"答え  約{ANS['5']}か月", f"答えは、約{ANS['5']}か月です。")
        # (6)
        self.drop(*objs)
        self.sub(["(6) うお座の方向に太陽がある日の", "午後6時、真南にくる星座は？"], narr="6。うお座の方向に太陽がある日の、午後6時に、真南にくる星座は、どれでしょうか。", think=6, prompt="考えてみましょう。")
        self.push(T("夕方の南中 ＝ 真夜中の「西」", th.SIZE_BODY, th.WARN), "午後6時に真南の星座は、真夜中には、西に見える星座です。")
        self.push(T("太陽 うお座 → 真夜中の南 うお座の反対", th.SIZE_NOTE, th.TEXT), "太陽がうお座なら、真夜中の南は、反対側のおとめ座です。")
        s6 = dir_arrow(ring, E["Q"], E["Q"], th.OK, "南", side=-1)
        w6 = dir_arrow(ring, E["Q"], E["Q"] - 90.0, th.WARN, "西")
        self.add_q(s6, w6)
        self.say("そこから時計回りに90°の、西が、ふたご座です。")
        self.play(Create(s6), Create(w6), ring.hl("おとめ座", th.OK), ring.hl(ANS["6"], th.WARN), run_time=1.6)
        self.sync(0.2)
        self.finish(f"答え  {ANS['6']}", f"答えは、{ANS['6']}です。")
        self.clear_q()
        self.close_chapter(
            [("太陽の向きは 地球と同じ側", "太陽の向きは 地球から見て 反対側の延長"),
             ("夕方の南中は 真夜中の東", "夕方の南中は 真夜中の西（明け方が東）")],
            ["太陽は黄道を 1か月で 30°、西から東へ", "太陽の向き ＝ 地球と太陽を結ぶ線の先", "真夜中の南 ＝ 太陽の反対側", "夕方の南中 ＝ 真夜中の西"],
            narr_x="よくある間違いです。太陽の向きは、地球から太陽を通った、延長線の先です。夕方の南中は、真夜中の西、明け方が東です。",
            narr_m="まとめです。太陽は、黄道を、1か月に30°、西から東へ進みます。太陽の向きは、地球と太陽を結ぶ線の先。真夜中の南は、太陽の反対側。夕方の南中は、真夜中の西です。")

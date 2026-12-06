"""章6「透明半球と昼の長さ」(1/6)：章の扉 ＋ 練習問題1 太陽の1日の動きと季節 (1)〜(3)（p.193）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "練習問題1", "p.193"
LAT = A.LAT_JAPAN


class ProbsX1P193A(AstroScene):
    def construct(self):
        self.open_chapter("天体　問題解説 6", "透明半球と昼の長さ", "ゴール：太陽の道すじを透明半球に描いて読む",
                          "頂点の高さ ＝ 南中高度，道すじの長さ ＝ 昼の長さ",
                          narration="最後の章は、透明半球に描いた、太陽の道すじと、昼の長さの問題です。",
                          narr_rule="ルールはこの一行です。道すじの、いちばん高い点が南中高度、道すじの長さが、昼の長さです。")
        q = P.p193_1()
        hv = HemiView(center=(3.9, -0.3), R=2.5, el=22.0)
        base = hv.base()
        letters = VGroup(T("A", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(hv.p(0, -1, 0) + pt(-0.4, 0.0)),
                         T("B", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(hv.p(1, 0, 0) + pt(0.0, -0.36)),
                         T("C", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(hv.p(0, 1, 0) + pt(0.4, 0.0)),
                         T("D", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(hv.p(-1, 0, 0) + pt(0.0, 0.34)),
                         T("O", th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(hv.p(0, 0, 0) + pt(0.3, -0.25)))
        path1 = hv.path(0.0, th.SUN, 5)
        dots1 = hv.hour_dots(0.0, [8, 9, 10, 11, 12, 13, 14, 15, 16], th.TEXT, r=0.06)
        dec2 = q["dec2"]
        P_pt = hv.point(dec2, 0.0)
        Pdot = Dot(P_pt, radius=0.12, color=th.OK)
        Plab = T("P", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(P_pt + pt(0.05, 0.62))
        fig = VGroup(base, letters, path1, dots1, Pdot, Plab)
        self.ask(K, PG, ["観測1：透明半球に1時間おきに", "太陽の位置の印をつけ、結んで", "円のふちまで延ばした。", "観測2：約1か月後の12時の", "太陽の位置がP。A〜Dは方位。"], fig=fig,
                 narr=["練習問題1。日本のある場所で、透明半球を使って、太陽の動きを観測しました。",
                       "観測1では、1時間おきに、太陽の位置に印をつけ、なめらかな線で結んで、円のふちまで延ばしました。AからDは、東西南北のいずれかです。",
                       "観測2では、観測1の約1か月後に、同じ場所で、12時の太陽の位置を記録しました。それが、Pです。"], think=0)
        self.sub(["(1) 観測1を行った日は、春分・", "　夏至・秋分・冬至のいつか。", "　そう考えた理由も答える。"],
                 narr="1。観測1を行った日は、春分、夏至、秋分、冬至の日のうち、いつでしょうか。また、そのように考えた理由を、簡単に答えましょう。", think=7)
        self.say("まず、観測1の線を見ます。線は、BとDを通っています。BとDは、東と西です。")
        self.play(Indicate(path1, color=th.SUN, scale_factor=1.03), run_time=1.5)
        self.sync(0.2)
        self.push(T("道すじが 真東 → 真西 を通る", th.SIZE_NOTE, th.SUN, weight="BOLD"), "太陽が、真東から出て、真西に沈むのは、昼と夜の長さが等しい、春分か秋分の日です。")
        # 1か月後：高くなる(春分) と 低くなる(秋分) の比較
        alt0 = A.culmination_altitude(LAT, 0.0)
        Pup = P_pt
        Pdn = hv.point(-dec2, 0.0)
        ddn = Dot(Pdn, radius=0.1, color=th.HINT)
        tdn = T("秋分なら低く", th.SIZE_NOTE, th.HINT).move_to(Pdn + pt(-0.9, -0.1))
        self.add_q(ddn, tdn)
        self.say("1か月後のPは、観測1の線より、高い位置にあります。春分なら、1か月後に、太陽は高くなります。秋分なら、反対に、低くなります。")
        self.play(FadeIn(ddn), FadeIn(tdn), Indicate(Pdot, color=th.OK, scale_factor=2.0), run_time=2.0)
        self.sync(0.2)
        self.push(T("1か月後の P が高い → 春分", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.drop(ddn, tdn)
        self.finish(f"答え  (1) {q['season']}", "答えは、春分です。理由は、道すじが真東から真西を通り、1か月後に南中高度が高くなっているからです。")
        # ---- (2)
        path2 = hv.path(dec2, th.OK, 6)
        tpath2 = T("1か月後", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(pt(1.4, 2.55))
        lead2 = Line(tpath2.get_right() + pt(0.1, 0), P_pt + pt(-0.12, 0.0), color=th.OK, stroke_width=2.5)
        rise1 = hv.point(0.0, -A.hour_angle_rise(LAT, 0.0))
        rise2 = hv.point(dec2, -A.hour_angle_rise(LAT, dec2))
        self.add_q(path2, tpath2, lead2)
        self.sub(["(2) 観測2で、日の出から", "　日の入りまでの太陽の動きを", "　透明半球に記録すると、", "　どのようになるか。図にかく。"],
                 narr="2。観測2で、日の出から日の入りまでの、太陽の動きを、透明半球に記録すると、どのようになるでしょうか。図にかきましょう。", think=7)
        self.push(T("P を通り 観測1の線と平行な曲線", th.SIZE_NOTE, th.TEXT), "1日の道すじは、観測1の線と、ほぼ平行で、Pを通る曲線になります。")
        self.say("そして、日の出と日の入りの位置は、真東と真西より、少し、北にずれます。")
        self.play(Create(path2), FadeIn(tpath2), FadeIn(lead2), run_time=2.5)
        self.sync(0.2)
        self.push(T("日の出・日の入りは 北寄り", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.finish("答え  (2) Pを通る平行な曲線", "答えは、Pを通る、観測1より高く、日の出と日の入りが北寄りの曲線です。")
        # ---- (3)
        self.drop(tpath2, lead2)
        extra = VGroup()
        cols = [th.WARN, th.VENUS]
        for m, c_ in ((2, th.WARN), (3, th.VENUS)):
            extra.add(hv.path(P.dec_at_month_offset(m), c_, 5))
        rises = VGroup(*[Dot(hv.point(P.dec_at_month_offset(m), -A.hour_angle_rise(LAT, P.dec_at_month_offset(m))), radius=0.1, color=c_)
                         for m, c_ in ((0, th.SUN), (1, th.OK), (2, th.WARN), (3, th.VENUS))])
        self.add_q(extra, rises)
        self.sub(["(3) 日の出の位置がもっとも", "　C寄りになるのは、観測1を", "　行った日から約何か月後か。"],
                 narr="3。日の出の位置が、もっとも、C寄りになるのは、観測1を行った日から、約何か月後と考えられるでしょうか。", think=6)
        self.say("Cは、方位でいうと、北です。日の出の位置が、もっとも北寄りになるのは、夏至の日です。")
        self.sync(0.2)
        self.push(T("C ＝ 北　日の出が最も北 ＝ 夏至", th.SIZE_NOTE, th.WARN, weight="BOLD"), None)
        self.say("春分から、1か月ごとに、日の出の位置は北へ動き、3か月後の夏至で、いちばん北になります。")
        self.play(Create(extra), FadeIn(rises), run_time=3.0)
        self.sync(0.2)
        self.push(T("春分 → 夏至：90° ÷ 30° ＝ 3か月", th.SIZE_NOTE, th.TEXT), "春分から夏至までは、公転で90度ぶん、1か月が30度なので、3か月です。")
        self.finish(f"答え  (3) 約{q['most_north_after_months']}か月後", "答えは、約3か月後です。")
        self.clear_q()

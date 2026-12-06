"""章4(6/6)：練習問題3 地球の公転と季節の変化 (1)〜(4)（p.194）＋ 章4のまとめ。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "練習問題3", "p.194"
TAGS = {"B": "A", "A": "B", "D": "C", "C": "D"}      # 位置キー(上=B,左=A,下=D,右=C) → 図の文字(上A・左B・下C・右D)
POS_OF = {"A": "B", "B": "A", "C": "D", "D": "C"}    # 図の文字 → SeasonOrbit の位置キー
SCOL = {"夏至": th.SUN, "冬至": th.HINT, "春分": th.OK, "秋分": th.WARN}


def choice_fig(q):
    """(3) a〜i：地平線(南←西→北)と、日の入りの位置・太陽の動く向き。a,b,c=南寄り d,e,f=真西 g,h,i=北寄り。
    各グループ内: 1つめ=北へ動く(右下へ) 2つめ=まっすぐ下 3つめ=南へ動く(左下へ)。"""
    g = VGroup()
    y0 = -1.1
    g.add(Line(pt(0.5, y0), pt(6.7, y0), color=th.LINE, stroke_width=5))
    g.add(T("南", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(0.55, y0 - 0.4)), T("西", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(3.6, y0 - 0.4)),
          T("北", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(6.65, y0 - 0.4)))
    arrows = {}
    for gi, xc in enumerate((1.6, 3.6, 5.6)):
        for j, dx in enumerate((+0.75, 0.0, -0.75)):          # 右下 / 真下 / 左下 へ（3本が地平線上の同じ点に集まる）
            L = "abcdefghi"[gi * 3 + j]
            a = Arrow(pt(xc - dx, y0 + 2.5), pt(xc, y0 + 0.02), buff=0, color=th.SUN, stroke_width=6, max_tip_length_to_length_ratio=0.15)
            t = T(L, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(pt(xc - dx, y0 + 2.9))
            g.add(a, t)
            arrows[L] = (a, t)
    return g, arrows


class ProbsX1P194A(AstroScene):
    def construct(self):
        E = P.EARTH_194_3                                      # 季節→図の文字
        q = P.p194_3()
        so = SeasonOrbit(center=(3.6, 0.3), rx=2.3, ry=1.5, r_earth=0.42, arrow=True, tags=TAGS)
        ring = lambda s_: Circle(radius=0.52, stroke_color=SCOL[s_], stroke_width=5).move_to(so.pos(POS_OF[E[s_]]))
        self.ask(K, PG, ["図は、春分・夏至・秋分・", "冬至の地球の位置。", "(1) 地球がAの位置にある", "　ときは、春分・夏至・秋分・", "　冬至のいつか。"], fig=so.group,
                 narr=["練習問題3。図は、春分、夏至、秋分、冬至の、地球の位置を表したものです。", "1。地球がAの位置にあるときは、春分、夏至、秋分、冬至の、いつでしょうか。"],
                 think=6, recap=["(1) 地球がAのとき、", "　春分・夏至・秋分・冬至の", "　いつか。"])
        rB, rD = ring("夏至"), ring("冬至")
        self.add_q(rB, rD)
        self.say("左のBは、北半球が太陽の方向に傾いているので、夏至です。")
        self.play(Create(rB), run_time=1.0)
        self.sync(0.2)
        self.push(T("B：北半球が太陽側に傾く → 夏至", th.SIZE_NOTE, th.SUN, weight="BOLD"), None)
        self.say("右のDは、太陽と反対に傾いているので、冬至です。")
        self.play(Create(rD), run_time=1.0)
        self.sync(0.2)
        self.push(T("D：太陽と反対に傾く → 冬至", th.SIZE_NOTE, th.HINT, weight="BOLD"), None)
        self.say("地球は、矢印の向き、反時計回りに、AからB、C、Dの順に公転します。冬至のDの次が、Aです。")
        self.play(Indicate(so.group[-1], color=th.EARTH, scale_factor=1.4), run_time=1.4)
        self.sync(0.2)
        self.push(T("公転の順 A → B → C → D → A", th.SIZE_NOTE, th.TEXT), None)
        self.push(T("冬至(D)の次 ＝ 春分(A)", th.SIZE_NOTE, th.OK, weight="BOLD"), "冬至の次は、春分です。")
        self.finish(f"答え  (1) {q['1']}", f"答えは、春分です。")
        # ---- (2)
        self.sub(["(2) 北半球で、昼の長さが", "　もっとも短いのは、地球が", "　図のA〜Dのどこにあるとき。"],
                 narr="2。北半球で、昼の長さが、もっとも短いのは、地球が、図のAからDの、どこにあるときでしょうか。", think=4)
        self.say("昼の長さが、もっとも短いのは、冬至です。冬至は、Dの位置です。")
        self.play(Indicate(so.earth[POS_OF["D"]], color=th.HINT, scale_factor=1.25), run_time=1.2)
        self.sync(0.2)
        self.finish(f"答え  (2) {q['2']}（冬至）", "答えは、D、冬至の位置です。")
        # ---- (3)
        self.drop(rB, rD)
        fig3, arr = choice_fig(q)
        self.add_q(fig3)
        self.play(FadeOut(so.group), FadeIn(fig3), run_time=0.8)
        self._q_objs = [o for o in self._q_objs if o is not so.group]
        self.sub(["(3) 地球がBの位置にあるとき、", "　日本では日の入りは", "　どのように見えるか。", "　a〜iから選ぶ。"],
                 narr=["3。地球が、Bの位置にあるとき、日本では、日の入りは、どのように見えるでしょうか。", "太陽の沈む位置と、その向きを、正しく表したものを、aからiから選びましょう。"],
                 think=6, recap=["(3) Bのとき、日の入りの", "　位置と向きを表す図は", "　a〜iのどれか。"])
        self.push(T("Bは夏至（太陽側に傾く）", th.SIZE_NOTE, th.SUN), "Bは、夏至の位置です。")
        self.say("夏至の日の入りは、真西より、北寄りです。北寄りの、右のグループ、gとhとiです。")
        self.play(*[Indicate(arr[L][0], color=th.SUN, scale_factor=1.1) for L in "ghi"], run_time=1.6)
        self.sync(0.2)
        self.push(T("夏至の日の入り：真西より北寄り", th.SIZE_NOTE, th.SUN, weight="BOLD"), None)
        self.say("次に、向きです。沈んだ太陽は、夏は北のほうへ動いて、地平線の下へ入ります。右下へ向かう矢印の、gです。")
        self.play(Indicate(arr["g"][0], color=th.OK, scale_factor=1.25), run_time=1.6)
        self.sync(0.2)
        self.push(T("北寄りへ沈む向き（右下）→ g", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.finish(f"答え  (3) {q['3']}", f"答えは、gです。")
        # ---- (4)
        self.clear_q()
        hv = HemiView(center=(3.9, -0.3), R=2.5, el=22.0)
        d_eq, d_wi = 0.0, -A.EPS
        pe, pw = hv.path(d_eq, th.OK, 5), hv.path(d_wi, th.HINT, 5)
        re_ = hv.point(d_eq, -A.hour_angle_rise(A.LAT_JAPAN, d_eq))
        rw_ = hv.point(d_wi, -A.hour_angle_rise(A.LAT_JAPAN, d_wi))
        de, dw = Dot(re_, radius=0.11, color=th.OK), Dot(rw_, radius=0.11, color=th.HINT)
        te = T("秋分", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(re_ + pt(0.65, -0.12))
        tw = T("冬至", th.SIZE_NOTE, th.HINT, weight="BOLD").move_to(rw_ + pt(-0.45, -0.3))
        fig4 = VGroup(hv.base(), hv.dir_labels(), pe, pw, de, dw, te, tw)
        self.ask(K, PG, ["(4) 地球がCからDまで", "　移動する間、日本の", "　日の出の位置は（①）寄り", "　へと移動し、日の出の", "　時刻はしだいに（②）なる。"], fig=fig4,
                 narr=["4。地球が、CからDまで移動する間、日本における、日の出の位置は、何寄りへと移動し、日の出の時刻は、しだいにどうなるでしょうか。"],
                 think=6, recap=["(4) C→Dの間に、", "　日の出の位置は（①）寄り、", "　日の出の時刻は（②）なる。"])
        self.push(T("C → D ＝ 秋分 → 冬至", th.SIZE_NOTE, th.TEXT), "CからDは、秋分から冬至へ、向かう間です。")
        self.say("秋分は、真東から昇ります。冬至は、真東より、南寄りから昇ります。日の出の位置は、南へ移ります。")
        self.play(Indicate(VGroup(de, te), color=th.OK, scale_factor=1.2), Indicate(VGroup(dw, tw), color=th.HINT, scale_factor=1.2), run_time=1.8)
        self.sync(0.2)
        self.push(T("① 南寄りへ移る", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        g, ch, rc, sc, marks = rise_set_chart(x0=0.9, y0=-1.6, w=5.5, h=3.9, show_period=False)
        d0, d1 = doy_x(ch, P.EQ_DAY["秋分"]), doy_x(ch, P.EQ_DAY["冬至"])
        band = Rectangle(width=d1 - d0, height=3.9, stroke_width=0, fill_color=th.HINT, fill_opacity=0.18).move_to(pt((d0 + d1) / 2, 0.35))
        tg = VGroup(g, band, T("秋分", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(pt(d0 - 0.45, -1.3)), T("冬至", th.SIZE_NOTE, th.HINT, weight="BOLD").move_to(pt(d1 - 0.1, -1.3)),
                    T("日の出", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(ch.p(150, A.sunrise_time(A.LAT_JAPAN, 0.0) - 2.4) + pt(0, 0)))
        self.add_q(tg)
        self.say("図2の日の出の時刻を見ると、秋分から冬至にかけて、グラフは上がります。つまり、時刻は、しだいに遅くなります。")
        self.play(FadeOut(fig4), FadeIn(tg), run_time=1.0)
        self._q_objs = [o for o in self._q_objs if o is not fig4]
        self.sync(0.2)
        self.push(T("② 遅くなる（グラフが上がる）", th.SIZE_NOTE, th.WARN, weight="BOLD"), None)
        self.finish(f"答え  ① {q['4'][0]}  ② {q['4'][1]}", f"答えは、1が南、2が遅く、です。")
        self.clear_q()
        # ---- 章のまとめ
        self.close_chapter(
            [("夏は地球が太陽に近いから暑い", "地軸が傾き、南中高度が高く昼が長いから"),
             ("冬至は日の出・日の入りが北寄り", "冬至は南寄り（夏至が北寄り）"),
             ("南中高度 ＝ 90° − 緯度 − 赤緯", "90° − 緯度 ＋ 赤緯（夏至は＋23.4°）")],
            ["地軸の傾き 約23.4° は、いつも同じ向き", "公転の順（北から見て反時計回り）", "夏至：南中高度が高い・昼が長い・北寄り", "冬至：南中高度が低い・昼が短い・南寄り"],
            narr_x="よくある間違いです。夏が暑いのは、地球が太陽に近いからではありません。地軸が傾き、南中高度が高く、昼が長いからです。冬至の日の出は、南寄りです。南中高度は、90度ひく緯度、たす赤緯です。",
            narr_m="まとめです。地軸は、いつも同じ向きに、約23.4度傾いています。夏至は、南中高度が高く、昼が長く、日の出と日の入りが北寄りです。冬至は、その反対です。")

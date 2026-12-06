"""章4(5/6)：練習問題2 太陽の動きと季節の変化 (1)〜(4)（p.193）。公転図1と日の出・日の入りのグラフ図2。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "練習問題2", "p.193"
TAGS = {"A": "A", "B": "D", "C": "C", "D": "B"}      # SeasonOrbit の位置(左=A, 上=B, 右=C, 下=D) に、図1の文字(左A・下B・右C・上D)を貼る


def arc_arrow(center, r, a0, a1, color, width=5):
    arc = Arc(radius=r, start_angle=math.radians(a0), angle=math.radians(a1 - a0), stroke_color=color, stroke_width=width)
    arc.shift(center - arc.get_arc_center())
    arc.add_tip(tip_length=0.2)
    return arc


class ProbsX1P193B(AstroScene):
    def construct(self):
        E = P.EARTH_193_2                                     # 季節→文字
        so = SeasonOrbit(center=(3.6, 0.3), rx=2.3, ry=1.5, r_earth=0.42, arrow=False, tags=TAGS)
        pA = so.pos("A")
        # 図1：a,b=自転の向き（北極側から見て 反時計/時計）, c,d=公転の向き
        ia = arc_arrow(pA, 0.66, 10, 100, th.TEXT)             # a：反時計回り
        ib = arc_arrow(pA, 0.92, 100, 10, th.TEXT)             # b：時計回り
        ta = T("a", th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(pA + pt(-0.12, 1.2))
        tb = T("b", th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(pA + pt(1.25, 0.2))

        def orb_pt(t, k=1.0, off=0.38):
            a = math.radians(t)
            return pt(so.cx + (so.rx + off) * math.cos(a), so.cy + (so.ry + off) * math.sin(a))
        ic = Arrow(orb_pt(300, off=-0.55), orb_pt(335, off=-0.55), buff=0, color=th.TEXT, stroke_width=5, max_tip_length_to_length_ratio=0.35)
        id_ = Arrow(orb_pt(240, off=-0.55), orb_pt(205, off=-0.55), buff=0, color=th.TEXT, stroke_width=5, max_tip_length_to_length_ratio=0.35)
        tc = T("c", th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(orb_pt(337, off=-0.2) + pt(0.28, 0.0))
        td = T("d", th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(orb_pt(203, off=-0.2) + pt(-0.28, 0.0))
        fig1 = VGroup(so.group, ia, ib, ta, tb, ic, id_, tc, td)
        self.ask(K, PG, ["図1は日本の春分・夏至・", "秋分・冬至の地球と太陽、", "図2は日の出と日の入りの", "時刻の1年の変化。", "(1) 地球の自転と公転の", "　向きを、a〜dから選ぶ。"], fig=fig1,
                 narr=["練習問題2。図1は、日本における、春分、夏至、秋分、冬至の、地球と太陽の位置関係です。図2は、日の出と日の入りの時刻の、1年の変化です。",
                       "1。地球の自転と公転の向きを、図1のaからdから、それぞれ選びましょう。"],
                 think=6, recap=["(1) 自転の向きは a か b、", "　公転の向きは c か d。"])
        self.push(T("北極側から見て、どちらも反時計回り", th.SIZE_NOTE, th.OK, weight="BOLD"), "地球は、北極側から見て、自転も公転も、反時計回りです。")
        self.say("反時計回りの矢印は、自転がa、公転がcです。")
        self.play(Indicate(VGroup(ia, ta), color=th.OK, scale_factor=1.15), Indicate(VGroup(ic, tc), color=th.OK, scale_factor=1.15), run_time=1.6)
        self.sync(0.2)
        self.finish("答え  自転 a　公転 c", "答えは、自転がa、公転がcです。")
        # ---- (2)
        self.sub(["(2) 日本で、太陽の南中高度が", "　もっとも低くなるときの", "　地球の位置は、A〜Dのどれか。"],
                 narr="2。日本において、太陽の南中高度が、もっとも低くなるときの、地球の位置は、AからDのどれでしょうか。", think=5)
        ringA = Circle(radius=0.52, stroke_color=th.SUN, stroke_width=5).move_to(so.pos("A"))
        ringC = Circle(radius=0.52, stroke_color=th.HINT, stroke_width=5).move_to(so.pos("C"))
        self.add_q(ringA, ringC)
        self.say("南中高度がもっとも低いのは、冬至です。冬至は、北半球が太陽と反対に傾く位置です。")
        self.play(Create(ringC), run_time=1.0)
        self.sync(0.2)
        self.push(T("冬至：北半球が太陽と反対に傾く", th.SIZE_NOTE, th.HINT, weight="BOLD"), None)
        self.say("図で、地軸の北側が、太陽から遠ざかっているのは、右のCです。")
        self.play(Indicate(so.earth["C"], color=th.HINT, scale_factor=1.2), run_time=1.2)
        self.sync(0.2)
        self.finish(f"答え  (2) {E['冬至']}（冬至）", f"答えは、{E['冬至']}、冬至の位置です。")
        # ---- (3)
        self.drop(ringC)
        self.sub(["(3) 地球が図1のBの位置に", "　あるときの、日の出と日の入り", "　の時刻は、図2のp〜sの", "　どの期間にあるか。"],
                 narr="3。地球が、図1のBの位置にあるときの、日の出と日の入りの時刻は、図2のpからsの、どの期間にあるでしょうか。", think=5)
        ringB = Circle(radius=0.52, stroke_color=th.WARN, stroke_width=5).move_to(so.pos("D"))
        self.add_q(ringB)
        self.say("夏至のAから、反時計回りに進むと、次のBは、秋分の位置です。")
        self.play(Create(ringB), run_time=1.0)
        self.sync(0.2)
        self.push(T("A 夏至 → B 秋分（9月23日ごろ）", th.SIZE_NOTE, th.WARN, weight="BOLD"), None)
        g, ch, rc, sc, marks = rise_set_chart(x0=0.9, y0=-1.6, w=5.5, h=3.9, show_period=True)
        self.add_q(g)
        self.say("図2のグラフで、9月23日ごろは、どの期間でしょうか。")
        self.play(FadeOut(so.group), FadeOut(VGroup(ia, ib, ta, tb, ic, id_, tc, td)), FadeOut(VGroup(ringA, ringB)), FadeIn(g), run_time=1.0)
        self.remove(fig1)
        self._q_objs = [o for o in self._q_objs if o not in (fig1, ringA, ringB)]
        self.sync(0.2)
        x = doy_x(ch, P.EQ_DAY["秋分"])
        mk = Line(pt(x, -1.6), pt(x, 2.3), color=th.WARN, stroke_width=4)
        mt = T("秋分", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(x - 0.4, -1.3))
        self.add_q(mk, mt)
        self.say("図2は2月から始まっています。秋分は、8月から10月の、期間rの中にあります。")
        self.play(Create(mk), FadeIn(mt), run_time=1.2)
        self.sync(0.2)
        self.push(T("2〜4月 p　5〜7月 q　8〜10月 r　11〜1月 s", th.SIZE_NOTE, th.TEXT), None)
        self.finish(f"答え  (3) {P.p193_2()['3']}", f"答えは、{P.p193_2()['3']}です。")
        # ---- (4)
        self.sub(["(4) 真東より北寄りの地平線", "　から太陽が昇る日しか", "　含まれていないのは、", "　図2のp〜sのどの期間か。"],
                 narr="4。日本において、真東よりも北寄りの地平線から、太陽が昇る日しか、ふくまれていないのは、図2のpからsの、どの期間でしょうか。", think=5)
        d0, d1 = doy_x(ch, P.EQ_DAY["春分"]), doy_x(ch, P.EQ_DAY["秋分"])
        band = Rectangle(width=d1 - d0, height=3.9, stroke_width=0, fill_color=th.OK, fill_opacity=0.18).move_to(pt((d0 + d1) / 2, 0.35))
        e1 = Line(pt(d0, -1.6), pt(d0, 2.3), color=th.OK, stroke_width=3)
        t1 = T("春分", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(pt(d0 + 0.4, -1.3))
        self.add_q(band, e1, t1)
        self.drop(mk, mt)
        self.say("真東より北寄りから昇るのは、太陽が真東より北に出る、春分から秋分までの間です。")
        self.play(FadeIn(band), Create(e1), FadeIn(t1), run_time=1.5)
        self.sync(0.2)
        self.push(T("北寄りから昇る＝春分〜秋分（3/21〜9/23）", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.say("この帯に、まるごと入っている期間は、5月から7月の、qだけです。pとrは、帯からはみ出します。")
        self.wait(1.0)
        self.sync(0.2)
        self.finish(f"答え  (4) {P.p193_2()['4']}", f"答えは、{P.p193_2()['4']}です。")
        self.clear_q()

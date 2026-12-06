"""章1「公転と星座の問題」(1/4)：今日のゴール・ルール・基本演習① 地球の公転と星の1年の動き (1)〜(8)（p.184）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P


def bd_figure(center=(3.55, 0.35), r=2.15):
    """北斗七星の記録の図（北極星が中心。A, X(4月), B, C）。角度は数学の向き(反時計回りが正)"""
    cx, cy = center
    g = VGroup(Circle(radius=r + 0.15, stroke_color=th.LINE, stroke_width=2.5, stroke_opacity=0.5).move_to(pt(cx, cy)))
    pos = {"A": 90.0, "X": 60.0, "B": 150.0, "C": -30.0}
    dots = {}
    for k, a in pos.items():
        p = pt(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
        g.add(DashedLine(pt(cx, cy), p, color=th.MUTED, stroke_width=2))
        d = Dot(p, radius=0.11, color=th.SUN if k == "X" else th.TEXT)
        lab = T("X（4月）" if k == "X" else k, th.SIZE_NOTE, th.SUN if k == "X" else th.TEXT, weight="BOLD")
        q = pt(cx + (r + 0.62) * math.cos(math.radians(a)), cy + (r + 0.42) * math.sin(math.radians(a)))
        if k == "X":
            q = q + pt(0.45, -0.1)
        lab.move_to(q)
        g.add(d, lab)
        dots[k] = d
    g.add(Dot(pt(cx, cy), radius=0.07, color=th.SUN), T("北極星", th.SIZE_NOTE, th.SUN).move_to(pt(cx + 0.0, cy - 0.5)))
    arc = Arc(radius=1.0, start_angle=math.radians(60), angle=math.radians(30), stroke_color=th.HINT, stroke_width=4).shift(pt(cx, cy))
    g.add(arc, T("30°", th.SIZE_NOTE, th.HINT).move_to(pt(cx + 0.55, cy + 1.62)))
    return g, dots, pos


def mk_ring():
    r = zodiac_ring(P.ARR_186, {"今": 150.0}, orbit_arrow=False, sun_label=False)
    r.earth["今"].tag.set_opacity(0)
    return r


def ring_spin():
    """公転と自転の向き（どちらも反時計回り）を示す図"""
    r = zodiac_ring(P.ARR_186, {"今": 150.0}, orbit_arrow=True, arrow_theta=180.0, sun_label=False)
    r.earth["今"].tag.set_opacity(0)
    ep = r.at(150.0)
    spin = Arc(radius=0.38, start_angle=math.radians(20), angle=math.radians(300), stroke_color=th.OK, stroke_width=5).shift(ep - pt(0, 0))
    spin.add_tip(tip_length=0.18)
    r.group.add(spin)
    r.group.add(T("自転", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(ep + pt(0.0, 0.72)),
                T("公転", th.SIZE_NOTE, th.EARTH, weight="BOLD").move_to(r.at(195.0) * 1.0 + pt(-0.65, -0.1)))
    return r.group


class ProbsX1P184A(AstroScene):
    def construct(self):
        self.open_chapter("天体　問題解説 1", "公転と星座の問題", "ゴール：星座の動きを「角度」で読む",
                          "星は 1か月で30°、1時間で15°、東から西へ動く",
                          narration="ここからは、問題集の問題を一問ずつ解いていきます。まず、公転と星座の問題です。",
                          narr_rule="ルールはこの一行です。星は、一か月で三十度、一時間で十五度、東から西へ動きます。")
        K, pg = "基本演習①", "p.184"
        # (1)
        self.ask(K + "(1)", pg, ["(1) 地球を北極側から見ると、", "公転の向きは自転の向きと", "同じか、逆か。"], fig=ring_spin().group if False else ring_spin(),
                 narr="一問目。地球を北極側から見ると、公転の向きは自転の向きと、同じですか、逆ですか。", think=4)
        self.push(T("公転 ＝ 反時計回り", th.SIZE_BODY, th.EARTH), "図で見ましょう。地球の公転は、反時計回りです。")
        self.push(T("自転 ＝ 反時計回り", th.SIZE_BODY, th.EARTH), "地球の自転も、北極側から見ると、反時計回りです。")
        self.finish("答え  同じ", "答えは、同じです。どちらも、反時計回りです。")
        # (2)
        r2 = mk_ring()
        self.ask(K + "(2)", pg, ["(2) 地球は1年で（ ）°", "公転する。1日に約（ ）°、", "1か月に約（ ）°公転する。"], fig=r2.group,
                 narr="二問目。地球は一年で何度公転して、一日と一か月では、約何度公転するでしょうか。", think=5)
        self.push(T("1年で 1周 ＝ 360°", th.SIZE_BODY, th.TEXT), None)
        tr, objs = self.sweep(r2, 150.0, 360.0, run_time=4.0, say="一年で一周しますから、三百六十度です。")
        self.freeze(objs)
        self.drop(*objs)
        self.push(T("1日  360° ÷ 365 日 ≒ 1°", th.SIZE_BODY, th.TEXT), "一日は、三百六十度わる三百六十五日で、約一度です。")
        self.push(T("1か月  360° ÷ 12 ＝ 30°", th.SIZE_BODY, th.TEXT), None)
        tr, objs = self.sweep(r2, 150.0, 30.0, run_time=2.5, say="一か月は、三百六十度わる十二か月で、三十度です。")
        self.finish("答え  360 ／ 約1 ／ 約30", "答えは、三百六十、約一、約三十です。")
        self.freeze(objs)
        # (3)
        r3 = mk_ring()
        self.ask(K + "(3)", pg, ["(3) 地球が太陽のまわりを", "（ ）しているため、同じ時刻に", "見える星座の星は少しずつ", "（ ）から（ ）へ移動する。"], fig=r3.group,
                 narr="三問目。同じ時刻に見える星座の星は、少しずつ、どの向きへ移動するでしょうか。", think=5, recap=["(3) 星は少しずつ", "　（ ）から（ ）へ移動する。"])
        self.push(T("地球が公転 → 南の向きがずれる", th.SIZE_BODY, th.TEXT), None)
        tr, objs = self.sweep(r3, 150.0, 30.0, run_time=3.0, arrow_t=21, star_dir=105.0, say="地球が公転すると、同じ時刻に南を向く向きが、少しずつずれていきます。")
        self.freeze(objs)
        self.push(T("星は 東 → 西 へずれて見える", th.SIZE_BODY, th.OK), "そのため、星は東から西へ、ずれて見えます。")
        self.finish("答え  公転 ／ 東 ／ 西", "答えは、公転、東、西です。")
        # (4)
        r4 = mk_ring()
        self.ask(K + "(4)", pg, ["(4) 1年間で天球上を1周", "するように見える星の動きを", "何というか。"], fig=r4.group,
                 narr="四問目。一年間で天球上を一周するように見える、星の動きを、何というでしょうか。", think=3.5)
        tr, objs = self.sweep(r4, 150.0, 360.0, run_time=5.0, arrow_t=21, star_dir=105.0, say="地球が一年で一周すると、星は、一年かけて一周して見えます。")
        self.freeze(objs)
        self.finish("答え  年周運動", "答えは、年周運動です。ちなみに、一日で一周して見える動きは、日周運動です。")
        # (5)
        r5 = mk_ring()
        self.ask(K + "(5)", pg, ["(5) 星は1年で1周（360°）。", "同じ時刻に見える位置は、", "1か月で約（ ）°、1日で約（ ）°、", "東から西へ移動する。"], fig=r5.group,
                 narr="五問目。星の同じ時刻の位置は、一か月で約何度、一日で約何度、動くでしょうか。", think=5, recap=["(5) 1か月で約（ ）°", "　1日で約（ ）°動く。"])
        self.push(T("(2)と同じ：360° ÷ 12 ＝ 30°", th.SIZE_BODY, th.TEXT), None)
        tr, objs = self.sweep(r5, 150.0, 30.0, run_time=2.5, say="二問目と同じ計算です。一か月で三十度。")
        self.freeze(objs)
        self.push(T("1日  360° ÷ 365 ≒ 1°", th.SIZE_BODY, th.TEXT), "一日では、約一度です。")
        self.finish("答え  30 ／ 1", "答えは、三十と、一です。")
        # (6) 北斗七星
        fig, dots, pos = bd_figure()
        self.ask(K + "(6)", pg, ["(6) 毎月10日の同じ時刻に", "北斗七星の位置を記録した。", "図のXは4月の記録。", "① Aは、Xの1か月前か後か。", "② B、Cは何月の記録か。"],
                 fig=fig, narr=["六問目。毎月十日の同じ時刻に、北斗七星の位置を記録しました。", "図のXは四月です。Aは一か月前ですか、後ですか。Bと、Cは、何月でしょうか。"], think=6,
                 recap=["① Aは Xの1か月前か後か", "② B、Cは何月か"])
        # 北極星のまわりを反時計回りに 30°/月
        self.push(T("北の空の星は 1か月で", th.SIZE_BODY, th.TEXT), "北の空の星は、北極星を中心に、反時計回りに回ります。")
        self.push(T("反時計回りに 30° 進む", th.SIZE_BODY, th.OK), "同じ時刻なら、一か月で三十度、反時計回りです。")
        a_ccw = ValueTracker(0.0)
        self.track("bd_angle", a_ccw, "inc")
        marker = always_redraw(lambda: Dot(pt(3.55, 0.35) + 2.15 * np.array([math.cos(math.radians(60 + a_ccw.get_value())), math.sin(math.radians(60 + a_ccw.get_value())), 0]),
                                           radius=0.17, color=th.OK, stroke_width=0, fill_opacity=0.9))
        mon = always_redraw(lambda: T(f"{int(round(4 + a_ccw.get_value() / 30.0))}月", th.SIZE_BODY, th.OK, weight="BOLD").move_to(pt(1.5, -2.0)))
        self.add(marker, mon)
        self.add_q(marker, mon)
        self.say("Xの四月から、反時計回りに三十度で、五月。Aは、一か月後です。")
        self.play(a_ccw.animate.set_value(30.0), run_time=2.0, rate_func=smooth)
        self.sync(0.3)
        self.say("さらに三十度ずつ回すと、六月、七月。Bは、七月です。")
        self.play(a_ccw.animate.set_value(90.0), run_time=2.6, rate_func=smooth)
        self.sync(0.3)
        self.finish("答え  ① 1か月後  ② B 7月", None)
        self.say("Cは、Xから時計回りに九十度、つまり三か月前です。")
        marker.clear_updaters(); mon.clear_updaters()
        self.play(FadeOut(mon), marker.animate.move_to(pt(3.55 + 2.15 * math.cos(math.radians(-30)), 0.35 + 2.15 * math.sin(math.radians(-30)))), run_time=1.2)
        self.add_q(T("1月", th.SIZE_BODY, th.OK, weight="BOLD").move_to(pt(1.5, -2.0)))
        self.play(FadeIn(self._q_objs[-1]), run_time=0.4)
        self.sync(0.3)
        self.say("四月の三か月前ですから、一月です。答えは、Bが七月、Cが一月です。")
        self.sync(0.3)
        # (7) 真夜中に南中する季節
        ring = zodiac_ring(P.ARR_186, {"春": 150.0, "夏": 240.0, "秋": 330.0, "冬": 60.0}, orbit_arrow=False, sun_label=False)
        self.ask(K + "(7)", pg, ["(7) 次の星座が真夜中に南中する", "季節は、春・夏・秋・冬のどれか。", "① オリオン座　② ペガスス座", "③ しし座　　　④ さそり座", "（図の中央は太陽）"],
                 fig=ring.group, narr=["七問目。次の星座が真夜中に南中する季節は、春、夏、秋、冬の、どれでしょうか。", "オリオン座、ペガスス座、しし座、さそり座です。"], think=7,
                 recap=["真夜中に南中する季節は？", "①オリオン ②ペガスス", "③しし ④さそり"])
        self.push(T("真夜中の南中 ＝ 太陽の反対側", th.SIZE_BODY, th.OK), "真夜中に南中する星座は、太陽と反対側にあります。")
        self.push(T("図：太陽→地球の延長線の先", th.SIZE_BODY, th.TEXT), "図では、太陽から地球へ引いた線の、延長線の先にある星座です。")
        for k, nm in (("春", "おとめ座"), ("夏", "いて座"), ("秋", "うお座"), ("冬", "ふたご座")):
            ray = ring.ray(P.EARTH_186 and {"春": 150.0, "夏": 240.0, "秋": 330.0, "冬": 60.0}[k], color=th.HINT, width=3)
            self.add_q(ray)
            self.play(Create(ray), ring.hl(nm, th.HINT), run_time=0.8)
        self.sync(0.1)
        self.push(T("冬 ふたご座 → 隣のオリオン座", th.SIZE_NOTE, th.TEXT), "冬の真夜中は、ふたご座のとなり、オリオン座が南中します。")
        self.push(T("春 しし座 ／ 夏 さそり座 ／ 秋 ペガスス座", th.SIZE_NOTE, th.TEXT), "春はしし座、夏はさそり座、秋はペガスス座です。覚えておきましょう。")
        self.finish("答え ① 冬 ② 秋 ③ 春 ④ 夏", "答えは、オリオン座が冬、ペガスス座が秋、しし座が春、さそり座が夏です。")
        # (8)
        r8 = mk_ring()
        self.ask(K + "(8)", pg, ["(8) 年周運動で1か月に約", "（ ）°、日周運動で1時間に", "約（ ）°、東から西へ移動する", "ため、同じ位置に見える時刻は", "1か月で約（ ）時間早くなる。"],
                 fig=r8.group, narr="八問目。星が同じ位置に見える時刻は、一か月で、約何時間早くなるでしょうか。", think=6,
                 recap=["(8) 同じ位置に見える時刻は、", "　1か月で約何時間早くなるか。"])
        self.push(T("年周運動 1か月 30°（東→西）", th.SIZE_BODY, th.TEXT), None)
        tr, objs = self.sweep(r8, 150.0, 30.0, run_time=2.5, arrow_t=21, star_dir=105.0, say="年周運動で、星は一か月に三十度動きます。")
        self.freeze(objs)
        self.push(T("日周運動 1時間 15°（東→西）", th.SIZE_BODY, th.TEXT), "日周運動では、一時間に十五度動きます。")
        self.push(T("30° ÷ 15°/時間 ＝ 2 時間", th.SIZE_BODY, th.OK, weight="BOLD"), "三十度を、時間あたり十五度でわると、二時間です。")
        self.finish("答え  30 ／ 15 ／ 2", "答えは、三十、十五、二時間です。1か月たつと、同じ位置に二時間早く来ます。")
        self.clear_q()

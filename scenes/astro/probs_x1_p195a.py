"""章5(2/3)：練習問題5 太陽の動きと棒のかげ (1)〜(3)（p.195）。冬至・北緯36°。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "練習問題5", "p.195"
LAT = 36.0
DEC_WIN = -A.EPS
HOURS = [10 + 0.5 * i for i in range(9)]
HLAB = {10.0: "午前10時", 11.0: "午前11時", 12.0: "午後0時", 13.0: "午後1時", 14.0: "午後2時"}


def fig2():
    """図2：冬至のかげの先の軌跡（真上から。西が上・東が下・南が左・北が右）。30分ごとの点。"""
    sg, to_s = shadow_view(center=(3.6, 0.4), scale=1.6, half=(3.3, 2.3), pole_dx=-1.55)
    tr = P.shadow_trace(DEC_WIN, LAT, HOURS)
    tips = {h: to_s(*q) for h, q in tr if q}
    curve = poly([tips[h] for h in HOURS], th.HINT, 5)
    g = VGroup(sg, curve)
    dots, labs = {}, {}
    for h in HOURS:
        d = Dot(tips[h], radius=0.1 if h in HLAB else 0.06, color=th.HINT if h in HLAB else th.TEXT)
        dots[h] = d
        g.add(d)
        if h in HLAB:
            lab = T(HLAB[h], th.SIZE_NOTE, th.TEXT).move_to(tips[h] + pt(0.85, 0.0))
            labs[h] = lab
            g.add(lab)
    return g, to_s, tips, dots, labs


class ProbsX1P195A(AstroScene):
    def swap(self, old, new):
        self.add_q(new)
        self.play(FadeOut(old), FadeIn(new), run_time=0.8)
        self._q_objs = [o for o in self._q_objs if o is not old]

    def construct(self):
        q = P.p195()
        g2, to_s, tips, dots, labs = fig2()
        self.ask(K, PG, ["冬至の日に、棒のかげの", "先端の位置を午前10時から", "午後2時まで30分ごとに", "記録した。図2は、その点を", "なめらかに結んだ線。"], fig=g2,
                 narr=["練習問題5、太陽の動きと、棒のかげの動きです。日本のある場所で、冬至の日に、棒のかげの先端の位置を、午前10時から午後2時まで、30分ごとに記録しました。",
                       "図2は、記録した点を、なめらかに結んだ線です。真上から見た図で、上が西、下が東です。"], think=0)
        self.wait(0.4)
        # ---- (1) 図3：棒とかげを真横から
        alt = math.degrees(math.atan2(1.0, math.hypot(*P.shadow_tip(DEC_WIN, 10.5, LAT))))
        Lsh = 1.0 / math.tan(math.radians(alt))
        h_ = 2.0
        O = pt(1.6, -1.0)
        Apt = O + pt(0, h_)
        Bpt = O + pt(Lsh * h_, 0)
        u = (Bpt - Apt) / np.linalg.norm(Bpt - Apt)
        ground = Line(pt(0.5, -1.0), pt(6.7, -1.0), color=th.LINE, stroke_width=5)
        pole = Line(O, Apt, color=th.WARN, stroke_width=9)
        shadow = Line(O, Bpt, color=th.MUTED, stroke_width=9)
        ray = Arrow(Apt - u * 1.4, Bpt, buff=0, color=th.SUN, stroke_width=5, max_tip_length_to_length_ratio=0.1)
        ang_B = Arc(radius=0.75, start_angle=math.radians(180), angle=-math.radians(alt), stroke_color=th.OK, stroke_width=6).shift(Bpt - Arc(radius=0.75, start_angle=math.radians(180), angle=-math.radians(alt)).get_arc_center())
        ang_A = Arc(radius=0.6, start_angle=math.radians(-90), angle=math.radians(90 - alt), stroke_color=th.WARN, stroke_width=5)
        ang_A.shift(Apt - ang_A.get_arc_center())
        rt = right_angle(O, (1, 0, 0), (0, 1, 0), 0.28, th.MUTED)
        tO, tA, tB = (T(n, th.SIZE_NOTE, th.TEXT, weight="BOLD") for n in "OAB")
        tO.move_to(O + pt(-0.35, -0.3)); tA.move_to(Apt + pt(-0.35, 0.2)); tB.move_to(Bpt + pt(0.1, -0.4))
        tsun = T("太陽の光", th.SIZE_NOTE, th.SUN).move_to(Apt - u * 1.4 + pt(0.0, 0.35))
        tbar = T("棒", th.SIZE_NOTE, th.WARN).move_to(O + pt(0.5, 1.0))
        tsh = T("かげ", th.SIZE_NOTE, th.MUTED).move_to(O + pt(Lsh * h_ * 0.5, -0.35))
        g3 = VGroup(ground, pole, shadow, ray, ang_B, ang_A, rt, tO, tA, tB, tsun, tbar, tsh)
        self.ask(K, PG, ["(1) 図3は午前10時30分の", "　棒のかげのようす。", "　太陽の高度を表す角は？", "ア ∠OAB　イ ∠OBA", "ウ ∠AOB　エ 180°−∠OAB"], fig=g3,
                 narr=["1。図3は、この日の、午前10時30分の、棒のかげのようすです。このときの、太陽の高度を表している角は、どれでしょうか。"],
                 think=6, recap=["(1) 太陽の高度を表す角は？", "ア ∠OAB　イ ∠OBA", "ウ ∠AOB　エ 180°−∠OAB"])
        self.push(T("太陽の高度 ＝ 光と地面のつくる角", th.SIZE_NOTE, th.TEXT), "太陽の高度は、太陽の光と、水平な地面がつくる角です。")
        self.say("光は、棒の先Aを通って、かげの先Bに届きます。地面は、OからBの線です。")
        self.play(Indicate(ray, color=th.SUN, scale_factor=1.05), Indicate(shadow, color=th.MUTED, scale_factor=1.05), run_time=1.6)
        self.sync(0.2)
        self.say("光ABと、地面OBの間の角は、Bのところの、角OBAです。")
        self.play(Indicate(ang_B, color=th.OK, scale_factor=1.3), run_time=1.4)
        self.sync(0.2)
        self.push(T("∠OBA が 高度（Aの角は天頂側）", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.finish(f"答え  (1) {q['1']}", "答えは、イの、角OBAです。")
        # ---- (2)(3) 図2に戻る
        self.swap(g3, g2)
        self.sub(["(2) この日、太陽が南中した", "　時刻はいつか。", "ア 午前11時20分", "イ 午前11時40分", "ウ 午後0時　エ 午後0時20分"],
                 narr="2。この日、太陽が南中した時刻は、いつでしょうか。次の、アからエから選びましょう。", think=7,
                 recap=["(2) 太陽が南中した時刻は？", "ア 11時20分　イ 11時40分", "ウ 0時　エ 0時20分"])
        self.push(T("南中 ＝ かげが 南北の線 上にくる", th.SIZE_NOTE, th.TEXT), "太陽が南中すると、かげは真北にのびて、南北の線の上にきます。")
        ax = Line(pt(0.45, 0.4), pt(6.75, 0.4), color=th.WARN, stroke_width=4)
        self.add_q(ax)
        self.say("図2で、南北の線は、この横線です。かげの先が、この線を通る時刻を、読み取ります。")
        self.play(Create(ax), run_time=1.2)
        self.sync(0.2)
        self.say("午前11時の点は、線の上、午後0時の点は、線の下です。そのあいだを、線が横切ります。")
        self.play(Indicate(dots[11.0], color=th.WARN, scale_factor=2.0), Indicate(dots[12.0], color=th.WARN, scale_factor=2.0), run_time=1.6)
        self.sync(0.2)
        # 先端が南北の線を通る点（モデル：南中の時刻）
        noon = to_s(*P.shadow_tip(DEC_WIN, P.LOCAL_NOON_CLOCK, LAT))
        dn = Dot(noon, radius=0.14, color=th.OK)
        tn = T("午前11時40分", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(noon + pt(-1.2, 0.42))
        self.add_q(dn, tn)
        self.say("11時と12時の点の、およそ3分の2のところで、線を横切ります。時刻は、午前11時40分ごろです。")
        self.play(FadeIn(dn, scale=2.0), FadeIn(tn), run_time=1.4)
        self.sync(0.2)
        self.push(T("11時と12時の間で 約2/3 → 11時40分", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.finish(f"答え  (2) {q['2']}", "答えは、イ、午前11時40分です。")
        # ---- (3)
        self.sub(["(3) 太陽が南中したとき、", "　棒のかげの長さは1日の", "　うちでどのようになるか。"],
                 narr="3。太陽が南中したとき、棒のかげの長さは、1日のうちで、どのようになっているでしょうか。簡単に答えましょう。", think=5)
        lines = VGroup()
        for h in HOURS:
            col = th.OK if abs(h - 11.5) < 1e-9 else th.MUTED
            lines.add(Line(to_s(0, 0), tips[h], color=th.MUTED, stroke_width=2, stroke_opacity=0.6))
        short = Line(to_s(0, 0), noon, color=th.OK, stroke_width=6)
        self.add_q(lines, short)
        self.say("棒の根もとから、各時刻のかげの先まで、線を引いてみます。かげの長さは、午前は短くなり、午後は長くなります。")
        self.play(FadeIn(lines), run_time=1.6)
        self.sync(0.2)
        self.say("いちばん短いのは、南中したときの、かげです。")
        self.play(Create(short), run_time=1.2)
        self.sync(0.2)
        self.push(T("太陽の高度が最大 → かげが最短", th.SIZE_NOTE, th.OK, weight="BOLD"), "南中のときは、太陽の高度が最大で、かげは、もっとも短くなります。")
        self.finish(f"答え  (3) {q['3']}", "答えは、1日のうちで、もっとも短くなる、です。")
        self.clear_q()

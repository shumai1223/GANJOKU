"""章6(6/6)：入試対策演習 課題30 の問い（秋分の日の北緯26°・35°・40°）(1)(2) ＋ 章6のまとめ（p.197）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "課題30", "p.197"
LATS = {26: ("点線", th.HINT, 3.5, True), 35: ("太い線", th.SUN, 6.0, False), 40: ("細い線", th.OK, 2.5, False)}


def hit_rim(p0, d, c, R):
    """点 p0 から向き d への半直線が、中心 c・半径 R の円に当たる点"""
    rel = p0 - c
    b = rel[0] * d[0] + rel[1] * d[1]
    cc = rel[0] ** 2 + rel[1] ** 2 - R * R
    t = -b + math.sqrt(max(b * b - cc, 1e-9))
    return p0 + t * d


def panel(cx, base, R, alts, offs, letter):
    """東側から見た半球（左=南）。alts: {緯度: 高度[°]}、offs: {緯度: 底面での出発位置のずれ}"""
    O = pt(cx, base)
    g = VGroup(Arc(radius=R, start_angle=0, angle=PI, stroke_color=th.LINE, stroke_width=3).shift(O - Arc(radius=R, start_angle=0, angle=PI).get_arc_center()),
               Line(O + pt(-R, 0), O + pt(R, 0), color=th.LINE, stroke_width=3))
    lines = {}
    for lat, (nm, col, w, dashed) in LATS.items():
        a = math.radians(alts[lat])
        d = np.array([-math.cos(a), math.sin(a), 0.0])
        p0 = O + pt(offs[lat], 0)
        end = hit_rim(p0, d, O, R)
        ln = (DashedLine(p0, end, color=col, stroke_width=w, dash_length=0.12) if dashed else Line(p0, end, color=col, stroke_width=w))
        lines[lat] = ln
        g.add(ln)
    g.add(T(letter, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(O + pt(-R - 0.1, R + 0.1) + pt(0.25, -0.05)))
    g.add(T("南", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(O + pt(-R + 0.2, -0.3)), T("北", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(O + pt(R - 0.2, -0.3)))
    return g, lines


class ProbsX1K30B(AstroScene):
    def construct(self):
        q = P.k30()
        cul = {la: A.culmination_altitude(la, 0.0) for la in LATS}            # 秋分：90°−緯度
        wrong = {26: cul[40], 35: cul[35], 40: cul[26]}                       # 高さの順を逆にしたもの
        cells = {"ア": (2.0, 0.55, {la: 55.0 for la in LATS}, {26: -0.55, 35: 0.0, 40: 0.55}),
                 "イ": (5.3, 0.55, wrong, {la: 0.0 for la in LATS}),
                 "ウ": (2.0, -1.85, cul, {la: 0.0 for la in LATS}),
                 "エ": (5.3, -1.85, {la: 40.0 for la in LATS}, {26: -0.6, 35: 0.0, 40: 0.6})}
        pans, lns = {}, {}
        fig = VGroup()
        for L, (cx, base, alts, offs) in cells.items():
            pans[L], lns[L] = panel(cx, base, 1.55, alts, offs, L)
            fig.add(pans[L])
        self.ask(K, PG, ["2 秋分の日に、北緯26°・35°・", "40°の各地点の太陽の1日の", "動きを透明半球に記録した。", "(1) 東側から見た図を", "　ア〜エから選ぶ。"], fig=fig,
                 narr=["課題30の問題です。秋分の日に、北緯26度、35度、40度の、各地点の太陽の1日の動きを、透明半球に記録しました。",
                       "1。この透明半球を、東側から見た図を、次の、アからエから選びましょう。点線が北緯26度、太い線が北緯35度、細い線が北緯40度です。"], think=0)
        self.sub(["点線 ＝ 北緯26°", "太い線 ＝ 北緯35°", "細い線 ＝ 北緯40°"], think=7, narr=None)
        self.say("秋分の日は、どの地点でも、太陽は、真東から出て、真西に沈みます。")
        self.sync(0.2)
        self.push(T("秋分：真東 → 真西（中心Oを通る）", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.say("東側から見ると、すべての通り道は、中心を通る、直線になります。ア と エ は、中心を通っていないので、ちがいます。")
        self.play(Indicate(pans["ア"], color=th.NG, scale_factor=1.03), Indicate(pans["エ"], color=th.NG, scale_factor=1.03), run_time=1.8)
        self.sync(0.2)
        self.push(T("ア・エ：中心を通らない ×", th.SIZE_NOTE, th.NG), None)
        self.say("次に、傾きです。南中高度は、90度ひく緯度です。北緯26度は64度、35度は55度、40度は50度。緯度が低いほど、急な線です。")
        self.sync(0.2)
        self.push(T(f"26°→{cul[26]:.0f}°　35°→{cul[35]:.0f}°　40°→{cul[40]:.0f}°", th.SIZE_NOTE, th.TEXT), None)
        self.say("点線が、いちばん急で、細い線が、いちばんゆるやかな図は、ウです。イは、順番が逆です。")
        self.play(Indicate(pans["ウ"], color=th.OK, scale_factor=1.05), run_time=1.6)
        self.sync(0.2)
        self.finish("答え  (1) ウ", "答えは、ウです。")
        # ---- (2)
        chx, chy, chw, chh = 1.0, -1.5, 5.4, 3.8
        ch = Chart(chx, chy, chw, chh, (0, 45), (0, 90))
        cg = VGroup(Rectangle(width=chw, height=chh, stroke_color=th.LINE, stroke_width=3, fill_color="#101A33", fill_opacity=1).move_to(pt(chx + chw / 2, chy + chh / 2)))
        for v in (30, 60, 90):
            cg.add(Line(ch.p(0, v), ch.p(45, v), color=th.LINE, stroke_width=1.5, stroke_opacity=0.5), T(f"{v}", th.SIZE_NOTE, th.MUTED).move_to(ch.p(0, v) + pt(-0.3, 0)))
        for la in (0, 10, 20, 30, 40):
            cg.add(T(f"{la}", th.SIZE_NOTE, th.MUTED).move_to(ch.p(la, 0) + pt(0, -0.3)))
        cg.add(T("北緯(°)", th.SIZE_NOTE, th.MUTED).move_to(ch.p(22, 0) + pt(0, -0.65)), T("南中高度(°)", th.SIZE_NOTE, th.MUTED).move_to(pt(chx + 1.0, chy + chh + 0.3)))
        line = Line(ch.p(0, 90), ch.p(45, 45), color=th.OK, stroke_width=5)
        dots = VGroup(*[Dot(ch.p(la, A.culmination_altitude(la, 0.0)), radius=0.1, color=col) for la, col in ((0, th.WARN), (26, th.HINT), (35, th.SUN), (40, th.OK))])
        cg.add(line, dots)
        self.add_q(cg)
        self.play(FadeOut(fig), FadeIn(cg), run_time=0.9)
        self._q_objs = [o for o in self._q_objs if o is not fig]
        self.sub(["(2) この日、太陽が天頂を", "　通る地点をア〜エから選ぶ。", "ア 北極付近　イ 北緯23.4°付近", "ウ 南緯23.4°付近　エ 赤道付近"],
                 narr="2。この日、太陽が、天頂を通る地点を、次の、アからエから、選びましょう。", think=6,
                 recap=["(2) 太陽が天頂を通る地点は", "ア 北極付近　イ 北緯23.4°付近", "ウ 南緯23.4°付近　エ 赤道付近"])
        self.push(T("天頂を通る ＝ 南中高度 90°", th.SIZE_NOTE, th.TEXT), "太陽が天頂を通るのは、南中高度が、90度になる地点です。")
        self.push(T("秋分：南中高度 ＝ 90° − 緯度", th.SIZE_NOTE, th.OK, weight="BOLD"), "秋分の日の南中高度は、90度ひく緯度です。")
        self.say("90度になるのは、緯度が0度のとき、つまり、赤道付近です。")
        self.play(Indicate(dots[0], color=th.WARN, scale_factor=2.5), run_time=1.5)
        self.sync(0.2)
        self.push(T("90° ＝ 90° − 0° → 赤道", th.SIZE_NOTE, th.WARN, weight="BOLD"), None)
        self.finish(f"答え  (2) {q['mon2_2']}", "答えは、エ、赤道付近です。")
        self.clear_q()
        # ---- 章のまとめ
        self.close_chapter(
            [("秋分の日の通り道は、赤道以外では天頂を通る", "天頂を通るのは南中高度90°の地点（秋分は赤道）"),
             ("昼の長さは、高緯度ほどいつも長い", "夏（春分〜秋分）は高緯度ほど長く、冬は短い"),
             ("透明半球の道すじは、中心から離れる", "春分・秋分は 真東 → 真西 で、中心を通る")],
            ["道すじの高さ ＝ 南中高度、長さ ＝ 昼の長さ", "春分・秋分：真東→真西、南中高度 90°−緯度", "夏至に近いほど 北寄り・高い・長い", "地軸が垂直なら 季節は生じない"],
            narr_x="よくある間違いです。昼の長さは、高緯度ほどいつも長い、のではありません。春分から秋分は、高緯度ほど長く、秋分から春分は、短くなります。秋分の日に、太陽が天頂を通るのは、赤道付近です。",
            narr_m="まとめです。道すじの高さが南中高度、道すじの長さが昼の長さです。春分と秋分は、真東から真西へ動き、南中高度は、90度ひく緯度です。夏至に近いほど、北寄りで、高く、長くなります。")

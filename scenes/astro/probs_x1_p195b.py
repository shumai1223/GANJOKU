"""章5(3/3)：練習問題5 (4)〜(6)（p.195）＋ 章5のまとめ。かげの軌跡の選択肢ア〜エ、季節の理由、光電池の発電量。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "練習問題5", "p.195"
LAT = 36.0
HOURS = [10 + 0.5 * i for i in range(9)]
CHOICE_DEC = {"ア": A.EPS, "イ": -A.EPS, "ウ": 0.0}       # ア=夏至の形、イ=冬至の形、ウ=春分の形、エ=Oを通る直線（選択肢のおとり）


def panels():
    """選択肢ア〜エの4つの小さな俯瞰図（2×2）。戻り値 (VGroup, {文字: (枠, 線)})"""
    g = VGroup()
    items = {}
    cells = {"ア": (1.95, 1.55), "イ": (5.25, 1.55), "ウ": (1.95, -0.95), "エ": (5.25, -0.95)}
    for L, (cx, cy) in cells.items():
        sg, to_s = shadow_view(center=(cx, cy), scale=0.75, half=(1.5, 1.1), pole_dx=-0.55)
        if L in CHOICE_DEC:
            pts_ = [to_s(*p) for h, p in P.shadow_trace(CHOICE_DEC[L], LAT, HOURS) if p]
        else:
            pts_ = [to_s(0.0, w) for w in np.linspace(-0.9, 0.9, 9)]
        ln = poly(pts_, th.HINT, 5)
        tag = T(L, th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(pt(cx - 1.5 + 0.28, cy + 1.1 - 0.28))
        g.add(sg, ln, tag)
        items[L] = (sg, ln, tag)
    return g, items


def solar_fig():
    """(6) 光電池に当たる光（真横から）。上から 夏至・春分(秋分)・冬至 の南中時。単位面積あたりの光線の数が、南中高度で変わる。"""
    g = VGroup()
    rows = [("夏至", A.culmination_altitude(LAT, A.EPS), th.SUN, "多い", 1.9), ("春分", A.culmination_altitude(LAT, 0.0), th.OK, "ふつう", 0.3),
            ("冬至", A.culmination_altitude(LAT, -A.EPS), th.HINT, "少ない", -1.3)]
    px0, plen = 3.6, 1.5
    for name, alt, col, amt, gy in rows:
        a = math.radians(alt)
        g.add(Line(pt(1.8, gy), pt(6.0, gy), color=th.LINE, stroke_width=4))
        g.add(Rectangle(width=plen, height=0.14, stroke_width=0, fill_color="#3E8E5A", fill_opacity=1).move_to(pt(px0 + plen / 2, gy + 0.07)))
        sp = 0.34 / math.sin(a)                                   # 地面での光線の間隔（光線どうしの間隔は一定）
        x = px0 + sp / 2
        while x < px0 + plen:
            tail = pt(x - 1.0 * math.cos(a), gy + 1.0 * math.sin(a))
            g.add(Arrow(tail, pt(x, gy + 0.14), buff=0, color=th.SUN, stroke_width=4, max_tip_length_to_length_ratio=0.2))
            x += sp
        g.add(T(f"{name} {alt:.1f}°", th.SIZE_NOTE, col, weight="BOLD").move_to(pt(1.3, gy + 0.35)))
        g.add(T(amt, th.SIZE_NOTE, col, weight="BOLD").move_to(pt(5.6, gy + 0.55)))
    g.add(T("光電池（地面と水平）", th.SIZE_NOTE, th.MUTED).move_to(pt(4.35, -2.25)))
    return g


class ProbsX1P195B(AstroScene):
    def construct(self):
        q = P.p195()
        pg, items = panels()
        self.ask(K, PG, ["(4) 春分の日と夏至の日に、", "　同じ場所・同じ時刻に観察", "　すると、かげの先端を結ぶ", "　線はどうなるか。", "　ア〜エからそれぞれ選ぶ。"], fig=pg,
                 narr=["4。春分の日と、夏至の日に、同じ場所で、同じ時刻に、同様の観察を行うと、棒のかげの先端の位置を、なめらかに結んだ線は、どのようになるでしょうか。",
                       "次の、アからエから、それぞれ選びましょう。"], think=7, recap=["(4) 春分と夏至の、かげの", "　先端を結んだ線は、", "　ア〜エのどれか。"])
        self.push(T("春分・秋分：かげの先は 直線", th.SIZE_NOTE, th.OK, weight="BOLD"), "春分と秋分の日は、太陽が、真東から出て、真西に沈むので、かげの先は、直線になります。")
        self.say("直線になっているのは、ウです。エも直線ですが、棒の根もとを通っているので、かげがない、ということになり、あてはまりません。")
        self.play(Indicate(items["ウ"][1], color=th.OK, scale_factor=1.15), run_time=1.6)
        self.sync(0.2)
        self.push(T("夏至：かげが短く、北にふくらむ曲線", th.SIZE_NOTE, th.SUN, weight="BOLD"), "夏至は、南中高度が高いので、かげが短く、先端の線は、棒のすぐ近くを通る、北にふくらむ曲線です。")
        self.play(Indicate(items["ア"][1], color=th.SUN, scale_factor=1.6), run_time=1.6)
        self.sync(0.2)
        self.say("イは、遠くを通る曲線で、かげの長い、冬至の形です。")
        self.play(Indicate(items["イ"][1], color=th.HINT, scale_factor=1.1), run_time=1.4)
        self.sync(0.2)
        items["ウ"][1].set_color(th.OK)
        items["ア"][1].set_color(th.SUN)
        self.finish(f"答え  (4) 春分 {q['4']['春分']}　夏至 {q['4']['夏至']}", "答えは、春分がウ、夏至がアです。")
        # ---- (5)
        so = SeasonOrbit(center=(3.6, 0.3), rx=2.3, ry=1.5, r_earth=0.42, arrow=True,
                         tags={"A": "夏至", "B": "春分", "C": "冬至", "D": "秋分"})
        self.add_q(so.group)
        self.play(FadeOut(pg), FadeIn(so.group), run_time=0.8)
        self._q_objs = [o for o in self._q_objs if o is not pg]
        self.sub(["(5) 季節でかげの動きが違う理由", "ア 地球が自転しているから", "イ 地軸を傾けて公転するから", "ウ 自転と公転の向きが同じ"],
                 narr=["5。季節によって、棒のかげの動くようすが異なるのは、なぜでしょうか。次の、アからウから選びましょう。",
                       "ア、地球が、地軸を中心に、1日に1回、自転しているから。イ、地球が、地軸を傾けたまま、公転しているから。ウ、地球の自転の向きと、公転の向きが、同じだから。"],
                 think=6)
        self.say("かげの動きが季節で変わるのは、太陽の南中高度が、季節で変わるからです。")
        self.sync(0.2)
        self.push(T("かげの違い ← 南中高度の違い", th.SIZE_NOTE, th.TEXT), None)
        self.say("南中高度が変わるのは、地球が、地軸を傾けたまま、公転しているからです。")
        self.play(Indicate(so.earth["A"], color=th.SUN, scale_factor=1.2), Indicate(so.earth["C"], color=th.HINT, scale_factor=1.2), run_time=1.6)
        self.sync(0.2)
        self.push(T("原因は 地軸の傾き ＋ 公転", th.SIZE_NOTE, th.OK, weight="BOLD"), "アの自転は、1日の動きの原因です。季節の違いの原因は、イです。")
        self.finish(f"答え  (5) {q['5']}", "答えは、イです。")
        # ---- (6)
        sf = solar_fig()
        self.add_q(sf)
        self.play(FadeOut(so.group), FadeIn(sf), run_time=0.8)
        self._q_objs = [o for o in self._q_objs if o is not so.group]
        self.sub(["(6) 春分・夏至・冬至に、光電池", "　を地面と水平に置いた。", "　2時間の発電量が最も多い", "　のは（①）の日。これは", "　（②）ため、光を多く受ける", "　から。①と②を答える。"],
                 narr=["6。春分、夏至、冬至の日に、同じ場所で、光電池を、日当たりのよい場所に、地面と水平になるように、12時から14時の間、置いておきました。",
                       "2時間に発電される電力量が、もっとも多かったのは、何の日でしょうか。また、そのわけを、南中高度、ということばを用いて、簡単に答えましょう。"],
                 think=7, recap=["(6) 発電量が最も多いのは", "　（①）の日。これは（②）", "　ため、光電池が受ける光の", "　量が多くなるから。"])
        self.say("光電池は、地面と水平です。同じ面積に当たる光の量は、光が垂直に近く当たるほど、多くなります。")
        self.play(Indicate(sf, scale_factor=1.02), run_time=1.2)
        self.sync(0.2)
        self.push(T("夏至は 南中高度が 最も高い", th.SIZE_NOTE, th.SUN, weight="BOLD"), "夏至は、南中高度が、もっとも高い日です。光は、ほぼ真上から当たります。")
        self.push(T("光電池に当たる光の本数が 最多", th.SIZE_NOTE, th.TEXT), "光電池に当たる光の線の数が、いちばん多くなります。")
        self.finish(f"答え  ① {q['6'][0]}  ② 南中高度が高い", "答えは、1が夏至、2が、南中高度が高い、です。")
        self.clear_q()
        # ---- 章のまとめ
        self.close_chapter(
            [("南中のとき、かげはいちばん長い", "南中のとき、かげはいちばん短い"),
             ("南中時刻は、どこでも午後0時", "場所で違う（この問題は午前11時40分）"),
             ("春分・秋分のかげの先は、曲線", "春分・秋分は直線、冬至は南にふくらむ、夏至は北にふくらむ")],
            ["かげは 西 → 東 に動き、南中で最短", "冬至：かげが長い　夏至：かげが短い", "南中高度＝90°−緯度＋赤緯", "南中高度が高い日ほど 光の量が多い"],
            narr_x="よくある間違いです。かげは、南中のとき、いちばん短くなります。南中時刻は、場所によって違い、この問題では、午前11時40分でした。春分と秋分のかげの先は、直線です。",
            narr_m="まとめです。かげは、西から東へ動き、南中で、いちばん短くなります。冬至はかげが長く、夏至は短くなります。南中高度が高い日ほど、地面が受ける光の量が、多くなります。")

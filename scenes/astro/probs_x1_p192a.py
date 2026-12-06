"""章4「季節と地軸の問題」(3/6)：基本演習① 太陽の動きと季節の変化 (1)〜(6) と 文章記述（p.192）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

LETTER_DEC = {"A": -A.EPS, "B": 0.0, "C": A.EPS}          # 図の読み取り：A=いちばん低い道すじ、C=いちばん高い道すじ
LCOL = {"A": th.HINT, "B": th.OK, "C": th.SUN}
K, PG = "基本演習① 太陽の動きと季節", "p.192"


class ProbsX1P192A(AstroScene):
    def fig(self):
        hv = HemiView(center=(3.95, -0.3), R=2.5, el=22.0)
        g, parts = hemi_paths(hv, [(k, LETTER_DEC[k], LCOL[k]) for k in ("C", "B", "A")])
        return VGroup(hv.base(), hv.dir_labels(), g), hv, parts

    def construct(self):
        q = P.p192_1()
        S = q["season"]                                       # {"A": "冬至", ...}
        L_of = {}                                             # 季節→文字
        for k, v in S.items():
            for s_ in v.split("・"):
                L_of[s_] = k
        # ---- (1)
        fig, hv, parts = self.fig()
        self.ask(K, PG, ["(1) 図で、春分・夏至・", "　秋分・冬至の日の太陽の", "　動きを表しているのは", "　A〜Cのどれか。"], fig=fig,
                 narr=["基本演習、太陽の動きと季節の変化です。", "1。図で、春分、夏至、秋分、冬至の日の太陽の動きを表しているのは、AからCのどれでしょうか。"],
                 think=5, recap=["(1) 春分・夏至・秋分・", "　冬至は A〜C のどれか。"])
        self.push(T("南中高度が高い道すじほど 夏至", th.SIZE_NOTE, th.TEXT), "道すじの高さに注目します。南中高度は、夏至がいちばん高く、冬至がいちばん低くなります。")
        for k, name in (("C", "最も高い → 夏至"), ("A", "最も低い → 冬至"), ("B", "中間 → 春分・秋分")):
            self.say({"C": "いちばん高いCが、夏至です。", "A": "いちばん低いAが、冬至です。", "B": "そのまん中のBが、春分と秋分です。"}[k])
            self.play(Indicate(parts[k]["path"], color=LCOL[k], scale_factor=1.03), run_time=1.2)
            self.push(T(f"{k}：{name}", th.SIZE_NOTE, LCOL[k], weight="BOLD"), None)
            self.sync(0.2)
        self.finish(f"答え  春分{L_of['春分']}  夏至{L_of['夏至']}  秋分{L_of['秋分']}  冬至{L_of['冬至']}",
                    f"答えは、春分がB、夏至がC、秋分がB、冬至がAです。")
        # ---- (2)
        self.sub(["(2) 図で、太陽の南中", "　高度がもっとも高いのは", "　A〜Cのどれか。"],
                 narr="2。図で、太陽の南中高度が、もっとも高いのは、AからCのどれでしょうか。", think=3.5)
        self.say("南中高度は、道すじのいちばん高い点です。いちばん高いのは、Cです。")
        self.play(Indicate(parts["C"]["dot"], color=th.SUN, scale_factor=2.0), run_time=1.2)
        self.sync(0.2)
        self.push(T(f"夏至 77.4° ＝ 90° − 36° ＋ 23.4°", th.SIZE_NOTE, th.SUN), "北緯36度なら、夏至の南中高度は、77.4度です。")
        self.finish(f"答え  (2) {q['highest']}", f"答えは、{q['highest']}です。")
        # ---- (3)
        self.sub(["(3) 図で、夜の長さが", "　もっとも長いのは、", "　A〜Cのどれか。"],
                 narr="3。図で、夜の長さが、もっとも長いのは、AからCのどれでしょうか。", think=3.5)
        self.say("昼の長さは、道すじの長さです。いちばん短いAは、昼がもっとも短く、夜がもっとも長い日です。")
        self.play(Indicate(parts["A"]["path"], color=th.HINT, scale_factor=1.03), run_time=1.4)
        self.sync(0.2)
        self.push(T("道すじが短い ＝ 昼が短い ＝ 夜が長い", th.SIZE_NOTE, th.TEXT), None)
        self.finish(f"答え  (3) {q['longest_night']}（冬至）", f"答えは、{q['longest_night']}、冬至の日です。")
        # ---- (4)
        rise = {k: hv.point(LETTER_DEC[k], -A.hour_angle_rise(A.LAT_JAPAN, LETTER_DEC[k])) for k in "ABC"}
        sett = {k: hv.point(LETTER_DEC[k], A.hour_angle_rise(A.LAT_JAPAN, LETTER_DEC[k])) for k in "ABC"}
        dots = VGroup(*[Dot(p, radius=0.1, color=LCOL[k]) for k in "ABC" for p in (rise[k], sett[k])])
        self.add_q(dots)
        self.play(FadeIn(dots), run_time=0.6)
        self.sub(["(4) 日の出・日の入りの位置。", "春分・秋分の日は（①）から", "出て（②）に沈み、夏至の日", "は真東より（③）寄りから", "出て、真西より（④）寄りに", "沈む。"],
                 narr=["4。日の出と日の入りの位置です。", "春分と秋分の日は、何から出て、何に沈むでしょうか。また、夏至の日は、真東より、どちら寄りから出て、真西より、どちら寄りに沈むでしょうか。"],
                 think=5, recap=["(4) 春分・秋分：（①）から出て", "　（②）に沈む。", "　夏至：真東より（③）寄り", "　から出て、真西より（④）", "　寄りに沈む。"])
        self.say("Bの道すじは、地平線の、ちょうど真東と真西を結んでいます。春分と秋分は、真東から出て、真西に沈みます。")
        self.play(Indicate(dots[2:4], color=th.OK, scale_factor=2.0), run_time=1.3)
        self.sync(0.2)
        self.push(T("春分・秋分：真東 → 真西", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.say("夏至のCは、日の出も日の入りも、真東と真西より、北側にずれています。")
        self.play(Indicate(dots[4:6], color=th.SUN, scale_factor=2.0), run_time=1.3)
        self.sync(0.2)
        self.push(T("夏至：どちらも北寄り", th.SIZE_NOTE, th.SUN, weight="BOLD"), None)
        self.finish("答え  ① 真東 ② 真西 ③ 北 ④ 北", "答えは、1が真東、2が真西、3が北、4が北です。")
        # ---- (5)
        self.sub(["(5) 夏至・秋分・冬至のうち、", "　昼と夜の長さがほぼ", "　同じになるのは、どの日か。"],
                 narr="5。夏至、秋分、冬至の日のうち、昼と夜の長さが、ほぼ同じになるのは、どの日でしょうか。", think=3.5)
        self.say("道すじが、地平線の真東から真西まで、ちょうど半円になるのは、春分と秋分です。昼と夜が、ほぼ同じ長さです。")
        self.play(Indicate(parts["B"]["path"], color=th.OK, scale_factor=1.03), run_time=1.4)
        self.sync(0.2)
        self.finish("答え  (5) 秋分の日", "三つの中では、秋分の日です。")
        # ---- (6)
        self.sub(["(6) 地表が太陽から受ける", "　光の量が多くなるのは、", "　夏、冬のどちらか。"],
                 narr="6。地表が、太陽から受ける光の量が、多くなるのは、夏と冬の、どちらでしょうか。", think=3.5)
        self.push(T("夏：南中高度が高く、昼が長い", th.SIZE_NOTE, th.SUN), "夏は、南中高度が高く、昼の長さも長いので、地表が受ける光の量が多くなります。")
        self.finish("答え  (6) 夏", "答えは、夏です。")
        # ---- 文章記述
        self.sub(["【文章記述】(1)", "冬至の日の日の出・日の入りの", "位置は、ほかの季節と比べて", "どうなっているか。"],
                 narr="文章記述、1。冬至の日の、日の出と日の入りの位置は、ほかの季節と比べて、どうなっているでしょうか。", think=4)
        self.say("Aの道すじを見ると、日の出も日の入りも、真東と真西より、南側にずれています。")
        self.play(Indicate(dots[0:2], color=th.HINT, scale_factor=2.0), run_time=1.3)
        self.sync(0.2)
        self.finish("答え  日の出・日の入りの位置が最も南寄りになる", "答えは、日の出と日の入りの位置が、ほかの季節より、もっとも南寄りになる、です。")
        self.sub(["【文章記述】(2)", "夏に気温が高くなる理由の", "1つは、太陽の南中高度が", "どうなるからか。"],
                 narr="文章記述、2。夏に気温が高くなる理由の1つは、太陽の南中高度が、どうなるからでしょうか。", think=4)
        self.push(T("南中高度が高い → 光の量が多い", th.SIZE_NOTE, th.SUN), "南中高度が高いと、一定の面積に受ける光の量が多くなり、気温が高くなります。")
        self.finish("答え  南中高度が高くなるから", "答えは、太陽の南中高度が、高くなるから、です。")
        self.clear_q()

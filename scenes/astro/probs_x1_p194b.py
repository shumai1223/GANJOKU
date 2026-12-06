"""章5「南中高度とかげ」(1/3)：章の扉 ＋ 練習問題4 太陽の南中高度 (1)〜(6)（p.194）。冬至の日、地点Xで太陽が南中したときの地球の模式図。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "練習問題4", "p.194"
LAT = 36.0


def polar(c, r, deg):
    return c + pt(r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


class ProbsX1P194B(AstroScene):
    def construct(self):
        self.open_chapter("天体　問題解説 5", "南中高度とかげ", "ゴール：地球の模式図から、南中高度を求める",
                          "冬至の南中高度 ＝ 90° －（緯度 ＋ 23.4°）",
                          narration="次は、南中高度を、地球の模式図から求める問題です。かげの動きも、あわせて確かめます。",
                          narr_rule="ルールはこの一行です。冬至の南中高度は、90°ひく、緯度たす23.4°です。")
        q = P.p194_4(LAT)
        es = EarthSection(center=(3.95, 0.3), R=2.1, lat=LAT, tilt_dir=+1, sun_side=-1)
        g = es.g
        c = es.c()
        aX = es.dir_deg(g["X"])                    # OX の向き
        aN = es.dir_deg(g["n"])                    # 地軸（北）
        aE = es.dir_deg(g["e"])                    # 赤道（太陽側）
        a_sun = 180.0                              # 太陽の光が来る側（左）
        X = es.v(g["X"])
        ahor = aX + 90.0                           # 地平面の、太陽側(左下)の向き
        COLS = dict(a=th.WARN, b=th.SUN, c=th.EARTH, d=th.OK, e=th.VENUS, f=th.AXIS)
        parts = {}

        def mk(name, arc, letter_pos):
            lab = T(name, th.SIZE_NOTE, COLS[name], weight="BOLD").move_to(letter_pos)
            parts[name] = VGroup(arc, lab)
            return parts[name]

        R = es.R
        mk("f", es.angle_arc(aN, 90.0, 1.25 * 0 + 1.05, color=COLS["f"], at=c, width=5), polar(c, 1.7, (aN + 90) / 2))
        mk("e", es.angle_arc(aE, 180.0, 1.75, color=COLS["e"], at=c, width=5), polar(c, 1.25, (aE + 180) / 2))
        mk("d", es.angle_arc(aX, aE, 1.75, color=COLS["d"], at=c, width=5), polar(c, 1.25, (aX + aE) / 2))
        mk("c", es.angle_arc(aX, 180.0, 1.98, color=COLS["c"], at=c, width=5), polar(c, 2.45, (aX + 180) / 2 + 6))
        mk("a", es.angle_arc(aX, a_sun, 0.7, color=COLS["a"], at=X, width=5), polar(X, 1.12, (aX + a_sun) / 2))
        mk("b", es.angle_arc(a_sun, ahor, 0.7, color=COLS["b"], at=X, width=5), polar(X, 1.12, (a_sun + ahor) / 2))
        body = VGroup(es.circle(), es.orbit_plane(1.05), es.vertical(1.1), es.axis(1.3), es.equator(1.0), es.zenith_line(1.3),
                      es.sun_rays(2, span=1.1, length=0.8), es.ray_to_observer(length=1.5), es.horizon(1.0), es.observer())
        names = VGroup(T("地軸", th.SIZE_NOTE, th.AXIS).move_to(es.v(g["n"], 1.3) + pt(0.45, 0.05)),
                       T("赤道", th.SIZE_NOTE, th.WARN).move_to(es.v((g["e"][0] * -1, g["e"][1] * -1), 1.0) + pt(0.5, -0.25)),
                       T("X", th.SIZE_NOTE, th.SUN, weight="BOLD").move_to(X + pt(-0.05, 0.4)),
                       T("太陽の光", th.SIZE_NOTE, th.SUN).move_to(pt(0.95, 0.3 - 1.05 - 0.4)))
        allp = VGroup(*parts.values())
        fig = VGroup(body, names, allp)
        self.ask(K, PG, ["図は、冬至の日に地点Xで", "太陽が南中したときの", "地球の模式図。", "(1) 公転面に立てた垂線と", "　地軸のなす角f は何度か。"], fig=fig,
                 narr=["練習問題4、太陽の南中高度です。図は、冬至の日に、日本のある地点Xで、太陽が南中したときの、地球の模式図です。",
                       "1。図の公転面に立てた垂線と、地軸がなす角度、fは、何度でしょうか。"],
                 think=4)
        self.say("地軸は、公転面に垂直な方向に対して、約23.4度傾いています。fは、その角です。")
        self.play(Indicate(parts["f"], color=COLS["f"], scale_factor=1.3), run_time=1.4)
        self.sync(0.2)
        self.finish(f"答え  (1) {q['(1)']:.1f}°", "答えは、23.4度です。")
        # ---- (2)
        self.sub(["(2) 地点Xの太陽の南中高度と", "　緯度を表す角度を、図の", "　a〜eからそれぞれ選ぶ。"],
                 narr="2。地点Xの太陽の、南中高度と、緯度を表す角度を、図のaからeから、それぞれ選びましょう。", think=6)
        self.say("南中高度は、地平面と太陽の光がなす角です。Xで、地平面と光の間の、bです。")
        self.play(Indicate(parts["b"], color=COLS["b"], scale_factor=1.3), run_time=1.5)
        self.sync(0.2)
        self.push(T("南中高度 ＝ 地平面と光の角 → b", th.SIZE_NOTE, th.SUN, weight="BOLD"), None)
        self.say("緯度は、地球の中心Oから見て、赤道と、地点Xの間の角です。dです。")
        self.play(Indicate(parts["d"], color=COLS["d"], scale_factor=1.3), run_time=1.5)
        self.sync(0.2)
        self.push(T("緯度 ＝ 赤道とOXの角 → d", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        self.finish(f"答え  (2) 南中高度 {q['(2)'][0]}　緯度 {q['(2)'][1]}", "答えは、南中高度がb、緯度がdです。")
        # ---- (3)
        self.sub(["(3) 図のa〜fの角の関係を", "　正しく表したものを、", "　ア〜カから2つ選ぶ。", "ア a=c　イ a=d　ウ b=d", "エ b=e　オ d=f　カ e=f"],
                 narr=["3。図の、aからfの角度の関係を、正しく表したものを、次の、アからカから、2つ選びましょう。"], think=6,
                 recap=["(3) 正しいものを2つ選ぶ。", "ア a=c　イ a=d　ウ b=d", "エ b=e　オ d=f　カ e=f"])
        self.say("太陽の光は、公転面と平行です。平行な線にできる、錯角は等しいので、aとcは等しくなります。", "太陽の光は、公転面と平行です。平行な線にできる、さっかくは等しいので、aとcは等しくなります。")
        self.play(Indicate(parts["a"], color=COLS["a"], scale_factor=1.3), Indicate(parts["c"], color=COLS["c"], scale_factor=1.3), run_time=1.8)
        self.sync(0.2)
        self.push(T("光 ∥ 公転面 → ∠a ＝ ∠c  （ア）", th.SIZE_NOTE, th.WARN, weight="BOLD"), None)
        self.say("地軸と垂線の角fと、赤道と公転面の角eは、どちらも、直角から同じ角をひいた角なので、等しくなります。")
        self.play(Indicate(parts["e"], color=COLS["e"], scale_factor=1.3), Indicate(parts["f"], color=COLS["f"], scale_factor=1.3), run_time=1.8)
        self.sync(0.2)
        self.push(T("軸⊥赤道，垂線⊥公転面 → ∠e ＝ ∠f  （カ）", th.SIZE_NOTE, th.VENUS, weight="BOLD"), None)
        self.finish(f"答え  (3) {q['(3)'][0]}、{q['(3)'][1]}", "答えは、アとカです。")
        # ---- (4)
        self.sub(["(4) 地点Xの太陽の南中高度と", "　等しいものを選ぶ。", "ア c+d　イ 90°−(d+e)", "ウ c−d　エ 90°−(d−e)"],
                 narr="4。地点Xの太陽の南中高度と、等しいものを、次の、アからエから選びましょう。", think=6)
        self.push(T("南中高度 b ＝ 90° − a", th.SIZE_NOTE, th.SUN, weight="BOLD"), "Xで、光と地平面は直角に近い関係で、bは、90度ひく、aです。")
        self.push(T("a ＝ c ＝ d ＋ e", th.SIZE_NOTE, th.WARN, weight="BOLD"), "aはcに等しく、cは、dとeをたした角です。")
        self.say("よって、b は、90度ひく、dとeの和になります。")
        self.sync(0.2)
        self.push(T("b ＝ 90° −(d ＋ e)", th.SIZE_BODY, th.OK, weight="BOLD"), None)
        self.finish(f"答え  (4) {q['(4)']}", "答えは、イです。")
        # ---- (5)
        self.sub(["(5) 地点Xの緯度は36°。", "　冬至の日の南中高度は", "　何度か。"],
                 narr="5。地点Xの緯度は、36度でした。冬至の日の、南中高度は、何度でしょうか。", think=5)
        self.push(T("d ＝ 36°，e ＝ 23.4°", th.SIZE_NOTE, th.TEXT), "緯度dは36度、eは23.4度です。")
        self.push(T(f"90° −（36° ＋ 23.4°）＝ {q['b']:.1f}°", th.SIZE_BODY, th.OK, weight="BOLD"), "式は、90度ひく、36度たす23.4度。")
        self.finish(f"答え  (5) {q['b']:.1f}°", "答えは、30.6度です。")
        # ---- (6)
        self.sub(["(6) 1年を通して、太陽の", "　南中高度が変化するのは", "　なぜか。「地軸」を使って", "　簡単に答える。"],
                 narr="6。1年を通して、太陽の南中高度が変化するのは、なぜでしょうか。地軸、ということばを使って、簡単に答えましょう。", think=6)
        self.push(T("地軸が傾いたまま公転", th.SIZE_BODY, th.OK, weight="BOLD"), "ポイントは、地軸が、傾いたままで、公転していることです。")
        self.push(T("→ 太陽の高さが 季節で変わる", th.SIZE_NOTE, th.TEXT), "そのため、季節によって、太陽に対する地軸の向きが変わり、南中高度が変わります。")
        self.finish("答え  地軸が傾いたまま公転するから", "答えは、地軸が、公転面に垂直な方向に対して傾いたまま、公転しているから、です。")
        self.clear_q()

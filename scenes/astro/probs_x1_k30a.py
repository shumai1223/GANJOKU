"""章6(5/6)：入試対策演習 課題30「地球のモデル図と太陽の南中高度」の解説（p.197 の枠内）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

K, PG = "課題30", "p.197"


def lat_obs(es: EarthSection, color, tag, tag_dx, tag_dy):
    """緯度 es.lat の観測点：点・地平面・光・南中高度の角（es.g の値から）"""
    X = es.v(es.g["X"])
    t = np.array([-es.g["X"][1], es.g["X"][0]])
    if t[0] > 0:
        t = -t
    a_hor = es.dir_deg(t)
    d = (180.0 - a_hor + 540.0) % 360.0 - 180.0
    arc = es.angle_arc(a_hor, a_hor + d, 0.7, color=color, at=X, width=5)
    mid = math.radians(a_hor + d / 2)
    lab = T(f"{tag}", th.SIZE_NOTE, color, weight="BOLD").move_to(X + pt(1.1 * math.cos(mid), 1.1 * math.sin(mid)))
    g = VGroup(es.horizon(0.85, color=color), es.ray_to_observer(length=1.5), es.observer(color=color), arc, lab)
    return g


def sun90_fig(kind):
    """南中高度が90°になる地点。太陽は左。kind: 春分・秋分 / 夏至 / 冬至"""
    lat, td, eps = {"春分・秋分": (0.0, +1, 0.0), "夏至": (A.EPS, -1, A.EPS), "冬至": (-A.EPS, +1, A.EPS)}[kind]
    es = EarthSection(center=(3.95, 0.2), R=2.0, lat=lat, tilt_dir=td, sun_side=-1, eps=eps)
    X = es.v(es.g["X"])
    body = VGroup(es.circle(), es.orbit_plane(1.12), es.axis(1.3), es.equator(1.0), es.sun_rays(3, span=0.9, length=0.8), es.ray_to_observer(length=1.5),
                  es.horizon(0.9), es.observer(th.WARN))
    lab = T(f"{es.g['culm']:.0f}°", th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(X + pt(0.0, 0.5))
    nm = T({"春分・秋分": "赤道上", "夏至": "北緯23.4°", "冬至": "南緯23.4°"}[kind], th.SIZE_NOTE, th.TEXT, weight="BOLD").move_to(pt(5.85, 2.45))
    return VGroup(body, lab, nm), es


class ProbsX1K30A(AstroScene):
    def construct(self):
        q = P.k30()
        # ---- 春分・秋分の日の緯度と南中高度
        e60 = EarthSection(center=(4.0, 0.2), R=2.0, lat=60.0, tilt_dir=+1, sun_side=-1, eps=0.0)
        e15 = EarthSection(center=(4.0, 0.2), R=2.0, lat=15.0, tilt_dir=+1, sun_side=-1, eps=0.0)
        body = VGroup(e60.circle(), e60.orbit_plane(1.12), e60.axis(1.3), e60.equator(1.0))
        o60 = lat_obs(e60, th.SUN, "x", 0, 0)
        o15 = lat_obs(e15, th.OK, "y", 0, 0)
        names = VGroup(T("北緯60°", th.SIZE_NOTE, th.SUN, weight="BOLD").move_to(e60.v(e60.g["X"]) + pt(0.55, 0.6)),
                       T("北緯15°", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(e15.v(e15.g["X"]) + pt(-0.9, 0.5)),
                       T("太陽の光", th.SIZE_NOTE, th.SUN).move_to(pt(1.2, -1.5)),
                       T("赤道", th.SIZE_NOTE, th.WARN).move_to(pt(6.3, 0.45)))
        fig = VGroup(body, names)
        self.ask(K, PG, ["地球のモデル図を使って、", "太陽の南中高度を読みとり、", "太陽の1日の動きを考える。", "まず、春分・秋分の日の", "緯度と南中高度。"], fig=fig,
                 narr=["入試対策演習、課題30です。地球のモデル図を利用して、太陽の南中高度を読みとり、太陽の1日の動きを考えましょう。",
                       "まず、春分と、秋分の日の、緯度と南中高度です。"], think=0)
        self.push(T("地平面は地球の円に接する線", th.SIZE_NOTE, th.TEXT), "地平面は、地球を表す円の、接線で表します。太陽の光は、公転面と平行です。")
        self.sub(["北緯60°と北緯15°の", "南中高度を求める。"], think=0)
        self.add_q(o60)
        self.say("北緯60度の地点では、地平面と光の角、xが、南中高度です。")
        self.play(FadeIn(o60), run_time=1.5)
        self.sync(0.2)
        self.push(T("x ＝ 90° − 60° ＝ 30°", th.SIZE_BODY, th.SUN, weight="BOLD"), "春分と秋分の日は、南中高度は、90度ひく緯度です。xは、90度ひく60度で、30度です。")
        self.add_q(o15)
        self.say("北緯15度の地点の、南中高度yは、どうでしょうか。")
        self.play(FadeIn(o15), run_time=1.5)
        self.sync(0.2)
        self.push(T("y ＝ 90° − 15° ＝ 75°", th.SIZE_BODY, th.OK, weight="BOLD"), "yは、90度ひく15度で、75度です。")
        self.push(T("低緯度ほど 南中高度が高い", th.SIZE_NOTE, th.OK, weight="BOLD"), "緯度が低い地点ほど、南中高度が高くなります。")
        # ---- 春分・秋分の日の太陽の動き
        hv = HemiView(center=(3.9, -0.3), R=2.5, el=22.0, lat=A.LAT_JAPAN)
        hvp = HemiView(center=(3.9, -0.3), R=2.5, el=22.0, lat=90.0)
        fig2 = VGroup(hv.base(), hv.dir_labels(), hv.path(0.0, th.OK, 6))
        self.add_q(fig2)
        self.play(FadeOut(fig), FadeOut(o60), FadeOut(o15), FadeIn(fig2), run_time=0.9)
        self._q_objs = [o for o in self._q_objs if o not in (fig, o60, o15)]
        self.sub(["春分・秋分の日の太陽"], think=0)
        self.push(T("北極・南極：地平線をはうように移動", th.SIZE_NOTE, th.TEXT), "北極や南極では、太陽は、地平線をはうように、移動します。")
        self.push(T("それ以外：真東から昇り、真西に沈む", th.SIZE_NOTE, th.OK, weight="BOLD"), "それ以外の地点では、太陽は、真東から昇り、真西に沈みます。")
        # ---- 南中高度が90°になる地点
        figs = {}
        for kind in ("春分・秋分", "夏至", "冬至"):
            figs[kind] = sun90_fig(kind)
        g0, es0 = figs["春分・秋分"]
        self.add_q(g0)
        self.play(FadeOut(fig2), FadeIn(g0), run_time=0.9)
        self._q_objs = [o for o in self._q_objs if o is not fig2]
        self.sub(["太陽の南中高度が90°になる地点", "・春分・秋分の日"], think=0,
                 narr="次に、太陽の南中高度が、90度になる地点です。まず、春分と秋分の日です。")
        self.say("太陽の光が、地面に垂直に当たる地点です。春分と秋分の日は、赤道上です。")
        self.sync(0.2)
        self.push(T("春分・秋分の日 … 赤道上", th.SIZE_NOTE, th.OK, weight="BOLD"), None)
        cur = g0
        for kind, txt, nar in (("夏至", "夏至の日 … 北緯23.4°", "夏至の日は、地軸の北が太陽側に傾くので、北緯23.4度です。"),
                               ("冬至", "冬至の日 … 南緯23.4°", "冬至の日は、地軸の南が太陽側に傾くので、南緯23.4度です。")):
            gk, esk = figs[kind]
            self.add_q(gk)
            self.play(FadeOut(cur), FadeIn(gk), run_time=0.8)
            self._q_objs = [o for o in self._q_objs if o is not cur]
            cur = gk
            self.push(T(txt, th.SIZE_NOTE, th.SUN if kind == "夏至" else th.HINT, weight="BOLD"), nar)
        self.finish("南中高度 90° ＝ 赤緯と同じ緯度", "このように、南中高度が90度になる緯度は、その日の太陽の赤緯と、同じ緯度です。")
        self.clear_q()

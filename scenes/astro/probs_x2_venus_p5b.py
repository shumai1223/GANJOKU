"""章3「金星の問題」(6/6)：練習問題5 (4)大きさの比べ (5)見えなくなった位置（p.203）＋まとめ。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

PHI_E = P.PHI_EARTH_BOTTOM
VC, VS = (4.0, 0.3), 2.1


class ProbsX2VenusP5b(SciScene, QuizMixin):
    def construct(self):
        a5 = P.p5_answers()
        info = a5["info"]
        v = VenusOrbitView(center=VC, scale=VS, letters_venus=P.P5_VENUS_PHI, planet_r=0.1, sun_r=0.17)
        em = v.earth_mark(PHI_E)
        el = T("地球", th.SIZE_NOTE, th.EARTH).move_to(v.epos(PHI_E) + v3(-0.8, -0.05))
        sl = T("太陽", th.SIZE_NOTE, th.SUN).move_to(v.c + v3(0.0, -0.5))
        fig = VGroup(v.group, em, el, sl)
        # ---------- (4)
        self.set_chip("練習問題5 (4)　p.203")
        col = self.new_col()
        self.play(FadeIn(fig), run_time=0.7)
        self.say("四問目。AとDの金星の、見かけの大きさを比べると、Dのほうが大きく見えます。")
        self.sync(0.1)
        self.say("それは、なぜでしょうか。簡単に答えましょう。")
        self.play(*self.ask_lines(col, "(4) (3)で、A、Dの位置にある金星の見かけの大きさを比べると、Dのほうが大きい。それはなぜか。", 18), run_time=0.9)
        self.sync()
        self.q_think(6, pos=(-3.6, -0.6))
        la = Line(v.epos(PHI_E), v.vpos(P.P5_VENUS_PHI["A"]), color=th.HINT, stroke_width=4)
        ld = Line(v.epos(PHI_E), v.vpos(P.P5_VENUS_PHI["D"]), color=th.WARN, stroke_width=5)
        self.say("地球からの距離を、見てみましょう。Aは、遠くにあります。")
        self.play(col.clear(), Create(la), run_time=0.9)
        self.play(col.push(M(f"A：地球から <b>{a5['dist_A']:.2f}</b>", th.SIZE_BODY, th.HINT)), run_time=0.5)
        self.sync(0.2)
        self.say("Dは、すぐ近くです。距離は、Aの何分の一かです。")
        self.play(Create(ld), run_time=0.7)
        self.play(col.push(M(f"D：地球から <b>{a5['dist_D']:.2f}</b>", th.SIZE_BODY, th.WARN)), col.push(T("（地球と太陽の距離を1とする）", th.SIZE_NOTE, th.MUTED)), run_time=0.5)
        self.sync(0.2)
        rA, rD = 0.12, 0.12 * a5["size_ratio"]
        dA = Circle(radius=rA, stroke_width=0, fill_color=th.VENUS, fill_opacity=1).move_to([-5.4, -1.75, 0])
        dD = Circle(radius=rD, stroke_width=0, fill_color=th.VENUS, fill_opacity=1).move_to([-3.3, -1.75, 0])
        tA, tD = T("A", th.SIZE_NOTE, th.HINT).move_to([-4.95, -1.75, 0]), T("D", th.SIZE_NOTE, th.WARN).move_to([-2.5, -1.75, 0])
        self.say(f"近いほど大きく見えます。Dは、Aの約{a5['size_ratio']:.1f}倍の大きさです。", f"ちかいほど おおきく みえます。Dは、Aの やく よんてんろく ばいの おおきさです。")
        self.play(FadeIn(dA), FadeIn(dD), FadeIn(tA), FadeIn(tD), run_time=0.8)
        self.play(col.push(M(f"見かけの大きさ ∝ 1／距離 → D は A の約 <b>{a5['size_ratio']:.1f} 倍</b>", th.SIZE_NOTE)), run_time=0.5)
        self.sync(0.2)
        self.ans_box(col, "答え\nDのほうが地球に近いから", px=44, markup=True)
        self.sync(0.5)
        self.play(*[FadeOut(m) for m in (col.items, la, ld, dA, dD, tA, tD)], run_time=0.4)
        # ---------- (5)
        self.set_chip("練習問題5 (5)　p.203")
        col = self.new_col()
        self.say("五問目。夕方に見えていた金星が、ある日見えなくなり、数十日後に、明け方に再び現れました。")
        self.play(*self.ask_lines(col, "(5) 夕方に見えていた金星がある日見えなくなったが、数十日後には明け方に再び現れた。見えなくなったとき、金星は図のA〜Gのどこにあったか。", 18), run_time=0.9)
        self.sync()
        self.q_think(7, pos=(-3.6, -1.6))
        self.play(col.clear(), run_time=0.3)
        phi = ValueTracker(P.P5_VENUS_PHI["B"])
        self.track("phi_venus", phi, "inc")
        mk = always_redraw(lambda: v.venus_mark(phi.get_value() % 360))

        def state():
            i = P.venus_info(PHI_E, phi.get_value() % 360)
            return "見えない" if not i["visible"] else ("夕方、西の空に見える" if i["elong"] > 0 else "明け方、東の空に見える")
        st = always_redraw(lambda: T(state(), th.SIZE_BODY, th.WARN).move_to([-3.6, 0.8, 0]))
        self.say("金星は、反時計回りに、地球より速く公転します。Bから、Cを通って、Eへ進みます。")
        self.play(FadeIn(mk), FadeIn(st), run_time=0.5)
        self.play(phi.animate.set_value(P.P5_VENUS_PHI["E"]), run_time=9.0, rate_func=linear)
        self.sync(0.1)
        mk.clear_updaters(); st.clear_updaters()
        self.play(FadeOut(st), run_time=0.3)
        ring = Circle(radius=0.17, stroke_color=th.OK, stroke_width=5).move_to(v.vpos(P.P5_VENUS_PHI[a5["hidden"]]))
        self.say("地球と太陽の間に来る、Cのとき、見えません。夕方の星から、明け方の星に、入れかわります。")
        self.play(Create(ring), run_time=0.7)
        for s in ["C は 地球と太陽の間", "太陽と同じ向きで見えない"]:
            self.play(col.push(T(s, th.SIZE_BODY)), run_time=0.4)
        self.ans_box(col, "答え  " + a5["hidden"], px=64)
        self.sync(0.6)
        self.play(*[FadeOut(m) for m in (col.items, ring, mk, fig)], run_time=0.5)
        # ---------- まとめ
        self.set_chip("まとめ　金星")
        xs3 = [-4.6, -0.5, 4.0]
        hdr = [T("", th.SIZE_BODY), T("よいの明星", th.SIZE_BODY, th.WARN, weight="BOLD"), T("明けの明星", th.SIZE_BODY, th.WARN, weight="BOLD")]
        rows = [("位置", "太陽の東側", "太陽の西側"), ("見える", "夕方・西の空", "明け方・東の空"), ("光る側", "右側", "左側")]
        sayings = ["よいの明星は、太陽の東側。明けの明星は、太陽の西側にあります。",
                   "よいの明星は、夕方の西の空。明けの明星は、明け方の東の空です。",
                   "光る側は、太陽のある側です。右か、左かを、まちがえないようにしましょう。"]
        g = VGroup(*[h.move_to([xs3[j], 2.2, 0]) for j, h in enumerate(hdr)])
        self.say("最後に、金星のまとめです。")
        self.play(FadeIn(g), run_time=0.6)
        self.sync(0.2)
        allm = []
        for i, (row_, sy) in enumerate(zip(rows, sayings)):
            y = 1.05 - i * 1.15
            ln = [T(row_[j], th.SIZE_BODY, th.MUTED if j == 0 else th.TEXT).move_to([xs3[j], y, 0]) for j in range(3)]
            self.say(sy)
            self.play(*[FadeIn(m, shift=UP * 0.15) for m in ln], run_time=0.6)
            allm += ln
            self.sync(0.3)
        foot = T("地球に近いほど　大きく・細く見える", th.SIZE_BODY, th.HINT).move_to([0, -2.0, 0])
        self.say("そして、地球に近いほど、大きく、細く見えます。")
        self.play(FadeIn(foot), run_time=0.6)
        self.sync(0.5)
        self.play(FadeOut(g), FadeOut(foot), *[FadeOut(m) for m in allm], run_time=0.5)

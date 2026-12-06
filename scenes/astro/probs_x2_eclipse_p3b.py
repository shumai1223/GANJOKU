"""章2「日食・月食の問題」(5/5)：練習問題3 (4)月食の見え方 (5)次の新月まで（p.202）＋まとめ。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


class ProbsX2EclipseP3b(SciScene, QuizMixin):
    def construct(self):
        a = P.p3_answers()
        opts = P.LUNAR_OPTIONS
        right = a["glyph"]
        # ---------- (4)
        self.set_chip("練習問題3 (4)　p.202")
        col = self.new_col()
        xs = {k: 1.2 + 1.65 * i for i, k in enumerate(opts)}
        row = VGroup()
        for k, kind in opts.items():
            row.add(lunar_option(kind, 0.72, [xs[k], 0.6, 0]), T(k, th.SIZE_BODY, th.WARN, weight="BOLD").move_to([xs[k], -0.55, 0]))
        self.say("四問目。月食のときの、月の見え方として、正しいものはどれでしょうか。")
        self.play(FadeIn(row), *self.ask_lines(col, "(4) 月食のときの月の見え方として正しいものを、ア〜エから選べ。（灰色は暗い部分）", 18), run_time=0.9)
        self.sync()
        self.q_think(8)
        self.say("月食の暗い部分は、地球のかげです。地球のかげの形から、考えましょう。")
        self.play(FadeOut(row), col.clear(), run_time=0.4)
        mc, r = [2.6, -0.45, 0], 0.8
        (sx, sy), Rr = lunar_shadow_circle(mc, r)
        sh = Circle(radius=Rr, stroke_color=th.HINT, stroke_width=4, fill_color=NIGHT, fill_opacity=0.35).move_to([sx, sy, 0])
        sh_lab = T("地球のかげ（円）", th.SIZE_NOTE, th.HINT).move_to([sx + 0.2, sy + 0.2, 0])
        moon = Circle(radius=r, stroke_width=3, stroke_color=OUTLINE, fill_color=th.MOON, fill_opacity=1).move_to(mc)
        ml = T("月", th.SIZE_NOTE, th.TEXT).move_to([mc[0] - 0.2, mc[1] - 1.1, 0])
        self.play(FadeIn(moon), FadeIn(ml), run_time=0.5)
        self.sync(0.2)
        self.say(f"地球のかげは丸い形で、半径は月の約{a['umbra_over_moon']:.1f}倍です。", "ちきゅうの かげは まるい かたちで、はんけいは つきの やく にてんろく ばいです。")
        self.play(FadeIn(sh), FadeIn(sh_lab), run_time=0.8)
        self.play(col.push(M(f"かげの半径 ＝ 月の <b>{a['umbra_over_moon']:.1f} 倍</b>", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        dark = lunar_option("curve_toward_lit", r, mc)
        self.say("月にかかった部分が、暗く見えます。かげの縁は、円の一部です。")
        self.play(FadeIn(dark[1]), run_time=0.8)
        self.play(col.push(T("かげの縁 ＝ 円の弧（曲線）", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("直線のイ、月の中の小さな円のアは、まちがいです。")
        self.play(col.push(M(f"<span color='{th.NG}'>×</span> ア 小さい円　<span color='{th.NG}'>×</span> イ 直線", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("弧は、かげの外側、つまり光る側へふくらみます。ウは、ふくらむ向きが逆です。エが正解です。")
        self.play(col.push(M(f"<span color='{th.NG}'>×</span> ウ ふくらむ向きが逆", th.SIZE_BODY)), run_time=0.5)
        self.ans_box(col, "答え  " + right, px=64)
        self.sync(0.6)
        self.play(*[FadeOut(m) for m in (col.items, sh, sh_lab, moon, ml, dark)], run_time=0.4)
        # ---------- (5)
        self.set_chip("練習問題3 (5)　p.202")
        col = self.new_col()
        self.say("五問目。月食が起こった日から、月を見続けたとき、最初に新月になるのは、約何日後でしょうか。")
        self.play(*self.ask_lines(col, "(5) 月食が起こった日から月を観察し続けたとき、最初に新月になるのは約何日後か。", 18),
                  col.push(T("ア 7日後　イ 14日後", th.SIZE_BODY)), col.push(T("ウ 21日後　エ 30日後", th.SIZE_BODY)), run_time=0.9)
        self.sync()
        self.q_think(7)
        view = MoonOrbitView(center=(2.3, 0.45), R=1.65, sun_angle=0.0, letters={}, moon_r=0.25, label_off=0.6)
        E = ValueTracker(180.0)
        self.track("moon_E", E, "inc")
        mk = always_redraw(lambda: view.moon_marker(E.get_value(), 0.25))
        days = always_redraw(lambda: T(f"{(E.get_value() - 180.0) / 360.0 * A.SYNODIC_DAYS:.2f} 日後", th.SIZE_BODY, th.HINT).move_to([5.7, -1.5, 0]))
        self.say("月食のときの月は、満月。新月までは、公転の半分です。")
        self.play(col.clear(), FadeIn(view.group), FadeIn(mk), run_time=0.8)
        self.play(col.push(T("月食のときの月 ＝ 満月", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("満月から新月まで、半周です。周期の半分なので、約14.75日かかります。", "まんげつから しんげつまで、はんしゅうです。しゅうきの はんぶんなので、やく じゅうよんてんななご にち かかります。")
        self.play(col.push(M(f"{A.SYNODIC_DAYS} 日 ÷ 2 ＝ <b>{a['days_to_new']} 日</b>", th.SIZE_BODY)), FadeIn(days), run_time=0.5)
        self.play(E.animate.set_value(360.0), run_time=6.0, rate_func=linear)
        self.sync(0.1)
        self.say("14.75日は、選択肢では、14日後に近いので、イです。")
        self.ans_box(col, f"答え  {a['choice5']}（14日後）", px=64)
        self.sync(0.6)
        mk.clear_updaters(); days.clear_updaters()
        self.play(*[FadeOut(m) for m in (col.items, view.group, mk, days)], run_time=0.4)
        # ---------- まとめ
        self.set_chip("まとめ　日食と月食")
        hdr = [T("", th.SIZE_BODY), T("日食", th.SIZE_BODY, th.SUN, weight="BOLD"), T("月食", th.SIZE_BODY, th.MOON, weight="BOLD")]
        rows = [("並び方", "太陽・月・地球", "太陽・地球・月"), ("月の形", "新月", "満月"), ("何が起こる", "月が太陽をかくす", "月が地球のかげに入る")]
        xs3 = [-4.6, -0.3, 4.4]
        g = VGroup()
        allm = []
        for j, h in enumerate(hdr):
            h.move_to([xs3[j], 2.2, 0])
            g.add(h)
        self.say("最後に、まとめです。日食と月食を、比べてみましょう。")
        self.play(FadeIn(g), run_time=0.6)
        self.sync(0.2)
        for i, row_ in enumerate(rows):
            y = 1.05 - i * 1.2
            ln = [T(row_[0], th.SIZE_BODY, th.MUTED).move_to([xs3[0], y, 0]), T(row_[1], th.SIZE_BODY).move_to([xs3[1], y, 0]), T(row_[2], th.SIZE_BODY).move_to([xs3[2], y, 0])]
            say_ = ["日食は、太陽、月、地球の順。月食は、太陽、地球、月の順です。", "月の形は、日食が新月、月食が満月です。", "日食は月が太陽をかくし、月食は月が地球のかげに入ります。"][i]
            self.say(say_)
            self.play(*[FadeIn(m, shift=UP * 0.15) for m in ln], run_time=0.6)
            allm += ln
            self.sync(0.3)
        self.play(FadeOut(g), *[FadeOut(m) for m in allm], run_time=0.5)

"""練習問題1 (5)〜(8)（p.201）＋よくある間違い・まとめ。日没直後の月・月の出の遅れ・周期・p点。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


class ProbsX2MoonP1b(SciScene, QuizMixin):
    def construct(self):
        ans = P.p1_answers()
        self.set_chip("練習問題1 (5)　p.201")
        col = self.new_col()
        # ---------- (5)
        self.say("五問目。日没直後に見える月は、日がたつにつれて、どう変わるでしょうか。")
        for s in ["(5) 日没直後の月は、日がたつにつれ", "① 位置が　ア 東から西　イ 西から東", "② 輝く部分が　ア 大きく　イ 小さく"]:
            self.play(col.push(T(s, th.SIZE_BODY)), run_time=0.4)
        self.sync()
        self.q_think(6)
        sk = SkyStrip(3.6, -1.7, w=6.2, h=2.5, alt_max=70, title="日没直後の空（南向き）")
        E = ValueTracker(45.0)
        self.track("moon_E", E, "inc")
        def moon_now():
            e = E.get_value()
            s = P.moon_sky_at(e, 18.0)
            g = P.moon_glyph(e)
            return phase_disc(g["frac"], g["side"], 0.25, sk.at(s["az"], s["alt"]))
        mk = always_redraw(moon_now)
        sm = sk.sun_mark(270, 3)
        self.play(col.clear(), FadeIn(sk.group), FadeIn(sm), FadeIn(mk))
        self.say("三日月は西、上弦の月は南、満月は東の地平線近くに見えます。")
        self.play(E.animate.set_value(180.0), run_time=8.0, rate_func=linear)
        self.sync(0.1)
        self.say("位置は西から東へ移り、輝く部分は大きくなっていきます。")
        self.play(col.push(M("① <b>イ</b>　西から東", th.SIZE_BODY, th.OK)))
        self.play(col.push(M("② <b>ア</b>　大きくなる", th.SIZE_BODY, th.OK)))
        self.sync(0.4)
        mk.clear_updaters()
        self.play(col.clear(), FadeOut(sk.group), FadeOut(mk), FadeOut(sm))
        # ---------- (6)
        self.set_chip("練習問題1 (6)　p.201")
        self.say("六問目。月が東の地平線から出てくる時刻は、日がたつにつれて、どうなるでしょうか。")
        self.play(*self.ask_lines(col, "(6) (5)のように位置が変わるのは、月が東の地平線から出る時刻が、日がたつにつれてどうなるからか。", 17), run_time=0.7)
        self.sync()
        self.q_think(6)
        self.play(col.clear())
        ax_y = -0.3
        x_of = lambda h: 0.9 + (h - 17.0) * 1.85
        axis = VGroup(Line([x_of(17), ax_y, 0], [x_of(20), ax_y, 0], color=th.LINE, stroke_width=4),
                      T("月の出の時刻", th.SIZE_NOTE, th.MUTED).move_to([3.6, ax_y + 1.9, 0]))
        self.play(FadeIn(axis))
        fig6 = VGroup(axis)
        self.say("月は、1日に約12度、東へ動きます。地球は、1時間に15度回ります。", "つきは、いちにちに やく じゅうにど、ひがしへ うごきます。ちきゅうは、いちじかんに じゅうごど まわります。")
        r1 = M(f"月：360° ÷ {A.SYNODIC_DAYS} 日 ＝ <b>{A.MOON_EAST_DEG_PER_DAY:.1f}°</b>／日", th.SIZE_BODY)
        self.play(col.push(r1), run_time=0.5)
        self.play(col.push(M("地球：360° ÷ 24 時間 ＝ <b>15°</b>／時間", th.SIZE_BODY)), run_time=0.5)
        self.sync()
        self.say("12.2度を15度で割ると、約0.81時間。つまり、約49分、遅れます。", "じゅうにてんにど を じゅうごど で わると、やく れいてんはちじゅういち じかん。つまり、やく よんじゅうきゅう ふん、おくれます。")
        self.play(col.push(M(f"{A.MOON_EAST_DEG_PER_DAY:.1f}° ÷ 15° ＝ {A.MOON_EAST_DEG_PER_DAY/15:.2f} 時間", th.SIZE_BODY)), run_time=0.5)
        self.play(col.push(M(f"＝ 約 <b>{A.MOON_DELAY_MIN_PER_DAY:.0f} 分</b>おそくなる", th.SIZE_BODY)), run_time=0.5)
        t0 = 18.0
        for k in range(3):
            h = t0 + k * A.MOON_DELAY_MIN_PER_DAY / 60.0
            d = moon_disc(180.0 + k * A.MOON_EAST_DEG_PER_DAY, 0.28, [x_of(h), ax_y + 0.0, 0])
            hh, mm = int(h), int(round((h - int(h)) * 60))
            lab = T(f"{hh}:{mm:02d}", th.SIZE_NOTE, th.TEXT).move_to([x_of(h), ax_y - 0.55, 0])
            day = T(f"{k+1}日目", th.SIZE_NOTE, th.HINT).move_to([x_of(h), ax_y + 0.6, 0])
            fig6.add(d, lab, day)
            self.play(FadeIn(d, scale=0.6), FadeIn(lab), FadeIn(day), run_time=0.7)
        self.sync(0.2)
        self.ans_box(col, "答え  遅くなる（1日に約50分）")
        self.say("答えは、おそくなる。1日に、約50分ずつ遅くなります。")
        self.sync(0.4)
        self.play(FadeOut(col.items), FadeOut(fig6))
        # ---------- (7)
        self.set_chip("練習問題1 (7)　p.201")
        col = self.new_col()
        self.say("七問目。半月が見られてから、再び同じ半月が見られるまで、およそ何週間でしょうか。")
        self.play(*self.ask_lines(col, "(7) 図2の半月が見られてから、再び同じ半月が見られるまで、およそ何週間かかるか。", 17), run_time=0.7)
        self.play(*[col.push(T(s, th.SIZE_BODY)) for s in ["ア 1週間　　イ 2週間", "ウ 3週間　　エ 4週間"]])
        self.sync()
        self.q_think(6)
        self.play(col.clear())
        day_x = lambda d: 0.8 + d * 0.158
        line = Line([day_x(0), -0.9, 0], [day_x(37), -0.9, 0], color=th.LINE, stroke_width=4)
        self.play(Create(line), run_time=0.6)
        items = [(0, 0.0, "新月"), (7.375, 90.0, "上弦"), (14.75, 180.0, "満月"), (22.125, 270.0, "下弦"), (29.5, 0.0, "新月"), (36.875, 90.0, "上弦")]
        grp = VGroup()
        for d, e, nm in items:
            grp.add(moon_disc(e, 0.3, [day_x(d), -0.9 + 0.65, 0]), T(nm, th.SIZE_NOTE, th.TEXT).move_to([day_x(d), -0.9 - 0.42, 0]))
        self.say("月の満ち欠けは、約29.5日で一周します。", "つきの みちかけは、やく にじゅうく てん ご にち で いっしゅうします。")
        self.play(FadeIn(grp), run_time=0.8)
        br = BraceBetweenPoints([day_x(36.875), -1.55, 0], [day_x(7.375), -1.55, 0], direction=DOWN, color=th.WARN)
        bt = T("29.5日", th.SIZE_NOTE, th.WARN).next_to(br, DOWN, buff=0.1)
        self.play(Create(br), FadeIn(bt), run_time=0.8)
        self.sync(0.2)
        self.say("1週間は7日。29.5日を7で割ると、約4.2週間。つまり、約4週間です。", "いっしゅうかんは なのか。にじゅうく てん ご にち を なな で わると、やく よん てん に しゅうかん。つまり、やく よんしゅうかん です。")
        self.play(col.push(M(f"{A.SYNODIC_DAYS} 日 ÷ 7 日 ＝ <b>{A.SYNODIC_DAYS/7:.1f}</b> 週間", th.SIZE_BODY)), run_time=0.5)
        self.ans_box(col, "答え  エ（約4週間）")
        self.sync(0.4)
        self.play(FadeOut(col.items), FadeOut(line), FadeOut(grp), FadeOut(br), FadeOut(bt))
        # ---------- (8)
        self.set_chip("練習問題1 (8)　p.201")
        col = self.new_col()
        self.say("八問目。月面上のp点は、月がCとEにあるとき、どの点にありますか。")
        self.play(*self.ask_lines(col, "(8) 月がAの位置にあるときの月面上のp点は、月がC、Eに移動したとき、a〜d、e〜hのどの点にあるか。", 17), run_time=0.7)
        self.sync()
        self.q_think(6)
        view = MoonOrbitView(center=(3.4, 0.9), R=1.35, sun_angle=0.0, letters={"A": 90, "C": 180, "E": 270}, moon_r=0.3, earth_label=False, label_off=1.0)
        view.group.remove(view.moons["A"], view.moons["C"], view.moons["E"])
        self.play(col.clear(), FadeIn(view.group))
        E2 = ValueTracker(90.0)
        self.track("moon_E8", E2, "inc")
        def moon_p():
            e = E2.get_value()
            c = view.pos(e)
            m = phase_disc(0.5, "R", 0.3, c, rot=0.0)
            pd = P.p_point_direction(e)
            m.add(Dot(c + 0.3 * np.array([math.cos(math.radians(pd)), math.sin(math.radians(pd)), 0]), radius=0.07, color=th.AXIS))
            return m
        mk = always_redraw(moon_p)
        self.add(mk)
        self.say("月は、公転と同じ向き、同じ周期で自転しています。だから、いつも同じ面を地球に向けます。")
        self.play(E2.animate.set_value(180.0), run_time=4.0, rate_func=linear)
        fc = moon_p()
        self.add(fc)
        self.sync(0.1)
        self.say("月がCにあるときは、地球は右側なので、p点はdです。", "つきが シーに あるときは、ちきゅうは みぎがわなので、ピーてんは ディーです。")
        letters_at = lambda pos_, ls: [T(l_, th.SIZE_NOTE, th.AXIS if l_ == ans["8"][pos_] else th.MUTED, weight="BOLD").move_to(
            view.pos(P.ELONG_P1[pos_]) + 0.62 * np.array([math.cos(math.radians(d_)), math.sin(math.radians(d_)), 0])) for l_, d_ in zip(ls, [90, 180, 270, 0])]
        lc = VGroup(*letters_at("C", "abcd"))
        self.play(FadeIn(lc), col.push(M("C → <b>d</b>（地球は右側）", th.SIZE_BODY, th.OK)), run_time=0.6)
        self.sync(0.2)
        self.say("さらにEへ進みます。Eにあるときは、地球は上側なので、p点はeです。", "さらに イーへ すすみます。イーに あるときは、ちきゅうは うえがわなので、ピーてんは イーです。")
        self.play(E2.animate.set_value(270.0), run_time=4.0, rate_func=linear)
        mk.clear_updaters()
        le = VGroup(*letters_at("E", "efgh"))
        self.play(FadeIn(le), col.push(M("E → <b>e</b>（地球は上側）", th.SIZE_BODY, th.OK)), run_time=0.6)
        self.sync(0.8)
        self.play(FadeOut(col.items), FadeOut(view.group), FadeOut(mk), FadeOut(fc), FadeOut(lc), FadeOut(le))
        # ---------- よくある間違い
        self.set_chip("よくある間違い")
        col = self.new_col()
        bad = lambda s: M(f"<span color='{th.NG}'>×</span> {s}", th.SIZE_BODY)
        good = lambda s: M(f"<span color='{th.OK}'>○</span> {s}", th.SIZE_BODY)
        left, right = moon_disc(315.0, 0.6, [2.4, 0.9, 0]), moon_disc(45.0, 0.6, [5.0, 0.9, 0])
        x_mark = VGroup(Line([1.8, 0.3, 0], [3.0, 1.5, 0], color=th.NG, stroke_width=8), Line([1.8, 1.5, 0], [3.0, 0.3, 0], color=th.NG, stroke_width=8))
        o_mark = Circle(radius=0.8, color=th.OK, stroke_width=8).move_to([5.0, 0.9, 0])
        self.say("よくある間違いです。三日月は、左ではなく、右が光ります。満ちていく月は、右が光ります。")
        self.play(col.push(bad("三日月は左が光る")), FadeIn(left), Create(x_mark), run_time=0.8)
        self.play(col.push(good("三日月は右が光る")), FadeIn(right), Create(o_mark), run_time=0.8)
        self.sync()
        self.say("もう一つ。同じ時刻の月は、日がたつと、東から西ではなく、西から東へ動きます。")
        self.play(col.push(bad("同じ時刻の月は 東から西へ")), run_time=0.6)
        self.play(col.push(good("同じ時刻の月は 西から東へ")), run_time=0.6)
        self.sync(0.4)
        self.play(FadeOut(col.items), FadeOut(left), FadeOut(right), FadeOut(x_mark), FadeOut(o_mark))
        # ---------- まとめ
        self.set_chip("まとめ")
        hdr = VGroup(T("月の形", th.SIZE_NOTE, th.MUTED).move_to([-4.6, 2.75, 0]), T("離角E", th.SIZE_NOTE, th.MUTED).move_to([-0.6, 2.75, 0]),
                     T("南中する時刻", th.SIZE_NOTE, th.MUTED).move_to([3.6, 2.75, 0]))
        rows = VGroup()
        for i, (nm, E_) in enumerate([("新月", 0.0), ("上弦の月", 90.0), ("満月", 180.0), ("下弦の月", 270.0)]):
            y = 1.7 - 1.2 * i
            rows.add(moon_disc(E_, 0.4, [-5.8, y, 0]), T(nm, th.SIZE_BODY).move_to([-3.4, y, 0]),
                     T(f"{int(E_)}°", th.SIZE_BODY).move_to([-0.6, y, 0]),
                     T(f"{int(A.moon_transit_time(E_)) if A.moon_transit_time(E_) else 24}時", th.SIZE_BODY, th.OK).move_to([3.6, y, 0]))
        self.say("まとめです。新月は12時、上弦の月は18時、満月は24時、下弦の月は6時に、南中します。")
        self.play(FadeIn(hdr), FadeIn(rows, lag_ratio=0.12), run_time=1.6)
        self.sync(0.4)
        self.say("南中時刻は、12時に、離角÷15の時間を足します。右が光る月は、満ちていく月です。", "なんちゅう じこくは、じゅうにじに、りかく わる じゅうご の じかんを たします。みぎが ひかる つきは、みちていく つきです。")
        self.sync(0.8)

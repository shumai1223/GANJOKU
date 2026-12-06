"""練習問題1 (1)〜(4)（p.201）月の公転と見え方：形から位置と時刻を読む。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

SYM = ["ア", "イ", "ウ", "エ", "オ", "カ", "キ", "ク"]


class ProbsX2MoonP1a(SciScene, QuizMixin):
    def construct(self):
        F2 = P.fig2_E()
        ans = P.p1_answers()
        self.set_chip("練習問題1　p.201")
        view = MoonOrbitView(center=(3.0, 1.1), R=1.7, sun_angle=0.0, letters=P.ELONG_P1, moon_r=0.25)
        row, discs = moon_row([F2[s] for s in SYM], SYM, y=-1.62, x0=0.45, x1=6.75, r=0.3)
        self.say("図1は、北極側から見た、太陽・地球・月の位置です。", "ず いち は、ほっきょく がわ から みた、たいよう・ちきゅう・つき の いち です。")
        self.play(FadeIn(view.group), run_time=1.0)
        self.sync()
        arrow = view.direction_arrow(100, 150)
        self.speak("月は、反時計回りに公転しています。", None, Create(arrow))
        self.speak("図2は、それぞれの位置の月を、地球から見た形です。", None, FadeIn(row, shift=UP * 0.2))
        # ---------- (1)
        col = self.new_col()
        self.say("問題の1です。図2のアの月は、いつごろ、どの方角の空に見られますか。")
        self.push_lines(col, "(1) 図2のアの月は、いつごろ、どの方角の空に見られるか。", 18)
        self.play(*[col.push(T(s, th.SIZE_BODY)) for s in ["ア 明け方・東　イ 夕方・東", "ウ 明け方・西　エ 夕方・西"]])
        self.sync()
        self.q_think(6)
        hl = SurroundingRectangle(discs["ア"], color=th.HINT, buff=0.1)
        self.speak("アは、右側が光る、細い月です。三日月ですね。", None, Create(hl))
        pos = ans["1"]["pos"]
        ring = Circle(radius=0.3, color=th.HINT, stroke_width=5).move_to(view.pos(P.ELONG_P1[pos]))
        self.speak("右が光る細い月は、図1ではＨの位置です。", "みぎが ひかる ほそい つき は、ず いち では エイチ の いち です。", Create(ring))
        self.play(col.clear(), FadeOut(hl))
        sk = SkyStrip(3.6, -2.05, w=6.0, h=1.0, title="日没のころ（南向き）")
        sk.group.add(sk.sun_mark(270, 4))
        slot = ans["1"]["slot"]
        dot = phase_disc(P.moon_glyph(45)["frac"], "R", 0.2, sk.at(slot["az"], slot["alt"]))
        self.speak("三日月は、日没のころ、もう西の空に傾いています。", None, FadeOut(row), FadeIn(sk.group))
        self.play(FadeIn(dot, scale=0.5), run_time=0.6)
        self.play(col.push(T("三日月 → 夕方、西の空", th.SIZE_BODY, th.TEXT)))
        self.ans_box(col, "答え  エ（夕方、西の空）")
        self.say("答えは、エ。夕方の西の空です。")
        self.sync()
        self.play(col.clear(), FadeOut(sk.group), FadeOut(dot), FadeOut(ring), FadeIn(row))
        # ---------- (2)
        self.say("次は、図2のカとキのような形の月を、何というかです。")
        self.push_lines(col, "(2) 図2のカ、キのような形の月を、それぞれ何というか。", 18)
        self.sync()
        self.q_think(5)
        hl = VGroup(SurroundingRectangle(discs["カ"], color=th.HINT, buff=0.1), SurroundingRectangle(discs["キ"], color=th.HINT, buff=0.1))
        self.play(Create(hl))
        self.speak("カは、左半分が光る半月で、下弦の月です。", None)
        self.play(col.push(T("カ → 左半分が光る半月 ＝ " + ans["2"]["カ"], th.SIZE_BODY, th.OK)))
        self.speak("キは、まん丸に光っているので、満月です。", None)
        self.play(col.push(T("キ → まる ＝ " + ans["2"]["キ"], th.SIZE_BODY, th.OK)))
        self.play(col.clear(), FadeOut(hl))
        # ---------- (3)
        self.say("次は、図2のイ、ウ、カ、クの形に見えるのは、月が図1のどの位置にあるときかです。")
        self.push_lines(col, "(3) 図2のイ、ウ、カ、クに見えるのは、月が図1のどの位置のときか。", 18)
        self.sync()
        self.q_think(6, "月が公転して、形が変わるようすを見ましょう。")
        E = ValueTracker(0.0)
        self.track("moon_E", E, "inc")
        mk = view.moon_marker(0.0, 0.22)
        mk.add_updater(lambda m: m.become(view.moon_marker(E.get_value() % 360, 0.22)))
        self.add(mk)
        self.play(col.clear())
        keys = {"G": 0, "H": 45, "A": 90, "B": 135, "C": 180, "D": 225, "E": 270, "F": 315}
        sym_of = {v: k for k, v in F2.items()}
        want = {"イ": "F", "ウ": "B", "カ": "E", "ク": "G"}
        self.say("新月から順に、一周してみます。")
        hlb = None
        for i, (L, ang) in enumerate(keys.items()):
            if i > 0:
                self.play(E.animate.set_value(ang), run_time=0.7, rate_func=linear)
            s = sym_of[float(ang)]
            nh = SurroundingRectangle(discs[s], color=th.OK if s in want else th.HINT, buff=0.1)
            self.play(Create(nh) if hlb is None else Transform(hlb, nh), run_time=0.3)
            hlb = hlb or nh
            self.wait(0.5)
        self.sync(0.1)
        self.play(*[FadeOut(x) for x in (hlb,)])
        for s, L in want.items():
            self.play(col.push(M(f"<span color='#FFB84D'>{s}</span>  →  位置 <b>{L}</b>", th.SIZE_BODY, th.OK)), run_time=0.4)
        self.say("答えは、イがＦ、ウがＢ、カがＥ、クがＧです。", "こたえは、イが エフ、ウが ビー、カが イー、クが ジー です。")
        self.sync()
        mk.clear_updaters()
        self.play(col.clear(), FadeOut(mk))
        # ---------- (4)
        self.say("次は、図2のオ、キの月が南中するのは、いつごろかです。")
        self.push_lines(col, "(4) 図2のオ、キの月が南中するのはいつごろか。", 18)
        self.play(*[col.push(T(s, th.SIZE_BODY)) for s in ["ア 明け方　イ 正午", "ウ 夕方　エ 真夜中"]])
        self.sync()
        self.q_think(6)
        self.play(col.clear())
        self.speak("太陽は正午に南中します。月は太陽より東にあるので、その角度を15で割った時間だけ遅れます。",
                   "たいようは しょうごに なんちゅうします。つきは たいようより ひがしに あるので、その かくどを じゅうごで わった じかん だけ おくれます。")
        for s in ("オ", "キ"):
            a = ans["4"][s]
            line = M(f"{s}：<b>{int(a['E'])}°</b> ÷ 15° ＝ {int(a['E'] // 15)}時間", th.SIZE_BODY)
            self.play(col.push(line), run_time=0.5)
            res = T(f"12時 ＋ {int(a['E'] // 15)}時間 ＝ {int((12 + a['E'] // 15) % 24 or 24)}時", th.SIZE_BODY, th.TEXT)
            self.play(col.push(res), run_time=0.5)
            self.say({"オ": "オは上弦の月で、90度。6時間遅れて、18時、夕方です。", "キ": "キは満月で、180度。12時間遅れて、24時、真夜中です。"}[s],
                     {"オ": "オは じょうげんの つきで、きゅうじゅうど。ろくじかん おくれて、じゅうはちじ、ゆうがたです。", "キ": "キは まんげつで、ひゃくはちじゅうど。じゅうにじかん おくれて、にじゅうよじ、まよなかです。"}[s])
            self.sync()
        self.ans_box(col, "答え  オ＝ウ（夕方）、キ＝エ（真夜中）")
        self.say("答えは、オがウ、キがエです。")
        self.sync(0.5)

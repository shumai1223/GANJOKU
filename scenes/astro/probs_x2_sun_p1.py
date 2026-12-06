"""章5「太陽と太陽系」(4/6)：練習問題1 太陽の表面のようす (1)(2)(3)（p.209）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

C, R = (3.9, 0.2), 1.9
ANG_B = 55.0
CORONA_COL = "#FFF6DC"


class ProbsX2SunP1(SciScene, QuizMixin):
    def construct(self):
        a = P.sun_p1()
        Tm = P.SUN_TEMP_C
        c3 = v3(*C)
        sun = sun_disc(C, R, spots=[(8, -2), (11, 14), (14, -34), (4, -42)], spot_size=0.26, fill="#FFC93A")
        cor = corona_ring(C, R, 0.5, color=CORONA_COL, opacity=0.55)
        prom = prominence_arc(C, R, ANG_B, w=0.5, h=0.65)
        sp = P.sunspot_xy(8, -2)
        sp_pos = v3(C[0] - R * sp[0], C[1] + R * sp[1])
        lc_line = Line(sp_pos + v3(0.1, -0.1), sp_pos + v3(0.75, -0.65), color="#2A1A10", stroke_width=3)
        lets = VGroup(T("A", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(polar(c3, R + 1.0, 155)),
                      T("B", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(polar(c3, R + 1.2, ANG_B + 10)),
                      T("C", th.SIZE_BODY, "#2A1A10", weight="BOLD").move_to(sp_pos + v3(0.95, -0.85)))
        la_line = Line(polar(c3, R + 0.85, 155), polar(c3, R + 0.3, 155), color=th.WARN, stroke_width=3)
        fig = VGroup(cor, sun, prom, lets, lc_line, la_line)
        moon = Circle(radius=R + 0.04, stroke_width=0, fill_color=th.BG, fill_opacity=1).move_to(c3).set_z_index(3)
        self.set_chip("練習問題1　p.209")
        col = self.new_col()
        self.say("練習問題1です。図は、太陽の表面の様子を、模式的に表したものです。")
        self.play(FadeIn(fig), run_time=0.9)
        self.sync(0.1)
        qr = self.qa_round
        qr(col, "(1)です。太陽の表面温度は、約何度でしょうか。", "(1) 太陽の表面温度は約何℃か。", 3,
           f"太陽の表面温度は、約{Tm['surface']}度です。", f"答え  約{a['temp']}℃", hi=sun,
           a_read=f"たいようの ひょうめんおんどは、やく ろくせん ど です。")
        self.say("(2)です。皆既日食のとき、太陽をとり巻く層Aと、炎のような形のBを、何というでしょうか。")
        self.play(*self.ask_lines(col, "(2) 皆既日食のとき、太陽をとり巻くAのガスの層、表面から噴き出す炎のような形のBを何というか。", 18), run_time=0.8)
        self.sync(0.1)
        self.q_think(5, pos=(-3.6, -1.9))
        self.play(col.clear(), FadeIn(moon), run_time=0.8)
        self.say("皆既日食では、月が太陽の本体をかくします。すると、まわりのガスの層が、見えてきます。")
        self.play(Indicate(cor, color=th.WARN, scale_factor=1.05), run_time=0.9)
        self.sync(0.2)
        self.say("太陽をとり巻く、うすいガスの層Aは、コロナです。")
        self.play(col.push(T("A　太陽をとり巻く層", th.SIZE_BODY)), col.push(M(f"　<b>{a['A']}</b>", th.SIZE_BODY, th.OK)), run_time=0.7)
        self.sync(0.2)
        self.say("表面から噴き出す、炎のような形のBは、プロミネンス、紅炎です。")
        self.play(Indicate(prom, color=th.WARN, scale_factor=1.2), run_time=0.9)
        self.play(col.push(T("B　炎のような形", th.SIZE_BODY)), col.push(M(f"　<b>{a['B']}</b>", th.SIZE_BODY, th.OK)), run_time=0.7)
        self.sync(0.3)
        self.ans_box(col, f"A  {a['A']}\nB  {a['B']}", px=48, markup=True)
        self.sync(0.6)
        self.play(col.clear(), FadeOut(moon), run_time=0.4)
        qr(col, "(3)です。Cは、太陽の表面に見られる黒点です。黒点が、黒く見える理由を、簡単に答えましょう。", "(3) Cは、太陽の表面に見られる黒点である。黒点が黒く見える理由を簡単に答えなさい。", 5,
           f"黒点は約{Tm['sunspot']}度。まわりの約{Tm['surface']}度より低く、暗く見えます。",
           "答え\nまわりより温度が低いから", hi=[sun[1]],
           extra=[M(f"まわり　約{Tm['surface']}℃", th.SIZE_NOTE, th.MUTED), M(f"黒点　約{Tm['sunspot']}℃", th.SIZE_NOTE, th.HINT)], ans_px=48)
        self.play(FadeOut(fig), run_time=0.5)

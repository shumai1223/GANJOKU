"""章5「太陽と太陽系」(1/6)：章カード・基本演習1 太陽 (1)〜(5)（p.208）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P

C, R = (3.7, 0.2), 2.3
ANG_A = 118.0


class ProbsX2SunBasic(SciScene, QuizMixin):
    def construct(self):
        B = P.SUN_BASIC
        Tm = P.SUN_TEMP_C
        self.chapter_card("天体　問題解説 5", "太陽と太陽系", "ゴール：太陽の表面と、太陽系の天体を答える",
                          narration="最後は、太陽と太陽系です。基本演習から、一問ずつ、確かめましょう。")
        self.set_chip("基本演習1 太陽　p.208")
        sun = sun_disc(C, R, spots=[(20, -40), (40, -30)], spot_size=0.3, fill="#FFC93A")
        core = Circle(radius=0.95, stroke_width=0, fill_color="#E8890C", fill_opacity=1).move_to(v3(*C)).set_z_index(1)
        prom = prominence_arc(C, R, ANG_A)
        pa = polar(np.array([C[0], C[1], 0.0]), R + 0.85, ANG_A)
        sp = P.sunspot_xy(20, -40)
        sp_pos = v3(C[0] - R * sp[0], C[1] + R * sp[1])
        la = T("A", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(pa + v3(-0.3, 0.2))
        lb = T("B", th.SIZE_BODY, th.WARN, weight="BOLD").move_to(sp_pos + v3(1.2, 0.85))
        lbl = Line(sp_pos + v3(0.12, 0.1), sp_pos + v3(0.9, 0.68), color=th.WARN, stroke_width=3)
        core_t = T("内部", th.SIZE_NOTE, th.BG, weight="BOLD").move_to(v3(*C)).set_z_index(2)
        fig = VGroup(sun, core, core_t, prom, la, lb, lbl)
        col = self.new_col()
        self.play(FadeIn(fig), run_time=0.9)

        def qa(q_say, q_read, qtext, think, ans_say, ans_read, ans, hi=None, extra=None):
            self.say(q_say, q_read)
            self.play(*self.ask_lines(col, qtext, 18), run_time=0.7)
            self.sync(0.1)
            self.q_think(think, pos=(-3.6, -1.5))
            self.play(col.clear(), run_time=0.3)
            self.say(ans_say, ans_read)
            anims = []
            if hi is not None:
                anims.append(Indicate(hi, color=th.WARN, scale_factor=1.15))
            self.play(*anims, run_time=0.9)
            if extra:
                self.play(*[col.push(e) for e in extra], run_time=0.6)
            self.ans_box(col, ans, px=56, markup=("\n" in ans))
            self.sync(0.6)
            self.play(col.clear(), run_time=0.3)

        qa("一問目。太陽や星座の星のように、自ら光を出す天体を、何というでしょうか。", None,
           "(1) 太陽や星座の星のように、自ら光を出す天体を何というか。", 3,
           "自分で光る天体は、恒星です。太陽も、恒星の一つです。", None, f"答え  {B['1-1']}", sun)
        qa("二問目。太陽は、気体、液体、固体の、どれからできているでしょうか。", None,
           "(2) 太陽は、気体、液体、固体のうちどれからできているか。", 3,
           "太陽は、高温の、気体のかたまりです。", None, f"答え  {B['1-2']}", core)
        qa("三問目。太陽の表面と内部では、どちらの温度が高いでしょうか。", None,
           "(3) 太陽の表面と内部では、どちらの温度が高いか。", 4,
           f"表面は、約{Tm['surface']}度。内部は、約{Tm['core'] // 10000}万度です。内部のほうが、ずっと高温です。",
           f"ひょうめんは、やく ろくせん ど。ないぶは、やく せんろっぴゃくまん ど です。ないぶのほうが、ずっと こうおんです。",
           f"答え  {B['1-3']}", core,
           [M(f"表面　約{Tm['surface']}℃", th.SIZE_NOTE, th.MUTED), M(f"内部　約{Tm['core'] // 10000}万℃", th.SIZE_NOTE, th.HINT)])
        qa("四問目。図のAの炎のような濃いガスと、表面にあるBの黒い斑点を、何というでしょうか。", None,
           "(4) 図のA（炎のような形の濃いガス）とB（表面の黒い斑点）を何というか。", 4,
           "Aは、プロミネンス、または、紅炎です。Bは、黒点です。", None,
           f"A  {B['1-4'][0]}\nB  {B['1-4'][1]}", prom, None)
        qa("五問目。AとBのうち、温度が高いのは、どちらでしょうか。", None,
           "(5) 図のA、Bのうち、温度が高いのはどちらか。", 4,
           f"Bの黒点は、約{Tm['sunspot']}度で、まわりより低温です。Aのプロミネンスのほうが、高温です。",
           f"Bの こくてんは、やく よんせん ど で、まわりより ていおんです。Aの プロミネンスの ほうが、こうおんです。",
           f"答え  {B['1-5']}", prom,
           [M(f"A　約{Tm['prominence']}℃", th.SIZE_NOTE, th.HINT), M(f"B　約{Tm['sunspot']}℃", th.SIZE_NOTE, th.MUTED)])
        self.play(FadeOut(fig), run_time=0.5)

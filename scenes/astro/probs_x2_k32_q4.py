"""章4(6/7)：課題32 問4 太陽の直径は金星の直径の何倍か（p.205）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


class ProbsX2K32Q4(SciScene, QuizMixin):
    def construct(self):
        q = P.k32_q4()
        a, b = int(q["a"]), int(q["b"])
        sv = a - b                                  # 太陽–金星 10800万km
        f = cone_fig(0.8, 5.5, 0.7, 1.3, float(q["d_over_c"]), body_col=th.VENUS, la=f"距離 a ＝ {a}万km", lb=f"距離 b ＝ {b}万km", lc="太陽", ld="d")
        labs = VGroup(T("地球", th.SIZE_NOTE, th.EARTH).move_to(v3(0.8, 0.7 + 0.45)),
                      T("金星", th.SIZE_NOTE, th.VENUS).move_to(v3(f["xv"], 0.7 - 0.5)))
        self.set_chip("課題32 問4　p.205")
        col = self.new_col()
        self.say("問4です。金星が、太陽の前を通過する様子を、記録しました。")
        self.play(FadeIn(f["group"]), FadeIn(labs), FadeIn(f["dot"]), run_time=0.8)
        self.sync(0.1)
        self.say("図の太陽の直径は、金星の直径の、33倍でした。実際の太陽は、金星の何倍でしょうか。")
        self.play(*self.ask_lines(col, "(問4) 図の太陽の直径は金星の直径の33倍。実際の太陽の直径は実際の金星の何倍か。小数第1位を四捨五入。太陽から金星まで1億800万km、太陽から地球まで1億5000万km（一直線上）。", 18), run_time=0.9)
        self.sync(0.1)
        self.say("太陽までは1億5000万km、金星までは、太陽から1億800万km。一直線上です。", "たいようまでは 1おく 5000まん キロメートル、きんせいまでは、たいように から 1おく 800まん キロメートル。いっちょくせんじょうです。")
        self.play(FadeIn(f["br_a"]), run_time=0.7)
        self.sync()
        self.q_think(8, pos=(-3.6, -2.0))
        self.play(col.clear(), run_time=0.4)
        self.say(f"まず、地球から太陽までの距離aは、{a}万kmです。", f"まず、ちきゅうから たいようまでの きょり エーは、{a}まん キロメートルです。")
        self.play(col.push(M(f"① a ＝ <b>{a}万km</b>", th.SIZE_BODY)), run_time=0.5)
        self.sync(0.2)
        self.say("金星は、地球と太陽の間です。地球から金星までの距離bは、引き算で求めます。")
        self.play(FadeIn(f["br_b"]), run_time=0.6)
        self.play(col.push(M(f"② b ＝ {a} − {sv} ＝ <b>{b}万km</b>", th.SIZE_BODY)), run_time=0.6)
        self.sync(0.2)
        self.say("太陽と同じ大きさに見えると仮定した、金星の直径を、dとします。")
        self.play(Create(f["seg_d"]), FadeIn(f["td"]), run_time=0.7)
        self.sync(0.2)
        self.say("距離の比は、直径の比と、等しいので、aたいbは、cたいdです。", "きょりの ひは、ちょっけいの ひと、ひとしいので、エー たい ビーは、シー たい ディーです。")
        self.play(col.push(T("距離a : 距離b ＝ 直径c : 直径d", th.SIZE_NOTE, th.OK)), run_time=0.6)
        self.play(col.push(M(f"③ {a} : {b} ＝ c : d　→　d ＝ c × <b>{b}/{a}</b>", th.SIZE_NOTE)), run_time=0.7)
        self.sync(0.2)
        self.say(f"dは、cの、{a}分の{b}、つまり、0.28倍です。", f"でぃーは、しーの、{a}ぶんの{b}、つまり、れいてんにはち ばいです。")
        self.play(col.push(M(f"　d ＝ c × <b>{float(q['d_over_c']):.2f}</b>", th.SIZE_NOTE)), run_time=0.5)
        self.sync(0.2)
        self.say("実際の金星は、このdの、33分の1です。")
        self.play(col.push(M("④ 実際の金星 ＝ d × 1/33", th.SIZE_NOTE)), Indicate(f["dot"], color=th.WARN, scale_factor=2.0), run_time=0.8)
        self.sync(0.2)
        self.say("太陽を金星で割ると、33を、0.28で割った値になります。約117.9倍です。")
        self.play(col.push(M(f"　太陽 ÷ 金星 ＝ 33 ÷ {float(q['d_over_c']):.2f} ＝ <b>{q['ratio_float']:.1f}</b>", th.SIZE_NOTE)), run_time=0.7)
        self.sync(0.2)
        self.say("小数第1位を、四捨五入して、約118倍です。")
        self.ans_box(col, f"答え  約{q['answer']}倍", px=60)
        self.sync(0.6)
        self.play(*[FadeOut(x) for x in (col.items, f["group"], f["br_a"], f["br_b"], f["seg_d"], f["td"], f["dot"], labs)], run_time=0.5)

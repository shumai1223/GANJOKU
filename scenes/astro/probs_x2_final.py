"""章5(最終)：月・金星・太陽の「よくある間違い」と「まとめ」（p.200〜210 の総まとめ）。"""
from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x2 import *
from model import astro as A
from model import astro_prob_x2 as P


class ProbsX2Final(SciScene, QuizMixin):
    def construct(self):
        Tm = P.SUN_TEMP_C
        self.set_chip("よくある間違い")
        XL, XR = -3.5, 3.5
        hdr = VGroup(T("× ありがちな誤り", th.SIZE_BODY, th.NG, weight="BOLD").move_to(v3(XL, 2.55)),
                     T("○ 正しくは", th.SIZE_BODY, th.OK, weight="BOLD").move_to(v3(XR, 2.55)))
        rows = [("満月のときに日食が起こる", "日食は新月、月食は満月", "まず、日食と月食です。日食は、新月のとき。月食は、満月のときに起こります。"),
                ("よいの明星は、朝に見える", "よいの明星は、夕方の西の空", "金星です。よいの明星は、夕方の西の空。明けの明星は、明け方の東の空です。"),
                ("金星はいつも同じ形", "近いほど大きく、細く見える", "金星の形と大きさは、地球からの距離で、変わります。近いほど、大きく、細く見えます。"),
                ("同じ大きさに見えるなら距離も同じ", "距離の比 ＝ 直径の比", "同じ大きさに見える天体は、距離の比と、直径の比が、等しくなります。"),
                ("黒点の移動は地球の自転", "黒点の移動は太陽の自転", "太陽の像が動くのは、地球の自転。黒点が動くのは、太陽の自転です。")]
        self.say("最後に、よくある間違いを、確かめましょう。")
        self.play(FadeIn(hdr), run_time=0.6)
        self.sync(0.2)
        allm = []
        for i, (ng, ok, sy) in enumerate(rows):
            y = 1.7 - i * 0.8
            tn = T(ng, th.SIZE_BODY, th.TEXT).move_to(v3(XL, y))
            to = T(ok, th.SIZE_BODY, th.OK).move_to(v3(XR, y))
            bar = Line(v3(XL - tn.width / 2, y), v3(XL + tn.width / 2, y), color=th.NG, stroke_width=5)
            bar.qa_allow = True
            self.say(sy)
            self.play(FadeIn(tn, shift=UP * 0.15), run_time=0.5)
            self.play(Create(bar), FadeIn(to, shift=UP * 0.15), run_time=0.6)
            allm += [tn, to, bar]
            self.sync(0.3)
        self.play(FadeOut(hdr), *[FadeOut(m) for m in allm], run_time=0.5)
        # ---------- まとめ（数値は model から）
        self.set_chip("まとめ　数値")
        items = [("金星の最大離角", f"約{P.BOOK_MAX_ELONG}°（接線で半月）"),
                 ("金星の公転周期", f"{float(P.VENUS_PERIOD)}年"),
                 ("地球の自転", "15°／時間（360°÷24時間）"),
                 ("太陽の自転", f"約{P.SUN_ROTATION_DAYS:.0f}日で1周"),
                 ("太陽の表面", f"約{Tm['surface']}℃　黒点 約{Tm['sunspot']}℃"),
                 ("地球〜月の距離", "太陽の約1/400（直径も1/400）")]
        sayings = ["金星の最大離角は、約47度。接線の位置で、半月に見えます。",
                   "金星の公転周期は、0.62年です。",
                   "地球は、1時間に、15度、自転します。",
                   "太陽は、約27日で、1周自転します。",
                   "太陽の表面は、約6000度。黒点は、約4000度です。",
                   "月までの距離は、太陽までの、約400分の1です。"]
        self.say("最後に、大切な数値を、まとめます。")
        self.sync(0.2)
        ms = []
        for i, ((k, v), sy) in enumerate(zip(items, sayings)):
            y = 2.35 - i * 0.82
            a = T(k, th.SIZE_BODY, th.MUTED).move_to(v3(-3.9, y))
            b = T(v, th.SIZE_BODY, th.TEXT, weight="BOLD").move_to(v3(3.0, y))
            a.shift(RIGHT * (-6.8 - a.get_left()[0]))
            b.shift(RIGHT * (0.3 - b.get_left()[0]))
            self.say(sy)
            self.play(FadeIn(a, shift=UP * 0.12), FadeIn(b, shift=UP * 0.12), run_time=0.5)
            ms += [a, b]
            self.sync(0.3)
        self.say("これで、月・金星・太陽の問題は、おしまいです。しっかり見直して、試験に備えましょう。")
        self.sync(0.8)
        self.play(*[FadeOut(m) for m in ms], run_time=0.5)

from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Title, Tex, lines

class Demo(SciScene):
    def construct(self):
        self.chapter_card("物理 第1章", "仕事と仕事率", "今日のゴール：仕事の求め方を式で言えること", narration="では、仕事について、一緒に見ていきましょう。")
        title = Title("仕事の求め方")
        self.play(FadeIn(title))
        f = Tex(r"W = F \times s", 60).move_to([0, 1.2, 0])
        lab = T("仕事[J] ＝ 力[N] × 距離[m]", th.SIZE_BODY).next_to(f, DOWN, buff=0.4)
        self.say("仕事は、力の大きさと、力の向きに動いた距離の積です。")
        self.play(Write(f), run_time=1.2)
        self.play(FadeIn(lab, shift=UP*0.2), run_time=0.8)
        self.sync()
        box = Rectangle(width=2, height=1.2, color=th.MUTED).move_to([-3, -1.2, 0])
        arr = Arrow(box.get_right(), box.get_right()+RIGHT*2.5, color=th.FORCE, buff=0)
        fl = T("力 F", th.SIZE_NOTE, th.FORCE).next_to(arr, UP, buff=0.1)
        self.say("たとえば、二ニュートンの力で、三メートル動かすと、六ジュールです。", reading="たとえば、2ニュートンの力で、3メートル動かすと、6ジュールです。")
        self.play(Create(box), GrowArrow(arr), FadeIn(fl))
        self.play(box.animate.shift(RIGHT*3), arr.animate.shift(RIGHT*3), fl.animate.shift(RIGHT*3), run_time=2)
        self.sync()
        self.think(5, prompt="では、五ニュートンで四メートルなら、どうでしょう。")
        self.speak("答えは、二十ジュールです。", reading="答えは、20ジュールです。")

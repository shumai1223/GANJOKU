"""章1(2/4)：練習問題1 南の空の星の年周運動（p.185）。オリオン座。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

CEN = (3.6, 0.55)


def moving(panel, tracker, color=th.TEXT):
    """時角 tracker[°]（西が正）のオリオン座を毎フレーム描く"""
    return always_redraw(lambda: panel.const_at_hour_angle("Ori", tracker.get_value(), color))


def box_at(panel, H, label):
    cx, cy = panel.center_of("Ori", H)
    b = DashedVMobject(Rectangle(width=1.25, height=1.6, stroke_color=th.MUTED, stroke_width=2.5).move_to(pt(cx, cy)), num_dashes=24)
    t = T(label, th.SIZE_NOTE, th.MUTED, weight="BOLD").move_to(pt(cx, cy + 1.2))
    return VGroup(b, t)


class ProbsX1P185A(AstroScene):
    def construct(self):
        sp = SkyPanel(center=CEN, size=(6.2, 3.6), az_span=75.0, alt_max=75.0)
        boxes = VGroup(box_at(sp, -30, "A"), box_at(sp, 30, "B"))
        ori0 = sp.const_at_hour_angle("Ori", 0.0)
        fig = VGroup(sp.frame, boxes, ori0)
        K, pg = "練習問題1", "p.185"
        self.ask(K, pg, ["南の空のオリオン座を観察。", "図はある日の21時の位置。", "(1) 次のとき、どの位置か。", "　　ア Aの付近　イ 図と同じ", "　　ウ Bの付近", "　① 1か月後の21時", "　② 1か月前の23時"],
                 fig=fig, narr=["練習問題1。南の空のオリオン座を観察しました。", "図は、ある日の21時の位置です。", "1か月後の21時と、1か月前の23時には、どこに見えるでしょうか。"],
                 think=7, recap=["(1) ① 1か月後の21時", "　 ② 1か月前の23時", "　ア A　イ 同じ　ウ B"])
        self.push(T("星は 1か月で 30° 西へ", th.SIZE_BODY, th.TEXT), "同じ時刻なら、星は、一か月で三十度、西へ動きます。")
        self.push(T("星は 1時間で 15° 西へ", th.SIZE_BODY, th.TEXT), "同じ日なら、一時間で十五度、西へ動きます。")
        # ①
        h1 = ValueTracker(0.0)
        self.track("ori_H1", h1, "inc")
        m1 = moving(sp, h1, th.OK)
        self.add(m1)
        self.add_q(m1)
        self.push(T("① 1か月後 ＝ 西へ 30°", th.SIZE_BODY, th.OK), "一つ目。一か月後ですから、西へ三十度。")
        self.say("図の、Bの付近です。")
        self.play(h1.animate.set_value(30.0), run_time=2.0)
        self.sync(0.3)
        m1.clear_updaters()
        self.drop(m1)
        # ②
        self.sub(["② 1か月前の23時"])
        gl = sp.const_at_hour_angle("Ori", -30.0, th.WARN)
        self.add_q(gl)
        self.push(T("② 1か月前 ＝ 東へ 30°（A）", th.SIZE_BODY, th.WARN), "二つ目。一か月前の二十一時は、東へ三十度の、Aの位置です。")
        self.play(FadeIn(gl), run_time=0.6)
        self.sync(0.1)
        self.push(T("23時は 21時の 2時間後", th.SIZE_BODY, th.TEXT), "二十三時は、二十一時の、二時間後です。")
        self.push(T("2時間 × 15° ＝ 西へ 30°", th.SIZE_BODY, th.OK), "二時間で十五度かける二で、西へ三十度。Aから、もとの位置へ戻ります。")
        h2 = ValueTracker(-30.0)
        self.track("ori_H2", h2, "inc")
        m2 = moving(sp, h2, th.OK)
        self.add(m2)
        self.add_q(m2)
        self.remove(gl)
        self._q_objs.remove(gl)
        self.play(h2.animate.set_value(0.0), run_time=2.0)
        self.sync(0.3)
        m2.clear_updaters()
        self.finish("答え  ① ウ（B）  ② イ（同じ位置）", "答えは、一つ目がウ、二つ目がイです。")
        # (2)
        self.sub(["(2) 南中する時刻は、だんだん", "（ア 早く　イ 遅く）なる。", "同じ時刻の位置は、", "（ア 東から西　イ 西から東）へ動く。"],
                 narr="次は、二問目です。南中する時刻と、同じ時刻の位置の動きを、選びましょう。", think=5,
                 prompt="考えてみましょう。")
        self.push(T("1か月で 30° ÷ 15° ＝ 2 時間", th.SIZE_BODY, th.TEXT), "一か月たつと、星は三十度西へ動いています。三十度は、二時間ぶんです。")
        self.push(T("2時間 早く 南中する → ア", th.SIZE_BODY, th.OK), "つまり、南中する時刻は、二時間ずつ早くなります。")
        self.push(T("位置は 東 → 西 → ア", th.SIZE_BODY, th.OK), "同じ時刻に見える位置は、東から西へ動いていきます。")
        self.finish("答え  ① ア  ② ア", "答えは、どちらもアです。")
        # (3)
        ring = zodiac_ring(P.ARR_186, {"今": 150.0}, center=(3.6, 0.15), orbit_arrow=False)
        self.sub(["(3) 同じ時刻に見える星座の位置が", "変わるのは、なぜか。"], narr="最後の三問目。同じ時刻に見える星座の位置が変わるのは、なぜでしょうか。",
                 think=5, prompt="考えてみましょう。")
        self.play(FadeOut(fig), FadeOut(m2), run_time=0.4)
        self._q_objs.remove(m2)
        self.play(FadeIn(ring.group), run_time=0.6)
        self._q_objs.remove(fig)
        self.add_q(ring.group)
        th_e = ValueTracker(150.0)
        self.track("earth_theta", th_e, "inc")
        star_a = 105.0
        star = Dot(ring.at(star_a, "star"), radius=0.1, color=th.SUN)
        stl = T("星", th.SIZE_NOTE, th.SUN).move_to(ring.at(star_a, "star") + pt(0.3, -0.26))
        ring.earth["今"].tag.set_opacity(0)
        ed = always_redraw(lambda: Circle(radius=0.14, stroke_color=th.BG, stroke_width=2, fill_color=th.EARTH, fill_opacity=1).move_to(ring.at(th_e.get_value())))
        ring.earth["今"].dot.set_opacity(0)

        def south_arrow():
            e = th_e.get_value()
            a = math.radians(e + 15 * (21 - 24))
            p0 = ring.at(e)
            return Arrow(p0, p0 + 0.85 * np.array([math.cos(a), math.sin(a), 0]), buff=0, color=th.OK, stroke_width=5,
                         max_tip_length_to_length_ratio=0.35)
        sa = always_redraw(south_arrow)
        sline = always_redraw(lambda: DashedLine(ring.at(th_e.get_value()), ring.at(star_a, "star"), color=th.SUN, stroke_width=3))
        sname = always_redraw(lambda: T("南", th.SIZE_NOTE, th.OK, weight="BOLD").move_to(
            ring.at(th_e.get_value()) + 0.45 * np.array([math.cos(math.radians(th_e.get_value() - 45)), math.sin(math.radians(th_e.get_value() - 45)), 0])
            + 0.3 * np.array([math.cos(math.radians(th_e.get_value() + 45)), math.sin(math.radians(th_e.get_value() + 45)), 0])))
        self.add(ed, sa, sline, sname)
        self.add_q(ed, sa, sline, sname, star, stl)
        self.play(FadeIn(star), FadeIn(stl), run_time=0.5)
        self.push(T("地球が公転する", th.SIZE_BODY, th.EARTH), "答えは、地球が、太陽のまわりを公転しているからです。")
        self.say("二十一時に南を向く向きは、地球が動くと、反時計回りにずれます。")
        self.play(th_e.animate.set_value(180.0), run_time=3.0)
        self.sync(0.2)
        self.push(T("南の向きがずれる → 星は西へ", th.SIZE_BODY, th.OK), "そのため、星は、南から見て西へ、ずれて見えるのです。")
        self.finish("答え  地球が公転しているから", "答えは、地球が公転しているから、です。")
        for m in (ed, sa, sline, sname):
            m.clear_updaters()
        self.clear_q()

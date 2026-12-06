"""章3(2/4)：課題27 問2（北の空のカシオペヤ座）・問3（南の空のオリオン座）（p.188）。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro_prob_x1 as P

CEN = (3.6, 0.4)
ANS2, ANS3 = P.k27_2(), P.k27_3()


class ProbsX1K27B(AstroScene):
    def construct(self):
        K, pg = "課題27", "p.188"
        # ---- 問2
        marks = {("21時" if n.startswith("上") else n): (-v) % 360.0 for n, v in P.CAS_PSI.items()}
        g, cas, labs = cas_wheel(CEN, marks=marks)
        fig = VGroup(g, T("11月29日 午後9時のカシオペヤ座の位置", th.SIZE_NOTE, th.MUTED).move_to(pt(CEN[0], CEN[1] - 2.7 + 0.05)))
        self.ask(K + " 問2", pg, ["図は北の空のカシオペヤ座と", "北極星の位置（模式図）。", "(1) 11月29日、Gの位置に見られる", "　　のは何時ごろか。", "(2) 2月28日午前0時の位置を", "　　A〜Gから選べ。"],
                 fig=fig, narr=["問2。図は、北の空に見える、カシオペヤ座と北極星の位置を、模式的に表したものです。",
                                "1つ目。11月29日に、カシオペヤ座がGの位置に見られるのは、何時ごろでしょうか。",
                                "2つ目。2月28日の午前0時に見られる位置を、AからGから選びなさい。"],
                 think=7, recap=["(1) 11月29日、Gの位置に", "　　見られるのは何時ごろか。"])
        self.push(T("21時の位置から G は 時計回りに 45°", th.SIZE_NOTE, th.TEXT), "図の上が、21時の位置です。Gは、そこから、時計回りに、45°の位置です。")
        self.push(T("星は反時計回り → 時計回りは「前」", th.SIZE_NOTE, th.TEXT), "星は反時計回りに回りますから、時計回りは、時間をさかのぼる向きです。")
        t1 = ValueTracker(0.0)
        self.track("cas_k27_1", t1, "dec")
        m1 = always_redraw(lambda: polar_cas(CEN, 0.052, 0.0 - t1.get_value(), th.OK, 3.5))
        self.add(m1)
        self.add_q(m1)
        self.say("21時の位置から、時計回りに45°動かします。")
        self.play(t1.animate.set_value(-45.0), run_time=2.2)
        self.sync(0.2)
        m1.clear_updaters()
        self.play(labs["G"].animate.set_color(th.OK), run_time=0.4)
        self.push(T("45° ÷ 15°/時間 ＝ 3 時間前", th.SIZE_BODY, th.OK, weight="BOLD"), "45°を、1時間15°でわって、3時間前です。")
        self.finish(f"答え  (1) {ANS2['1']:.0f}時ごろ", "21時の3時間前ですから、答えは、18時ごろです。")
        # (2)
        self.drop(m1)
        self.play(labs["G"].animate.set_color(th.WARN), run_time=0.3)
        self.sub(["(2) 2月28日午前0時の", "　　位置は A〜G のどれか。"], narr="次は、二つ目です。2月28日の、午前0時の位置です。", think=5, prompt="考えてみましょう。")
        self.push(T("11月29日 → 2月28日 ＝ 3か月後", th.SIZE_BODY, th.TEXT), "11月29日から、2月28日は、3か月後です。")
        self.push(T("3か月 × 30° ＝ 反時計回りに 90°", th.SIZE_BODY, th.TEXT), "3か月で、30°かける3で、反時計回りに90°。")
        t2 = ValueTracker(0.0)
        self.track("cas_k27_2", t2, "inc")
        m2 = always_redraw(lambda: polar_cas(CEN, 0.052, 0.0 - t2.get_value(), th.HINT, 3.5))
        self.add(m2)
        self.add_q(m2)
        self.say("21時のまま、3か月たつと、反時計回りに90°です。")
        self.play(t2.animate.set_value(90.0), run_time=2.0)
        self.sync(0.2)
        self.push(T("21時 → 0時 ＝ 3時間後 ＝ 45°", th.SIZE_BODY, th.TEXT), "21時から0時は、3時間後。15°かける3で、さらに反時計回りに45°。")
        self.say("合わせて、反時計回りに135°。Cの位置です。")
        self.play(t2.animate.set_value(135.0), run_time=2.0)
        self.sync(0.2)
        m2.clear_updaters()
        self.play(labs[ANS2["2"]].animate.set_color(th.OK), run_time=0.4)
        self.finish(f"答え  (2) {ANS2['2']}", f"答えは、{ANS2['2']}です。")
        # ---- 問3
        self.drop(m2)
        sp = SkyPanel(center=(3.6, 0.45), size=(6.6, 4.5), az_span=95.0, alt_max=62.0)
        g3 = VGroup(sp.frame)
        for nm, h in P.ORI_POS.items():
            g3.add(sp.const_at_hour_angle("Ori", h, th.TEXT))
            g3.add(T(nm, th.SIZE_NOTE, th.WARN, weight="BOLD").move_to(pt(sp.center_of("Ori", h)[0], 2.4)))
        self.clear_q()
        self.ask(K + " 問3", pg, ["図は12月10日20時から翌4時まで", "2時間ごとのオリオン座。Cは南中。", "(1) 2か月後の2月10日18時の", "　　位置をA〜Eから選べ。", "(2) 図の日から約何か月後か。", "　① 20時にEの位置　② 0時に真西"],
                 fig=g3, narr=["問3。図は、12月10日の午後8時から、翌日の午前4時まで、2時間ごとに観測した、オリオン座の位置です。Cは、オリオン座が南中した位置です。",
                               "1つ目。2か月後の2月10日の、午後6時に見られるオリオン座の位置を、AからEから選びなさい。",
                               "2つ目。図の日から、およそ何か月後か。20時にEの位置に見える。午前0時に真西に沈む。"],
                 think=8, recap=["(1) 2か月後の2月10日18時の", "　　位置はA〜Eのどれか。"])
        self.push(T("A は 12/10 の 20時（C の 4時間前）", th.SIZE_NOTE, th.TEXT), "Aは、12月10日の20時の位置です。2時間ごとに、30°ずつ西へ進みます。")
        self.push(T("2か月後 ＝ 西へ 30°×2 ＝ 60°", th.SIZE_BODY, th.TEXT), "2か月後の同じ時刻は、西へ60°進んだ位置です。")
        t3 = ValueTracker(P.ORI_POS["A"])
        self.track("ori_k27_a", t3, "inc")
        m3 = always_redraw(lambda: sp.const_at_hour_angle("Ori", t3.get_value(), th.OK))
        self.add(m3)
        self.add_q(m3)
        self.say("Aから、西へ60°動かします。")
        self.play(t3.animate.set_value(P.ORI_POS["A"] + 60.0), run_time=2.0)
        self.sync(0.2)
        m3.clear_updaters()
        t3b = ValueTracker(P.ORI_POS["A"] + 60.0)
        self.track("ori_k27_b", t3b, "dec")
        m3b = always_redraw(lambda: sp.const_at_hour_angle("Ori", t3b.get_value(), th.HINT))
        self.remove(m3)
        self.add(m3b)
        self.add_q(m3b)
        self.push(T("18時 ＝ 20時の 2時間前 ＝ 東へ 30°", th.SIZE_NOTE, th.TEXT), "18時は、20時の2時間前。15°かける2で、東へ30°戻します。")
        self.play(t3b.animate.set_value(P.ORI_POS["A"] + 60.0 - 30.0), run_time=2.0)
        self.sync(0.2)
        m3b.clear_updaters()
        self.finish(f"答え  (1) {ANS3['1']}", f"答えは、{ANS3['1']}です。")
        # (2)
        self.drop(m3b)
        self.sub(["(2) ① 20時にEの位置に", "　　見えるのは約何か月後か。", "　② 0時に真西に沈むのは？"], narr="次は、二つ目です。20時にEの位置、午前0時に真西に沈むのは、何か月後でしょうか。", think=6, prompt="考えてみましょう。")
        self.push(T("① A→E ＝ 120° ＝ 30°×4 → 4か月後", th.SIZE_NOTE, th.OK), "一つ目。Aから、Eまでは、120°。30°で1か月ですから、4か月後です。")
        t4 = ValueTracker(P.ORI_POS["A"])
        self.track("ori_k27_c", t4, "inc")
        m4 = always_redraw(lambda: sp.const_at_hour_angle("Ori", t4.get_value(), th.OK))
        self.add(m4)
        self.add_q(m4)
        self.play(t4.animate.set_value(P.ORI_POS["E"]), run_time=2.5)
        m4.clear_updaters()
        self.drop(m4)
        self.push(T("② 0時は C（南中）→ 真西まで 90°", th.SIZE_NOTE, th.OK), "二つ目。0時は、Cで南中。真西までは、90°です。")
        t5 = ValueTracker(P.ORI_POS["C"])
        self.track("ori_k27_d", t5, "inc")
        m5 = always_redraw(lambda: sp.const_at_hour_angle("Ori", t5.get_value(), th.HINT))
        self.add(m5)
        self.add_q(m5)
        self.play(t5.animate.set_value(90.0), run_time=2.5)
        m5.clear_updaters()
        self.push(T("90° ÷ 30°/月 ＝ 3 か月後", th.SIZE_BODY, th.OK, weight="BOLD"), "90°を、1か月30°でわって、3か月後です。")
        self.finish(f"答え  (2) ① {ANS3['2_1']:.0f}か月後  ② {ANS3['2_2']:.0f}か月後", "答えは、一つ目が4か月後、二つ目が3か月後です。")
        self.clear_q()

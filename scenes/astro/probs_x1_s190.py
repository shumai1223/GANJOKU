"""章4「季節と地軸の問題」(1/6)：p.190 の解説（太陽の1日の動きと季節の変化）▼1〜▼5。"""
from manim import *
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from lib.astro2d_flow_x1 import AstroScene
from model import astro as A
from model import astro_prob_x1 as P

LAT = A.LAT_JAPAN
DEC = {"夏至": A.EPS, "春分・秋分": 0.0, "冬至": -A.EPS}
COL = {"夏至": th.SUN, "春分・秋分": th.OK, "冬至": th.HINT}


class ProbsX1S190(AstroScene):
    def construct(self):
        self.open_chapter("天体　問題解説 4", "季節と地軸の問題", "ゴール：季節と地軸の傾きを図で読む",
                          "南中高度 ＝ 90° － 緯度 ＋ 太陽の赤緯",
                          narration="次は、季節の変化と、地軸の傾きです。まず、教科書の解説ページから確認します。",
                          narr_rule="ルールはこの一行です。南中高度は、90°ひく緯度、たす太陽の赤緯です。")
        # ---------- ▼1 太陽の日周運動の変化（北緯36°）
        hv = HemiView(center=(3.95, -0.3), R=2.5, el=22.0)
        paths = {k: hv.path(d, COL[k], 5) for k, d in DEC.items()}
        culm = {k: A.culmination_altitude(LAT, d) for k, d in DEC.items()}
        fig = VGroup(hv.base(), hv.dir_labels())
        self.ask("解説 ▼1", "p.190", ["▼1 太陽の日周運動の変化（北緯36°）", "透明半球に道すじを描く。"],
                 fig=fig, narr=["解説、図1。北緯36度での、太陽の日周運動の変化です。", "透明半球に、日の出から日の入りまでの道すじを、季節ごとに描いてみます。"], think=0)
        items = []
        for k in ("夏至", "春分・秋分", "冬至"):
            ln = paths[k]
            mp = hv.point(DEC[k], 0.0)
            lab = T(f"{k.replace('春分・秋分', '春秋分')} {culm[k]:.1f}°", th.SIZE_NOTE, COL[k], weight="BOLD")
            lab.move_to(pt(1.55, {"夏至": 2.55, "春分・秋分": 1.95, "冬至": 1.35}[k]))
            dot = Dot(mp, radius=0.09, color=COL[k])
            lead = Line(lab.get_right() + pt(0.12, 0), mp + (lab.get_right() + pt(0.12, 0) - mp) / np.linalg.norm(lab.get_right() + pt(0.12, 0) - mp) * 0.12,
                        color=COL[k], stroke_width=2.5)
            self.add_q(ln, lab, dot, lead)
            self.say({"夏至": "夏至の日の道すじは、いちばん高く、南中高度は77.4度です。",
                      "春分・秋分": "春分と秋分は、そのまん中で、南中高度は54度です。",
                      "冬至": "冬至の日は、いちばん低く、南中高度は30.6度です。"}[k])
            self.play(Create(ln), FadeIn(dot), FadeIn(lab), FadeIn(lead), run_time=2.0)
            self.sync(0.2)
        self.push(T("南中高度  夏至＞春秋分＞冬至", th.SIZE_BODY, th.OK, weight="BOLD"), "南中高度は、夏至にもっとも高く、冬至にもっとも低くなります。")
        self.push(T("夏至 77.4° = 90° − 36° ＋ 23.4°", th.SIZE_NOTE, th.TEXT), "計算は、90°ひく36°、たす23.4°で、77.4°。")
        self.sub(["日の出・日の入りの位置と昼の長さ"])
        self.push(T("日の出・日の入り：夏至は北寄り", th.SIZE_NOTE, th.TEXT), "日の出と日の入りの位置は、夏至は、真東真西より北寄り、冬至は南寄りです。")
        self.push(T("昼の長さ  夏至＞春秋分＞冬至", th.SIZE_NOTE, th.TEXT), "道すじの長さは、昼の長さです。夏至が最長で、冬至が最短です。")
        self.wait(0.4)
        # ---------- ▼2 南中高度の変化
        self.clear_q()
        ch = Chart(1.0, -1.55, 5.5, 3.9, (0, 365), (20.0, 80.0))
        frame = Rectangle(width=5.5, height=3.9, stroke_color=th.LINE, stroke_width=3, fill_color="#101A33", fill_opacity=1).move_to(pt(1.0 + 2.75, -1.55 + 1.95))
        grp = VGroup(frame)
        for v in (30, 50, 70):
            grp.add(Line(ch.p(0, v), ch.p(365, v), color=th.LINE, stroke_width=1.5, stroke_opacity=0.5),
                    T(f"{v}°", th.SIZE_NOTE, th.MUTED).move_to(ch.p(0, v) + pt(-0.45, 0)))
        st = 32                                   # 2月1日スタート
        pts = []
        for d in range(0, 366, 4):
            doy = (st + d - 1) % 365 + 1
            pts.append(ch.p(d, A.culmination_altitude(LAT, P.sun_dec_doy(doy))))
        curve = VMobject(stroke_color=th.SUN, stroke_width=5)
        curve.set_points_smoothly(pts)
        for mm in (2, 4, 6, 8, 10, 12):
            grp.add(T(f"{mm}", th.SIZE_NOTE, th.MUTED).move_to(ch.p(P.month_to_doy(mm, 15) - st, 20) + pt(0, -0.3)))
        grp.add(T("月", th.SIZE_NOTE, th.MUTED).move_to(ch.p(365, 20) + pt(0.35, -0.3)), T("南中高度", th.SIZE_NOTE, th.MUTED).move_to(ch.p(0, 80) + pt(0.55, 0.3)))
        marks = VGroup()
        for k, doy in (("夏至", P.EQ_DAY["夏至"]), ("冬至", P.EQ_DAY["冬至"]), ("春分", P.EQ_DAY["春分"]), ("秋分", P.EQ_DAY["秋分"])):
            x_ = (doy - st) % 365
            al = A.culmination_altitude(LAT, P.sun_dec_doy(doy))
            c_ = COL["春分・秋分" if "分" in k else k]
            marks.add(Dot(ch.p(x_, al), radius=0.09, color=c_), T(f"{k} {al:.1f}°" if "分" not in k else f"{k}", th.SIZE_NOTE, c_).move_to(ch.p(x_, al) + {"夏至": pt(0.0, 0.32), "冬至": pt(0.0, -0.36), "春分": pt(0.45, -0.32), "秋分": pt(-0.45, -0.32)}[k]))
        self.ask("解説 ▼2", "p.190", ["▼2 南中高度の変化", "　（北緯36°、1年）", "夏至にもっとも高く、", "冬至にもっとも低い。"],
                 fig=VGroup(grp), narr="図2。南中高度の、1年の変化です。", think=0)
        self.add_q(curve, marks)
        self.say("南中高度は、夏至の6月ごろに最大、冬至の12月ごろに最小になります。")
        self.play(Create(curve), run_time=3.0)
        self.play(FadeIn(marks), run_time=0.8)
        self.sync(0.2)
        self.push(T("最大 77.4°、最小 30.6°", th.SIZE_BODY, th.OK, weight="BOLD"), "最大は77.4°、最小は30.6°。春分と秋分は、そのまん中の54°です。")
        self.wait(0.4)
        # ---------- ▼3 昼の長さの変化
        self.clear_q()
        g3, ch3, rc, sc, _ = rise_set_chart(x0=0.9, y0=-1.6, w=5.5, h=3.9, show_period=False)
        self.ask("解説 ▼3", "p.190", ["▼3 昼と夜の長さの変化", "　（北緯36°）", "日の出〜日の入りが昼。", "夏至が最長、冬至が最短。"],
                 fig=g3, narr="図3。昼と夜の長さの変化です。日の出の時刻と、日の入りの時刻を、グラフにします。", think=0)
        self.say("日の出が早く、日の入りが遅い夏至が、昼がもっとも長い日です。")
        self.sync(0.2)
        dl = {k: A.day_length(LAT, d) for k, d in DEC.items()}
        self.push(T(f"夏至 昼 {dl['夏至']:.1f} 時間（約14.4）", th.SIZE_NOTE, th.SUN), "夏至の昼の長さは、約14時間半、夜は約9時間半です。")
        self.push(T(f"春秋分 昼 {dl['春分・秋分']:.0f} 時間", th.SIZE_NOTE, th.OK), "春分と秋分は、昼と夜が、ほぼ同じ12時間ずつです。")
        self.push(T(f"冬至 昼 {dl['冬至']:.1f} 時間（約9.6）", th.SIZE_NOTE, th.HINT), "冬至は、昼がもっとも短く、約9時間半。夜が長くなります。")
        self.wait(0.4)
        # ---------- ▼4 棒のかげ
        self.clear_q()
        sg, to_s = shadow_view(center=(3.6, 0.4), scale=1.5, half=(3.25, 2.3), pole_dx=-1.45)
        trs = {}
        for k, d in DEC.items():
            tr = P.shadow_trace(d, LAT, [10 + 0.5 * i for i in range(9)])
            pts_ = [to_s(*q) for h_, q in tr if q]
            trs[k] = poly(pts_, COL[k], 5)
        self.ask("解説 ▼4", "p.190", ["▼4 棒のかげの動き", "　で太陽の動きを調べる。", "かげは西から東へ動く。", "南中時、かげは最も短い。"],
                 fig=sg, narr="図4。棒のかげの動きで、太陽の動きを調べます。かげの先の動きを、午前10時から午後2時まで、記録します。", think=0)
        for k in ("冬至", "春分・秋分", "夏至"):
            tx = {"冬至": "冬至 かげは長く、南にふくらむ曲線", "春分・秋分": "春分・秋分 直線", "夏至": "夏至 かげは短く、北にふくらむ曲線"}[k]
            lab = T(k.replace("春分・秋分", "春秋分"), th.SIZE_NOTE, COL[k], weight="BOLD").move_to(pt(*{"冬至": (5.95, 1.3), "春分・秋分": (4.05, 1.3), "夏至": (2.8, 1.6)}[k]))
            self.add_q(trs[k], lab)
            self.say({"冬至": "冬至は、かげが長く、先の軌跡は、南にふくらみます。", "春分・秋分": "春分と秋分は、かげの先が、直線になります。", "夏至": "夏至は、かげが短く、軌跡は、北にふくらみます。"}[k])
            self.play(Create(trs[k]), FadeIn(lab), run_time=2.0)
            self.sync(0.2)
        self.push(T("かげは 西 → 東、南中で最短", th.SIZE_BODY, th.OK, weight="BOLD"), "かげは、西から東へ動き、太陽が南中したとき、いちばん短くなります。")
        self.wait(0.4)
        # ---------- ▼5 光の当たる角度
        self.clear_q()
        f5 = VGroup()
        ground_y = -1.4
        for i, (ang, nm, col) in enumerate(((90.0, "90°（真上から）", th.OK), (40.0, "40°（ななめ）", th.WARN))):
            x0 = 0.4 + i * 3.3
            f5.add(Line(pt(x0, ground_y), pt(x0 + 3.1, ground_y), color=th.LINE, stroke_width=5))
            width = 1.3
            L = width / math.sin(math.radians(ang))
            a = math.radians(ang)
            d = np.array([math.cos(a), -math.sin(a), 0.0])        # 光の進行方向（右下へ。真上からは真下へ）
            if ang > 89:
                d = np.array([0.0, -1.0, 0.0])
            xc = x0 + (1.55 if i == 0 else 2.1)
            hit0 = np.array([xc - L / 2, ground_y, 0.0])
            hit1 = np.array([xc + L / 2, ground_y, 0.0])
            for hp in (hit0, hit1, (hit0 + hit1) / 2):
                f5.add(Arrow(hp - d * 2.4, hp, buff=0.0, color=th.SUN, stroke_width=4, max_tip_length_to_length_ratio=0.15))
            f5.add(Line(hit0 + pt(0, -0.12), hit1 + pt(0, -0.12), color=col, stroke_width=8))
            f5.add(T(nm, th.SIZE_NOTE, col, weight="BOLD").move_to(pt(x0 + 1.55, ground_y - 0.55)))
        self.ask("解説 ▼5", "p.190", ["▼5 太陽の光の当たる角度", "光が地面に90°に近いほど、", "一定の面積に受ける光の量が", "多くなり、温度上昇が大きい。"],
                 fig=f5, narr="図5。太陽の光の当たる角度の、ちがいです。", think=0)
        self.say("同じ幅の光でも、ななめに当たると、広い面積に広がり、一定の面積あたりの光の量は少なくなります。")
        self.sync(0.3)
        self.push(T("夏：高度が高い → 光の量が多い", th.SIZE_NOTE, th.SUN), "夏は、南中高度が高く、昼も長いので、受ける光の量が多く、気温が高くなります。")
        self.finish("南中高度が高い → 光の量 多い → 気温 高い", "このつながりを、覚えておきましょう。")
        self.clear_q()

"""滑車の図（定滑車・動滑車・組合せ滑車）。ひもの長さが保存されるように幾何から作り、
「物体が s 上がると、ひもの自由端は n×s 下がる」を図の上で実際に確かめられる。

Rig(kind, n)   kind: "fixed"（定滑車1個）／"movable"（動滑車1個＋定滑車1個、ひもは天井に固定）
                     "same"（ひも1本・動滑車 n 個＋定滑車 n 個。課題19①／問3図1）
                     "separate"（動滑車 n 個にそれぞれ別のひも。課題19②／問3図2）
  rig.s      ValueTracker: 物体が上がった量（図の単位）。self.track("lift", rig.s, "inc") で単調性を検査
  rig.supports   物体を支えるひもの本数（= 引く距離が持ち上げる高さの何倍か）
  rig.free_drop(s)  自由端が下がった量（ひもの長さ保存から計算）
  rig.rope_lengths(s)  各ひもの全長（保存されることを tests/test_physics_lib.py で確認）
座標は rig 内部の局所座標（天井 y=0、下向き負）。描画では origin + scale×局所 に写す。
"""
import numpy as np
from manim import (VGroup, Line, Arc, Circle, Rectangle, Dot, ValueTracker, always_redraw, PI, UP, DOWN, LEFT, RIGHT)
from . import theme as th
from .text import T

R = 0.34                 # 滑車の半径（局所）
ROPE = "#D8C7A0"
ROPE_W = 5


class Rig:
    def __init__(self, kind, n=1, origin=(0.0, 0.0), scale=1.0, s_max=0.5, load_w=0.9, load_h=0.55, load_label="物体"):
        assert kind in ("fixed", "movable", "same", "separate")
        self.kind, self.n, self.scale = kind, n, scale
        self.origin = np.array([origin[0], origin[1], 0.0])
        self.s_max = s_max
        self.s = ValueTracker(0.0)
        self.lw, self.lh = load_w, load_h
        self._layout()
        self.dyn = always_redraw(self._draw)
        self.dyn.qa_skip = True
        self.load = self._make_load(load_label)

    # ------------------------------------------------------------------ 幾何
    def _layout(self):
        n, r = self.n, R
        k = self.kind
        if k == "fixed":
            self.yF = -0.85
            self.xF = 0.0
            self._y_load0 = -4.0
            self.load_x = -r
            self.supports = 1
        elif k == "movable":
            self.xM = -r - 0.1
            self.xF = self.xM + 2 * r
            self.yF = -0.95
            self.yM0 = -2.4
            self.load_x = self.xM
            self.supports = 2
        elif k == "same":
            self.x0 = 0.0
            self.xm = [self.x0 + r + 4 * r * i for i in range(n)]
            self.xf = [x + 2 * r for x in self.xm]
            self.yF = -0.95
            self.yM0 = -2.5
            self.load_x = (self.xm[0] + self.xm[-1]) / 2
            self.supports = 2 * n
        else:  # separate
            self.xk = [0.0 + r * i for i in range(n)]          # 動滑車 k（k=0 が物体を支える一番下）
            self.xF = self.xk[-1] + 2 * r
            self.yF = -0.95
            self.gap = 1.35
            bottom = -(1.9 + 0.95 * (n - 1))
            self.yk0 = [bottom + 0.95 * i for i in range(n)]        # i=0 が一番下（物体を支える）
            self.load_x = self.xk[0]
            self.supports = 2 ** n
        if k == "movable" or k == "same":
            self._y_load0 = self.yM0 - R - 0.25 - self.lh
        elif k == "separate":
            self._y_load0 = self.yk0[0] - R - 0.25 - self.lh
        else:
            pass

    def _ymov(self, i, s):
        """動滑車 i の中心の高さ（s は物体の上昇量）。separate では上の滑車ほど 2^i 倍動く"""
        if self.kind == "separate":
            return self.yk0[i] + s * 2 ** i
        return self.yM0 + s

    def segments(self, s):
        """(局所座標の) 直線 [(x, y0, y1, role)]、滑車 [(x, y, fixed)]、自由端 (x, y)、各ひもの長さ [..]"""
        r, n = R, self.n
        segs, pul = [], []
        lens = []
        if self.kind == "fixed":
            yL = self.y_load0 + s
            pul.append((self.xF, self.yF, True))
            segs.append((-r, self.yF, yL + self.lh + 0.0, "support"))
            L_other = (self.yF - (yL + self.lh)) + PI * r
            # 自由端: 全長 = 初期長さ（保存）
            L0 = (self.yF - (self.y_load0 + self.lh)) + PI * r + (self.yF - self.y_free0())
            yH = self.yF - (L0 - L_other)
            segs.append((r, self.yF, yH, "free"))
            lens.append(L_other + (self.yF - yH))
            free = (r, yH)
        elif self.kind == "movable":
            yM = self.yM0 + s
            pul += [(self.xM, yM, False), (self.xF, self.yF, True)]
            segs.append((self.xM - r, 0.0, yM, "support"))
            segs.append((self.xM + r, yM, self.yF, "support"))
            other = (0.0 - yM) + (self.yF - yM) + 2 * PI * r
            L0 = (0.0 - self.yM0) + (self.yF - self.yM0) + 2 * PI * r + (self.yF - self.y_free0())
            yH = self.yF - (L0 - other)
            segs.append((self.xF + r, self.yF, yH, "free"))
            lens.append(other + (self.yF - yH))
            free = (self.xF + r, yH)
        elif self.kind == "same":
            yM = self.yM0 + s
            for i in range(n):
                pul.append((self.xm[i], yM, False))
                pul.append((self.xf[i], self.yF, True))
            segs.append((self.xm[0] - r, 0.0, yM, "support"))
            other = 0.0 - yM + 2 * n * PI * r
            for i in range(n):
                segs.append((self.xm[i] + r, yM, self.yF, "support"))
                other += self.yF - yM
                if i < n - 1:
                    segs.append((self.xf[i] + r, self.yF, yM, "support"))
                    other += self.yF - yM
            L0 = self._same_len(self.yM0) + (self.yF - self.y_free0())
            yH = self.yF - (L0 - other)
            segs.append((self.xf[-1] + r, self.yF, yH, "free"))
            lens.append(other + (self.yF - yH))
            free = (self.xf[-1] + r, yH)
        else:
            ys = [self._ymov(i, s) for i in range(n)]
            hook = 0.0
            for i in range(n):
                pul.append((self.xk[i], ys[i], False))
                segs.append((self.xk[i] - r, 0.0, ys[i], "support" if i == 0 else "other"))
                if i < n - 1:
                    segs.append((self.xk[i] + r, ys[i], ys[i + 1] - r - hook, "support" if i == 0 else "other"))
                    lens.append((0.0 - ys[i]) + (ys[i + 1] - r - hook - ys[i]) + PI * r)
            pul.append((self.xF, self.yF, True))
            top = n - 1
            segs.append((self.xk[top] + r, ys[top], self.yF, "other"))
            other = (0.0 - ys[top]) + (self.yF - ys[top]) + 2 * PI * r
            ys0 = [self._ymov(i, 0.0) for i in range(n)]
            L0 = (0.0 - ys0[top]) + (self.yF - ys0[top]) + 2 * PI * r + (self.yF - self.y_free0())
            yH = self.yF - (L0 - other)
            segs.append((self.xF + r, self.yF, yH, "free"))
            lens.append(other + (self.yF - yH))
            free = (self.xF + r, yH)
        return segs, pul, free, lens

    def _same_len(self, yM):
        n, r = self.n, R
        L = 0.0 - yM + 2 * n * PI * r
        for i in range(n):
            L += self.yF - yM
            if i < n - 1:
                L += self.yF - yM
        return L

    def y_free0(self):
        """自由端の初期位置（局所）: 手の高さ"""
        return {"fixed": -3.4, "movable": -3.2, "same": -3.4, "separate": -3.4}[self.kind]

    def rope_lengths(self, s):
        return self.segments(s)[3]

    def free_drop(self, s):
        return self.y_free0() - self.segments(s)[2][1]

    # ------------------------------------------------------------------ 描画
    def P(self, x, y):
        return self.origin + self.scale * np.array([x, y, 0.0])

    def _draw(self):
        s = self.s.get_value()
        segs, pul, free, _ = self.segments(s)
        g = VGroup()
        sw = ROPE_W * max(self.scale, 0.8)
        for x, y0, y1, role in segs:
            col = ROPE
            g.add(Line(self.P(x, y0), self.P(x, y1), stroke_width=sw, color=col))
        for x, y, fixed in pul:
            c = Circle(radius=R * self.scale, stroke_color=th.LINE, stroke_width=4, fill_color=th.PANEL, fill_opacity=1)
            c.move_to(self.P(x, y))
            g.add(c)
            g.add(Arc(radius=R * self.scale, start_angle=0 if fixed else PI, angle=PI, stroke_color=ROPE,
                      stroke_width=sw, arc_center=self.P(x, y)))
            g.add(Dot(self.P(x, y), radius=0.05 * self.scale, color=th.LINE))
        for i in range(self.n if self.kind in ("same",) else 0):
            pass
        # 動滑車と物体のつなぎ（棒・フック）
        yM = None
        if self.kind == "movable":
            yM = self.yM0 + s
            g.add(Line(self.P(self.xM, yM), self.P(self.xM, self.y_load0 + s + self.lh), stroke_width=4, color=th.LINE))
        elif self.kind == "same":
            yM = self.yM0 + s
            g.add(Line(self.P(self.xm[0], yM), self.P(self.xm[-1], yM), stroke_width=6, color=th.LINE))
            g.add(Line(self.P(self.load_x, yM), self.P(self.load_x, self.y_load0 + s + self.lh), stroke_width=4, color=th.LINE))
        elif self.kind == "separate":
            ys = [self._ymov(i, s) for i in range(self.n)]
            g.add(Line(self.P(self.xk[0], ys[0]), self.P(self.xk[0], self.y_load0 + s + self.lh), stroke_width=4, color=th.LINE))
            for i in range(self.n - 1):
                g.add(Line(self.P(self.xk[i + 1], ys[i + 1] - R), self.P(self.xk[i + 1], ys[i + 1] - R - 0.0), stroke_width=1, color=th.LINE))
        # 自由端（手の位置）
        g.add(Dot(self.P(*free), radius=0.13 * max(self.scale, 0.8), color=th.FORCE))
        # 天井
        xs = [p[0] for p in pul] + [sg[0] for sg in segs]
        ceil = Line(self.P(min(xs) - 0.7, 0.0), self.P(max(xs) + 0.7, 0.0), stroke_width=8, color=th.LINE)
        g.add(ceil)
        return g

    def load_pos(self, s):
        return self.P(self.load_x, self.y_load0 + s + self.lh / 2)

    @property
    def y_load0(self):
        return self._y_load0

    @y_load0.setter
    def y_load0(self, v):
        self._y_load0 = v

    def _make_load(self, label):
        box = Rectangle(width=self.lw * self.scale, height=self.lh * self.scale, stroke_color=th.TEXT, stroke_width=4,
                        fill_color="#2A3552", fill_opacity=1)
        lab = T(label, th.SIZE_NOTE, th.TEXT)
        grp = VGroup(box, lab)
        lab.move_to(box)
        lab.qa_allow = True      # 箱の上の文字
        grp.move_to(self.load_pos(0))

        def upd(m):
            m.move_to(self.load_pos(self.s.get_value()))
        grp.add_updater(upd)
        return grp

    def group(self):
        return VGroup(self.dyn, self.load)

    def hand_pos(self):
        return self.P(*self.segments(self.s.get_value())[2])

    def support_marks(self):
        """物体を支えるひも（role=support）の中点（画面座標）のリスト。数えるための番号を付ける位置"""
        segs = self.segments(self.s.get_value())[0]
        return [self.P(x, (y0 + y1) / 2) for x, y0, y1, role in segs if role == "support"]

    def top_y(self):
        return self.P(0, 0)[1]


# ------------------------------------------------------------------ 力の矢印・ひもを数える印
def force_arrows(rig, W_N, F_N, scale, labels=True):
    """物体の重力 W（赤・下向き）と、手が引く力 F（黄・下向き）。長さは 値×scale に比例。物体・手に追従する。"""
    from .phys_fig import force_arrow
    w = always_redraw(lambda: force_arrow(rig.load_pos(rig.s.get_value()) + np.array([0, -rig.lh * rig.scale / 2, 0]), (0, -1, 0), W_N, scale, th.WEIGHT))
    f = always_redraw(lambda: force_arrow(rig.hand_pos(), (0, -1, 0), F_N, scale, th.FORCE))
    w.qa_skip = f.qa_skip = True
    out = [w, f]
    if labels:
        wl = T(f"重力 {W_N:g} N", th.SIZE_NOTE, th.WEIGHT)
        fl = T(f"手の力 {F_N:g} N", th.SIZE_NOTE, th.FORCE)
        wl.add_updater(lambda m: m.move_to(rig.load_pos(rig.s.get_value()) + np.array([-(rig.lw * rig.scale / 2 + 0.2 + m.width / 2), -rig.lh * rig.scale / 2 - 0.25, 0])))
        fl.add_updater(lambda m: m.move_to(rig.hand_pos() + np.array([0.2 + m.width / 2, -0.45, 0])))
        out += [wl, fl]
    return out


def count_marks(rig, color=th.HINT):
    """物体を支えるひもに番号を付ける（初期位置）。(線の強調, 番号ラベル) のリストを返す"""
    segs = rig.segments(0.0)[0]
    hl, labs = [], []
    n = 0
    for x, y0, y1, role in segs:
        if role != "support":
            continue
        n += 1
        hl.append(Line(rig.P(x, y0), rig.P(x, y1), stroke_width=9, color=color))
        mid = rig.P(x, (y0 + y1) / 2)
        lab = T(["①", "②", "③", "④", "⑤", "⑥"][n - 1], th.SIZE_NOTE + 6, color)
        lab.move_to(mid + np.array([-0.3, 0, 0]))
        labs.append(lab)
    return hl, labs

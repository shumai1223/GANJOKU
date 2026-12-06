"""力学的エネルギーの図: 運動の数値シミュレーション（経路上の保存力のみ）と、そこから描く棒グラフ・ボール。

PathSim(pts, g)  経路（折れ線の点列, 画面座標）に沿ってなめらかに（摩擦なし）運動するボールの
                 ニュートンの運動方程式  s'' = −g·dy/ds  を数値積分し、各時刻の位置・速度を配列にする。
                 at(t) → (x, y, vx, vy)、UK(t) → (位置E, 運動E) （単位質量あたり、位置E = g(y − y_base)、運動E = v²/2）
                 launch=True なら経路の終点で接線方向へ飛び出し、放物運動で最高点まで続ける。
位置E + 運動E = 一定 は、この数値積分の結果が満たす（tests/test_physics_lib.py で検査）。
"""
import numpy as np
from manim import (VGroup, Circle, Dot, Line, VMobject, Rectangle, ValueTracker, always_redraw, PI)
from . import theme as th
from .text import T


class PathSim:
    def __init__(self, pts, g=6.0, y_base=None, launch=False, dt=0.001, t_max=30.0, end_when="end"):
        P = np.asarray(pts, dtype=float)[:, :2]
        d = np.linalg.norm(np.diff(P, axis=0), axis=1)
        s = np.concatenate([[0.0], np.cumsum(d)])
        self.P, self.s, self.S = P, s, s[-1]
        self.g = g
        self.y_base = float(P[:, 1].min()) if y_base is None else y_base
        slope = np.diff(P[:, 1]) / np.where(d > 0, d, 1)          # dy/ds（区間ごと）
        tang = np.diff(P, axis=0) / np.where(d > 0, d, 1)[:, None]
        ts, rows = [0.0], []
        sc, v, t = 0.0, 0.0, 0.0
        i = 0
        x, y = P[0]
        rows.append((x, y, 0.0, 0.0))
        flying = False
        px = py = pvx = pvy = 0.0
        H = P[0, 1]
        while t < t_max:
            if not flying:
                i = min(int(np.searchsorted(s, sc, side="right") - 1), len(slope) - 1)
                a = -g * slope[i]
                v += a * dt
                sc += v * dt
                t += dt
                if sc >= self.S:
                    sc = self.S
                    if launch:
                        flying = True
                        px, py = P[-1]
                        pvx, pvy = tang[-1] * v
                    else:
                        i = len(slope) - 1
                        x, y = P[-1]
                        ts.append(t); rows.append((x, y, *(tang[i] * v)))
                        break
                elif v < 0.0 and t > 10 * dt:
                    # 向きが逆転 = 反対側の最高点で一瞬止まった（launch でない経路ではここで終わる）
                    xx, yy = P[i] + ((sc - s[i]) / (s[i + 1] - s[i])) * (P[i + 1] - P[i])
                    ts.append(t); rows.append((xx, yy, 0.0, 0.0))
                    break
                else:
                    i = min(int(np.searchsorted(s, sc, side="right") - 1), len(slope) - 1)
                    f = (sc - s[i]) / (s[i + 1] - s[i]) if s[i + 1] > s[i] else 0
                    x, y = P[i] + f * (P[i + 1] - P[i])
                    vx, vy = tang[i] * v
                    ts.append(t); rows.append((x, y, vx, vy))
            else:
                pvy -= g * dt
                px += pvx * dt
                py += pvy * dt
                t += dt
                ts.append(t); rows.append((px, py, pvx, pvy))
                if pvy <= 0:
                    break
        self.t = np.array(ts)
        self.R = np.array(rows)
        self.T = float(self.t[-1])

    def at(self, t):
        t = min(max(t, 0.0), self.T)
        return tuple(float(np.interp(t, self.t, self.R[:, k])) for k in range(4))

    def UK(self, t):
        x, y, vx, vy = self.at(t)
        return self.g * (y - self.y_base), 0.5 * (vx * vx + vy * vy)

    def E(self):
        """全エネルギー（出発点の位置エネルギー、運動エネルギー 0）"""
        return self.g * (self.P[0, 1] - self.y_base)

    def drift(self):
        """保存からのずれ（最大の相対誤差）"""
        e = self.R
        tot = self.g * (e[:, 1] - self.y_base) + 0.5 * (e[:, 2] ** 2 + e[:, 3] ** 2)
        return float(np.max(np.abs(tot - self.E())) / max(self.E(), 1e-9))


def smooth_path(fn, x0, x1, n=400):
    """高さ関数 y=fn(x) の経路の点列"""
    xs = np.linspace(x0, x1, n)
    return np.stack([xs, [fn(x) for x in xs]], 1)


def arc_path(pivot, L, th0, th1, n=300):
    """ふりこの円弧: 支点 pivot、糸の長さ L、角 th0 から th1 まで（鉛直下向きから測る, 右が正）"""
    ths = np.linspace(th0, th1, n)
    return np.stack([pivot[0] + L * np.sin(ths), pivot[1] - L * np.cos(ths)], 1)


def polyline_mob(pts, color=th.TEXT, width=6):
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    m.set_points_as_corners([[x, y, 0] for x, y in pts])
    return m


def ball(radius=0.2, color=th.WARN):
    return Circle(radius=radius, stroke_color=th.TEXT, stroke_width=3, fill_color=color, fill_opacity=1)


def drive(mob, sim, t_tracker, offset=(0.0, 0.0)):
    """tracker の値（時刻）に合わせて mob を sim の位置へ動かす"""
    def upd(m):
        x, y, _, _ = sim.at(t_tracker.get_value())
        m.move_to([x + offset[0], y + offset[1], 0])
    mob.add_updater(upd)
    upd(mob)
    return mob

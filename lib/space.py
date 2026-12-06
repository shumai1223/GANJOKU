"""Manim と OpenGL 3D 層をつなぐ。

SpaceStage … 1つの 3D 画面。ImageMobject（GL の描画結果）を背面に置き、その上に Manim の文字・図を重ねる。
  - カメラは「注視点まわりの球面座標」(az, el, dist, target) を ValueTracker で持つ → self.play(stage.az.animate...) で動かす。
  - 状態（公転角など）は呼び出し側のトラッカーを draw 関数が読む。時間依存の量は updater の dt で増やす（fps 不変）。
  - ラベル(world→画面)は stage.label() 。球の裏に隠れたら自動で消える（occluders に球を登録）。
"""
from __future__ import annotations
import math
import numpy as np
from manim import ImageMobject, ValueTracker, VGroup, RoundedRectangle, Rectangle, FadeIn, FadeOut, Line
from PIL import Image
from . import theme as th
from .text import T
from .gl3d import GL, Camera

_GL = None


def get_gl(w=1920, h=1080):
    global _GL
    if _GL is None or (_GL.w, _GL.h) != (w, h):
        _GL = GL(w, h)
    return _GL


class SpaceStage:
    def __init__(self, scene, draw, az=-90.0, el=35.0, dist=16.0, target=(0, 0, 0), fov=36.0, size=(1920, 1080),
                 z_index=-10, frame_w=th.FRAME_W, frame_h=th.FRAME_H, center=(0.0, 0.0), shift=(0.0, 0.0)):
        self.shift = shift
        self.scene = scene
        self.draw = draw                       # draw(gl, cam, stage)
        self.az, self.el, self.dist = ValueTracker(az), ValueTracker(el), ValueTracker(dist)
        self.tx, self.ty, self.tz = (ValueTracker(float(v)) for v in target)
        self.fov = fov
        self.size = size
        self.gl = get_gl(*size)
        self.occluders: list = []              # [(center_fn, radius)]
        self._last_key = None
        self._img = None
        self.view = ImageMobject(np.zeros((size[1], size[0], 4), np.uint8))
        self.view.set_height(frame_h * (size[1] / 1080.0) * (1080.0 / size[1]) if False else frame_h)
        self.view.stretch_to_fit_width(frame_w * (size[0] / 1920.0))
        self.view.stretch_to_fit_height(frame_h * (size[1] / 1080.0))
        self.view.move_to([center[0], center[1], 0])
        self.view.set_z_index(z_index)
        self.view.qa_skip = True
        self.view.add_updater(lambda m: self._refresh())
        self._center = center
        self._fw, self._fh = frame_w * (size[0] / 1920.0), frame_h * (size[1] / 1080.0)
        scene.add(self.view)
        self._refresh()

    # ---- カメラ ----
    def camera(self) -> Camera:
        az, el, d = math.radians(self.az.get_value()), math.radians(self.el.get_value()), self.dist.get_value()
        tgt = np.array([self.tx.get_value(), self.ty.get_value(), self.tz.get_value()])
        pos = tgt + d * np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
        return Camera(pos, tgt, (0, 0, 1), fov=self.fov, aspect=self.size[0] / self.size[1], shift=self.shift)

    def _key(self):
        return (round(self.az.get_value(), 5), round(self.el.get_value(), 5), round(self.dist.get_value(), 5),
                round(self.tx.get_value(), 5), round(self.ty.get_value(), 5), round(self.tz.get_value(), 5),
                getattr(self, "state_key", lambda: None)())

    def _refresh(self):
        key = self._key()
        if key != self._last_key or self._img is None:
            cam = self.camera()
            self.gl.begin(cam)
            self.draw(self.gl, cam, self)
            self._img = self.gl.end()
            self._last_key = key
            self.view.pixel_array = self._img

    # ---- world → Manim 座標（このステージの画面内） ----
    def to_screen(self, p):
        cam = self.camera()
        x, y, ok, w = cam.project1(p)
        sx = self._center[0] + x * self._fw / th.FRAME_W
        sy = self._center[1] + y * self._fh / th.FRAME_H
        return np.array([sx, sy, 0.0]), ok

    def occluded(self, p):
        cam = self.camera()
        o = cam.pos
        d = np.asarray(p, float) - o
        L = np.linalg.norm(d)
        d = d / L
        for cfn, r in self.occluders:
            c = np.asarray(cfn(), float)
            oc = o - c
            b = np.dot(oc, d)
            cc = np.dot(oc, oc) - r * r
            disc = b * b - cc
            if disc > 0:
                t = -b - math.sqrt(disc)
                if 0 < t < L - 1e-6:
                    return True
        return False

    def label(self, text: str, world, offset=(0.0, 0.0), px=th.SIZE_NOTE, color=th.TEXT, backing=True, hide_when_occluded=True):
        """3D の点に付くラベル。world は 3 点の配列か、それを返す関数。offset は Manim 単位の画面ずらし。"""
        from manim import VMobject
        t = T(text, px, color)
        bg = None
        grp = VGroup()
        if backing:
            bg = RoundedRectangle(corner_radius=0.08, width=t.width + 0.28, height=t.height + 0.18, stroke_width=0,
                                  fill_color="#000000", fill_opacity=0.55)
            bg.qa_skip = True
            grp.add(bg)
        grp.add(t)
        fn = world if callable(world) else (lambda w=world: w)

        def upd(m):
            p = np.asarray(fn(), float)
            s, ok = self.to_screen(p)
            s = s + np.array([offset[0], offset[1], 0.0])
            on_screen = abs(s[0]) < th.FRAME_W / 2 - 0.1 and abs(s[1]) < th.FRAME_H / 2 - 0.1
            vis = ok and on_screen and not (hide_when_occluded and self.occluded(p))
            m.move_to(s)
            op = 1.0 if vis else 0.0
            t.set_opacity(op)
            if bg is not None:
                bg.set_fill(opacity=0.55 * op)
        grp.add_updater(upd)
        upd(grp)
        grp.qa_stage_label = True
        return grp

    def remove(self):
        self.scene.remove(self.view)

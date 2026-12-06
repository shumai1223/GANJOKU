"""観測者の目線（地平座標）の 3D 画面。SpaceStage のカメラだけ差し替える。
az=向く方位[°]（北0・東90・南180・西270）, el=仰角[°]。"""
from __future__ import annotations
from .space import SpaceStage
from . import skyview as K


class SkyStage(SpaceStage):
    def __init__(self, scene, draw, az=180.0, el=21.0, fov=66.0, shift=(0.0, 0.0), **kw):
        super().__init__(scene, draw, az=az, el=el, dist=1.0, fov=fov, shift=shift, **kw)

    def camera(self):
        return K.view_camera(self.az.get_value(), self.el.get_value(), fov=self.fov, aspect=self.size[0] / self.size[1],
                             shift=self.shift)

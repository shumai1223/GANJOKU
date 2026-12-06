from manim import *
import numpy as np
from lib.base import SciScene
from lib import theme as th
from lib.text import T
from lib.space import SpaceStage
from lib.gl3d import *
from model import astro as A, skydata as S

class SpaceDemo(SciScene):
    def construct(self):
        phi = ValueTracker(0.0)
        self.track("phi", phi, "inc")
        spin = ValueTracker(0.0)
        self.track("spin", spin, "inc")
        d, mag, col = S.background_stars(5.5)
        sizes = S.star_size_px(mag); cols = col * np.clip((6.6 - mag) / 4.5, 0.25, 1)[:, None]
        tex = ROOT / "cache" / "earth_day.png"
        def draw(gl, cam, st):
            gl.stars(d, cols, sizes)
            gl.sphere((0, 0, 0), 1.0, "sun", color=(1.0, 0.82, 0.3))
            ep = A.earth_position(phi.get_value(), 4.0)
            th_ = np.linspace(0, 2*np.pi, 240)
            gl.polyline(np.c_[4*np.cos(th_), 4*np.sin(th_), 0*th_], color=(0.55, 0.65, 0.85), width=3, alpha=0.8)
            M = rot_from_z_to(A.axis_vector()) @ rot_z(spin.get_value())
            gl.sphere(ep, 0.8, "earth", model_rot=M, sun_dir=A.sun_dir_from_earth(phi.get_value()), texture=tex)
        st = SpaceStage(self, draw, az=-90, el=38, dist=15)
        st.state_key = lambda: (round(phi.get_value(), 5), round(spin.get_value(), 5))
        spin.add_updater(lambda m, dt: m.increment_value(360.0 / 6.0 * dt))     # deg/s（6秒で1回転）
        self.add(spin)
        lab = st.label("地球", lambda: A.earth_position(phi.get_value(), 4.0), offset=(0.0, 0.9))
        self.add(lab)
        self.play(phi.animate.set_value(phi.get_value() + 90), run_time=3, rate_func=smooth)
        self.play(phi.animate.set_value(phi.get_value() + 90), run_time=3, rate_func=smooth)

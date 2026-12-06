from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T, M, Tex
from lib.astro2d_x1 import *
from model import astro as A
from model import astro_prob_x1 as P


class GalleryX1(SciScene):
    def construct(self):
        # 1 ring 186
        r = zodiac_ring(P.ARR_186, P.EARTH_186)
        self.add(r.group)
        self.wait(0.5)
        self.clear()
        # 2 ring 184 with ellipse
        r = zodiac_ring(P.ARR_184, P.EARTH_184, orbit=(1.5, 0.7), star=(2.6, 1.3), lab=(3.1, 1.55))
        self.add(r.group)
        self.wait(0.5)
        self.clear()
        # 3 sky panel
        sp = SkyPanel()
        self.add(sp.frame, sp.const("Ori", 90 + 180))
        self.add(sp.const("Ori", 150, color=th.HINT))
        self.wait(0.5)
        self.clear()
        # 4 polar
        pc = polar_chart()
        self.add(pc.frame, pc.polaris, pc.cas(0), pc.dipper(90, color=th.HINT))
        self.wait(0.5)
        self.clear()
        # 5 hemi
        hv = HemiView()
        self.add(hv.base(), hv.dir_labels(), hv.path(23.4), hv.path(0, color=th.OK), hv.path(-23.4, color=th.HINT), hv.meridian(),
                 hv.hour_dots(0, [6, 9, 12, 15, 18]))
        self.wait(0.5)
        self.clear()
        # 6 earth section
        es = EarthSection(tilt_dir=+1, sun_side=-1)
        self.add(es.circle(), es.orbit_plane(), es.axis(), es.equator(), es.observer(), es.horizon(), es.zenith_line(), es.sun_rays(), es.ray_to_observer())
        self.wait(0.5)
        self.clear()
        # 7 chart
        g, ch, rc, sc, marks = rise_set_chart()
        self.add(g)
        self.wait(0.5)
        self.clear()
        # 8 shadow
        sg, ts = shadow_view()
        self.add(sg)
        tr = P.shadow_trace(-23.4)
        self.add(poly([ts(*q) for h,q in tr if q], th.WARN))
        self.wait(0.5)

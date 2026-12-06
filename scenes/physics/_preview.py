from manim import *
from lib.base import SciScene
from lib import theme as th
from lib.text import T
from lib.phys_pulley import Rig

class PrevRigs(SciScene):
    def construct(self):
        specs=[("fixed",1,-5.4),("movable",1,-2.4),("same",2,1.0),("separate",3,5.0)]
        for k,n,x in specs:
            r=Rig(k,n,origin=(x,3.0),scale=0.8)
            r.s.set_value(0.25)
            self.add(r.dyn, r.load)
        self.wait(0.1)

from lib.phys_mech import *
from lib.phys_fig import *
from lib.phys_energy import *
import model.physics as ph

class PrevMech(SciScene):
    def construct(self):
        inc = Incline(2.6, 1.5, origin=(-6.5, -2.0))
        self.add(inc, inc.block(0.5))
        lv = Lever(2, 0.5, origin=(-1.0,-1.5)); lv.tilt.set_value(lv.theta_for_lift(0.2))
        self.add(lv.group())
        wa = WheelAxle(20, 40, center=(4.5, 2.0)); wa.phi.set_value(0.6)
        self.add(wa.group())
        g = Graph((0,12),(0,5),[0,3,6,9,12],[0,1,2,3,4,5],"台車をはなした高さ [cm]","ものさしが動いた距離 [cm]",w=4.5,h=2.6)
        g.shift_(np.array([-5,1.5,0]))
        self.add(g, g.polyline([(0,0),(12,4)]))
        a = force_arrow([-1,2,0],[1,0,0],30)
        self.add(a, scale_key().shift(UP*2.8+LEFT*3))
        pe=PathSim(smooth_path(lambda x: 0.2*x*x,-2.5,2.5),g=6)
        bars=EnergyBars(lambda: pe.UK(1.2), pe.E(), h=2.2)
        bars.move_to([4.5,-1.2,0]); self.add(bars)
        self.wait(0.1)

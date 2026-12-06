from manim import *
from lib.chem_flow import ChemScene
from lib.chem_parts import *
from lib.chem_apparatus import *
from lib.chem_figs import *
from lib import theme as th
from lib.text import T, M


class C2Migrate(ChemScene):
    """なぜ色が広がるのか：イオンは、電圧をかけると反対の電気の極へ動く。"""

    def construct(self):
        self.title("イオンは、電極へ動く")
        rig = Rig(center=(0, 0.0), width=9.0, height=2.4, pole_left="cathode", label_inset=0.0)
        hs = swarm("H+", 3, rig, 0.35, rig.x_cathode(), scale=0.8)
        cs = swarm("Cl-", 3, rig, -0.35, rig.x_anode(), scale=0.8)
        self.say("陰極はマイナス、陽極はプラスの電気を持つ極です。左が陰極、右が陽極です。")
        self.play(FadeIn(rig.group), run_time=0.9)
        self.sync()
        self.add(hs, cs)
        self.say("水素イオンはプラスなので、マイナスの陰極へ引かれます。")
        self.play(move_anim(hs, rig.x_cathode(), rig.cx, run_time=3.0), run_time=3.0)
        self.sync()
        self.say("塩化物イオンはマイナスなので、プラスの陽極へ引かれます。")
        self.play(move_anim(cs, rig.x_anode(), rig.cx, run_time=3.0), run_time=3.0)
        self.sync()
        self.rule_screen(["陽イオン（＋）→ 陰極（−）へ", "陰イオン（−）→ 陽極（＋）へ"],
                         "プラスの陽イオンは陰極へ、マイナスの陰イオンは陽極へ動きます。", px=th.SIZE_BODY)


class C2Litmus(ChemScene):
    """練習3 の実験を、イオンの動きで説明する（実験1：塩酸、実験2：NaOH）。"""

    def construct(self):
        for exp, band, who, ttl in [(1, "塩酸", "塩酸", "塩酸"), (2, "水酸化ナトリウム水溶液", "水酸化ナトリウム水溶液", "NaOH水溶液")]:
            if self.mobjects:
                self.wipe()
            self.title(f"実験{exp}：{ttl}をしみこませる")
            rig = litmus_rig(center=(0, 0.0), width=9.6, height=3.0, strip_len=4.0, inset=0.0, band=band)
            ions, anims = litmus_run(rig, exp)
            self.say(f"硝酸カリウムのろ紙の中央に、{who}をしみこませます。上は赤、下は青のリトマス紙です。")
            self.play(FadeIn(rig.group), run_time=1.0)
            self.sync()
            if exp == 1:
                sd = "塩酸は、水素イオンと塩化物イオンに電離しています。電圧を加えましょう。"
            else:
                sd = "水酸化ナトリウムは、ナトリウムイオンと水酸化物イオンに電離しています。電圧を加えましょう。"
            self.say(sd)
            self.sync()
            for g in ions:
                self.add(g)
            if exp == 1:
                self.say("水素イオンは陰極へ、左へ進みます。通った所の青リトマス紙は、赤くなります。")
            else:
                self.say("水酸化物イオンは陽極へ、右へ進みます。通った所の赤リトマス紙は、青くなります。")
            self.play(*anims, run_time=3.2)
            self.sync()
            if exp == 1:
                self.say("変わったのは、陰極側の C です。酸性の正体の水素イオンが、動いたからです。")
                self.play(Indicate(rig.strips["C"], color=th.WARN, scale_factor=1.05), run_time=1.6)
            else:
                self.say("変わったのは、陽極側の B です。アルカリ性の正体の水酸化物イオンが、動いたからです。")
                self.play(Indicate(rig.strips["B"], color=th.WARN, scale_factor=1.05), run_time=1.6)
            self.sync()
        self.rule_screen(["m:色を変えるのは <b>H<sup>+</sup></b> と <b>OH<sup>−</sup></b>", "m:Cl<sup>−</sup> や Na<sup>+</sup> は変えない"],
                         "色を変えるのは、水素イオンと水酸化物イオンだけです。ナトリウムイオンや塩化物イオンは、色を変えません。", px=th.SIZE_BODY)


class C2Btb(ChemScene):
    """練習4 の実験：BTB入りのろ紙に NaOH（A点）と HCl（B点）。"""

    def construct(self):
        self.title("BTBのろ紙でも、イオンが動く")
        rig = btb_rig(center=(0, 0.0), width=9.6, height=2.8, strip_len=4.0, inset=0.0)
        ions, anims = btb_run(rig)
        self.say("食塩水と緑色のBTBをしみこませたろ紙です。中央のA点に水酸化ナトリウム、B点に塩酸を置きます。")
        self.play(FadeIn(rig.group), run_time=1.0)
        self.sync()
        self.say("電圧を加えると、イオンが動きます。ナトリウムイオンと水素イオンは、陰極へ向かいます。")
        for g in ions:
            self.add(g)
        self.sync()
        self.say("水酸化物イオンは陽極へ進み、通った所を青くします。水素イオンは陰極へ進み、黄色くします。")
        self.play(*anims, run_time=3.2)
        self.sync()
        self.say("青は右の陽極側へ、黄色は左の陰極側へ広がりました。")
        self.play(Indicate(rig.strips["AR"], color=th.WARN, scale_factor=1.04), Indicate(rig.strips["BL"], color=th.WARN, scale_factor=1.04), run_time=1.6)
        self.sync()
        self.rule_screen(["m:<b>OH<sup>−</sup></b> は陽極側へ → 青が広がる", "m:<b>H<sup>+</sup></b> は陰極側へ → 黄が広がる"],
                         "水酸化物イオンは陽極側へ、水素イオンは陰極側へ。色が広がる向きは、ここで決まります。", px=th.SIZE_BODY)

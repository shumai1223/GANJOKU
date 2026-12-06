"""実験の図（イオンの移動）の組み立て。lib/chem_apparatus.py の Rig の上に、資料どおりの配置を作る。

p.62 練習3: 硝酸カリウム水溶液をしみこませたろ紙。上段 A(左)・B(右)=赤リトマス紙、下段 C(左)・D(右)=青リトマス紙。
            中央に塩酸（実験1）または水酸化ナトリウム水溶液（実験2）をしみこませたろ紙。左=陰極(−)、右=陽極(＋)。
p.62 練習4: 塩化ナトリウム水溶液＋緑色BTBのろ紙の中央に A点(NaOH)・B点(HCl)。左=陰極、右=陽極。
"""
from manim import VGroup, Circle, FadeIn, FadeOut
from . import theme as th
from .text import T, M
from .chem_apparatus import (Rig, swarm, move_anim, RED_LITMUS, BLUE_LITMUS, BTB_GREEN, BTB_YELLOW, BTB_BLUE)

RED_AFTER = "#E0453F"      # 青リトマス紙が酸で変わった赤
BLUE_AFTER = "#3F66E0"     # 赤リトマス紙がアルカリで変わった青


def litmus_rig(center=(3.6, -0.1), width=6.1, height=2.6, strip_len=2.2, inset=0.9, band="塩酸", pole_left="cathode"):
    """練習3 の装置。戻り値 rig。rig.band_label を group に含む。"""
    s = dict(length=strip_len, h=0.5)
    rig = Rig(center=center, width=width, height=height, pole_left=pole_left, label_inset=inset,
              strips=[dict(name="A", side="L", row_y=0.62, color=RED_LITMUS, label="A", **s),
                      dict(name="B", side="R", row_y=0.62, color=RED_LITMUS, label="B", **s),
                      dict(name="C", side="L", row_y=-0.62, color=BLUE_LITMUS, label="C", **s),
                      dict(name="D", side="R", row_y=-0.62, color=BLUE_LITMUS, label="D", **s)])
    lab = T(band, th.SIZE_NOTE, th.TEXT).move_to([center[0], center[1] - height / 2 - 0.4, 0])
    rig.group.add(lab)
    rig.band_label = lab
    return rig


def litmus_run(rig, exp):
    """練習3 の動き。exp=1: 塩酸（H⁺→陰極(左)、Cl⁻→陽極(右)）、exp=2: NaOH（Na⁺→左、OH⁻→右）。
    戻り値: (イオン群を表示に加える VGroup 一覧, アニメの一覧)。"""
    k_l, k_r = ("H+", "Cl-") if exp == 1 else ("Na+", "OH-")
    lanes = (-0.62, -0.62) if exp == 1 else (0.62, 0.62)        # 変色する紙の列に沿って動かす
    left = swarm(k_l, 3, rig, lanes[0], rig.x_cathode(), scale=0.7)
    right = swarm(k_r, 3, rig, lanes[1], rig.x_anode(), scale=0.7)
    if exp == 1:
        rig.overlay("C", RED_AFTER)
        sp = rig.spread_anim("C", 0.85, 3.2)
    else:
        rig.overlay("B", BLUE_AFTER)
        sp = rig.spread_anim("B", 0.85, 3.2)
    anims = [move_anim(left, rig.x_cathode(), rig.cx, run_time=3.2), move_anim(right, rig.x_anode(), rig.cx, run_time=3.2), sp]
    return [left, right], anims


def btb_rig(center=(3.6, -0.1), width=6.1, height=2.6, strip_len=2.2, inset=0.9):
    """練習4 の装置：緑色のろ紙。上段が A 点(NaOH)、下段が B 点(HCl)。"""
    s = dict(length=strip_len, h=0.7)
    rig = Rig(center=center, width=width, height=height, label_inset=inset, band_w=0.001,
              strips=[dict(name="AL", side="L", row_y=0.55, color=BTB_GREEN, **s),
                      dict(name="AR", side="R", row_y=0.55, color=BTB_GREEN, **s),
                      dict(name="BL", side="L", row_y=-0.55, color=BTB_GREEN, **s),
                      dict(name="BR", side="R", row_y=-0.55, color=BTB_GREEN, **s)])
    cx, cy = center
    spots = VGroup()
    for nm, dy, col in (("A", 0.55, BTB_BLUE), ("B", -0.55, BTB_YELLOW)):
        c = Circle(radius=0.3, stroke_color="#FFFFFF", stroke_width=3, fill_color=col, fill_opacity=1).move_to([cx, cy + dy, 0])
        t = T(nm, th.SIZE_NOTE, th.BG, weight="BOLD").move_to(c)
        c.qa_allow = True
        t.qa_allow = True
        spots.add(c, t)
    rig.group.add(spots)
    rig.spots = spots
    return rig


def btb_run(rig):
    """A: Na⁺→陰極(左)、OH⁻→陽極(右、青く広がる)／B: H⁺→陰極(左、黄色く広がる)、Cl⁻→陽極(右)。"""
    ions, anims = [], []
    plan = [("Na+", 0.55, "cathode"), ("OH-", 0.55, "anode"), ("H+", -0.55, "cathode"), ("Cl-", -0.55, "anode")]
    for k, y, pole in plan:
        g = swarm(k, 2, rig, y, 0, scale=0.7)
        to = rig.x_cathode() if pole == "cathode" else rig.x_anode()
        ions.append(g)
        anims.append(move_anim(g, to, rig.cx, run_time=3.2, stagger=0.3, gap=0.7))
    rig.overlay("AR", BTB_BLUE)
    rig.overlay("BL", BTB_YELLOW)
    anims += [rig.spread_anim("AR", 0.85, 3.2), rig.spread_anim("BL", 0.85, 3.2)]
    return ions, anims

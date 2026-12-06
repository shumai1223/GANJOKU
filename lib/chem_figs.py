"""実験の図（イオンの移動）の組み立て。lib/chem_apparatus.py の Rig の上に、資料どおりの配置を作る。

p.62 練習3: 硝酸カリウム水溶液をしみこませたろ紙。上段 A(左)・B(右)=赤リトマス紙、下段 C(左)・D(右)=青リトマス紙。
            中央に塩酸（実験1）または水酸化ナトリウム水溶液（実験2）をしみこませたろ紙。左=陰極(−)、右=陽極(＋)。
p.62 練習4: 塩化ナトリウム水溶液＋緑色BTBのろ紙の中央に A点(NaOH)・B点(HCl)。左=陰極、右=陽極。
"""
from manim import VGroup, Circle, FadeIn, FadeOut, RIGHT
from . import theme as th
from .text import T, M
from .chem_apparatus import (Rig, swarm, move_anim, RED_LITMUS, BLUE_LITMUS, BTB_GREEN, BTB_YELLOW, BTB_BLUE)

RED_AFTER = "#E0453F"      # 青リトマス紙が酸で変わった赤
BLUE_AFTER = "#3F66E0"     # 赤リトマス紙がアルカリで変わった青


def litmus_rig(center=(3.6, -0.1), width=6.1, height=3.4, strip_len=2.2, inset=0.9, band="塩酸", pole_left="cathode", labels="ABCD"):
    """練習3 の装置。戻り値 rig。rig.band_label を group に含む。"""
    row = height * 0.27                         # 上段・下段の試験紙の高さ（中心から）
    s = dict(length=strip_len, h=row * 0.85)
    rig = Rig(center=center, width=width, height=height, pole_left=pole_left, label_inset=inset,
              strips=[dict(name="A", side="L", row_y=row, color=RED_LITMUS, label=labels[0], **s),
                      dict(name="B", side="R", row_y=row, color=RED_LITMUS, label=labels[1], **s),
                      dict(name="C", side="L", row_y=-row, color=BLUE_LITMUS, label=labels[2], **s),
                      dict(name="D", side="R", row_y=-row, color=BLUE_LITMUS, label=labels[3], **s)])
    rig.row = row
    lab = T(band, th.SIZE_NOTE, th.TEXT).move_to([center[0], center[1] - height / 2 - 0.4, 0])
    rig.group.add(lab)
    rig.band_label = lab
    return rig


def litmus_run(rig, exp):
    """練習3 の動き。exp=1: 塩酸（H⁺→陰極、Cl⁻→陽極）、exp=2: NaOH（Na⁺→陰極、OH⁻→陽極）。
    変色するのは、exp1 は陰極側の青リトマス紙（下段）、exp2 は陽極側の赤リトマス紙（上段）。
    極の左右は rig.pole_left で決まる（問99 の図は 左＝陽極）。
    戻り値: (イオン群を表示に加える VGroup 一覧, アニメの一覧)。"""
    cath_left = rig.pole_left == "cathode"
    k_cat, k_an = ("H+", "Cl-") if exp == 1 else ("Na+", "OH-")
    lane = -rig.row if exp == 1 else rig.row                     # 変色する紙の列に沿って動かす
    cat = swarm(k_cat, 3, rig, lane, rig.x_cathode(), scale=0.85)
    an = swarm(k_an, 3, rig, lane, rig.x_anode(), scale=0.85)
    if exp == 1:
        name = "C" if cath_left else "D"                     # 下段・陰極側の青リトマス紙
    else:
        name = "B" if cath_left else "A"                     # 上段・陽極側の赤リトマス紙
    rig.overlay(name, RED_AFTER if exp == 1 else BLUE_AFTER)
    sp = rig.spread_anim(name, 0.85, 3.2)
    anims = [move_anim(cat, rig.x_cathode(), rig.cx, run_time=3.2), move_anim(an, rig.x_anode(), rig.cx, run_time=3.2), sp]
    return [cat, an], anims


def tube_rig(center=(0.0, 0.0), width=9.0, height=1.5, strip_len=4.0, inset=0.0, x="HCl", pre=0.0):
    """寒天（BTB入り）の管と、中央にはさんだ X のろ紙（問99 実験2・問103）。左＝陰極、右＝陽極。
    戻り値 (rig, ions, anims)：HCl は黄色が陰極（左）へ、NaOH は青色が陽極（右）へ広がる。"""
    rig = Rig(center=center, width=width, height=height, label_inset=inset, band_w=0.5, band_color="#F4F0D8",
              strips=[dict(name="L", side="L", row_y=0.0, color=BTB_GREEN, length=strip_len, h=height * 0.5),
                      dict(name="R", side="R", row_y=0.0, color=BTB_GREEN, length=strip_len, h=height * 0.5)])
    cx, cy = center
    lab = T("X", th.SIZE_NOTE, th.BG, weight="BOLD").move_to([cx, cy, 0])
    lab.qa_allow = True
    rig.group.add(lab)
    if x == "HCl":
        kc, ka, name, col = "H+", "Cl-", "L", BTB_YELLOW
    else:
        kc, ka, name, col = "Na+", "OH-", "R", BTB_BLUE
    cat = swarm(kc, 3, rig, 0.0, rig.x_cathode(), scale=0.85)
    an = swarm(ka, 3, rig, 0.0, rig.x_anode(), scale=0.85)
    rig.overlay(name, col)
    anims = [move_anim(cat, rig.x_cathode(), rig.cx, run_time=3.2), move_anim(an, rig.x_anode(), rig.cx, run_time=3.2), rig.spread_anim(name, 0.85, 3.2, frac0=pre)]
    rig.pre_anim = rig.spread_anim(name, pre, 1.2) if pre else None      # ろ紙のまわりがまず色づく（電圧をかける前）
    return rig, [cat, an], anims


def btb_rig(center=(3.6, -0.1), width=6.1, height=3.4, strip_len=2.2, inset=0.9):
    """練習4 の装置：緑色のろ紙。上段が A 点(NaOH)、下段が B 点(HCl)。"""
    row = height * 0.21
    s = dict(length=strip_len, h=row * 1.27)
    rig = Rig(center=center, width=width, height=height, label_inset=inset, band_w=0.001,
              strips=[dict(name="AL", side="L", row_y=row, color=BTB_GREEN, **s),
                      dict(name="AR", side="R", row_y=row, color=BTB_GREEN, **s),
                      dict(name="BL", side="L", row_y=-row, color=BTB_GREEN, **s),
                      dict(name="BR", side="R", row_y=-row, color=BTB_GREEN, **s)])
    rig.row = row
    cx, cy = center
    spots = VGroup()
    for nm, dy, col in (("A", row, BTB_BLUE), ("B", -row, BTB_YELLOW)):
        c = Circle(radius=0.4, stroke_color="#FFFFFF", stroke_width=3, fill_color=col, fill_opacity=1).move_to([cx, cy + dy, 0])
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
    r = rig.row
    plan = [("Na+", r, "cathode"), ("OH-", r, "anode"), ("H+", -r, "cathode"), ("Cl-", -r, "anode")]
    for k, y, pole in plan:
        g = swarm(k, 2, rig, y, 0, scale=0.85)
        to = rig.x_cathode() if pole == "cathode" else rig.x_anode()
        sgn = 1 if to > rig.cx else -1
        g.shift(RIGHT * sgn * 0.5)          # 出発点を行き先の側へずらし、反対向きに進むイオンと重ならないようにする
        ions.append(g)
        anims.append(move_anim(g, to, rig.cx + sgn * 0.5, run_time=3.2, stagger=0.3, gap=0.95))
    rig.overlay("AR", BTB_BLUE)
    rig.overlay("BL", BTB_YELLOW)
    anims += [rig.spread_anim("AR", 0.85, 3.2), rig.spread_anim("BL", 0.85, 3.2)]
    return ions, anims

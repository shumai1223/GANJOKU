"""物理の章の一覧（tools/build.py が読む）。"""
CH1 = [("p1_work", "P1Work"), ("p1b_basic", "P1BasicQ1"), ("p1b_basic", "P1BasicQ2"), ("p1c_friction", "P1Friction1"),
       ("p1c_friction", "P1Friction2"), ("p1d_mistakes", "P1Mistakes")]
CH2 = [("p2a_pulley", "P2Fixed"), ("p2a_pulley", "P2Movable"), ("p2b_q2", "P2Q2a"), ("p2b_q2", "P2Q2b"),
       ("p2c_lever", "P2Lever"), ("p2c_lever", "P2Q3a"), ("p2c_lever", "P2Q3b"),
       ("p2d_slope", "P2Slope"), ("p2d_slope", "P2Q17"), ("p2d_slope", "P2Q4a"), ("p2d_slope", "P2Q4b"),
       ("p2e_wheel", "P2Wheel"), ("p2e_wheel", "P2Q18"),
       ("p2f_combo", "P2ComboSame"), ("p2f_combo", "P2ComboSep"), ("p2f_combo", "P2Q19"), ("p2g_mistakes", "P2Mistakes")]
CH3 = [("p3_power", "P3Power"), ("p3_power", "P3Q5a"), ("p3_power", "P3Q5b"), ("p3_power", "P3Q6"), ("p3_power", "P3Q20"), ("p3_power", "P3Mist")]
CH4 = [("p4_energy", "P4Energy"), ("p4_energy", "P4Basic"), ("p4_energy", "P4Graphs"), ("p4_energy", "P4Mist")]
CH5 = [("p5_exp", "P5Q1"), ("p5_exp", "P5Q2"), ("p5_exp", "P5Q3"), ("p5_exp", "P5Q4"), ("p5_exp", "P5Q56"),
       ("p5b_exp2", "P5Q7"), ("p5b_exp2", "P5Q8"), ("p5b_exp2", "P5Q21"), ("p5b_exp2", "P5Q22"), ("p5b_exp2", "P5Mist")]
CH6 = [("p6_photo", "P6Photo1S"), ("p6_photo", "P6Photo1N"), ("p6_photo", "P6Photo2S"), ("p6_photo", "P6Photo2N"), ("p6_photo", "P6End")]


def _s(lst):
    return [(f"scenes/physics/{f}.py", c) for f, c in lst]


CHAPTERS = [
    {"title": "1 仕事", "scenes": _s(CH1)},
    {"title": "2 仕事の原理", "scenes": _s(CH2)},
    {"title": "3 仕事率", "scenes": _s(CH3)},
    {"title": "4 力学的エネルギー", "scenes": _s(CH4)},
    {"title": "5 実験の表・グラフ", "scenes": _s(CH5)},
    {"title": "6 写真の2問", "scenes": _s(CH6)},
]

"""化学の章の一覧（tools/build.py が読む）。"""
CH1 = [("c1_intro", "C1Intro"), ("c1_indicators", "C1Indicators"), ("c1_indicators", "C1PhMg"), ("c1_p60", "C1P60A"), ("c1_p60", "C1P60B"),
       ("c1_p61", "C1P61A"), ("c1_p61", "C1P61B"), ("c1_end", "C1Suppl"), ("c1_end", "C1End")]
CH2 = [("c2_ionize", "C2Ionize"), ("c2_ionize", "C2Formulas"), ("c2_migrate", "C2Migrate"), ("c2_migrate", "C2Litmus"), ("c2_migrate", "C2Btb"),
       ("c2_p62", "C2P62A"), ("c2_p62", "C2P62B"), ("c2_end", "C2End")]


CH3 = [("c3_intro", "C3Intro"), ("c3_intro", "C3Mechanism"), ("c3_intro", "C3Salt"), ("c3_extra", "C3Pipette"), ("c3_extra", "C3Mg"),
       ("c3_extra", "C3Heat"), ("c3_p66", "C3P66A"), ("c3_p66", "C3P66B"), ("c3_p67", "C3P67A"), ("c3_p67", "C3P67B"), ("c3_end", "C3End")]


def _s(lst):
    return [(f"scenes/chem/{f}.py", c) for f, c in lst]


CHAPTERS = [
    {"title": "1 酸とアルカリ", "scenes": _s(CH1)},
    {"title": "2 電離とイオン", "scenes": _s(CH2)},
    {"title": "3 中和と塩", "scenes": _s(CH3)},
]

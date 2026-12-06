"""化学の章の一覧（tools/build.py が読む）。"""
CH1 = [("c1_intro", "C1Intro"), ("c1_indicators", "C1Indicators"), ("c1_indicators", "C1PhMg"), ("c1_p60", "C1P60Aa"), ("c1_p60", "C1P60Ab"), ("c1_p60", "C1P60Ba"), ("c1_p60", "C1P60Bb"),
       ("c1_p61", "C1P61A"), ("c1_p61", "C1P61B"), ("c1_end", "C1Suppl"), ("c1_end", "C1End")]
CH2 = [("c2_ionize", "C2Ionize"), ("c2_ionize", "C2Formulas"), ("c2_migrate", "C2Migrate"), ("c2_migrate", "C2Litmus"), ("c2_migrate", "C2Btb"),
       ("c2_p62", "C2P62A"), ("c2_p62", "C2P62B"), ("c2_end", "C2End")]


CH3 = [("c3_intro", "C3Intro"), ("c3_intro", "C3Mechanism"), ("c3_intro", "C3Salt"), ("c3_extra", "C3Pipette"), ("c3_extra", "C3Mg"),
       ("c3_extra", "C3Heat"), ("c3_p66", "C3P66A"), ("c3_p66", "C3P66Ba"), ("c3_p66", "C3P66Bb"), ("c3_p67", "C3P67A"), ("c3_p67", "C3P67B"), ("c3_end", "C3End")]


CH4 = [("c4_count", "C4Count"), ("c4_count", "C4Ba"), ("c4_count", "C4Graph"), ("c4_p68", "C4P68Aa"), ("c4_p68", "C4P68Ab"), ("c4_p68", "C4P68B"), ("c4_p69", "C4P69"), ("c4_p69", "C4End")]


CH5 = [("c5_theory", "C5Conc"), ("c5_theory", "C5Mg"), ("c5_theory", "C5K5"), ("c5_theory", "C5K6"), ("c5_p63", "C5P63A"), ("c5_p63", "C5P63B"), ("c5_p70", "C5P70A"), ("c5_p70", "C5P70B"), ("c5_p71", "C5P71a"), ("c5_p71", "C5P71b"), ("c5_p63", "C5End")]


CH6 = [("c6_q98_99", "C6Q98"), ("c6_q98_99", "C6Q99a"), ("c6_q98_99", "C6Q99b"), ("c6_q100_101", "C6Q100"), ("c6_q100_101", "C6Q101a"), ("c6_q100_101", "C6Q101b"), ("c6_q102_103", "C6Q102"), ("c6_q102_103", "C6Q103"), ("c6_q104_105", "C6Q104A"), ("c6_q104_105", "C6Q104B"), ("c6_q104_105", "C6Q105"), ("c6_q106", "C6Q106"), ("c6_end", "C6End")]


def _s(lst):
    return [(f"scenes/chem/{f}.py", c) for f, c in lst]


CHAPTERS = [
    {"title": "1 酸とアルカリ", "scenes": _s(CH1)},
    {"title": "2 電離とイオン", "scenes": _s(CH2)},
    {"title": "3 中和と塩", "scenes": _s(CH3)},
    {"title": "4 中和とイオンの数", "scenes": _s(CH4)},
    {"title": "5 体積・濃さ・量の計算", "scenes": _s(CH5)},
    {"title": "6 PDF 問98〜106", "scenes": _s(CH6)},
]

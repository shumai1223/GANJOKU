"""化学の全計算問題の答え（model/chem.py から計算）。docs/answers_audit_chem.md の元データ。

資料の設問には答えが載っていないので、資料の図・表・文から独立に解いた結果。
"""
from fractions import Fraction as F
from . import chem as C


def _f(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}（{float(x):.4g}）"


def rows():
    """(問題番号, 式, 答え, 資料) のリスト。"""
    a5 = C.p69_analysis()
    rem, cap, left = C.p69_remaining_A_after_second_mg()
    k5 = C.k5q2_analysis()
    ba, sa = C.k5q2_for_mass(F(288, 100))
    r = []
    add = lambda q, e, ans, src: r.append((q, e, ans, src))
    add("p63 課題4 問2(1)", "H₂ = 300 × 18/12", _f(C.H2_FULL_CM3 * 18 / 12) + " cm³", "p63")
    add("p63 課題4 問2(2)", "塩酸 = 12 × (0.30/0.30) ÷ 3 ／ H₂ = 1000 × 0.30", f"塩酸 {_f(C.hcl_for_mg(F(3,10), 3))} cm³、水素 {_f(C.h2_volume(C.hcl_for_mg(F(3,10), 3), F(3,10), 3))} cm³", "p63")
    add("p68 練習3(2)", "NaOH 4 cm³ が 塩酸 5 cm³（H⁺2個）を中和 → OH⁻ 2個", "Na⁺ 2個, OH⁻ 2個", "p68")
    add("p68 練習3(5)", "NaOH 2 cm³ = 1組 → H⁺ 2−1 = 1", "H⁺1, Cl⁻2, Na⁺1（＋H₂O1）", "p68")
    add("p68 練習4(2)(3)", "中性は 4 cm³（2回目）", "(2) 1・2回目 (3) 3・4回目", "p68")
    add("p69 練習5(1)", "P↑ → 残るMg↑ → H⁺が減る", "NaOH", "p69")
    add("p69 練習5 k", "(0.08−0.02)/(4−2)", _f(a5["k_g_per_cm3"]) + " g/cm³", "p69")
    add("p69 練習5 x", "4 + 0.02/0.03", _f(a5["x_cm3"]) + " cm³", "p69")
    add("p69 練習5(4)", "0.10 − (0.03×(14/3−1) − 0.10)", _f(rem) + " g", "p69")
    add("p70 課題5 問1(2)", "2.8 / 0.16", _f(C.k5_neutral_volume()) + " cm³", "p70")
    add("p70 課題5 問2(1) A", "2 × (3/2)/4 × n", _f(C.k5q2_water(0)) + " n", "p70")
    add("p70 課題5 問2(1) B", "2 × (5/2)/4 × n", _f(C.k5q2_water(1)) + " n", "p70")
    add("p70 課題5 問2(1) C", "2 × (7/2)/4 × n", _f(C.k5q2_water(2)) + " n", "p70")
    add("p70 課題5 問2(1) D,E", "2 × 4/4 × n", _f(C.k5q2_water(3)) + " n", "p70")
    add("p70 課題5 問2(2)", "100 × 2.88/2.4 ／ 4.0 × 2.88/2.4", f"① {_f(ba)} ② {_f(sa)}", "p70")
    add("p71 課題6 問3", "10/4", _f(C.k6_ratio_q3()) + " 倍", "p71")
    add("p71 課題6 問4(1)", "15 × 10/5", _f(C.k6_naoh_for(15, "A")) + " cm³", "p71")
    add("p71 課題6 問4(2)", "2 ÷ (1/3)", _f(C.k6_conc_ratio_AB()) + " 倍", "p71")
    add("p71 課題6 問4(3)", "(10 × 10/5) × 1/2", _f(C.k6_q4_3()) + " cm³", "p71")
    add("p71 課題6 問4(4)", "n × 3/5", _f(C.k6_q4_4()) + " n 個", "p71")
    add("p62 課題3 問1①", "2 × 1/2", f"Na⁺{_f(C.scale_ions(2, F(1,2)))}, OH⁻{_f(C.scale_ions(2, F(1,2)))}", "p63")
    add("p62 課題3 問1②", "2 × 3/2", f"Na⁺{_f(C.scale_ions(2, 1, F(3,2)))}, OH⁻{_f(C.scale_ions(2, 1, F(3,2)))}", "p63")
    add("PDF 問101 ⑬", "30 × 50/20", _f(C.q101_neutral_naoh_for_hcl50()) + " cm³", "PDF p6")
    add("PDF 問101 ⑮", "30×40/20 − 30", _f(C.q101_d_add_naoh()) + " cm³", "PDF p6")
    add("PDF 問105(2)", "10 × 60/15", _f(C.q105(60)) + " cm³", "PDF p10")
    add("PDF 問105(3)", "10 × (1/2)", _f(C.q105(15, F(1, 2))) + " cm³", "PDF p10")
    for i, nm in enumerate("ABCDE"):
        d = C.q106_beaker(i)
        add(f"PDF 問106 {nm}", f"HCl 2組 + NaOH {i}組", ", ".join(f"{k}:{_f(v)}" for k, v in d.items() if v), "PDF p11")
    return r

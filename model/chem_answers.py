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
    add("p63 課題3 問1①", "2 × 1/2", f"Na⁺{_f(C.scale_ions(2, F(1,2)))}, OH⁻{_f(C.scale_ions(2, F(1,2)))}", "p63")
    add("p63 課題3 問1②", "2 × 3/2", f"Na⁺{_f(C.scale_ions(2, 1, F(3,2)))}, OH⁻{_f(C.scale_ions(2, 1, F(3,2)))}", "p63")
    add("p70 課題5 問1(1)", "H₂SO₄→2H⁺+SO₄²⁻ ／ Ba(OH)₂→Ba²⁺+2OH⁻", "A：H⁺, SO₄²⁻　B：Ba²⁺, OH⁻", "p70")
    add("p68 練習4(1)", "SO₄²⁻ + Ba²⁺ → BaSO₄（沈殿）", "硫酸バリウム", "p68")
    add("p68 練習4(4)", "C（2回目）はH⁺・SO₄²⁻・Ba²⁺・OH⁻が全部沈殿・水になりイオンがほぼ0 → 電流が流れない", "A, B, D, E", "p68")
    add("PDF 演習【1】(1)(2)", "アレニウス：酸→H⁺、アルカリ→OH⁻を放出／ブレンステッド・ローリー：酸はH⁺を与え、アルカリは受けとる", "水素イオン・水酸化物イオン・与える・受けとる", "PDF p2")
    add("PDF 演習【2】(1)〜(9)", "H₂SO₄ 2H⁺+SO₄²⁻ 2価強酸／Al(OH)₃ Al³⁺+3OH⁻ 3価弱アルカリ／Ca(OH)₂ 2価強アルカリ／KOH 1価強アルカリ／HCl・HNO₃ 1価強酸／CH₃COOH 1価弱酸／H₃PO₄ 3価弱酸／HCN 1価弱酸", "電離式と価数・強弱は動画（C1Suppl）の表のとおり", "PDF p2")
    add("PDF 演習【2】(10)", "NH₃＋H₂O → NH₄⁺＋OH⁻ は OH⁻ を出す＝アルカリ。1個・弱い", "1価の弱アルカリ（手書きの「1価の弱酸」は誤り）", "PDF p2")
    add("PDF 演習【2】(11)〜(15)", "NaOH 1価強アルカリ／Ba(OH)₂ 2価強アルカリ／H₂S 2価弱酸／Fe(OH)₃ 3価弱アルカリ／H₂C₂O₄ 2価弱酸", "電離式は動画（C1Suppl）の表のとおり", "PDF p2")
    add("PDF 問98 ①②", "酸：塩酸・硫酸・酢酸・炭酸水・レモン汁／アルカリ：NaOH・Ba(OH)₂・石灰水・アンモニア水・せっけん水", "① B,C,G,J,M　② A,E,F,H,K", "PDF p3")
    add("PDF 問98 ③〜⑭", "リトマス 青→赤（酸）・赤→青（アルカリ）／BTB 黄・青・緑／PP アルカリで赤／Mg 酸で水素／pH 7 より小→酸", "③青→赤 ④赤→青 ⑤黄 ⑥青 ⑦緑 ⑧アルカリ ⑨赤 ⑩酸 ⑪水素 ⑫7 ⑬小 ⑭大", "PDF p3")
    add("PDF 問99 ①〜⑦", "酸→H⁺、HCl→H⁺+Cl⁻、H₂SO₄→2H⁺+SO₄²⁻、アルカリ→OH⁻、NaOH→Na⁺+OH⁻", "水素・H⁺・（式）・水酸化物・OH⁻・（式）", "PDF p4")
    add("PDF 問99 ⑧〜⑮", "実験1 の図は 左＝陽極。H⁺→陰極(右)で 青リトマス エ が赤。OH⁻→陽極(左)で 赤リトマス ア が青", "⑧水素 ⑨陰極 ⑩エ ⑪赤 ⑫水酸化物 ⑬陽極 ⑭ア ⑮青", "PDF p4")
    add("PDF 問99 ⑯〜⑲", "実験2 の図は 左＝陰極。HCl：黄が陰極へ／NaOH：青が陽極へ", "⑯黄 ⑰陰極 ⑱青 ⑲陽極", "PDF p4")
    add("PDF 問100", "H⁺+OH⁻→H₂O 中和、塩、NaCl は立方体(ア)、BaSO₄ 白、ピペットは持ち方イ", "①水素 ②水酸化物 ③水 ④中和 ⑤H⁺+OH⁻→H₂O ⑥塩 ⑦HCl+NaOH→NaCl+H₂O ⑧ア ⑨塩化ナトリウム ⑩H₂SO₄+Ba(OH)₂→BaSO₄+2H₂O ⑪硫酸バリウム ⑫白 ⑬こまごめピペット ⑭イ", "PDF p5")
    add("PDF 問101 ①〜⑧", "BTB 青→緑→黄、PP 赤→無→無、Mg：酸で水素が発生、中性・アルカリでは発生しない", "①青 ②緑 ③黄 ④赤 ⑤無 ⑥水素 ⑦する ⑧しない", "PDF p6")
    add("PDF 問101 ⑨〜⑫", "H⁺ は減少(A)、Cl⁻ は一定(C)、Na⁺ は増加(D)、OH⁻ は中和後に増加(B)", "⑨A ⑩C ⑪D ⑫B", "PDF p6")
    add("PDF 問102(1)", "酸：塩酸・硫酸・レモン汁", "A, E, H", "PDF p7")
    add("PDF 問102(2)", "酸性に共通", "イ, ウ, キ, ク", "PDF p7")
    add("PDF 問102(3)", "アルカリ：NaOH・Ba(OH)₂・アンモニア水・石けん水", "B, F, G, I", "PDF p7")
    add("PDF 問102(4)", "アルカリ性に共通", "ア, エ, オ, カ, ク", "PDF p7")
    add("PDF 問103", "H⁺ は＋ → 陰極へ。BTB 黄は陰極側に広がる", "(4)① 黄色 ② 陰極", "PDF p8")
    add("PDF 問104(4)(9)", "NaCl は立方体結晶／こまごめピペットは球をにぎり先を下", "エ・塩化ナトリウム／ウ", "PDF p9")
    add("PDF 問101 ⑬", "30 × 50/20", _f(C.q101_neutral_naoh_for_hcl50()) + " cm³", "PDF p6")
    add("PDF 問101 ⑮", "30×40/20 − 30", _f(C.q101_d_add_naoh()) + " cm³", "PDF p6")
    add("PDF 問105(2)", "10 × 60/15", _f(C.q105(60)) + " cm³", "PDF p10")
    add("PDF 問105(3)", "10 × (1/2)", _f(C.q105(15, F(1, 2))) + " cm³", "PDF p10")
    for i, nm in enumerate("ABCDE"):
        d = C.q106_beaker(i)
        add(f"PDF 問106 {nm}", f"HCl 2組 + NaOH {i}組", ", ".join(f"{k}:{_f(v)}" for k, v in d.items() if v), "PDF p11")
    return r

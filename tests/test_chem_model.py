"""model/chem.py のテスト。sympy で独立に再計算する。"""
from fractions import Fraction as F
import sympy as sp
from model import chem as C
from model import chem_answers as A


def test_mix_hcl_naoh_conserves():
    for h in range(0, 5):
        for x in range(0, 6):
            d = C.mix_hcl_naoh(h, x)
            assert d["Cl-"] == h and d["Na+"] == x
            assert d["H+"] - d["OH-"] == h - x          # 電荷（H⁺−OH⁻）は結びついても変わらない
            assert d["H2O"] == min(h, x) and d["H+"] * d["OH-"] == 0


def test_q106_models_match_figure():
    # 資料の図 A〜E（PDF p11 を拡大して数えた）
    exp = [
        {"H+": 2, "Cl-": 2, "Na+": 0, "OH-": 0, "H2O": 0},
        {"H+": 1, "Cl-": 2, "Na+": 1, "OH-": 0, "H2O": 1},
        {"H+": 0, "Cl-": 2, "Na+": 2, "OH-": 0, "H2O": 2},
        {"H+": 0, "Cl-": 2, "Na+": 3, "OH-": 1, "H2O": 2},   # D は空欄（答え）
        {"H+": 0, "Cl-": 2, "Na+": 4, "OH-": 2, "H2O": 2},
    ]
    for i in range(5):
        assert C.q106_beaker(i) == exp[i]
    assert [C.btb_color(d["H+"], d["OH-"]) for d in map(C.q106_beaker, range(5))] == ["黄", "黄", "緑", "青", "青"]


def test_p65_h2so4_baoh2_figures():
    # p65 の図：硫酸 SO4²⁻×2, H⁺×4 に Ba(OH)₂ を 1, 2, 3 組
    d1 = C.mix_h2so4_baoh2(2, 1)
    assert d1 == {"H+": 2, "SO4 2-": 1, "Ba2+": 0, "OH-": 0, "H2O": 2, "BaSO4": 1}
    d2 = C.mix_h2so4_baoh2(2, 2)
    assert d2["H+"] == 0 and d2["OH-"] == 0 and d2["H2O"] == 4 and d2["BaSO4"] == 2
    d3 = C.mix_h2so4_baoh2(2, 3)
    assert d3["Ba2+"] == 1 and d3["OH-"] == 2 and d3["H2O"] == 4 and d3["BaSO4"] == 2


def test_p65_hcl_naoh_figure():
    # 塩酸 H⁺2, Cl⁻2 に NaOH を 1, 2, 3 組
    assert C.mix_hcl_naoh(2, 1) == {"H+": 1, "Cl-": 2, "Na+": 1, "OH-": 0, "H2O": 1}
    assert C.mix_hcl_naoh(2, 3) == {"H+": 0, "Cl-": 2, "Na+": 3, "OH-": 1, "H2O": 2}


def test_mg_hcl_sympy():
    x = sp.Rational(18, 12) * 300
    assert C.h2_volume(18, F(10)) == 450                               # Mg 十分 → 塩酸で決まる
    assert C.H2_FULL_CM3 * 18 / 12 == F(int(x))                       # 450
    assert C.hcl_for_mg(F(3, 10), 3) == 4                              # 課題4 問2(2) 塩酸 4 cm³
    assert C.h2_volume(4, F(3, 10), 3) == 300                          # 水素 300 cm³
    assert C.h2_volume(12, F(3, 10), 1) == 300 and C.h2_volume(12, F(1, 10), 1) == 100
    assert C.h2_volume(12, F(1, 2), 1) == 300                          # Mg 過剰 → 一定
    assert C.hcl_for_mg(F(3, 10), 1) == 12                             # 暫定答え「12 cm³」は濃さ 1 倍のとき


def test_p69():
    a = C.p69_analysis()
    assert a["k_g_per_cm3"] == F(3, 100) and a["x_cm3"] == F(14, 3)
    rem, cap, left = C.p69_remaining_A_after_second_mg()
    assert cap == F(11, 100) and left == F(1, 100) and rem == F(9, 100)
    # 表の再現：反応した Mg ＝ min(0.10, k(x−P))
    for p, r in zip(C.P69_P_CM3, C.P69_REMAIN_G):
        used = min(C.P69_MG_G, max(F(0), a["k_g_per_cm3"] * (a["x_cm3"] - p)))
        assert C.P69_MG_G - used == r


def test_k5():
    assert C.k5_neutral_volume() == F(35, 2)
    assert C.k5_precip_mass(10) == F(8, 5) and C.k5_precip_mass(25) == F(14, 5)
    a = C.k5q2_analysis()
    assert a["slope"] == F(3, 5) and a["v_neutral"] == 4
    assert [C.k5q2_water(i) for i in range(5)] == [F(3, 4), F(5, 4), F(7, 4), 2, 2]
    ba, sa = C.k5q2_for_mass(F(288, 100))
    assert ba == 120 and sa == F(24, 5)
    for v, m in zip(C.K5_Q2_V_H2SO4, C.K5_Q2_MASS):
        assert min(a["slope"] * v, a["m_max"]) == m


def test_k6():
    assert C.k6_ratio_q3() == F(5, 2)
    assert C.k6_naoh_for(15, "A") == 30
    assert C.k6_conc_ratio_AB() == 6
    assert C.k6_q4_3() == 10
    assert C.k6_q4_4() == F(3, 5)
    assert C.k6_naoh_for(20, "B") == F(20, 3)    # 図の B の終点 (20, 6.67)


def test_q101_q105():
    assert C.q101_neutral_naoh_for_hcl50() == 75 and C.q101_d_add_naoh() == 30
    assert C.q105(60) == 40 and C.q105(15, F(1, 2)) == 5
    assert C.q105_ions(12)["H+"] == 2 and C.q105_ions(6)["OH-"] == 4


def test_scale():
    assert C.scale_ions(2, F(1, 2)) == 1 and C.scale_ions(2, 1, F(3, 2)) == 3
    assert C.ion_destination(+1) == "陰極" and C.ion_destination(-1) == "陽極"


def test_audit_rows_nonempty():
    rows = A.rows()
    assert len(rows) >= 30 and all(len(r) == 4 for r in rows)

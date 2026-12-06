"""化学の答え（docs/answers_audit_chem.md の元データ）と、第4〜6章で使う数値のテスト。sympy で独立に検算する。"""
from fractions import Fraction as F
import sympy as sp
from model import chem as C
from model import chem_answers as A


def test_audit_rows_have_no_blank_and_unique():
    rows = A.rows()
    assert len(rows) >= 40
    assert all(all(str(x).strip() for x in r) for r in rows)
    assert len({r[0] for r in rows}) == len(rows)


def test_k4_q2_discrepancy_value():
    # 課題4 問2(2)：濃さが違うと 12 cm³ ではなく 4 cm³、水素は 300 cm³
    v = C.hcl_for_mg(F(3, 10), 3)
    assert v == 4
    assert C.h2_volume(v, F(3, 10), 3) == 300


def test_k5_q1_sympy():
    x = sp.symbols("x")
    assert sp.solve(sp.Rational(16, 100) * x - sp.Rational(28, 10), x) == [sp.Rational(35, 2)]
    assert C.k5_neutral_volume() == F(35, 2)
    a = C.k5_ions_at(10)       # 硫酸が残る側
    b = C.k5_ions_at(20)       # Ba(OH)₂ が余る側
    assert a["H+"] > 0 and a["Ba2+"] == 0 and a["OH-"] == 0
    assert b["Ba2+"] > 0 and b["OH-"] > 0 and b["H+"] == 0


def test_k5_q2_water_and_mass():
    assert [C.k5q2_water(i) for i in range(5)] == [F(3, 4), F(5, 4), F(7, 4), 2, 2]
    ba, sa = C.k5q2_for_mass(F(288, 100))
    assert (ba, sa) == (120, F(24, 5))


def test_k6_values():
    assert C.k6_ratio_q3() == F(5, 2)
    assert C.k6_naoh_for(15, "A") == 30
    assert C.k6_conc_ratio_AB() == 6
    assert C.k6_q4_3() == 10
    assert C.k6_q4_4() == F(3, 5)


def test_q101_q105():
    assert C.q101_neutral_naoh_for_hcl50() == 75
    assert C.q101_d_add_naoh() == 30
    assert C.q105(60) == 40
    assert C.q105(15, F(1, 2)) == 5
    # B（6 cm³）は NaOH が余り青、E（12 cm³）は塩酸が余り黄、D は緑
    cols = [C.btb_color(C.q105_ions(v)["H+"], C.q105_ions(v)["OH-"]) for v in (4, 6, 8, 10, 12)]
    assert cols == ["青", "青", "青", "緑", "黄"]
    # H⁺ は中性まで 0 → あとは増える／Cl⁻ は最初から比例
    assert [C.q105_ions(v)["H+"] for v in (0, 5, 10, 12)] == [0, 0, 0, 2]
    assert [C.q105_ions(v)["Cl-"] for v in (0, 5, 10, 12)] == [0, 5, 10, 12]


def test_q106_cl_constant_and_h2o():
    d = [C.q106_beaker(i) for i in range(5)]
    assert {x["Cl-"] for x in d} == {2}
    assert [x["H2O"] for x in d] == [0, 1, 2, 2, 2]
    assert [x["Na+"] for x in d] == [0, 1, 2, 3, 4]
    # D：H⁺ なし、OH⁻ 1
    assert d[3]["H+"] == 0 and d[3]["OH-"] == 1


def test_p69_k5_values():
    a = C.p69_analysis()
    assert a["k_g_per_cm3"] == F(3, 100)
    assert a["x_cm3"] == F(14, 3)
    rem, cap, left = C.p69_remaining_A_after_second_mg()
    assert rem == F(9, 100)

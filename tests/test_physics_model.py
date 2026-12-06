"""物理 model の答えを、資料の図・文から手で導いた値と照合する（独立再計算）。"""
from fractions import Fraction as Fr
import sympy as sp
import model.physics as P

SQ2, SQ3 = sp.sqrt(2), sp.sqrt(3)


def test_work_basics():
    assert P.b142_work3()["W"] == 6
    assert P.b142_work5a()["W"] == 20 and P.b142_work5b()["W"] == 200
    d = P.r143_1()
    assert d["W1"] == 0 and d["friction"] == 3 and d["W2"] == Fr(12, 5)


def test_r143_2_pulleys():
    d = P.r143_2()
    assert d["A_work"] == 60
    assert (d["B"]["F"], d["C"]["F"]) == (30, 15)
    assert (d["B"]["dist"], d["C"]["dist"]) == (2, 4)
    assert d["B_work"] == d["C_work"] == 60


def test_tools_basic():
    t = P.b142_tools()
    assert t["movable"] == (Fr(1, 2), 2) and t["lever"] == (Fr(1, 4), 4) and t["slope_dist"] == 3


def test_lever_r144_3():
    d = P.r144_3()
    assert d["F"] == 30 and d["d"] == Fr(4, 5) and d["W_A"] == d["W_B"] == 24 and d["d8"] == 1


def test_incline_r144_4():
    d = P.r144_4()
    assert d["W"] == Fr(24, 5) and d["F"] == 8 and d["X_W"] == 6 and d["X_wt"] == 24 and d["X_m"] == Fr(12, 5)


def test_incline_ratios_trig_free():
    r30, r45, r60 = (P.incline_ratios(a) for a in (30, 45, 60))
    assert r30["force"] == sp.Rational(1, 2) and r30["dist"] == 2
    assert sp.simplify(r45["force"] - SQ2 / 2) == 0 and sp.simplify(r45["dist"] - SQ2) == 0
    assert sp.simplify(r60["force"] - SQ3 / 2) == 0 and sp.simplify(r60["dist"] - 2 * SQ3 / 3) == 0
    # 三角定規: 斜辺² = 高さ² + 底辺²
    for r in (r30, r45, r60):
        assert sp.simplify(r["L"] ** 2 - r["H"] ** 2 - r["B"] ** 2) == 0


def test_k17_k18_k19():
    d = P.k17_1()
    assert d["a"]["F"] == 6 and d["F2"] == 5 and d["dist2_cm"] == 40
    w = P.k18_2()
    assert w["F"] == 15 and w["d"] == 4 and w["work_load"] == w["work_pull"] == 60
    c = P.k19_3()
    assert c["fig1"]["F"] == Fr(1, 6) and c["fig1"]["dist"] == 3
    assert c["fig2"]["F"] == Fr(1, 8) and c["fig2"]["dist"] == 4
    # 課題19 解説: 動滑車2個 ①1/4 ②1/4
    assert P.combo_same_rope(1, 1, 2)["F"] == Fr(1, 4) and P.combo_separate(1, 1, 2)["F"] == Fr(1, 4)


def test_power():
    b = P.b142_power()
    assert b["P2"] == 20 and b["P_fixed"] == 4 and b["P_movable"] == 10
    r = P.r145_5()
    assert (r["W_A"], r["W_B"], r["P_A"], r["t_C"], r["F_B"], r["t_B"], r["P_B"]) == (600, 600, 30, 15, 100, 12, 50)
    s = P.r145_6()
    assert {k: v["W"] for k, v in s["rows"].items()} == {"A": 3600, "B": 5400, "C": 4860}
    assert {k: v["P"] for k, v in s["rows"].items()} == {"A": 240, "B": 300, "C": 270}
    assert s["best_W"] == s["best_P"] == "B" and s["t_A"] == 12
    k = P.k20_4()
    assert k["P"] == 6 and all(c["P"] == 6 for c in k["cases"].values())


def test_energy_tables():
    d = P.r151_1()
    assert d["h_exp2"] == 6 and d["d"] == 10
    assert [x[1] for x in d["table1"]] == [1, 2, 3, 4] and [x[1] for x in d["table2"]] == [2, 3, 4, 5]
    e = P.r151_2()
    assert e["A1"] == 4 and e["A3"] == 6 and e["A4"] == 8 and e["line12"](70) == 14
    # 図2の直線: 60 g → 14 cm で 14 cm、30 g → 7 cm
    assert 60 * 14 * e["k"] == 14 and 30 * 14 * e["k"] == 7
    f = P.r152_3()
    assert [x[1] for x in f["table1"]] == [5, 20, 45] and [x[1] for x in f["table2"]] == [5, 10, 15] and f["A2"] == Fr(25, 2)
    g = P.r152_4()
    assert g["dt"] == Fr(1, 10) and g["v"] == 89
    k = P.k22_2()
    assert k["A1"] == 10 and k["h10"] == 16 and k["h15"] == 24
    assert 40 * 30 * k["k"] == 30 and 20 * 40 * k["k"] == 20 and 10 * 40 * k["k"] == 10


def test_conservation_problems():
    d = P.r153_6()
    assert d["ratio"] == (4, 3) and d["a1"] == "エ" and d["a2"] == "イ"
    e = P.r154_7()
    assert e["hE"] == e["hA"] and e["hF"] > e["hA"] and e["hG"] < e["hA"]
    p = P.r154_8()
    assert p["order"] == ["C", "D", "B", "E"]
    for k in "BD":
        assert p["pe"][k] + p["ke"][k] == p["total"]
    pts = P.pend8_points()
    for k, (x, y) in pts.items():   # 糸の長さは一定
        assert abs((x * x + y * y) ** 0.5 - P.PEND8["L"]) < 1e-9
    k = P.k21_1()
    assert (k["A1"], k["A2"], k["A3"]) == (3, Fr(5, 4), 6)
    assert k["K"]["B" if "B" in k["K"] else "P"] >= 0


def test_graph_b150_conserved():
    for kind in (1, 2, 3, 4):
        for x in [i / 10 for i in range(0, 51)]:
            U, K, E = P.graph_b150(kind, x)
            assert abs(U + K - E) < 1e-12 and U >= -1e-12 and K >= -1e-12
    # ③ ④ は両端で運動エネルギー 0（一瞬止まる）
    for kind in (3, 4):
        assert abs(P.graph_b150(kind, 0)[1]) < 1e-12 and abs(P.graph_b150(kind, 5)[1]) < 1e-12
    for x in (0, 1, 2, 3, 4, 5):
        U, K = P.k21_graph(x)
        assert abs(U + K - 3) < 1e-12


def test_photos():
    a = P.photo1_numeric()
    assert a["W_F"] == 50 and a["W_N"] == 0 and sp.simplify(a["W_g"] + 20 * SQ3) == 0
    s = P.photo1_symbolic()
    m, g, d, F = sp.symbols("m g d F", positive=True)
    assert sp.simplify(s["W_g"] + m * g * SQ3 / 2 * d) == 0 and s["W_N"] == 0
    b = P.photo2_numeric()
    assert b["U_A"] == 36 and b["vC"] == 6 and sp.simplify(b["vB"] ** 2 - 18) == 0 and b["l"] == Fr(18, 5)
    assert b["friction"] * b["l"] == b["U_A"]           # 摩擦の仕事 = 失った力学的エネルギー
    sy = P.photo2_symbolic()
    h, mu, gg = sp.symbols("h mu g", positive=True)
    assert sp.simplify(sy["l"] - h / mu) == 0 and sp.simplify(sy["vC"] ** 2 - 2 * gg * h) == 0 and sp.simplify(sy["vB"] ** 2 - gg * h) == 0
    # 数値版を記号式に代入して一致
    sub = {gg: 10, h: sp.Rational(9, 5), mu: sp.Rational(1, 2)}
    assert sp.simplify(sy["vC"].subs(sub) - b["vC"]) == 0 and sy["l"].subs(sub) == sp.Rational(18, 5)


def test_weight_rule():
    assert P.weight(Fr(1, 10)) == 1 and P.weight(3) == 30 and P.weight(20) == 200
    assert abs(P.arrow_len(30, 0.05) - 1.5) < 1e-12


def test_heavy_pulley_example_is_larger():
    from model import physics as ph
    h = ph.r143_2_heavy_pulley(6)
    assert h["F"] == 18 and h["dist"] == 4 and h["W"] == 72 and h["W"] > h["W0"] == 60


def test_combo_and_power_values():
    from model import physics as ph
    assert ph.combo_same_rope(24, "0.5", 3) == dict(F=4, dist=3, strands=6)
    assert ph.combo_separate(24, "0.5", 3)["F"] == 3 and ph.combo_separate(24, "0.5", 3)["dist"] == 4
    assert ph.r145_5()["t_C"] == 15 and ph.r145_6()["t_A"] == 12

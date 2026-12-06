"""天体・問題解説（後半）の答えの検査。独立の式（余弦定理・Fraction・sympy）で再計算して assert する。"""
import math
from fractions import Fraction as Fr
import pytest
import sympy as sp
from model import astro as A
from model import astro_prob_x2 as P


# ---------------------------------------------------------------- 月（p200-201, 202）
def test_moon_positions_are_counterclockwise_and_fig1_letters():
    # 図1: G(太陽側)=新月、公転の矢印 G→H→A→B→C→D→E→F（反時計回り）
    order = ["G", "H", "A", "B", "C", "D", "E", "F"]
    assert [P.ELONG_P1[k] for k in order] == [45.0 * i for i in range(8)]
    ang = [P.moon_screen_angle(P.ELONG_P1[k], P.SUN_SCREEN_ANGLE_P1) for k in order]
    assert all((b - a) % 360 == 45 for a, b in zip(ang, ang[1:]))           # 反時計回り（増える）
    assert P.moon_screen_angle(P.ELONG_P1["G"], 0) == 0                     # G は太陽側（右）
    assert P.moon_screen_angle(P.ELONG_P1["C"], 0) == 180                   # C は太陽の反対（左）= 満月
    # 練習2: 光は左から、B が太陽側
    assert P.moon_screen_angle(P.ELONG_P2["B"], 180) == 180
    assert P.moon_screen_angle(P.ELONG_P2["D"], 180) == 270                 # 下 = 上弦（反時計回り）


def test_p1_answers():
    a = P.p1_answers()
    assert a["1"]["choice"] == "エ" and a["1"]["pos"] == "H" and a["1"]["slot"]["when"] == "夕方"
    assert a["2"]["カ"] == "下弦の月" and a["2"]["キ"] == "満月"
    assert a["3"] == {"イ": "F", "ウ": "B", "カ": "E", "ク": "G"}
    assert a["4"]["オ"]["choice"] == "ウ" and a["4"]["キ"]["choice"] == "エ"
    assert a["5"]["choice1"] == "イ" and a["5"]["choice2"] == "ア" and a["5"]["grows"]
    assert a["7"]["choice"] == "エ"
    assert a["8"] == {"C": "d", "E": "e"}
    # 日没直後の月の方位は 西→南→東（角が減る）＝西から東へ
    az = [x[1] for x in P.sunset_moon_azimuths()]
    assert all(b < a_ for a_, b in zip(az, az[1:]))


def test_moon_p_point_matches_rotation_independently():
    """p は地球側の点。月が公転と同じ向き・周期で自転 → 位置角 θ のとき 地球向きの方向は θ+180°。
    自転角 = 公転角 だから A(90°) の下向き(270°)から (θ−90°) だけ回る。2通りの式が一致。"""
    for pos in ("C", "E"):
        E = P.ELONG_P1[pos]
        theta = P.moon_screen_angle(E, 0)
        assert (theta + 180) % 360 == pytest.approx(P.p_point_direction(E))


def test_moon_glyph_matches_independent_lit_fraction():
    for E in range(0, 360, 15):
        g = P.moon_glyph(E)
        f = (1 - sp.cos(sp.rad(E))) / 2
        assert g["frac"] == pytest.approx(float(f))
        if 0 < E < 180:
            assert g["side"] in ("R", None)


def test_p2_answers():
    a = P.p2_answers()
    assert a["1"] == "B" and a["2"] == "新月" and a["3"]["choice"] == "イ" and a["3"]["name"] == "上弦の月"
    assert a["3"]["pos"] == "D" and a["4"] == {"c1": "イ", "c2": "イ"}
    # 1週間 = 85.4°
    assert a["3"]["E"] == pytest.approx(85.42, abs=0.01)


def test_p3_lunar_eclipse():
    a = P.p3_answers()
    assert a["name"] == "満月" and a["glyph"] == "エ" and a["choice5"] == "イ"
    assert a["days_to_new"] == pytest.approx(14.75)
    # 本影の半径/月の半径 を 独立に（km）計算
    Re, Rm, Rs, D, d = 6371.0, 1737.4, 696000.0, 1.496e8, 384400.0
    assert a["umbra_over_moon"] == pytest.approx((Re - d * (Rs - Re) / D) / Rm)
    assert 2.4 < a["umbra_over_moon"] < 2.9
    # 月食の段階: 月は影の中心に対し 右(西側)→左へ（東へ進む）
    st = P.lunar_eclipse_stage_offsets()
    assert st["contact1"] > st["total_begin"] > st["mid"] > st["total_end"] > st["contact4"]


# ---------------------------------------------------------------- 金星（余弦定理で独立に）
def venus_independent(dphi_deg, a=0.72):
    """地球(1,0)、金星 半径a、角度差 Δ=φ_v−φ_e。d²=1+a²−2a cosΔ。cos(離角)=(1−a cosΔ)/d。cos(位相角)=(a²+d²−1)/(2ad)。"""
    D = math.radians(dphi_deg)
    d = math.sqrt(1 + a * a - 2 * a * math.cos(D))
    elong = math.degrees(math.acos((1 - a * math.cos(D)) / d))
    if math.sin(D) > 0:          # 金星が地球より先（反時計回りに進んだ側）→ 太陽の西（明けの明星）
        elong = -elong
    cos_i = (a * a + d * d - 1) / (2 * a * d)
    return d, elong, (1 + cos_i) / 2


@pytest.mark.parametrize("pe,pv", [(270, 135), (270, 225), (270, 283), (270, 40), (202, 158.05), (166, 100), (0, 316)])
def test_venus_matches_law_of_cosines(pe, pv):
    info = P.venus_info(pe, pv)
    d, el, fr = venus_independent(pv - pe)
    assert info["dist"] == pytest.approx(d, abs=1e-9)
    assert info["elong"] == pytest.approx(el, abs=1e-6)
    assert info["frac"] == pytest.approx(fr, abs=1e-9)


def test_p4():
    a = P.p4_answers()
    assert a["choice4"] == "ウ" and a["motion"] == "c"
    assert a["info"]["ウ"]["elong"] == pytest.approx(46.0, abs=0.1)       # 最大離角ちかく
    assert a["info"]["ウ"]["kind"] == "half" and a["info"]["ウ"]["side"] == "R"


def test_p5():
    a = P.p5_answers()
    assert a["choice1"] == "エ" and a["morning"] == ["D", "E", "F"]
    assert a["shape_A"] == "ウ" and a["shape_D"] == "イ" and a["hidden"] == "C"
    assert a["dist_D"] < a["dist_A"] and a["size_ratio"] > 4
    # 大きさ比 = 距離の逆比
    assert a["size_ratio"] == pytest.approx(a["dist_A"] / a["dist_D"])


def test_k31_q1_q2():
    q = P.k31_q1()
    assert q["choice_a"] == "ウ" and q["choice_b"] == "イ" and q["bigger"] == "b"
    assert q["b"]["frac"] == pytest.approx(0.5) and q["b"]["elong"] == pytest.approx(A.MAX_ELONGATION, abs=0.01)
    # 地球が36°進む間（36.5日）に金星は58.1°（36.2日）。2本の式（周期比）で同じ日数
    assert q["days_earth"] == pytest.approx(q["days_venus"], abs=0.5)
    m = P.k31_q2()
    assert m["choice_mercury"] == "ウ" and m["choice_jupiter"] == "オ"
    assert m["mercury_elong"] < 0 and abs(m["mercury_frac"] - 0.5) < 0.02
    assert m["tangent_check"] == pytest.approx(P.MERCURY_A_FIG, abs=0.005)       # sin(離角)=軌道半径
    assert m["jup_min_frac"] > 0.99


def test_max_elongation_47_deg_textbook():
    assert A.MAX_ELONGATION == pytest.approx(46.05, abs=0.05)                     # 教科書は約47°
    assert math.degrees(math.asin(sp.Rational(72, 100))) == pytest.approx(A.MAX_ELONGATION)


# ---------------------------------------------------------------- 課題32・33（Fraction）
def test_k32():
    q3 = P.k32_q3()
    assert q3["moon_km"] == Fr(375_000) and q3["moon_man_km"] == Fr(75, 2)        # 37.5万km
    q4 = P.k32_q4()
    assert q4["b"] == Fr(4200) and q4["ratio"] == Fr(33 * 15000, 4200) and q4["answer"] == 118
    assert sp.Rational(33 * 15000, 4200) == sp.Rational(825, 7)
    assert float(q4["ratio"]) == pytest.approx(117.857, abs=1e-3)


def test_k33():
    s = P.k33_steps()
    assert s["x"] == Fr(100, 62) and s["x_round"] == 1.6
    assert float(s["ang1"]) == pytest.approx(580.645, abs=1e-3) and s["ang1_int"] == 581
    assert s["rest"] == 221 and s["venus_m_int"] == 48 and s["earth_m"] == 30 and s["diff"] == 18
    assert float(s["earth_ang"]) == pytest.approx(223.2) and s["earth_ang_int"] == 223
    assert sp.Rational(360) / sp.Rational(62, 100) == sp.Rational(18000, 31)
    q = P.k33_q5()
    assert q["choice"] == "ウ"
    assert q["i1"]["frac"] < q["i0"]["frac"] and q["i1"]["size"] > q["i0"]["size"] and q["i1"]["visible"]
    # 教科書の丸め(30°,48°)でも同じ形
    assert q["i1_book"]["kind"] == "crescent" and q["i1_book"]["side"] == "R"
    # 公転角の差は 約18°（精密には 47.7−29.6）
    assert q["dV"] - q["dE"] == pytest.approx(18.1, abs=0.2)


# ---------------------------------------------------------------- 太陽・太陽系
def test_solar_system_tables():
    assert P.period_monotone_with_distance()
    assert P.kepler_check()
    assert P.PLANETS[3][2] == 1.88 and P.PLANETS[1][2] == 0.62               # 資料の値
    assert [p[4] for p in P.PLANETS] == ["地球型"] * 4 + ["木星型"] * 4
    assert P.SOLAR_BASIC["2-3"] == "水星" and P.SOLAR_BASIC["2-12"] == "水"


def test_sun_p3_half_degree():
    s = P.sun_p3()
    assert s["a3_2"] == Fr(1, 2) and s["a3_1"] == "イ" and s["a2"] == "西"
    assert P.earth_rotation_deg(2) == pytest.approx(0.5)
    # 太陽の見かけの直径 ≒ 0.53°（実測値）と同程度
    assert abs(s["sun_angular_diameter_deg"] - 0.5) < 0.05
    # 検算: 太陽の直径/距離 = 1.392e6/1.496e8 rad
    assert math.degrees(1.392e6 / 1.496e8) == pytest.approx(0.533, abs=0.002)


def test_sunspots_move_east_to_west_and_squash_at_limb():
    xs = [P.sunspot_xy(10, lon)[0] for lon in (-60, -30, 0, 30, 60)]
    assert all(b > a for a, b in zip(xs, xs[1:]))                 # 西へ（x 増）
    z_c, z_l = P.sunspot_xy(0, 0)[2], P.sunspot_xy(0, 80)[2]
    assert z_c == pytest.approx(1.0) and z_l < 0.2               # 周辺ではつぶれる＝球形の証拠


def test_lunar_option_logic():
    assert [k for k, v in P.LUNAR_OPTIONS.items() if P.lunar_option_physical(v)] == ["エ"]


def test_eclipse_schematic_geometry_in_lib():
    """lib の模式図の寸法（要件2）: 皆既は本影が地球表面より10%以上奥・見かけ 月＞太陽。月食は月が本影に入る。"""
    from lib import astro2d_x2 as L
    g = L.solar_geom_check()
    assert g.umbra_tip_margin >= 0.1 * g.Re and g.apparent_moon > g.apparent_sun
    h = L.lunar_geom_check()
    assert h.umbra_radius_at(h.d) >= h.Re


def test_disc_intersection_is_circle_arc_boundary():
    """月食の欠け際は 影の円の弧: 交わり領域の境界点が影の円(半径R)上に乗る点を含む。"""
    import numpy as np
    from lib import astro2d_x2 as L
    R = P.lunar_umbra_radius_over_moon_radius()
    poly = L.disc_intersection((0, 0), 1.0, (-(R + 1.0) + 0.8, 0), R)
    assert poly is not None
    on_shadow = [p for p in poly if abs(np.hypot(p[0] + (R + 1.0) - 0.8, p[1]) - R) < 1e-6]
    assert len(on_shadow) > 10
    assert L.disc_intersection((0, 0), 1.0, (-(R + 1.0) - 0.1, 0), R) is None


def test_k31_method_relations():
    m = P.k31_method()
    assert m["ok"]
    assert abs(m["max_elong"] - 46.05) < 0.01 and m["book_max_elong"] == 47
    i = m["info"]
    assert i["A"]["elong"] > 0 and i["B"]["elong"] > 0 and i["C"]["elong"] > 0      # すべて太陽の東＝よいの明星側


def test_k32_k33_values():
    from fractions import Fraction as Fr
    q3, q4 = P.k32_q3(), P.k32_q4()
    assert q3["moon_km"] == 375000 and q4["answer"] == 118
    assert q4["ratio"] == Fr(33 * 15000, 4200)
    s = P.k33_steps()
    assert s["ang1_int"] == 581 and s["rest"] == 221 and (s["venus_m_int"], s["earth_m"], s["diff"]) == (48, 30, 18)
    assert s["earth_ang_int"] == 223
    assert P.k33_q5()["choice"] == "ウ"


def test_solar_values():
    assert P.sun_p1()["temp"] == 6000 and P.sun_p2()["c2"] == "イ" and P.sun_p2()["c3"] == "ア"
    s3 = P.sun_p3()
    assert s3["a2"] == "西" and s3["a3_1"] == "イ" and s3["a3_2_float"] == 0.5
    assert P.kepler_check() and P.period_monotone_with_distance()
